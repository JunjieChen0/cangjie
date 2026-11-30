"""投稿前修订实验（results/revision/）的统计，按 docs/修订实验方案.md 预先设定实现（只读结果文件，不调用 API）。

- 族 B（调用预算，第二节）：Doubao-Seed-2.1-lite、DeepSeek-V4.1-Flash、GPT-6-Luna 的 ClassEval direct 内
  B1 agent15 vs raw15、B2 raw15 vs raw、B3 agent15 vs rag15、B4 rag15 vs rag，共 12 个比较，族内 Holm。
  GPT-6-Luna 按第十二节用 MyUSAPI 上的 5 种反馈（results/revision/）；AMR 上原有的 raw、rag、agent15 作敏感性分析。
- 判定：第十二节（GPT-6-Luna 补跑 9 组）与第三节（Kimi Linux 重跑替换）的预先设定规则，由数据直接计算。
- 敏感性分析（第四节）：与 G / A / R 合并 Holm；去掉不稳定题与超时题（API 超时与 cjc 超时）；再去掉 ClassEval 48、53；
  置换 100,000 次。另有第五节的返回标识敏感性分析与第三节的 Kimi 敏感性分析。
- 只做描述（第五、九、十节）：各组通过率与含第 0 轮的每解一题成本、逐轮曲线、前 5 轮一致性、返回标识分布。

须先运行 review_stats.py（合并 Holm 与 Kimi 敏感性分析读取 results/stats/review_stats.json）。
用法：python src/revision_stats.py   # → results/stats/revision_stats.{md,json}
"""
from __future__ import annotations

import json
import os
import statistics as st
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import review_stats as R  # noqa: E402
from extra_stats import bootstrap_ci, fmt_p, holm  # noqa: E402
from run_matrix import N_TASKS  # noqa: E402
from stage3_stats import FLAKY, compare, load_groups, per_problem_diff, sign_flip_p, summarize  # noqa: E402

ALPHA = 0.05
OUT = os.path.join(R.RESULTS, "stats")
REV = os.path.join(R.RESULTS, "revision")
OLD_BASES = tuple(os.path.join(R.RESULTS, d) for d in ("review", "stage3", "original30"))   # 与 load_all 的取数顺序一致
CELL = ("ce", "direct")
B_MODELS = ("doubao21l", "ds_v41f", "gpt6l")
B_PAIRS = (("agent15", "raw15"), ("raw15", "raw"), ("agent15", "rag15"), ("rag15", "rag"))
B_ID = {p: f"B{i + 1}" for i, p in enumerate(B_PAIRS)}
NEW_ARMS, OLD_ARMS = ("raw15", "rag15"), ("raw", "rag", "agent15")
GPT = "gpt6l"                                       # 第十二节：raw、rag、agent15 在 MyUSAPI 上补跑
KNOWN_DEFECT = frozenset({"48", "53"})              # 第四节第 3 条（同补充实验统计方案第十节）
N_PERM_BIG = 100_000
TOKEN_TOL = 0.25                                    # 第十二节判定 2
FIRST5, CONSIST_MAX = 5, 5.0                        # 第九节第 4 条
# 第五节：与请求模型一致的返回标识。火山方舟 Coding Plan 返回不带版本号的标识，与带版本号的 Agent Plan
# 按同一渠道处理（docs/实验偏离记录.md 第 7 节）；其余标识（DeepSeek 的 DMXAPI 段）记为不一致。
SAME_MODEL_IDS = {"doubao21l": frozenset({"doubao-seed-2-1-lite-260915", "doubao-seed-2-1-lite"}),
                  "ds_v41f": frozenset({"deepseek-v4-1-flash-261017", "deepseek-v4-1-flash"}),
                  "gpt6l": frozenset({"gpt-6-luna"}),
                  "kimik31p": frozenset({"kimi-k3-1-pro-261024", "kimi-k3.1-pro"})}
KIMI_CELL = ("kimik31p", "ce", "direct")
KIMI_ID, KIMI_TEMP = "kimi-k3-1-pro-261024", [1.0]  # 第三节判定
KIMI_MIXED_ROWS = {1: 13, 2: 13}                    # blind_rep1、rep2 的前 13 行在 Coding Plan 上（偏离记录第 7 节）


