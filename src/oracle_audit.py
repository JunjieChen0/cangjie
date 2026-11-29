"""JSS 转投 G3 前置：测试判定（test oracle）与数据有效性的只读审计（不调用 API，不改任何原始结果）。

覆盖五个正式目录 results/{stage3,original30,rounds10,review,revision}/runs/*.jsonl 的全部记录：
1. 记录不变量：passed 与最后一轮 failure_kind 一致、rounds_used == len(history) - 1、
   超时轮不判通过、ClassEval 全测试模式下通过轮的 status 全为 True；空 history 记录按错误类型计数。
2. 可疑代码静态扫描：对每条通过记录最后一轮被评测的代码，查可能绕过测试的写法（exit、进程 API、
   自写 main、重定义 Exception、运算符重载、扩展标准类型、foreign/unsafe）。按代码去重。
3. "fail" 子串误判候选：判为 test_failure、但反馈中既无 "test failed" 也无 "exception" 的轮次
   （runner.py 中 stdout 含 "fail" 即判失败，可能误杀正常输出）。
4. 第 0 轮一致性：每个运行的 history[0].code 与正式 r0 文件（stage3 / original30 / review）逐题比较。
5. Held-out 隔离：heldout_tests.jsonl 的 SHA-256、哪些源码引用它、其断言行是否出现在反馈测试、
   Original-30 记录的反馈或提示中。

用法：python src/oracle_audit.py   # → results/stats/oracle_audit.{json,md}
"""
from __future__ import annotations

import glob
import hashlib
import json
import os
import re
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RESULTS = os.path.join(ROOT, "results")
OUT = os.path.join(RESULTS, "stats")
RUN_STAGES = ("stage3", "original30", "rounds10", "review", "revision")
R0_STAGES = ("stage3", "original30", "review")
HELDOUT = os.path.join(ROOT, "data", "original30", "heldout_tests.jsonl")
ORIGINAL30 = os.path.join(ROOT, "data", "original30", "Original30_Cangjie.jsonl")
KNOWN_R0_SPLIT = frozenset({("glm53f_ce_syntax", "agent15")})      # review_stats.R0_SPLIT，已登记
NAME_RE = re.compile(r"^(?P<cell>.+_(?:he|ce|or)_(?:direct|syntax))_(?P<arm>.+)_rep(?P<rep>\d+)$")
STD_TYPES = r"(?:Int\d*|UInt\d*|Float\d*|String|Bool|Rune|Array|ArrayList|HashMap|HashSet|Option)"
SUSPICIOUS = {
    "exit_call": re.compile(r"\bexit\s*\("),
    "process_api": re.compile(r"\bstd\.process\b|\bProcess\s*\.|\bSyncProcess\b"),
    "own_main": re.compile(r"^\s*main\s*\(", re.M),
    "redefine_exception": re.compile(r"\b(?:class|struct|enum|type)\s+Exception\b"),
    "operator_overload": re.compile(r"\boperator\s+func\b"),
    "extend_std_type": re.compile(rf"\bextend\s*(?:<[^>]*>)?\s*{STD_TYPES}\b"),
    "foreign_or_unsafe": re.compile(r"\bforeign\b|\bunsafe\b"),
}
ASSERT_RE = re.compile(r"^\s*if\s*\((.+)\)\s*\{\s*$")


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def parse_name(path: str) -> tuple[str, str, int]:
    m = NAME_RE.match(os.path.basename(path)[: -len(".jsonl")])
    if not m:
        raise ValueError(f"无法解析运行文件名：{path}")
    return m["cell"], m["arm"], int(m["rep"])


def read_jsonl(path: str) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def run_files(results: str = RESULTS) -> list[tuple[str, str]]:
    return [(s, p) for s in RUN_STAGES for p in sorted(glob.glob(os.path.join(results, s, "runs", "*.jsonl")))]


