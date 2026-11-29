# 逐轮边际收益与等成本回放分析协议（已冻结）

状态：**已冻结**（2026-11-29，第一作者批准，§九三项均按默认）。冻结前未计算任何策略之间的通过率差异，只计算了不含通过标签的成本分布与预算网格。
冻结方式：第一作者批准后提交本文件与预算网格文件（`results/stats/derived_v15/cost_grid.json`），在 §十 记下提交号；
此后若有改动，只能在 §十一 追加带日期的修订，不改原文。

本分析是在看过全部主结果之后、为转投 JSS 新增的事后分析：论文中只能作为**探索性、描述性**结果报告，
不进入任何预先设定的检验族，不做 Holm 校正，不据此改写主结论。新增 API 预算为 $0，只读已有记录。

## 一、数据范围

C2（等成本回放）分两层：

1. **主比较（同渠道、同 15 次上限）**：`results/revision/`，ClassEval `direct`，Doubao-Seed-2.1-lite、DeepSeek-V4.1-Flash、
   GPT-6-Luna（MyUSAPI），`raw15` / `rag15` / `agent15`，各 3 次重复，同一份 r0。
2. **五次上限组内对照**：`results/stage3/` 与 `results/review/` 中同一 (模型, 数据集, 提示) 格内共享 r0 的五次上限各组
   （`blind` / `raw` / `hint` / `rag` / `rag2` / `agent`）。
   - 排除 R0_SPLIT（GLM ClassEval `syntax` `agent15`）。
   - 排除 compile-only 消融组（`*_co`）。
   - 只在同一渠道内比较。GPT-6-Luna 的 AMR 组与 MyUSAPI 组不互比；DeepSeek 的 Windows 五次组与 Linux 十五次组不互比。

C1（逐轮成本—通过率曲线）覆盖 §七 所列 7 类配置。

不把 5 次上限的独立运行与 10 / 15 次上限的独立运行拼成同一条轨迹。

## 二、成本口径

| 口径 | 定义 | 地位 |
|---|---|---|
| Repair-only tokens | 运行记录 `usage.prompt_tokens + usage.completion_tokens`（含 Agent 的检索请求与无效回复；不含第 0 轮） | 主分析 |
| Repair-only USD | `pricing.usd_cost(model, prompt, completion)`，即论文统一的列表价口径 | 主分析 |
| Full-pipeline USD | Repair-only USD + 该题 r0 记录的第 0 轮用量 + `rag` 类组的查询改写用量（`rewrite_usage`，按改写模型列表价） | 补充分析 |

每题的成本按 (题, 重复, 组) 计。第 0 轮即通过的题，修复成本为 0。

## 三、Token 完整性（已在冻结前审计）

全部 123,696 条正式记录中：

- 244 条空 history 记录（API 超时 76 条，GLM ClassEval `syntax` `rag2` 检索服务连接失败 168 条）没有 usage，按失败计入。
- 2 条记录 `rounds_used = 1` 但 usage 为 0：
  - `glm53f_he_direct_rag_co_rep1#51`、`kimik31p_he_direct_rag_co_rep2#140`；
  - 两条都是 compile-only 消融组中的空回复，不在 C2 范围内。
- 其余记录 usage 完整；**所有通过记录都有非零 usage**（第 0 轮通过的除外，其成本按定义为 0）。

预设失败判据：对每个比较、每个预算点，把缺失 usage 的记录分别按 0 成本和按同组单题成本最大值代入，计算两组差值的符号。
若两种代入下符号不同，该点标为“不确定”，不下等成本胜负结论。
由于 P_a(B) 的分子只来自有 usage 的通过记录，缺失记录只影响截尾占比，预计不会触发此判据，但仍逐点计算并报告。

## 四、预算网格（只用成本分布，冻结前生成）

- **比较单元**：(模型, 数据集, 提示)。主比较为 3 个单元，五次上限对照每格一个单元。
- **成本样本**：单元内纳入比较的全部组、全部重复中 `rounds_used ≥ 1` 的题的 Repair-only 成本。成本样本**不含任何通过标签**。
- **网格**：Tokens 与 USD 各自生成一套网格，规则相同：
  - 成本样本的 10%、20%、…、90% 分位数（9 点）；
  - 再加上 5% 与 95% 分位数之间按对数等距取的 9 点；
  - 合并去重后升序。
- **预设读数点**：各单元网格的 50% 分位数点 B\*，用于摘要表。其余预算点只作曲线展示。
- 网格文件写出后计算 SHA-256，随本协议一并冻结。之后不增删预算点，不事后挑选“最有利”的预算点。

## 五、C2：共同预算下的累计通过率 P_a(B)

- Y_{i,r,a}(B) = 1，当且仅当题 i 在第 r 次重复、组 a 中最终通过，且修到通过为止的累计成本 ≤ B。
  - 修复成功后运行即停止，所以通过题的记录成本就是精确的“修到通过为止”成本。
  - 若某次调用使累计成本超过 B，该次调用带来的成功不计入。
