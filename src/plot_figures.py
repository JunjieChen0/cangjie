"""生成论文插图（第 3 阶段数据，英文标注，输出到 results/figures/）：
1. fig1_rounds_curve.png           — HumanEval：各模型 × 起点下四种反馈的 0–5 轮 Pass@1（3 次重复均值 ± SD）
2. fig2_cost_pareto.png            — 每次完整运行的成本（美元）vs R5 通过率（HumanEval / ClassEval）
3. fig3_error_repair.png           — Doubao HumanEval direct：按第 0 轮错误类别的修复成功率
4. fig4_rounds_curve_classeval.png — ClassEval（全部测试口径）：0–5 轮 Pass@1
5. budget15_curves.{png,pdf}       — 修订实验族 B：三个模型 ClassEval direct 的 raw15 / rag15 / agent15 第 0–15 次调用曲线，
                                     空心标记为 5 次调用的 raw、rag 终点（数据取自 results/stats/revision_stats.json）
6. cost_replay_main.{png,pdf}      — C2 等成本回放主图：三个模型 ClassEval direct 的 raw15 / rag15 / agent15 累计通过率
                                     随修复成本（tokens / 列表价 USD）变化，竖线为 B*
7. cost_replay_diff.{png,pdf}      — 补充差值图：agent15 减 raw15 / rag15，阴影为未校正的按题 bootstrap 95% 区间

1–4 的数据来自 results/stage3/（与 stage3_stats.py 同一筛选口径：完整且 errors = 0，Kimi 超时按失败计）；
5 须先运行 revision_stats.py；6–7 须先运行 cost_replay_analysis.py analyze。
用法：python src/plot_figures.py
"""
from __future__ import annotations

import hashlib
import json
import os
import statistics as st
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import FuncFormatter, LogLocator, NullFormatter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from analyze import classify_error  # noqa: E402
from data import ROOT  # noqa: E402
from stage3_stats import load_groups, run_cost  # noqa: E402

BASE = os.path.join(ROOT, "results", "stage3")
OUT_DIR = os.path.join(ROOT, "results", "figures")
MODELS = {"ds_v41f": "DeepSeek-V4.1-Flash", "doubao_mini": "Doubao-Seed-2.0-Mini", "kimik31p": "Kimi-K3.1-Pro"}
MODEL_COLOR = {"ds_v41f": "#1f77b4", "doubao_mini": "#d62728", "kimik31p": "#2ca02c"}
FEEDBACKS = ("blind", "raw", "hint", "rag")
FB_NAME = {"blind": "Blind", "raw": "Raw", "hint": "Hint", "rag": "RAG"}
FB_STYLE = {"blind": (":", "x", "#7f7f7f"), "raw": ("--", "^", "#ff7f0e"),
            "hint": ("-", "s", "#1f77b4"), "rag": ("-", "o", "#2ca02c")}
ERROR_CATS = (("foreign_syntax", "Foreign syntax"), ("api_or_undeclared", "API / undeclared"),
              ("other", "Other"))
MIN_CAT_SIZE = 10   # 题数少于此的类别并入 Other，避免小样本类别的比例误导
plt.rcParams.update({"font.family": "DejaVu Sans", "axes.unicode_minus": False})


def curve_band(reps: dict[int, dict]) -> tuple[list[float], list[float]]:
    """各轮通过率在重复间的均值与标准差（只有 1 次重复时标准差为 0）。"""
    curves = [reps[r]["curve"] for r in sorted(reps)]
    mean = [st.mean(c[k] for c in curves) for k in range(len(curves[0]))]
    sd = [st.stdev(c[k] for c in curves) if len(curves) > 1 else 0.0 for k in range(len(curves[0]))]
    return mean, sd


def error_repair_rates(cats: dict[str, str], reps: dict[int, dict]) -> dict[str, tuple[int, float, float]]:
    """cats：{题号: 第 0 轮错误类别}（来自共享第 0 轮）。返回 {类别: (题数, 修复成功率均值 %, 标准差)}。"""
    out = {}
    for cat in sorted(set(cats.values())):
        ids = [i for i, c in cats.items() if c == cat]
        rates = [100 * sum(reps[r]["passed"].get(i, False) for i in ids) / len(ids) for r in sorted(reps)]
        out[cat] = (len(ids), st.mean(rates), st.stdev(rates) if len(rates) > 1 else 0.0)
    return out