# ---------------------------------------------------------------- 读取
def run_path(key: tuple, rep: int, bases: tuple[str, ...]) -> str:
    for base in bases:
        p = os.path.join(base, "runs", f"{'_'.join(key)}_rep{rep}.jsonl")
        if os.path.exists(p):
            return p
    raise FileNotFoundError(f"{'_'.join(key)}_rep{rep}")


def read_summary(key: tuple, rep: int, bases: tuple[str, ...]) -> dict:
    with open(run_path(key, rep, bases)[: -len(".jsonl")] + ".summary.json", encoding="utf-8") as f:
        return json.load(f)


def cjc_timeout_ids(rows: dict[str, dict]) -> frozenset:
    return frozenset(i for i, r in rows.items()
                     if any(h.get("failure_kind") == "timeout" for h in r.get("history") or []))


def with_cjc_timeouts(groups: dict, bases: dict) -> dict:
    """timeout_ids 再并入 cjc 超时的题（第十二节：负载造成的 cjc 超时由第四节第 2 条覆盖）。"""
    out = {}
    for k, reps in groups.items():
        out[k] = {}
        for rep, d in reps.items():
            ids = cjc_timeout_ids(R._rows(run_path(k, rep, bases[k])))
            out[k][rep] = {**d, "timeout_ids": d["timeout_ids"] | ids, "cjc_timeouts": len(ids)}
    return out


def family_b(rev: dict, old: dict, gpt_from_revision: bool = True) -> tuple[dict, dict]:
    """族 B 的 15 个配置（3 模型 × 5 反馈）及各自的数据目录；缺组时报 KeyError。"""
    g, bases = {}, {}
    for m in B_MODELS:
        for fb in NEW_ARMS + OLD_ARMS:
            k = (m, *CELL, fb)
            use_rev = fb in NEW_ARMS or (m == GPT and gpt_from_revision)
            g[k], bases[k] = (rev if use_rev else old)[k], ((REV,) if use_rev else OLD_BASES)
    return with_cjc_timeouts(g, bases), bases


def rows_of(key: tuple, bases: dict, g: dict) -> list[dict[str, dict]]:
    return [R._rows(run_path(key, rep, bases[key])) for rep in sorted(g[key])]


# ---------------------------------------------------------------- 比较
def b_compare(g: dict, excl=None, drop_timeouts: bool = False) -> list[dict]:
    """逐个比较调用 compare（excl(model, a, b) 给出该比较要去掉的题），再在 12 个比较内做 Holm。"""
    rows = []
    for m in B_MODELS:
        for a, b in B_PAIRS:
            ka, kb = (m, *CELL, a), (m, *CELL, b)
            ex = excl(m, a, b) if excl else frozenset()
            rows += [{**r, "id": B_ID[(a, b)]} for r in
                     compare({ka: g[ka], kb: g[kb]}, exclude={"ce": ex}, drop_timeouts=drop_timeouts, pairs=((a, b),))]
    for r, ph in zip(rows, holm([r["p"] for r in rows])):
        r["p_holm"] = ph
    return rows


def b_big_perm(g: dict) -> list[dict]:
    rows = [{"model": m, "id": B_ID[(a, b)],
             "p": sign_flip_p(per_problem_diff(g[(m, *CELL, a)], g[(m, *CELL, b)]), n_perm=N_PERM_BIG)}
            for m in B_MODELS for a, b in B_PAIRS]
    for r, ph in zip(rows, holm([r["p"] for r in rows])):
        r["p_holm"] = ph
    return rows


def merged_holm(b_rows: list[dict], gar_rows: list[dict]) -> dict:
    """第四节第 1 条：族 B 与 G / A / R 的全部比较合并做一次 Holm。"""
    ph = holm([r["p"] for r in gar_rows] + [r["p"] for r in b_rows])
    n = len(gar_rows)
    return {"n_gar": n, "sig_gar": sum(p < ALPHA for p in ph[:n]), "b_p_holm": ph[n:]}