- P_a(B) = 对 i、r 的平均。
- **配对差值**：d_i(B) = mean_r Y_{i,r,a}(B) − mean_r Y_{i,r,b}(B)。
  - 以题为单位做 Bootstrap 重抽样，10,000 次，seed 0，取 95% 百分位区间（与正文其他区间同一做法）。
  - 不做显著性检验，不做多重校正。
- **截尾占比**：每组、每个 B，统计“已用满调用上限、最终失败、累计成本仍低于 B”的题占全部题的比例，与 P_a(B) 并列报告。
  这样可以区分“策略本身无效”与“受调用上限截断”。
- **15 次运行截断到第 5 次调用**（主比较的辅助视图）：截断点的成本对未停题不精确，用 §六 的折算值及其上下界，单独标注。

## 六、C1：逐轮成本—通过率曲线

- **精确终点**：各运行的 R0、R5、R10、R15。终点处所有题都已停止，成本精确。
- **中间轮 k**：
  - 已停止的题取精确成本。
  - 未停止的题按调用前缀长度折算：s_k = Σ_{t≤k} L_t ⁄ Σ_t L_t。L_t 是第 t 次调用发送的对话前缀字符数，即此前各轮代码、反馈与检索片段的累计长度（每次调用都会重发整个前缀）；折算成本为 s_k × 该题总成本。
  - 同时给出上下界包络：下界取 s_k = 0，上界取 s_k = 1。
  - 主表、主图只标精确终点，中间轮的折算点用不同标记表示。

## 七、逐轮边际收益

对每个完整运行的累计通过率曲线 P_0 … P_K：

- 单轮增量 Δ_k = P_k − P_{k−1}；
- 前 k 轮累计收益占比 G_k = (P_k − P_0) ⁄ (P_K − P_0)，P_K = P_0 时记为 N/A；
- 剩余失败题的单轮条件修复率 H_k = (P_k − P_{k−1}) ⁄ (1 − P_{k−1})，P_{k−1} = 1 时记为 N/A。

配置切片（7 类）：

1. ClassEval 九模型 `raw`（5 次）；
2. Doubao `raw15`；
3. DeepSeek `raw15`；
4. GPT-6-Luna `raw15`（MyUSAPI）；
5. 三模型 `rag15`；
6. 三模型 `agent15`；
7. Doubao-Seed-2.0-mini HumanEval 十轮。

每类报告前 3 轮、第 4–5 轮、第 6 轮至上限三段的收益占比，以重复间的均值 ± SD 表示。

Agent 效率表的四个维度：

1. 每次模型调用的收益：主维度，没有选择偏差；
2. 每次有效代码提交的收益：描述性；提交次数受策略选择影响，存在选择偏差，不作因果解读；
3. 每万 tokens 的收益；
4. 每美元（列表价）的收益。

## 八、输出

- `src/marginal_gain_analysis.py` → `results/stats/marginal_gain_stats.{json,md}`
- `src/cost_replay_analysis.py` → `results/stats/cost_replay_stats.{json,md}`、`results/figures/cost_replay_curves.{pdf,png}`
- 两个脚本都加入 `src/reproduce_offline.py`，新数字纳入 `src/check_numbers.py` 的核对范围。

## 九、待第一作者决定的选项（冻结前确认）

1. **B\* 取 50% 分位数**作为唯一摘要读数点，其余预算点只作描述。备选：只画曲线，不设摘要点。
2. **Full-pipeline 计入查询改写成本**。备选：只计第 0 轮。
3. **五次上限对照是否覆盖全部九个模型和三个数据集**。备选：只做 ClassEval。

## 十、冻结记录

- 批准人、日期：第一作者，2026-11-29（“Freeze with defaults”：B\* 取 50% 分位；Full-pipeline 计入查询改写；五次上限对照覆盖全部模型与数据集）。
- 网格：`src/cost_replay_analysis.py grid` 生成，共 57 个比较单元（主比较 3 个，五次上限 54 个）。
  - 主比较中，Doubao 和 DeepSeek 的 `agent15` 取自 `results/review/`，与族 B 一致；GPT-6-Luna 三组都取自 MyUSAPI（`results/revision/`）。
  - 复用第 0 轮的两个模型（`ds_v41f`、`doubao_mini`）的五次单元里，`rag2` / `agent` 组来自 review（Linux），其余组来自 stage3 / original30（Windows）。每个单元的 `arm_stages` 字段记录了各组的来源目录，分析时跨目录的组对单独标注。
- `cost_grid.json` SHA-256：`504a760273f5a8c408d04ff427ef23f1dad7dc0a332c6cee71f0fbe8f09c24e3`
- 协议与网格文件的提交号：见包含本行的提交（`git log -- docs/jss_audit/cost_analysis_protocol.md`）。

## 十一、冻结后修订

（无）