def merge_small_categories(cats: dict[str, str], min_size: int = MIN_CAT_SIZE) -> dict[str, str]:
    """题数少于 min_size 的错误类别统一改为 "other"。"""
    sizes = {c: sum(1 for v in cats.values() if v == c) for c in set(cats.values())}
    return {i: (c if sizes[c] >= min_size else "other") for i, c in cats.items()}


def load_r0(name: str) -> tuple[dict, list[dict]]:
    stem = os.path.join(BASE, "r0", name + "_r0")
    with open(stem + ".summary.json", encoding="utf-8") as f:
        s = json.load(f)
    with open(stem + ".jsonl", encoding="utf-8") as f:
        rows = [json.loads(line) for line in f if line.strip()]
    return s, rows


def _plot_panel(ax, groups, model, ds, prompt, title):
    for fb in FEEDBACKS:
        reps = groups.get((model, ds, prompt, fb))
        if not reps:
            continue
        mean, sd = curve_band(reps)
        ls, mk, col = FB_STYLE[fb]
        xs = range(len(mean))
        ax.plot(xs, mean, linestyle=ls, marker=mk, color=col, linewidth=1.8, markersize=5,
                label=f"{FB_NAME[fb]} ({mean[-1]:.1f}%)")
        if any(sd):
            ax.fill_between(xs, [m - s for m, s in zip(mean, sd)], [m + s for m, s in zip(mean, sd)],
                            color=col, alpha=0.15, linewidth=0)
    ax.set_title(title, fontsize=10.5)
    ax.set_xticks(range(6))
    ax.set_ylim(0, 102)
    ax.grid(True, linestyle="--", alpha=0.4)
    ax.legend(loc="best", fontsize=8)


def plot_he_curves(groups):
    fig, axes = plt.subplots(2, 3, figsize=(13, 7.4), sharex=True, sharey=True)
    for row, prompt in enumerate(("direct", "syntax")):
        for col, model in enumerate(MODELS):
            ax = axes[row][col]
            if (model, "he", prompt, "raw") not in groups:
                ax.axis("off")
                ax.text(0.5, 0.5, f"{MODELS[model]}\n'{prompt}' start not run", ha="center", va="center",
                        transform=ax.transAxes, color="#7f7f7f")
                continue
            reps = "1 run" if len(groups[(model, "he", prompt, "raw")]) == 1 else "3 runs"
            _plot_panel(ax, groups, model, "he", prompt, f"{MODELS[model]}\n{prompt} start ({reps})")
        axes[row][0].set_ylabel("Pass@1 (%)")
    for ax in axes[1]:
        ax.set_xlabel("Repair round")
    axes[0][2].set_xlabel("Repair round")
    axes[0][2].xaxis.set_tick_params(labelbottom=True)
    fig.suptitle("Pass@1 over repair rounds on HumanEval-Cangjie (N = 164, shared round 0, mean ± SD)",
                 fontsize=12.5)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "fig1_rounds_curve.png"), dpi=200)
    plt.close(fig)


def plot_ce_curves(groups):
    panels = [(m, p) for m in MODELS for p in ("direct", "syntax") if (m, "ce", p, "raw") in groups]
    fig, axes = plt.subplots(1, len(panels), figsize=(4.4 * len(panels), 4.3), sharey=True)
    for ax, (model, prompt) in zip(axes, panels):
        reps = "1 run" if len(groups[(model, "ce", prompt, "raw")]) == 1 else "3 runs"
        _plot_panel(ax, groups, model, "ce", prompt, f"{MODELS[model]}\n{prompt} start ({reps})")
        ax.set_xlabel("Repair round")
    axes[0].set_ylabel("Pass@1, all tests (%)")
    fig.suptitle("Pass@1 over repair rounds on ClassEval-Cangjie (N = 84, all-tests protocol)", fontsize=12.5)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "fig4_rounds_curve_classeval.png"), dpi=200)
    plt.close(fig)


