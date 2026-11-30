# 置换分辨率与留出测试的事后敏感性分析（回应外部审查二.1、二.3）

日期：2026-11-29。第一作者决定：**主分析保持 10,000 次蒙特卡罗置换不变，精确 p 值只作为事后敏感性分析报告。**
两项分析都在看过主结果之后补做，不改变任何预先规定的族内判定。

- 代码：`src/pooled_resolution.py`、`src/heldout_sensitivity.py`（测试：`tests/test_pooled_resolution.py`、`tests/test_heldout_sensitivity.py`），已加入 `src/reproduce_offline.py`。
- 输出：`results/stats/pooled_resolution.{md,json}`、`results/stats/heldout_sensitivity.{md,json}`。
- 只读归档记录，不调用模型 API。

## 一、置换分辨率与合并 Holm（审查二.1）

**问题**：10,000 次置换的 p 值只能取 (b+1)/10,001，最小 1.0×10⁻⁴、次小 2.0×10⁻⁴。合并 Holm 的阈值 α/m（m 为扣除更小 p 值后剩余检验数，约 313–348）在 1.4×10⁻⁴–1.6×10⁻⁴ 之间，正好落在这两个格点之间，所以合并校正实际上只看极端命中次数 b 是否为 0。385 个检验中有 37 个取到下限。

**方法**：同一批 385 个检验（G 186、A 107、R 53、B 12、I 21、I-explore 6）用三种 p 值重算族内 Holm 与三种合并 Holm：10,000 次（复算，与已存主分析逐项一致）、100,000 次（PCG64，同 `robustness_checks.py`）、精确枚举（差值放大为 1/60 的整数后卷积，得到全部 2ⁿ 种符号组合的分布）。

**显著数**（α = 0.05，只列有变化的族；完整表见 `pooled_resolution.md`）：

| 族 / 校正范围 | 10k（主分析） | 100k | 精确 |
|---|---|---|---|
| G 族内 | 24 | 25 | 25 |
| A 族内 | 16 | 18 | 18 |
| A，G/A/R 合并 | 9 | 11 | 13 |
| B 族内 | 3 | 4 | 4 |
| B，G/A/R/B 合并 | 2 | 3 | 3 |

G 在三种合并范围中都是 24 个，R 都是 0 个，I 与 I-explore 不变。"20 of 43"（raw vs blind）不受影响。

**按精确 p 改变显著性的检验**：

| 检验 | 差值 | 族内 p_Holm（10k → 精确） | G/A/R(/B) 合并 p_Holm（10k → 精确） |
|---|---|---|---|
| G Doubao-2.1-lite ClassEval direct rag vs raw | +10.32 | 0.1288 → **0.0418** | 0.2416 → 0.0793 |
| A Doubao-2.1-lite ClassEval direct agent vs rag | −10.32 | 0.0546 → **0.0391** | 0.1836 → 0.1308 |
| A Doubao-2.1-lite ClassEval syntax agent15 vs agent | +11.11 | 0.0623 → **0.0467** | 0.2121 → 0.1572 |
| A Doubao-2.1-lite HumanEval direct agent vs rag | −9.55 | 0.0196 → 0.0015 | 0.0626 → **0.0046** |
| A Doubao-2.0-mini Original-30 direct agent15 vs agent | +31.11 | 0.0196 → 0.0117 | 0.0626 → **0.0380** |
| A DeepSeek ClassEval syntax agent15 vs agent | +9.92 | 0.0376 → 0.0089 | 0.1236 → **0.0286** |
| A GPT-6-Luna ClassEval direct agent15 vs agent | +9.52 | 0.0376 → 0.0117 | 0.1236 → **0.0380** |
| B DeepSeek raw15 vs raw（B2） | +10.32 | 0.0020 → 0.0009 | 0.0646 → **0.0295** |
| B DeepSeek rag15 vs rag（B4） | +6.75 | 0.0513 → **0.0461** | 1.0000 → 1.0000 |

另：Doubao-2.1-lite 的 B2、B4 合并后报告为 p_Holm = 0.0358（10k 下限所致），精确值约 10⁻⁷。MiniMax ClassEval direct agent15 vs agent 的合并 p_Holm 精确值约 0.077（10k 下为 0.0626），仍不显著。