# ---------------------------------------------------------------- 返回标识（第五、十节）
def served_class(ids: list[str], same: frozenset) -> str:
    s = set(ids)
    return "none" if not s else "same" if s <= same else "other" if not s & same else "mixed"


def served_table(rev: dict) -> list[dict]:
    """修订目录中每组：题次按返回标识分为一致 / 不一致 / 两者都有 / 无修复调用（第 0 轮即通过）。"""
    out = []
    for k in sorted(rev):
        same = SAME_MODEL_IDS.get(k[0], frozenset())
        for rep in sorted(rev[k]):
            c, ids = Counter(), Counter()
            for r in R._rows(run_path(k, rep, (REV,))).values():
                s = list(r.get("served_models") or [])
                ids.update(s)
                c[served_class(s, same)] += 1
            out.append({"group": f"{'_'.join(k)}_rep{rep}", **{x: c[x] for x in ("same", "other", "mixed", "none")},
                        "ids": dict(sorted(ids.items()))})
    return out


def mismatch_ids(rows: list[dict[str, dict]], same: frozenset) -> frozenset:
    """任一次重复中有不一致返回标识的题（没有返回标识记录的旧组为空集）。"""
    return frozenset(i for rr in rows for i, r in rr.items() if set(r.get("served_models") or []) - same)


# ---------------------------------------------------------------- 判定
def median_tokens_per_call(rows: list[dict[str, dict]]) -> float:
    return st.median(r["usage"]["completion_tokens"] / r["rounds_used"]
                     for rr in rows for r in rr.values() if r.get("rounds_used", 0) >= 1)


def gpt_redo_check(rev: dict) -> dict:
    """第十二节判定 1、2（第 1 条中的「全部在 MyUSAPI 上完成」以偏离记录为准，数据中无渠道字段）。"""
    bases = {k: (REV,) for k in rev}
    base = median_tokens_per_call([rr for fb in NEW_ARMS for rr in rows_of((GPT, *CELL, fb), bases, rev)])
    groups = []
    for fb in OLD_ARMS:
        k = (GPT, *CELL, fb)
        for rep in sorted(rev.get(k, {})):
            s = read_summary(k, rep, (REV,))
            med = median_tokens_per_call([R._rows(run_path(k, rep, (REV,)))])
            groups.append({"group": f"{'_'.join(k)}_rep{rep}", "n": s["n"], "errors": s["errors"],
                           "served_models": s.get("served_models"), "temperature_used": s.get("temperature_used"),
                           "median_tokens_per_call": round(med, 2), "rel": round(med / base - 1, 6)})
    c1 = len(groups) == 9 and all(x["n"] == N_TASKS["ce"] and x["errors"] == 0 and x["served_models"] == ["gpt-6-luna"]
                                  and x["temperature_used"] == [0.3] for x in groups)
    c2 = len(groups) == 9 and all(abs(x["rel"]) <= TOKEN_TOL for x in groups)
    return {"baseline_median": round(base, 2), "groups": groups, "c1": c1, "c2": c2, "pass": c1 and c2}


def kimi_check(rev: dict) -> dict:
    groups = []
    for k in sorted(x for x in rev if x[:3] == KIMI_CELL):
        for rep in sorted(rev[k]):
            s = read_summary(k, rep, (REV,))
            groups.append({"group": f"{'_'.join(k)}_rep{rep}", "served_models": s.get("served_models"),
                           "temperature_used": s.get("temperature_used")})
    ok = len(groups) == 6 and all(x["served_models"] == [KIMI_ID] and x["temperature_used"] == KIMI_TEMP for x in groups)
    return {"groups": groups, "replace": ok}


# ---------------------------------------------------------------- 描述
def first5_diffs(early_rows: list[dict[str, dict]], late: list[dict[str, bool]]) -> list[float]:
    """每题：15 轮组各次重复「前 5 轮内通过」的平均 − 5 轮组各次重复通过的平均。"""
    early = [{i: bool(r["passed"]) and r.get("rounds_used", 0) <= FIRST5 for i, r in rr.items()} for rr in early_rows]
    ids = sorted(set.intersection(*(set(x) for x in early + late)))
    return [st.mean(x[i] for x in early) - st.mean(x[i] for x in late) for i in ids]