def plot_cost(groups):
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.8))
    r0_cache = {}
    for ax, (ds, title) in zip(axes, (("he", "HumanEval-Cangjie (N = 164)"), ("ce", "ClassEval-Cangjie (N = 84)"))):
        for (model, d, prompt, fb), reps in sorted(groups.items()):
            if d != ds or fb not in FEEDBACKS:
                continue
            key = f"{model}_{ds}_{prompt}"
            if key not in r0_cache:
                s, _ = load_r0(key)
                r0_cache[key] = (s["total_prompt_tokens"], s["total_completion_tokens"])
            x = run_cost(reps, r0_cache[key], model)
            r5 = [reps[r]["curve"][-1] for r in sorted(reps)]
            y, err = st.mean(r5), (st.stdev(r5) if len(r5) > 1 else 0.0)
            col = MODEL_COLOR[model]
            ax.errorbar(x, y, yerr=err, fmt=FB_STYLE[fb][1], markersize=8, color=col, capsize=2,
                        markerfacecolor=col if prompt == "direct" else "white", markeredgewidth=1.5)
        ax.set_xscale("log")
        ax.xaxis.set_major_locator(LogLocator(subs=(1, 2, 5)))
        ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}"))
        ax.xaxis.set_minor_formatter(NullFormatter())
        ax.set_title(title, fontsize=11)
        ax.set_xlabel("Cost of one full run (USD, log scale)")
        ax.set_ylim(0, 102)
        ax.grid(True, which="both", linestyle="--", alpha=0.35)
    axes[0].set_ylabel("Pass@1 after 5 rounds (%)")
    handles = [Line2D([], [], color=c, marker="o", linestyle="", label=MODELS[m]) for m, c in MODEL_COLOR.items()]
    handles += [Line2D([], [], color="black", marker=FB_STYLE[f][1], linestyle="", label=FB_NAME[f]) for f in FEEDBACKS]
    handles += [Line2D([], [], color="black", marker="o", linestyle="", label="direct start"),
                Line2D([], [], color="black", marker="o", markerfacecolor="white", linestyle="", label="syntax start")]
    fig.legend(handles=handles, loc="lower center", ncol=9, fontsize=8.5, frameon=False)
    fig.suptitle("Cost vs. effectiveness (shared round 0 + repair, list price, mean ± SD)", fontsize=12.5)
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    fig.savefig(os.path.join(OUT_DIR, "fig2_cost_pareto.png"), dpi=200)
    plt.close(fig)


def plot_error_repair(groups):
    _, rows = load_r0("doubao_mini_he_direct")
    cats = {str(r["id"]): classify_error(r["history"][0]) for r in rows if r.get("history")}
    cats = merge_small_categories({i: c for i, c in cats.items() if c != "passed"})
    fig, ax = plt.subplots(figsize=(8, 4.6))
    w = 0.2
    for k, fb in enumerate(FEEDBACKS):
        rates = error_repair_rates(cats, groups[("doubao_mini", "he", "direct", fb)])
        xs = [j + (k - 1.5) * w for j in range(len(ERROR_CATS))]
        ys = [rates.get(c, (0, 0.0, 0.0))[1] for c, _ in ERROR_CATS]
        es = [rates.get(c, (0, 0.0, 0.0))[2] for c, _ in ERROR_CATS]
        bars = ax.bar(xs, ys, width=w, yerr=es, capsize=2, color=FB_STYLE[fb][2], label=FB_NAME[fb])
        for b, y, e in zip(bars, ys, es):
            ax.text(b.get_x() + b.get_width() / 2, y + e + 1.5, f"{y:.1f}", ha="center", va="bottom", fontsize=7.5)
    counts = {c: sum(1 for v in cats.values() if v == c) for c, _ in ERROR_CATS}
    ax.set_xticks(range(len(ERROR_CATS)))
    ax.set_xticklabels([f"{name}\n(n = {counts[c]})" for c, name in ERROR_CATS])
    ax.set_ylim(0, 110)
    ax.set_ylabel("Repaired within 5 rounds (%)")
    ax.set_title("Doubao-Seed-2.0-Mini, HumanEval direct start: repair rate by round-0 error category\n"
                 "(mean ± SD of 3 runs; categories from the shared round 0)", fontsize=10.5)
    ax.grid(True, axis="y", linestyle="--", alpha=0.4)
    ax.legend(ncol=4, fontsize=9)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "fig3_error_repair.png"), dpi=200)
    plt.close(fig)


