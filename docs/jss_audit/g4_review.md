# G4 稿件核查报告（JSS_G4_Source / JSS_G4_Supplementary_Material）

核查日期：2026-11-29。核查对象：写作作者交付的 `JSS_G4_Source.zip`（`main.tex` 819 行、`references.bib`、6 幅图、`attachments/`）与 `JSS_G4_Supplementary_Material.zip`（`supplementary_material.md` 及 25 个数据文件）。只做核查，不改正文。

## 一、结论

| 项目 | 结果 |
|---|---|
| 编译（pdflatex + bibtex，三遍） | 通过：76 页，未定义引用 0、重复标签 0、Overfull 0；bibtex 仅 10 条“empty pages”（会议论文无页码，可接受） |
| 版式 | `elsarticle [preprint,12pt,review]`、`\linenumbers` 连续行号、`elsarticle-num` 数字引文，均符合 G4 要求 |
| 残留词 | 正文、附件、补充材料中无 SPE / Software: Practice / Supporting Information / Wiley / first systematic / representative / ASE 2026 |
| 正文数字（`check_numbers`，四类数字） | 全部可溯源：自动匹配后剩余 12 个“每千题成本”逐个核对到对应配置（见第三节） |
| 补充材料数字 | 全部可溯源：剩余 3 个已人工核对（$10.79、0.0437、0.0470） |
| 补充材料数据文件 | 25 个与仓库冻结输出内容一致（9 个逐字节相同，16 个仅换行符 CRLF/LF 不同） |
| C1 / C2 一位小数数字（脚本不覆盖） | 人工逐项核对一致 |
| Highlights | 5 条，71–80 字符（Elsevier 上限 85），数字与正文一致 |
| 回放主图 | 已按制图指南生成并编译进构建副本（第四节第 3 条） |
| 证据矩阵 X 项 | 第 12 条（日期、时区）已改；第 11 条（操作系统）基本已改，但有一处措辞和一处遗漏（第四节第 1 条） |

编译说明：本机 MiKTeX 缺 `collectbox`（`adjustbox` 的依赖），核查时在构建副本中用一个只实现 `max width` 的替身 `adjustbox.sty` 编译，作者源码未改。正式编译（TeX Live 或完整 MiKTeX）不受影响，但最终 PDF 的表格缩放需在完整环境中再看一遍。

## 二、核查方法

1. 两个压缩包解压到仓库外的隔离目录，路径逐条检查（无绝对路径、无 `..`）。
2. TeX 转纯文本（逐行，行号不变）：`$-$`→`−`、`$\pm$`→`±`、`\$`→`$`、`{,}`→`,`，去掉其余行内数学定界符；再运行 `src/check_numbers.py`。
3. `check_numbers.py` 扩展：等成本回放（`cost_replay_stats.json`）的曲线字段只取 B\* 处的值作为已知值（正文只引用 B\*；整条曲线入库会造成误匹配），非数值字段跳过。新增 2 个回归测试；全部 183 个测试通过。
4. 脚本不覆盖的数字（每千题成本、一位小数百分比、计数）按 JSON 字段逐一核对。

## 三、人工溯源的数字

| 位置（main.tex 行） | 数字 | 来源 |
|---|---|---|
| 452 | $415.73、$8.23 | `review_stats.json` summary：Kimi / GPT-6-Luna ClassEval `direct` `raw` 的 `usd_per_solve_with_r0` × 1000 |
| 482 | $41.84 → $49.46；$28.91 → $42.32 | Doubao-Seed-2.1-lite ClassEval `direct` `agent` / `agent15` 的 `usd_per_solve_with_r0`、`usd_per_pass` × 1000 |
| 484 | $2.09、$4.29、$1.96 | `stage3_stats.json` Doubao-Seed-2.0-mini HumanEval `syntax+raw`、`direct+hint`、`syntax+rag` |
| 545 | $4.60、$5.48、$7.40 | `rounds10_stats.json` `hint` / `rag` / `raw` |
| 300 | 62.2–91.8%；46.3 / 33.5 / 51.6%；7.4–18.6%；28.2–32.7% | `marginal_gain_stats.md` 切片 1–7 |
| 488 | 5.6 / 5.5、9.5 / 12.1；22.7 / 12.6、7.9 / 3.1、44.7 / 41.9 | `marginal_gain_stats.json` `agent_efficiency` |
| 490 | GPT 三组差值 ≤ 2.38、六个区间均含 0 | `cost_replay_stats.json` `main:gpt6l_ce_direct` 在 B\* 处 |
| 492 | USD 10 / 4 / 40；tokens 8 / 4 / 42 | `cost_replay_stats.json` 54 个 `five:` 格子的 `agent-rag` 在 B\* 处的区间位置 |
| 补充材料 394 | $10.79 | 由 `results/review/superseded/` 的 3 个 GLM 运行按 `pricing.py` 重算：0.99 + 4.51 + 5.29 |
| 补充材料 1515 | 0.0437–0.0470 | `robustness_checks.md` 第 11、13 行 |