## 二、留出测试（审查二.3）

**问题核实**：主分析的 "initial solutions" 7,759 个中，7,392 个是各修复组文件里 rounds_used = 0 的复制行，r0 文件中的唯一初始程序只有 367 个（失败 9 个）；另纳入了 original30 目录中 Kimi or_direct 的早期批次（210 行）。按题整群 bootstrap 使区间不因重复而变窄，但计数口径会误导读者。

**结果**（初始解只取 18 个 r0 文件，去掉 Kimi 早期批次；按题整群 bootstrap，seed 0，10,000 次）：

| 比较 | 全部题 | 去掉 1014、1022、1027 |
|---|---|---|
| 修复通过 vs 去重后的初始通过 | 6.72%（218/3,243）vs 2.31%（8/346）：+4.41 [−1.18, +11.42] | +1.65 [−2.19, +5.81] |
| 接触测试反馈的修复（raw、hint、rag、rag2、agent、agent15）vs blind 修复 | 7.23%（212/2,932）vs 1.93%（6/311）：**+5.30 [+0.90, +10.76]** | 4.39% vs 1.13%：**+3.26 [+0.19, +7.22]** |
| blind 修复 vs 去重后的初始通过 | −0.38 [−3.30, +2.32] | −1.29 [−3.69, +0.11] |

- 去重后主比较的结论不变，只是初始通过的样本量从 7,759 变为 346。
- blind 对照显示：接触测试反馈的修复，其留出失败率高于 blind 修复，两种口径区间都不含 0。失败集中在少数题（测试反馈组的 212 个失败中，1022 占 103 个、1028 占 57 个）。blind 修复通过的题可能更容易，这是事后比较，只能说明**不能排除**针对可见测试的过拟合，不能确认。

## 三、正文需要改的地方（行号为 2026-11-29 07:50 版 `main.tex`）

由写作作者改写；这里只列事实与数字。

1. **L36 摘要**："two favored fixed retrieval, and one survived pooled adjustment" 依赖 10k 分辨率。主分析数字可保留，但需说明合并校正受置换分辨率限制；按精确 p 为三项族内显著、两项通过合并校正。
2. **L334**："The Doubao-Seed-2.1-lite contrast did not remain significant under pooled Holm correction" 按精确 p 不成立（合并 p_Holm = 0.0046）。
3. **L338**："Pooling G/A/R reduces the total in family A from 16 significant contrasts to nine" 与 "six of those gains do not remain significant when the families are pooled"：按精确 p 为 18 → 13。
4. **L725 与 Table 10（tab:pooled-holm）**："only the two fixed-feedback gains for Doubao-Seed-2.1-lite remain significant within B (both p_Holm = 0.0358)" 按精确 p 不成立：DeepSeek B2 也保持显著（0.0295），Doubao 两项精确值约 10⁻⁷。建议 Table 10 增加精确 p 的一组列，或在表注中说明。
5. **L762**："Doubao-Seed-2.1-lite's two fixed-policy gains survived pooled Holm adjustment" 需与第 4 条一致。
6. **L703**：MiniMax "moved … across the pooled G/A/R threshold (p_Holm = 0.0626 to 0.0346)" 是 b = 1 与 b = 0 之间的跳变；精确基线约 0.077。
7. **L227 或第 7.4 节**：补一句 10,000 次置换的 p 值下限及其对合并校正的影响，并引用本分析。
8. **L683 留出测试**：(a) "2.36% of initial solutions (183/7,759)" 的计数口径需改为去重后的 2.31%（8/346），或明确说明 7,759 是跨组复制的题次；(b) "We did not detect evidence of repair overfitting" 需结合 blind 对照收紧（见第二节）；(c) Table S28 同步。
9. **L721**："with more permutations (p_Holm = 0.0472)"（B4）与本分析的 100k（0.0455）、精确（0.0461）都显著，结论一致；数值差异来自不同随机流，可保留原值。

## 四、对复现包的影响

新增两个脚本与 4 个输出文件，`reproduce_offline.py` 增加两个步骤。正文改完后需重新打包并发布 Zenodo 新版本（v1.6），稿件中的 DOI 同步更新。