BUDGET_MODELS = (("doubao21l", "Doubao-Seed-2.1-lite"), ("ds_v41f", "DeepSeek-V4.1-Flash"),
                 ("gpt6l", "GPT-6-Luna (MyUSAPI)"))
BUDGET_ARMS = {"raw15": ("-", "o", "#1f77b4"), "rag15": ("--", "s", "#d95f02"), "agent15": ("-.", "^", "#1b7f5f")}
BUDGET_ENDPOINTS = {"raw": BUDGET_ARMS["raw15"], "rag": BUDGET_ARMS["rag15"]}
REVISION_STATS = os.path.join(ROOT, "results", "stats", "revision_stats.json")


def budget15_series(summary: list[dict]) -> dict[str, dict]:
    """{模型: {"curves": {raw15 / rag15 / agent15: 逐轮平均}, "endpoints": {raw / rag: 5 次调用终点}}}。
    只用族 B 主分析的组（GPT-6-Luna 为 MyUSAPI，即 revision_stats summary 中 source 不是 AMR 的行）。"""
    out = {m: {"curves": {}, "endpoints": {}} for m, _ in BUDGET_MODELS}
    for s in summary:
        if s["model"] not in out or s.get("source") == "AMR":
            continue
        if s["feedback"] in BUDGET_ARMS:
            out[s["model"]]["curves"][s["feedback"]] = s["curve_mean"]
        elif s["feedback"] in BUDGET_ENDPOINTS:
            out[s["model"]]["endpoints"][s["feedback"]] = s["r5_mean"]
    return out


def plot_budget15(path: str = REVISION_STATS):
    with open(path, encoding="utf-8") as f:
        series = budget15_series(json.load(f)["summary"])
    fig, axes = plt.subplots(1, 3, figsize=(12, 4.2), sharey=True)
    for ax, (model, name), letter in zip(axes, BUDGET_MODELS, "abc"):
        ax.axvline(5, color="#bbbbbb", linewidth=1)
        for arm, (ls, mk, col) in BUDGET_ARMS.items():
            ys = series[model]["curves"][arm]
            ax.plot(range(len(ys)), ys, linestyle=ls, marker=mk, color=col, linewidth=1.8, markersize=5,
                    markevery=5, label=arm)
        for arm, (_, mk, col) in BUDGET_ENDPOINTS.items():
            ax.plot([5], [series[model]["endpoints"][arm]], marker=mk, markersize=10, markerfacecolor="none",
                    markeredgecolor=col, markeredgewidth=1.6, linestyle="")
        ax.set_title(f"({letter}) {name}", fontsize=11)
        ax.set_xticks(range(0, 16, 5))
        ax.set_xlim(-0.3, 15.3)
        ax.set_ylim(0, 100)
        ax.grid(True, axis="y", alpha=0.35)
    axes[0].set_ylabel("Cumulative pass rate (%)")
    fig.supxlabel("Repair-model calls after round 0", fontsize=10.5)
    handles = [Line2D([], [], linestyle=ls, marker=mk, color=col, label=arm) for arm, (ls, mk, col) in BUDGET_ARMS.items()]
    handles.append(Line2D([], [], marker="o", markerfacecolor="none", markeredgecolor="#444444", linestyle="",
                          markersize=9, label="Five-call endpoints (raw, rag)"))
    fig.legend(handles=handles, loc="upper center", ncol=4, fontsize=9.5, frameon=False)
    fig.tight_layout(rect=(0, 0, 1, 0.92))
    fig.savefig(os.path.join(OUT_DIR, "budget15_curves.png"), dpi=200)
    fig.savefig(os.path.join(OUT_DIR, "budget15_curves.pdf"), metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)