def first5(g: dict, bases: dict, model: str, long: str, short: str) -> dict:
    """第九节第 4 条（只报告）。"""
    ks = (model, *CELL, short)
    diffs = first5_diffs(rows_of((model, *CELL, long), bases, g), [g[ks][rep]["passed"] for rep in sorted(g[ks])])
    mean, lo, hi = bootstrap_ci(diffs)
    return {"model": model, "long": long, "short": short, "n": len(diffs), "diff": round(mean, 2),
            "ci_lo": round(lo, 2), "ci_hi": round(hi, 2), "meets_rule": lo <= 0 <= hi and abs(mean) <= CONSIST_MAX}


# ---------------------------------------------------------------- Kimi 敏感性分析（第三节）
def _ckey(r: dict) -> tuple:
    return r["family"], r["model"], r["ds"], r["prompt"], r["a"], r["b"]


def resub_holm(review_comps: list[dict], new_p: dict[tuple, float]) -> dict[tuple, tuple[float, float]]:
    """把 new_p 中比较的 p 换入 review 的比较，重做族内与 G / A / R 合并 Holm，返回被换比较的 (p_holm, p_holm_all)。"""
    ps = [new_p.get(_ckey(r), r["p"]) for r in review_comps]
    within = [0.0] * len(ps)
    for fam in {r["family"] for r in review_comps}:
        idx = [i for i, r in enumerate(review_comps) if r["family"] == fam]
        for i, ph in zip(idx, holm([ps[i] for i in idx])):
            within[i] = ph
    allp = holm(ps)
    return {_ckey(r): (within[i], allp[i]) for i, r in enumerate(review_comps) if _ckey(r) in new_p}


def mixed_rep_diffs(a: dict, b: dict, drop_b: dict[int, set]) -> list[float]:
    """A − B 每题平均通过之差；B 中 drop_b[rep] 的题次不计入，这些题只用 B 的其余重复求平均。"""
    ids = set.intersection(*(set(a[r]["passed"]) for r in a), *(set(b[r]["passed"]) for r in b))
    return [st.mean(a[r]["passed"][i] for r in a) - st.mean(b[r]["passed"][i] for r in b if i not in drop_b.get(r, ()))
            for i in sorted(ids)]


def kimi_sensitivity(old: dict, rev: dict, review_comps: list[dict]) -> list[dict]:
    sub = {**{k: v for k, v in old.items() if k[:3] == KIMI_CELL}, **{k: v for k, v in rev.items() if k[:3] == KIMI_CELL}}
    linux = []
    for fam, (_, pairs) in R.FAMILIES.items():
        linux += [{**r, "family": fam, "variant": "linux"} for r in compare(sub, pairs=pairs)
                  if {"blind", "agent"} & {r["a"], r["b"]}]
    drop = {}
    for rep, n in KIMI_MIXED_ROWS.items():
        with open(run_path((*KIMI_CELL, "blind"), rep, (REV,)), encoding="utf-8") as f:
            drop[rep] = {str(json.loads(line)["id"]) for line in f.readlines()[:n]}
    diffs = mixed_rep_diffs(sub[(*KIMI_CELL, "raw")], sub[(*KIMI_CELL, "blind")], drop)
    mean, lo, hi = bootstrap_ci(diffs)
    mixed = {"family": "G", "model": KIMI_CELL[0], "ds": KIMI_CELL[1], "prompt": KIMI_CELL[2], "a": "raw", "b": "blind",
             "n": len(diffs), "diff": round(mean, 2), "ci_lo": round(lo, 2), "ci_hi": round(hi, 2),
             "p": sign_flip_p(diffs), "variant": "linux_drop_coding_plan_rows"}
    adj = resub_holm(review_comps, {_ckey(r): r["p"] for r in linux})
    adj_mixed = resub_holm(review_comps, {**{_ckey(r): r["p"] for r in linux}, _ckey(mixed): mixed["p"]})
    rows = [{**r, "p_holm": adj[_ckey(r)][0], "p_holm_all": adj[_ckey(r)][1]} for r in linux]
    rows.append({**mixed, "p_holm": adj_mixed[_ckey(mixed)][0], "p_holm_all": adj_mixed[_ckey(mixed)][1]})
    win = {_ckey(r): r for r in review_comps}
    return [{**r, "windows": {k: win[_ckey(r)][k] for k in ("diff", "ci_lo", "ci_hi", "p", "p_holm", "p_holm_all")}}
            for r in rows]


