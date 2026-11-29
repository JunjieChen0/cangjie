"""JSS 转投 G3 前置：用 cjc 实机重跑抽检已记录的判定结果（只读原始结果；不调用 API）。

复跑集合（按 (数据集, 题号, 是否全测试, 代码 SHA-256) 去重）：
  original30  全部 Original-30 通过代码（original30 目录与九模型矩阵中的 or 格）
  revision    全部 revision 通过代码（ClassEval 全测试）
  suspicious  oracle_audit.py 静态扫描命中的全部通过代码
  stratified  stage3 / review 按 (目录, 数据集, 原判定) 分层随机抽样，每层 PER_STRATUM 份，seed 0
已知不稳定题（HumanEval 20、ClassEval 58）每份代码重复 FLAKY_REPEATS 次。
评测与 repair.evaluate 相同：全测试模式逐个测试拼接编译运行，否则拼接 data 加载的单个测试。

用法：
  python src/oracle_rerun.py build                     # → results/stats/derived_v15/oracle_rerun/jobs.jsonl
  python src/oracle_rerun.py run --tag linux -j 4      # 需 cjc；断点续跑 → results_<tag>.jsonl
  python src/oracle_rerun.py compare                   # → results/stats/oracle_rerun.{json,md}
  python src/oracle_rerun.py recheck-timeouts --tag linux   # 需 cjc、空闲主机；→ timeout_recheck_<tag>.jsonl
"""
from __future__ import annotations

import argparse
import json
import os
import random
import sys
import threading
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oracle_audit as O  # noqa: E402

DIR = os.path.join(O.OUT, "derived_v15", "oracle_rerun")
JOBS = os.path.join(DIR, "jobs.jsonl")
SEED = 0
PER_STRATUM = 100
FLAKY = {("he", "20"), ("ce", "58")}
FLAKY_REPEATS = 3


def job_key(ds: str, tid: str, all_tests: bool, code_sha: str) -> str:
    return f"{ds}|{tid}|{int(all_tests)}|{code_sha}"


def collect(files, suspicious: set[str]) -> tuple[dict, dict]:
    """jobs: key → job；strata: (目录, 数据集, 原判定) → 该层全部 key（供抽样）。"""
    jobs, strata = {}, defaultdict(set)
    for stage, path in files:
        cell, _, _ = O.parse_name(path)
        ds = cell.split("_")[-2]
        name = os.path.basename(path)[: -len(".jsonl")]
        for rec in O.read_jsonl(path):
            if not rec["history"]:
                continue
            last = rec["history"][-1]
            code, all_tests = last["code"], "status" in last
            digest = O.sha(code)
            key = job_key(ds, str(rec["id"]), all_tests, digest)
            job = jobs.setdefault(key, {"key": key, "ds": ds, "id": str(rec["id"]), "all_tests": all_tests,
                                        "code": code, "orig": [], "sets": set()})
            job["orig"].append([stage, name, rec["passed"]])
            if rec["passed"]:
                if ds == "or":
                    job["sets"].add("original30")
                if stage == "revision":
                    job["sets"].add("revision")
                if digest in suspicious:
                    job["sets"].add("suspicious")
            if stage in ("stage3", "review"):
                strata[(stage, ds, rec["passed"])].add(key)
    return jobs, strata


def select(jobs: dict, strata: dict, per_stratum: int = PER_STRATUM, seed: int = SEED) -> list[dict]:
    rng = random.Random(seed)
    for s in sorted(strata, key=str):
        keys = sorted(strata[s])
        for k in rng.sample(keys, min(per_stratum, len(keys))):
            jobs[k]["sets"].add("stratified")
    out = []
    for k in sorted(jobs):
        j = jobs[k]
        if j["sets"]:
            out.append({**j, "sets": sorted(j["sets"]),
                        "repeats": FLAKY_REPEATS if (j["ds"], j["id"]) in FLAKY else 1})
    return out