## 四、需要写作作者处理的问题

1. **操作系统描述（第 222 行，证据矩阵第 11 条）**
   - “A separate classification by summary path identifies approximately 247 Windows runs”不准确：247 是精确值，由“只有 Windows 痕迹的 217 组 + 无痕迹的 132 组中按 summary 路径判定为 Windows 的 30 组”合成；对应的全程 Linux 为 811 组（709 + 102），合计 247 + 7 + 811 = 1,065（审计报告 §八）。建议直接给出 247 / 7 / 811。
   - 第 222、710 行只写了跨系统格子 17/54（新运行内），没有写完整配对矩阵的 19/54（加入复用的 Doubao-Seed-2.0-mini ClassEval `direct` / `syntax` 基线后）。证据矩阵第三节第 3 条要求两个口径都保留。
2. **页脚**：`\ps@pprintTitle` 被改成 “JSS working draft for internal review”，投稿前须删除这段重定义，恢复 elsarticle 默认首页页脚。
3. **回放主图**：源码包未含 `figures/cost_replay_main.pdf`。已按 `attachments/Cost_Replay_Figure_Guide.md` 生成（`src/plot_figures.py` 的 `plot_cost_replay`，输出 `results/figures/cost_replay_main.pdf`，并接入离线复现）；出图前按指南 §3.3–3.4 做一致性检查，并核对网格 SHA-256。放入构建副本后编译通过（77 页，未定义引用 0、Overfull 0），图为 Figure 5，字体为嵌入的 TrueType 子集。需写作作者处理：
   - 图注写 “† marks the … agent arms”，而图中 † 标在 Doubao / DeepSeek 两列的面板标题上，应改为“面板标题中的 † 表示该列 `agent15` 与固定臂来自不同结果目录”。
   - 在 review 版式下图浮动到第 44 页，离 C2 正文较远，可调整浮动位置或在小节末加 `\FloatBarrier`。
   - 指南 §7 建议的补充差值图已一并生成（`results/figures/cost_replay_diff.pdf`），是否放入 S30 由写作作者决定。
4. **段落标题双句号**：21 个 `\paragraph{…}` 标题以句号结尾，elsarticle 会再补一个句号，PDF 中出现 24 处 “..”（如 “Pre-submission follow-up..”）。删去 `\paragraph{}` 内末尾的句号即可。
5. **投稿信**：方括号内的投稿资格声明待通讯作者填写；复现包 DOI 目前指向 v1.4（24640761），若 G5 发布 v1.5，需同步更新投稿信与 Data availability。
6. **交付文件署名**：`README.md`、补充材料 `README.md` 和 `Cost_Replay_Figure_Guide.md` 末尾带有制作工具署名，`main.tex` 第 814 行注释也有相关记录。这些属于 AI 使用披露范畴，由第一作者决定如何处理，本报告不作建议。

## 五、已确认满足的证据矩阵要求

- 第 4 条：合并 Holm 后 A 族 16 → 9（第 734 行）。
- 第 5 条：B1 / B3 “未检出”与 GPT-6-Luna 换渠道后的反转并列报告（摘要、第 347、730 行）。
- 第 6 条：DeepSeek B2 / B4 注明跨 Windows / Linux 与 DMXAPI，且 `raw15` 第 5 次调用 +6.35 [+1.98, +11.51] 未满足前 5 次一致判据（第 349 行）。
- 第 8 条与 N4、N7：等调用与等成本分两个口径写，明确不改写族 A 结论（第 490–492 行，摘要，Highlights 第 5 条）。
- 第 12 条：早期实验 17–18 日（PST），GLM / MiniMax 按北京时间 26 日完成（第 124 行）。
- 第 13 条：未再出现 “first systematic”。
- 第 14 条：FeedbackEval 限定在三轮实验内；Lalonde 为单次修复；Kiecker 写作 NIER 预印本（第 100、773 行；bib 条目一致）。
- 第三节第 8 条：负载超时 38 条复核 2 条翻转、MiniMax 合并 p 0.0626 → 0.0346（第 712 行）。
- 第三节第 9 条：DeepSeek ClassEval `syntax` 单独的初始生成（第 200 行）。

## 六、第二轮复核（修订版，2026-11-29）

写作作者交回修订版源码包和补充材料后复核：