REPLAY_STATS = os.path.join(ROOT, "results", "stats", "cost_replay_stats.json")
REPLAY_GRID = os.path.join(ROOT, "results", "stats", "derived_v15", "cost_grid.json")
REPLAY_GRID_SHA256 = "504a760273f5a8c408d04ff427ef23f1dad7dc0a332c6cee71f0fbe8f09c24e3"   # 协议冻结值
REPLAY_UNITS = (("main:doubao21l_ce_direct", "Doubao-Seed-2.1-lite$^\\dagger$"),
                ("main:ds_v41f_ce_direct", "DeepSeek-V4.1-Flash$^\\dagger$"),
                ("main:gpt6l_ce_direct", "GPT-6-Luna (MyUSAPI)"))
REPLAY_METRICS = (("tokens", "Repair-only tokens per task"), ("usd", "Repair-only list-price USD per task"))
REPLAY_ARMS = {"raw15": ("o", "#0072B2"), "rag15": ("s", "#E69F00"), "agent15": ("^", "#009E73")}  # Okabe–Ito
REPLAY_DIFFS = {"agent15-raw15": ("o", "#CC79A7"), "agent15-rag15": ("s", "#56B4E9")}
MM = 1 / 25.4


def cost_replay_series(replay: dict, grid: dict, unit: str, metric: str, n_points: int = 18) -> dict:
    """按制图指南 §3.3–3.4 取一个面板的三臂曲线、差值与 B*，并做一致性检查；不一致即报错，不出图。"""
    pairs = replay[unit]["pairs"]
    ar, ag, rr = (pairs[k][metric] for k in ("agent15-raw15", "agent15-rag15", "rag15-raw15"))
    points, b_star = ar["points"], grid[unit][metric]["b_star"]
    arms = {"raw15": ar["p_b"], "rag15": ag["p_b"], "agent15": ar["p_a"]}
    checks = {"三对格点相同": ar["points"] == ag["points"] == rr["points"],
              f"格点数为 {n_points}": len(points) == n_points,
              "rag15 两处取值一致": ag["p_b"] == rr["p_a"],
              "B* 在格点上且与 b_star_index 一致": b_star in points and points.index(b_star) == ar["b_star_index"],
              "曲线单调不减": all(a <= b for ys in arms.values() for a, b in zip(ys, ys[1:]))}
    failed = [k for k, ok in checks.items() if not ok]
    if failed:
        raise ValueError(f"{unit} {metric}：{'；'.join(failed)} 不成立")
    return {"points": points, "b_star": b_star, "arms": arms,
            "diff": {k: (pairs[k][metric]["diff"], pairs[k][metric]["ci_lo"], pairs[k][metric]["ci_hi"])
                     for k in REPLAY_DIFFS}}


def _replay_axes(ax, s, metric):
    ax.set_xscale("log")
    ax.axvline(s["b_star"], color="#888888", linestyle=(0, (3, 2)), linewidth=0.7, zorder=1)
    ax.text(s["b_star"], 0.98, "B*", transform=ax.get_xaxis_transform(), rotation=90, ha="right", va="top",
            fontsize=6.5, color="#555555")
    fmt = (lambda x, _: f"{x / 1e6:g}M" if x >= 1e6 else f"{x / 1000:g}k") if metric == "tokens" else (lambda x, _: f"{x:g}")
    ax.xaxis.set_major_locator(LogLocator(base=10))
    ax.xaxis.set_major_formatter(FuncFormatter(fmt))
    ax.xaxis.set_minor_formatter(NullFormatter())
    ax.tick_params(labelsize=7)
    ax.grid(True, axis="y", alpha=0.3, linewidth=0.5)