# ---------------------------------------------------------------- 主流程
def run() -> dict:
    rev = load_groups(REV)
    review, olds = R.bases(False)
    old = R.load_all(review, olds, N_TASKS)
    with open(os.path.join(OUT, "review_stats.json"), encoding="utf-8") as f:
        review_comps = json.load(f)["comparisons"]
    g, bases = family_b(rev, old)
    g_amr, bases_amr = family_b(rev, old, gpt_from_revision=False)
    main = b_compare(g)
    merged = merged_holm(main, review_comps)
    main = [{**r, "p_holm_merged": ph} for r, ph in zip(main, merged["b_p_holm"])]
    mism = {k: mismatch_ids(rows_of(k, bases, g), SAME_MODEL_IDS[k[0]]) for k in g}
    r0 = R.load_all_r0(review, olds)
    rates = R.load_shared_r0_rates(review, olds)
    amr_rows = [{**s, "source": "AMR"} for s in R.with_shared_r0(summarize(g_amr, r0), rates)
                if s["model"] == GPT and s["feedback"] in OLD_ARMS]
    return {
        "gpt_redo_check": gpt_redo_check(rev),
        "kimi_check": kimi_check(rev),
        "summary": [{**s, "source": "MyUSAPI" if s["model"] == GPT else "",
                     "cjc_timeouts": sum(d["cjc_timeouts"] for d in g[(s["model"], s["ds"], s["prompt"], s["feedback"])].values())}
                    for s in R.with_shared_r0(summarize(g, r0), rates)] + amr_rows,
        "family_b": main,
        "merged": {"n_gar": merged["n_gar"], "sig_gar": merged["sig_gar"]},
        "gpt_amr": [r for r in b_compare(g_amr) if r["model"] == GPT],
        "sens_flaky_timeouts": b_compare(g, excl=lambda m, a, b: FLAKY["ce"], drop_timeouts=True),
        "sens_known_defects": b_compare(g, excl=lambda m, a, b: FLAKY["ce"] | KNOWN_DEFECT, drop_timeouts=True),
        "sens_perm_100k": b_big_perm(g),
        "sens_served": b_compare(g, excl=lambda m, a, b: mism[(m, *CELL, a)] | mism[(m, *CELL, b)]),
        "served_excluded": {"_".join(k): sorted(v, key=int) for k, v in mism.items() if v},
        "first5": [first5(g, bases, m, lg, sh) for m in B_MODELS for lg, sh in (("raw15", "raw"), ("rag15", "rag"))]
                  + [{**first5(g_amr, bases_amr, GPT, lg, sh), "short_from": "AMR"} for lg, sh in (("raw15", "raw"), ("rag15", "rag"))],
        "served": served_table(rev),
        "kimi_sensitivity": kimi_sensitivity(old, rev, review_comps),
    }


# ---------------------------------------------------------------- 输出
def _ci(r: dict) -> str:
    return f"{r['diff']:+.2f} [{r['ci_lo']:+.2f}, {r['ci_hi']:+.2f}]"


def _dp(r: dict | None, with_n: bool = False) -> str:
    if not r:
        return "—"
    return f"{r['diff']:+.2f} / {fmt_p(r['p_holm'])}" + (f"（{r['n']} 题）" if with_n else "")