def cmd_build() -> None:
    with open(os.path.join(O.OUT, "oracle_audit.json"), encoding="utf-8") as f:
        suspicious = set(json.load(f)["records"]["suspicious_passed_codes"])
    jobs, strata = collect(O.run_files(), suspicious)
    sel = select(jobs, strata)
    os.makedirs(DIR, exist_ok=True)
    with open(JOBS, "w", encoding="utf-8", newline="\n") as f:
        for j in sel:
            f.write(json.dumps(j, ensure_ascii=False) + "\n")
    print(len(sel), Counter(s for j in sel for s in j["sets"]), Counter(j["ds"] for j in sel))


def load_items() -> dict[str, dict]:
    from data import load_classeval, load_humaneval, load_original30
    from reeval_classeval import load_classeval_tests
    ce_tests = load_classeval_tests()
    items = {}
    for ds, loader in (("he", load_humaneval), ("ce", load_classeval), ("or", load_original30)):
        for k, v in loader().items():
            items[f"{ds}|{k}"] = dict(v, tests=ce_tests[str(k)]["tests"]) if ds == "ce" else v
    return items


def evaluate(job: dict, item: dict) -> dict:
    from runner import compile_and_run
    if job["all_tests"]:
        res = [compile_and_run(job["code"] + "\n" + t) for t in item["tests"]]
        status = [r.passed for r in res]
        kinds = sorted({r.failure_kind for r in res if not r.passed})
        return {"passed": all(status), "status": status, "kinds": kinds}
    r = compile_and_run(job["code"] + "\n" + item["test"])
    return {"passed": r.passed, "kinds": [] if r.passed else [r.failure_kind]}


def cmd_run(tag: str, jobs_n: int, limit: int | None, stages: set[str] | None = None) -> None:
    out = os.path.join(DIR, f"results_{tag}.jsonl")
    done = set()
    if os.path.exists(out):
        done = {(r["key"], r["rep"]) for r in O.read_jsonl(out)}
    items = load_items()
    jobs = [j for j in O.read_jsonl(JOBS) if not stages or any(s in stages for s, _, _ in j["orig"])]
    todo = [(j, rep) for j in jobs for rep in range(j["repeats"]) if (j["key"], rep) not in done]
    todo = todo[:limit] if limit else todo
    lock = threading.Lock()
    print(f"[{tag}] 待跑 {len(todo)}，已完成 {len(done)}", flush=True)
    with ThreadPoolExecutor(jobs_n) as ex, open(out, "a", encoding="utf-8", newline="\n") as f:
        futs = {ex.submit(evaluate, j, items[f"{j['ds']}|{j['id']}"]): (j, rep) for j, rep in todo}
        for n, fut in enumerate(as_completed(futs), 1):
            j, rep = futs[fut]
            with lock:
                f.write(json.dumps({"key": j["key"], "rep": rep, **fut.result()}) + "\n")
                f.flush()
            if n % 200 == 0:
                print(f"[{tag}] {n}/{len(todo)}", flush=True)


def has_timeout(rec: dict) -> bool:
    """失败记录的最后一轮是否涉及运行超时（全测试模式下超时可能只出现在反馈文字中）。"""
    if rec["passed"] or not rec["history"]:
        return False
    last = rec["history"][-1]
    fb = last.get("feedback", "")
    return "timeout" in last["failure_kind"] or "timed out" in fb.lower() or " timeout]" in fb


def cmd_recheck_timeouts(tag: str) -> None:
    """对最终涉及超时的 ClassEval 失败记录，单线程（无并发负载）重跑全部测试。"""
    items = load_items()
    out = os.path.join(DIR, f"timeout_recheck_{tag}.jsonl")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        for _, path in O.run_files():
            cell, _, _ = O.parse_name(path)
            if cell.split("_")[-2] != "ce":
                continue
            for rec in O.read_jsonl(path):
                if not has_timeout(rec):
                    continue
                last = rec["history"][-1]
                job = {"code": last["code"], "all_tests": "status" in last}
                res = evaluate(job, items[f"ce|{rec['id']}"])
                row = {"run": os.path.basename(path)[: -len(".jsonl")], "id": str(rec["id"]),
                       "passed": res["passed"], "kinds": res["kinds"]}
                f.write(json.dumps(row) + "\n")
                print(json.dumps(row), flush=True)