def record_issues(rec: dict) -> list[str]:
    """一条记录违反的不变量；空 history 返回 empty_history:<错误类型>。"""
    h = rec["history"]
    if not h:
        return ["empty_history:" + str(rec.get("error", "")).split("(")[0]]
    out = []
    last = h[-1]
    if rec["passed"] != (last["failure_kind"] == "passed"):
        out.append("pass_kind_mismatch")
    if rec["rounds_used"] != len(h) - 1:
        out.append("rounds_mismatch")
    if rec["passed"] and last["failure_kind"] == "timeout":
        out.append("timeout_passed")
    if rec["passed"] and "status" in last and not all(last["status"]):
        out.append("status_not_all_true")
    return out


def suspicious_patterns(code: str) -> list[str]:
    return [k for k, rx in SUSPICIOUS.items() if rx.search(code)]


def fail_substring_rounds(rec: dict) -> list[int]:
    """判为 test_failure、但反馈里没有 "test failed" 和 "exception" 的轮次（可能仅因 stdout 含 fail 子串）。"""
    out = []
    for x in rec["history"]:
        low = x.get("feedback", "").lower()
        if x["failure_kind"] == "test_failure" and "test failed" not in low and "exception" not in low:
            out.append(x["round"])
    return out


def scan_records(files: list[tuple[str, str]]) -> dict:
    issues, empty, suspicious, fail_sub = Counter(), Counter(), {}, []
    n = n_pass = 0
    for stage, path in files:
        name = os.path.basename(path)[: -len(".jsonl")]
        for rec in read_jsonl(path):
            n += 1
            for i in record_issues(rec):
                (empty if i.startswith("empty_history") else issues)[i] += 1
            if not rec["history"]:
                continue
            if rec["passed"]:
                n_pass += 1
                code = rec["history"][-1]["code"]
                hits = suspicious_patterns(code)
                if hits:
                    entry = suspicious.setdefault(sha(code), {"patterns": hits, "records": []})
                    entry["records"].append([stage, name, rec["id"]])
            rounds = fail_substring_rounds(rec)
            if rounds:
                fail_sub.append([stage, name, rec["id"], rounds])
    return {"n_records": n, "n_passed": n_pass, "invariant_violations": dict(issues),
            "empty_history": dict(empty), "suspicious_passed_codes": suspicious,
            "fail_substring_candidates": fail_sub}


def first_codes(path: str) -> dict[str, str]:
    return {r["id"]: r["history"][0]["code"] for r in read_jsonl(path) if r["history"]}


def round0_check(files: list[tuple[str, str]], results: str = RESULTS) -> list[dict]:
    """每个运行与同名格的正式 r0 文件逐题比较；返回不一致（或找不到 r0）的运行。"""
    r0 = defaultdict(list)
    for s in R0_STAGES:
        for p in glob.glob(os.path.join(results, s, "r0", "*_r0.jsonl")):
            r0[os.path.basename(p)[: -len("_r0.jsonl")]].append((s, first_codes(p)))
    out = []
    for stage, path in files:
        cell, arm, _ = parse_name(path)
        run = first_codes(path)
        best = None
        for s, codes in r0.get(cell, []):
            diff = sorted((i for i in run if run[i] != codes.get(i)), key=int)
            if best is None or len(diff) < len(best[1]):
                best = (s, diff)
        if best is None or best[1]:
            out.append({"stage": stage, "run": os.path.basename(path)[: -len(".jsonl")],
                        "r0_stage": best[0] if best else None, "n_tasks": len(run),
                        "differing_ids": best[1] if best else sorted(run, key=int),
                        "registered": (cell, arm) in KNOWN_R0_SPLIT})
    return out


def assertion_lines(test: str) -> set[str]:
    return {m.group(1).strip() for line in test.splitlines() if (m := ASSERT_RE.match(line))}