def _verdict_md(res: dict) -> list[str]:
    gc, kc = res["gpt_redo_check"], res["kimi_check"]
    rel = [x["rel"] for x in gc["groups"]]
    gpt = "用 MyUSAPI 上的 5 种反馈进入主分析" if gc["pass"] else "按第九节退路作敏感性分析"
    kimi = ("满足，主分析替换为 Linux 重跑" if kc["replace"] else
            f"不满足（返回标识不全为 `{KIMI_ID}`），主分析保留 Windows 运行，Linux 重跑作敏感性分析（第 8 节）")
    return ["## 1. 预先设定的判定", "",
            f"- **第十二节（GPT-6-Luna MyUSAPI 补跑 9 组）**：判定 1 {'满足' if gc['c1'] else '不满足'}，"
            f"判定 2 {'满足' if gc['c2'] else '不满足'}（基准中位数 {gc['baseline_median']}，"
            f"各组相对偏差 {min(rel):+.1%} 至 {max(rel):+.1%}）→ GPT-6-Luna 的 B1–B4 {gpt}。",
            f"- **第三节（Kimi Linux 重跑）**：{kimi}。", ""]


def _summary_md(res: dict) -> list[str]:
    L = ["## 2. 族 B 各配置（ClassEval direct）", "",
         "| 模型 | 反馈 | 渠道 | 重复 | R0 | 末轮均值 ± sd | API 超时题次 | cjc 超时题次 | 美元/解（含 R0） |",
         "|---|---|---|---|---|---|---|---|---|"]
    for s in res["summary"]:
        yps = f"{s['usd_per_solve_with_r0']:.4f}" if s.get("usd_per_solve_with_r0") is not None else "—"
        L.append(f"| {s['model']} | {s['feedback']} | {s['source'] or '—'} | {s['reps']} | {s['r0']:.2f} | "
                 f"{s['r5_mean']:.2f} ± {s['r5_sd']:.2f} | {s['timeouts']} | {s.get('cjc_timeouts', '—')} | {yps} |")
    return L + ["", "GPT-6-Luna 两个渠道的每解一题成本不直接比较（第十一节）。", ""]


def _family_md(res: dict) -> list[str]:
    L = [f"## 3. 族 B 主分析（{len(res['family_b'])} 个比较，族内 Holm）", "",
         f"合并 Holm：族 B 与 review_stats 中 G / A / R 的 {res['merged']['n_gar']} 个比较一起校正（第四节第 1 条）；"
         f"合并后 G / A / R 中显著 {res['merged']['sig_gar']} 个。", "",
         "| 编号 | 模型 | A vs B | 题数 | 差值 [95% CI] | p | p(Holm，族内) | p(Holm，合并) |", "|---|---|---|---|---|---|---|---|"]
    L += [f"| {r['id']} | {r['model']} | {r['a']} vs {r['b']} | {r['n']} | {_ci(r)} | {fmt_p(r['p'])} | "
          f"{fmt_p(r['p_holm'])} | {fmt_p(r['p_holm_merged'])} |" for r in res["family_b"]]
    L += ["", "预先约定：B1、B3 都不显著时，只能说「在 15 次调用下未检出自主检索的优势」，不能说「两者等价」。", "",
          "## 4. 敏感性分析", "",
          "各列为 差值 / p(Holm，12 个比较内)。① GPT-6-Luna 的 raw、rag、agent15 改用 AMR 上的原有组；"
          "② 去掉不稳定题 ClassEval 58 与比较中任一组 API 或 cjc 超时的题；③ 在②的基础上再去掉 ClassEval 48、53；"
          "④ 置换 100,000 次（只列 p(Holm)）；⑤ 去掉返回标识与请求模型不一致的题次（第五节，见第 7 节）。", "",
          "| 编号 | 模型 | ① AMR | ② 不稳定 + 超时 | ③ 再去 48、53 | ④ 10 万次置换 | ⑤ 返回标识 |", "|---|---|---|---|---|---|---|"]
    amr = {(r["model"], r["id"]): r for r in res["gpt_amr"]}
    for r, s2, s3, s4, s5 in zip(res["family_b"], res["sens_flaky_timeouts"], res["sens_known_defects"],
                                 res["sens_perm_100k"], res["sens_served"]):
        L.append(f"| {r['id']} | {r['model']} | {_dp(amr.get((r['model'], r['id'])))} | {_dp(s2, True)} | "
                 f"{_dp(s3, True)} | {fmt_p(s4['p_holm'])} | {_dp(s5, True)} |")
    return L + [""]