| 项目 | 结果 |
|---|---|
| 编译 | 通过：78 页，未定义引用 0、Overfull 0；页脚重定义已删除；双句号 0 处 |
| 回放主图与差值图 | 源码包 `figures/cost_replay_main.pdf`、补充材料 `figures/cost_replay_diff.pdf` 与 `a67d9fd` 中的文件逐字节一致；主图（Figure 5，第 44 页）紧随 C2 结果段（第 43 页） |
| 数字 | `check_numbers` 剩余的仍是第三节已人工溯源的 15 个值，无新增未溯源数字 |
| 补充材料数据文件 | 25 个，内容与仓库冻结输出一致 |
| 残留词 | 无 |

第四节各条的处理情况：

1. 操作系统：已改为 247 / 7 / 811，并同时给出 17/54 与 19/54（正文、S26）。新增表述已对照审计报告 §八：DeepSeek ClassEval `direct` `agent15` 第 3 次重复由 Windows 续跑到 Linux；Kimi `blind` 第 1、3 次重复在 Linux 上完成。S26 新增的主机表、CangjieBench `68ed8f1` 与文档语料树哈希的表述与审计报告 §十一一致。
2. 页脚：已删除。
3. 回放图：图注已改为“面板标题中的 † 表示 `agent15` 来自不同结果目录”；差值图作为 Supplementary Figure S1 收入 S30。
4. 双句号：已全部修正。
5. 投稿信：未改动，资格声明仍待通讯作者填写；DOI 仍为 v1.4。
6. 交付文件署名：未改动，由第一作者决定。

结论：除投稿信与署名两项（均由第一作者处理）外，第一轮提出的问题都已解决。

## 七、实验作者 Methods 核对（2026-11-29）

实验作者按运行记录逐项核对了修订版 Methods、S26 主机表与隐私扫描：日期与时区、服务渠道、温度与超时、矩阵规模、DeepSeek 渠道与续跑、判题环境、操作系统划分、价格日期、超时与负载均一致；稿件和补充材料中没有服务器 IP、主机或账号名、本机路径。发现 2 处出入，均已对照代码与数据确认：

1. **`main.tex` 第 151 行（Repair loop 的 Record 步骤）**：写成“每轮记录 API input/output tokens”。`src/repair.py` 的 `record()` 每轮只存 `round`、`failure_kind`、截断反馈、`code` 和 ClassEval 的 `status`；token 用量（及 `rag2` 的改写用量、修订补跑起的 `served_models`）只累加写入最终记录。这也是 C1 需要按前缀长度分摊中间轮成本的原因，与第 255 行一致的写法应把 token 移到 final record。
2. **S26（`supplementary_material.md` 第 1549 行）**：Doubao-Seed-2.0-mini ClassEval `syntax` 在 stage3 中没有 `blind` 组（只有 `raw`、`hint`、`rag`）。该句源自审计报告 §八的同一笔误，审计报告已同步更正。

投稿打包提醒：上传 LaTeX 源码时不要包含顶层的中文 `README.md`。

## 八、定稿核查（2026-11-29）

写作作者交回定稿源码包、补充材料和完整环境编译的 PDF（`JSS_G4_Manuscript.pdf`，78 页）后复核：

| 项目 | 结果 |
|---|---|
| 第七节两处修改 | 已按建议原文修改（`main.tex` 第 151 行；S26 第 1549 行） |
| DOI | 正文 Data availability、投稿信、补充材料 README 均改为 v1.5 预留 DOI 10.5281/zenodo.24651866；正文、附件和补充材料中不再出现 v1.4 DOI 或 “v1.4” |
| v1.5 包含内容的表述 | 与复现包一致（源码、任务级记录、分析脚本、留出测试、渠道指纹、执行审计、C1/C2 与回放图）；引用提交 `87b8e5d`、`3982a5a`、`bc74c9e`、`86def78`、`a67d9fd` 均已推送 |
| 顶层中文 README | 已从源码包删除 |
| 编译（本机替身 `adjustbox`） | 78 页，未定义引用 0、Overfull 0、双句号 0 |
| 交付 PDF | 78 页，pdfTeX 生成，带连续行号；与本机构建的正文文本相似度 0.9997；无 “??”、无页脚残留 |
| 字体 | 30 个字体全部嵌入；其中 Figure 7（`fig5_rounds10_curve.pdf`）使用 Type 3 字体（字形直接画在 PDF 中），其余 6 幅图为嵌入的 TrueType；Elsevier 接受 Type 3 |
| 数字 | 只剩第三节已人工溯源的 15 个值 |
| 补充材料 | 25 个数据文件内容与仓库一致；两幅回放图与 `a67d9fd` 逐字节相同 |

结论：稿件、补充材料和 PDF 可以用于投稿。投稿前须先发布 Zenodo v1.5（替换草稿 24651866 中复制来的 v1.4 文件和标题），否则正文和投稿信中的 DOI 无法打开；投稿信的投稿资格声明仍待第一作者填写。