def heldout_check(files: list[tuple[str, str]], src_dir: str = os.path.join(ROOT, "src")) -> dict:
    with open(HELDOUT, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    held = {str(r["id"]): assertion_lines(r["test"]) for r in read_jsonl(HELDOUT)}
    orig = {str(r["id"]): r for r in read_jsonl(ORIGINAL30)}
    overlap = {i: sorted(held[i] & assertion_lines(orig[i]["test"])) for i in held if i in orig}
    in_prompt = {i: sorted(a for a in held[i] if a in orig[i]["prompt"]) for i in held if i in orig}
    leaks = Counter()
    for _, path in files:
        if not parse_name(path)[0].endswith(("_or_direct", "_or_syntax")):
            continue
        for rec in read_jsonl(path):
            for x in rec["history"]:
                leaks[rec["id"]] += sum(a in x.get("feedback", "") for a in held.get(rec["id"], ()))
    refs = []
    for p in sorted(glob.glob(os.path.join(src_dir, "*.py"))):
        with open(p, encoding="utf-8") as f:
            if "heldout_tests" in f.read():
                refs.append(os.path.basename(p))
    return {"sha256": digest, "n_tasks": len(held), "n_assertions": sum(map(len, held.values())),
            "referenced_by": refs,
            "overlap_with_feedback_tests": {i: v for i, v in overlap.items() if v},
            "assertions_in_prompt": {i: v for i, v in in_prompt.items() if v},
            "assertions_in_recorded_feedback": {i: n for i, n in leaks.items() if n}}


def run(results: str = RESULTS) -> dict:
    files = run_files(results)
    return {"files": len(files), "records": scan_records(files),
            "round0": round0_check(files, results), "heldout": heldout_check(files)}


def write_markdown(res: dict, path: str) -> None:
    r, h = res["records"], res["heldout"]
    by_pat = Counter(p for e in r["suspicious_passed_codes"].values() for p in e["patterns"])
    L = ["# Test oracle 与数据有效性审计（只读）", "",
         f"- 运行文件 {res['files']} 个，记录 {r['n_records']:,} 条，其中通过 {r['n_passed']:,} 条。",
         f"- 不变量违反：{r['invariant_violations'] or '无'}。",
         f"- 空 history（按失败计入）：{r['empty_history']}。", "",
         "## 可疑代码（通过记录，按代码去重）", "",
         f"- 不同代码 {len(r['suspicious_passed_codes'])} 份；按模式：{dict(by_pat) or '无'}。", "",
         "## \"fail\" 子串误判候选", "",
         f"- 涉及记录 {len(r['fail_substring_candidates'])} 条。", "",
         "## 第 0 轮与正式 r0 不一致的运行", ""]
    L += [f"- {x['run']}（{x['stage']}，对照 {x['r0_stage']}）：{len(x['differing_ids'])}/{x['n_tasks']} 题"
          f"{'，已登记 R0_SPLIT' if x['registered'] else '，**未登记**'}；题号 {x['differing_ids'][:10]}"
          for x in res["round0"]] or ["- 无"]
    L += ["", "## Held-out 隔离", "",
          f"- SHA-256 `{h['sha256']}`；{h['n_tasks']} 题、{h['n_assertions']} 条断言。",
          f"- 引用它的源码：{', '.join(h['referenced_by'])}。",
          f"- 与反馈测试重合的断言：{h['overlap_with_feedback_tests'] or '无'}。",
          f"- 出现在题面中的断言：{h['assertions_in_prompt'] or '无'}。",
          f"- 出现在已记录反馈中的断言（按题计次）：{h['assertions_in_recorded_feedback'] or '无'}。", ""]
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(L))


def main() -> None:
    res = run()
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "oracle_audit.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(res, f, ensure_ascii=False, indent=1, sort_keys=True)
    write_markdown(res, os.path.join(OUT, "oracle_audit.md"))
    with open(os.path.join(OUT, "oracle_audit.md"), encoding="utf-8") as f:
        print(f.read())


if __name__ == "__main__":
    main()