def _replay_figure(replay, grid, draw, ylabel, legend):
    """3 列（模型）× 2 行（tokens / USD）；y 轴六面板共用，x 轴各面板按数据。"""
    fig, axes = plt.subplots(2, 3, figsize=(145 * MM, 105 * MM), sharey=True)
    for r, (metric, xlabel) in enumerate(REPLAY_METRICS):
        for c, (unit, name) in enumerate(REPLAY_UNITS):
            ax, s = axes[r][c], cost_replay_series(replay, grid, unit, metric)
            _replay_axes(ax, s, metric)
            draw(ax, s)
            ax.set_title(f"({'abcdef'[r * 3 + c]}) {name}", fontsize=8)
        axes[r][1].set_xlabel(f"{xlabel} (log scale)", fontsize=8)
        axes[r][0].set_ylabel(ylabel, fontsize=8)
    fig.legend(handles=legend, loc="upper center", ncol=len(legend), fontsize=7.5, frameon=False)
    fig.tight_layout(rect=(0, 0, 1, 0.94), h_pad=0.8, w_pad=0.6)
    return fig


def _save_vector(fig, stem):
    fig.savefig(os.path.join(OUT_DIR, f"{stem}.png"), dpi=300)
    fig.savefig(os.path.join(OUT_DIR, f"{stem}.pdf"), metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)


def plot_cost_replay(stats_path: str = REPLAY_STATS, grid_path: str = REPLAY_GRID):
    """C2 等成本回放：主图（三臂累计通过率）与补充差值图（agent15 减固定臂，未校正的按题 bootstrap 区间）。
    规格见 G4 源码包 attachments/Cost_Replay_Figure_Guide.md；网格须与冻结 SHA-256 一致（换行统一为 LF 后计算）。"""
    with open(grid_path, "rb") as f:
        raw = f.read()
    if hashlib.sha256(raw.replace(b"\r\n", b"\n")).hexdigest() != REPLAY_GRID_SHA256:
        raise SystemExit(f"{grid_path} 与冻结网格的 SHA-256 不一致，停止出图")
    grid = json.loads(raw)
    with open(stats_path, encoding="utf-8") as f:
        replay = json.load(f)
    widest = max(abs(v) for unit, _ in REPLAY_UNITS for m, _ in REPLAY_METRICS for k in REPLAY_DIFFS
                 for v in replay[unit]["pairs"][k][m]["ci_lo"] + replay[unit]["pairs"][k][m]["ci_hi"])
    diff_lim = 10 * (int(widest // 10) + 1)          # 以 0 为中心对称，六面板共用

    def draw_main(ax, s):
        for arm, (mk, col) in REPLAY_ARMS.items():
            ax.plot(s["points"], s["arms"][arm], color=col, marker=mk, linestyle="-", linewidth=1.3,
                    markersize=3.2, markevery=2, zorder=3)
        ax.set_ylim(0, 100)
        ax.set_yticks(range(0, 101, 20))

    def draw_diff(ax, s):
        ax.axhline(0, color="black", linewidth=0.8, zorder=2)
        for k, (mk, col) in REPLAY_DIFFS.items():
            d, lo, hi = s["diff"][k]
            ax.fill_between(s["points"], lo, hi, color=col, alpha=0.18, linewidth=0, zorder=1)
            ax.plot(s["points"], d, color=col, marker=mk, linestyle="-", linewidth=1.2, markersize=3,
                    markevery=2, zorder=3)
        ax.set_ylim(-diff_lim, diff_lim)

    def legend(spec, label):
        return [Line2D([], [], color=col, marker=mk, linestyle="-", markersize=3.5, label=label(k))
                for k, (mk, col) in spec.items()]

    with plt.rc_context({"pdf.fonttype": 42}):       # TrueType 嵌入，便于期刊排版
        _save_vector(_replay_figure(replay, grid, draw_main, "Cumulative pass rate (%)",
                                    legend(REPLAY_ARMS, str)), "cost_replay_main")
        _save_vector(_replay_figure(replay, grid, draw_diff, "Difference (percentage points)",
                                    legend(REPLAY_DIFFS, lambda k: k.replace("-", " − "))), "cost_replay_diff")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    groups = load_groups(BASE)
    plot_he_curves(groups)
    plot_ce_curves(groups)
    plot_cost(groups)
    plot_error_repair(groups)
    plot_budget15()
    plot_cost_replay()
    print(f"Figures saved to {OUT_DIR}")


if __name__ == "__main__":
    main()