def _describe_md(res: dict) -> list[str]:
    L = ["## 5. 前 5 轮一致性（第九节第 4 条、第十节、第十二节；只报告，不作判定）", "",
         "每题 15 轮组「前 5 轮内通过」的平均 − 5 轮组的平均通过；参考规则：CI 含 0 且 |差值| ≤ 5 个百分点。", "",
         "| 模型 | 比较 | 题数 | 差值 [95% CI] | 符合参考规则 |", "|---|---|---|---|---|"]
    L += [f"| {r['model']} | {r['long']}（前 5 轮） vs {r['short']}{'（AMR）' if r.get('short_from') else ''} | {r['n']} | "
          f"{_ci(r)} | {'是' if r['meets_rule'] else '否'} |" for r in res["first5"]]
    L += ["", "## 6. 逐轮累计通过率（3 次重复平均）", "", "| 模型 | 反馈 | 第 0–15 轮 |", "|---|---|---|"]
    L += [f"| {s['model']} | {s['feedback']} | {' '.join(f'{x:.1f}' for x in s['curve_mean'])} |"
          for s in res["summary"] if s["feedback"] in ("raw15", "rag15", "agent15") and s["source"] != "AMR"]
    L += ["", "## 7. 返回标识（第五、十节，results/revision/ 各组）", "",
          "题次按修复调用的返回标识分类：一致 = 请求的模型名，或火山方舟 Coding Plan 返回的无版本号标识（偏离记录第 7 节）；"
          "不一致 = 其他标识；无调用 = 第 0 轮即通过。", "",
          "| 组 | 一致 | 不一致 | 两者都有 | 无调用 | 出现的标识（题次） |", "|---|---|---|---|---|---|"]
    L += [f"| {r['group']} | {r['same']} | {r['other']} | {r['mixed']} | {r['none']} | "
          f"{'；'.join(f'`{k}` {v}' for k, v in r['ids'].items())} |" for r in res["served"]]
    ex = "；".join(f"{k} {len(v)} 题" for k, v in res["served_excluded"].items()) or "无"
    return L + ["", f"⑤ 中各配置有不一致返回标识的题：{ex}（比较时两组的并集同时去掉）。", ""]


def _kimi_md(res: dict) -> list[str]:
    L = ["## 8. Kimi-K3.1-Pro ClassEval direct：Linux 重跑（敏感性分析）", "",
         "主分析用 Windows 运行（results/review/）。p(Holm) 为把这一格的比较换入后，族内与 G / A / R 合并重做的结果；"
         "「去掉 Coding Plan 行」：blind_rep1、rep2 前 13 行的题只用其余重复求平均（第三节）。", "",
         "| 族 | A vs B | 版本 | 题数 | 差值 [95% CI] | p(Holm，族内) | p(Holm，合并) | Windows：差值 / p(Holm，族内) |",
         "|---|---|---|---|---|---|---|---|"]
    for r in res["kimi_sensitivity"]:
        ver = "Linux" if r["variant"] == "linux" else "Linux，去掉 Coding Plan 行"
        L.append(f"| {r['family']} | {r['a']} vs {r['b']} | {ver} | {r['n']} | {_ci(r)} | {fmt_p(r['p_holm'])} | "
                 f"{fmt_p(r['p_holm_all'])} | {_dp(r['windows'])} |")
    return L + [""]


def write_markdown(res: dict) -> str:
    L = ["# 修订实验统计（自动生成）", "",
         "按 docs/修订实验方案.md 计算；方法同 stage3_stats（按题平均 3 次重复后求差，bootstrap CI 与符号翻转置换检验均为 seed 0、10000 次）。", ""]
    return "\n".join(L + _verdict_md(res) + _summary_md(res) + _family_md(res) + _describe_md(res) + _kimi_md(res))


def main():
    res = run()
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "revision_stats.json"), "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    with open(os.path.join(OUT, "revision_stats.md"), "w", encoding="utf-8") as f:
        f.write(write_markdown(res))
    print(f"族 B {len(res['family_b'])} 个比较；第十二节判定 {'通过' if res['gpt_redo_check']['pass'] else '未通过'}；"
          f"Kimi 替换 {'是' if res['kimi_check']['replace'] else '否'} → {OUT}/revision_stats.md")


if __name__ == "__main__":
    main()