def compare(jobs: list[dict], results: dict[str, list[dict]]) -> dict:
    """results: tag → 复跑行。按 job 汇总原判定与各平台复跑判定，列出不一致。"""
    by = {tag: defaultdict(list) for tag in results}
    for tag, rows in results.items():
        for r in rows:
            by[tag][r["key"]].append(r["passed"])
    summary, mismatches = {}, []
    for tag in results:
        c = Counter()
        for j in jobs:
            got = by[tag].get(j["key"])
            if not got:
                continue
            orig = {p for _, _, p in j["orig"]}
            rerun = set(got)
            c["jobs"] += 1
            if len(orig) > 1:
                c["orig_inconsistent"] += 1
            if len(rerun) > 1:
                c["rerun_nondeterministic"] += 1
            if orig == rerun and len(orig) == 1:
                c["agree"] += 1
                continue
            kind = ("false_positive" if orig == {True} and rerun == {False} else
                    "false_negative" if orig == {False} and rerun == {True} else "mixed")
            c[kind] += 1
            mismatches.append({"tag": tag, "key": j["key"], "ds": j["ds"], "id": j["id"], "sets": j["sets"],
                               "orig": sorted(orig), "rerun": got, "kind": kind,
                               "runs": sorted({f"{s}/{n}" for s, n, _ in j["orig"]})[:6]})
        summary[tag] = dict(c)
    return {"summary": summary, "mismatches": mismatches}


def cmd_compare() -> None:
    jobs = O.read_jsonl(JOBS)
    results = {}
    for name in sorted(os.listdir(DIR)):
        if name.startswith("results_") and name.endswith(".jsonl"):
            results[name[len("results_"):-len(".jsonl")]] = O.read_jsonl(os.path.join(DIR, name))
    res = compare(jobs, results)
    res["jobs"] = {"total": len(jobs), "by_set": dict(Counter(s for j in jobs for s in j["sets"])),
                   "by_ds": dict(Counter(j["ds"] for j in jobs))}
    with open(os.path.join(O.OUT, "oracle_rerun.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(res, f, ensure_ascii=False, indent=1, sort_keys=True)
    L = ["# cjc 实机复跑抽检", "", f"- 任务 {res['jobs']['total']} 份：{res['jobs']['by_set']}；{res['jobs']['by_ds']}。", ""]
    for tag, c in res["summary"].items():
        L.append(f"- **{tag}**：{c}")
    L += ["", "## 不一致", ""]
    L += [f"- [{m['tag']}] {m['ds']} {m['id']} {m['kind']}：原 {m['orig']} → 复跑 {m['rerun']}；{m['sets']}；{m['runs']}"
          for m in res["mismatches"]] or ["- 无"]
    with open(os.path.join(O.OUT, "oracle_rerun.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(L) + "\n")
    print("\n".join(L))


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("build")
    r = sub.add_parser("run")
    r.add_argument("--tag", required=True)
    r.add_argument("-j", type=int, default=4)
    r.add_argument("--limit", type=int)
    r.add_argument("--stages", help="只跑原记录来自这些目录的任务，逗号分隔（如 stage3,original30,rounds10）")
    sub.add_parser("compare")
    t = sub.add_parser("recheck-timeouts")
    t.add_argument("--tag", required=True)
    a = ap.parse_args()
    if a.cmd == "build":
        cmd_build()
    elif a.cmd == "run":
        cmd_run(a.tag, a.j, a.limit, set(a.stages.split(",")) if a.stages else None)
    elif a.cmd == "recheck-timeouts":
        cmd_recheck_timeouts(a.tag)
    else:
        cmd_compare()


if __name__ == "__main__":
    main()
