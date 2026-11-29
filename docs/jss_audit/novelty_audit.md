# G1 新增文献核查与创新性定位（供写作作者使用的事实清单，不含正文段落）

核查日期 2026-11-29。来源均为 arXiv 摘要页与 HTML 全文，由 Claude 读取原文核对；表中“原文”列为对原文的转述，引号内为短引。

## 一、三篇文献核查结果

| 文献 | 已核实的事实 | 与转投计划描述的出入 | 引用时的红线 |
|---|---|---|---|
| FeedbackEval（Dai 等，arXiv:2504.06939，v2 2026-02-26） | 1. 基准来自 HumanEval、CoderEval、SWE-Bench-verified，共 572 题，5 个模型，6 类反馈。<br>2. 混合反馈成功率最高（63.6%），之后依次为 LLM-Expert 62.9%、测试 57.9%、minimal 53.1%、编译器 49.2%、LLM-Skilled 48.8%。<br>3. 每题从**随机选取的一段错误代码**开始修复。<br>4. 迭代实验固定 3 轮；收益 "typically stabilizing after two to three repair cycles"，在 repair@3 前后趋平。 | 无 | 1. 它控制了初始错误代码，不能暗示它“未控制初始代码”。<br>2. “2–3 轮趋平”是在 3 轮窗口内观察到的，不能外推到 5、10、15 轮，也不能说成它“证明 3 轮以后没有收益”。 |
| Lalonde 等（arXiv:2609.00362v1，2026-08-31） | 1. 部分复现了 FeedbackEval（394 个 Python 修复任务，GPT-4o 与 Claude 3.5 Sonnet），主要趋势得到复现。<br>2. Java 探索性扩展：50 个任务、100 个错误实例，测试转写为 JUnit 4，编译反馈来自 javac。<br>3. Java 上 simple 与 JUnit 测试反馈没有显著差异；作者推测原因是反馈信息量和工具链差异。<br>4. **只做单次迭代修复**，明确排除了原文的多轮迭代 RQ3。 | 计划只写了“Python 复现 + Java 扩展”，没提单轮这个限制 | 只能用来说明“反馈形式的排序对语言和工具链敏感”，不能引用它支持任何关于多轮修复的结论。 |
| Kiecker 等（arXiv:2607.05197v1，2026-07-06） | 1. 研究对象覆盖代码生成、测试生成、代码翻译，使用多个低成本模型。<br>2. 前 3–4 次修复迭代贡献了大部分收益，之后收益递减。<br>3. 编排方式和反馈设计的影响大于模型本身。<br>4. 建议把修复预算作为显式实验变量。 | **arXiv 页面只注明 "4 Pages (+1 for references), NIER Paper"，没有写 ASE 2026**。计划中“ASE 2026 NIER”的说法没有核实 | 1. 引用为 arXiv 预印本；除非找到录用信息，否则不写会议名。<br>2. 不能把“5 轮以后仍有收益”的原因归到“低资源语言固有属性”上。 |

## 二、BibTeX（按 arXiv 元数据填写）

```bibtex
@misc{dai2025feedbackeval,
  title  = {{FeedbackEval}: A Benchmark for Evaluating Large Language Models in Feedback-Driven Code Repair Tasks},
  author = {Dai, Dekun and Liu, MingWei and Li, Anji and Cao, Jialun and Wang, Yanlin and Wang, Chong and Peng, Xin and Zheng, Zibin},
  year   = {2025},
  eprint = {2504.06939},
  archivePrefix = {arXiv},
  primaryClass  = {cs.SE},
  note   = {Version 2, February 2026}
}
@misc{lalonde2026revisiting,
  title  = {Revisiting Feedback-Driven {LLM} Code Repair: A Replication and Exploratory {Java} Extension},
  author = {Lalonde, Louis and Keddache, Wassim and Perron Touchette, Thomas and Da Silva, Leuson and Khomh, Foutse},
  year   = {2026},
  eprint = {2609.00362},
  archivePrefix = {arXiv},
  primaryClass  = {cs.SE}
}
@misc{kiecker2026three,
  title  = {Is Three the Magic Number? {An} Empirical Evaluation of {LLM}-Based Repair Loops},
  author = {Kiecker, Tobias and Reichmann, Eik and Kang, Hosung and An, Gabin and Grunske, Lars},
  year   = {2026},
  eprint = {2607.05197},
  archivePrefix = {arXiv},
  primaryClass  = {cs.SE},
  note   = {NIER paper}
}
```

FeedbackEval 的年份取 v1 所在的 2025 年（编号 2504 即 2025 年 4 月），v2 写在 note 中。写作作者若要改用 v2 年份，需全文统一。

## 三、对照矩阵：已有文献与本研究

| 维度 | FeedbackEval | Lalonde 等 | Kiecker 等 | 本研究（v1.4 数据） |
|---|---|---|---|---|
| 语言 | Python | Python + Java（探索性） | 多任务，具体语言见原文 | Cangjie（低资源通用语言） |
| 初始代码 | 随机选取的错误代码（受控） | 注入变异（受控） | 工作流各自生成 | 同一格内各组共享第 0 轮代码（受控；例外见 G3 审计） |
| 反馈形式 | 6 类，含 LLM 生成的反馈 | 测试、编译、simple、human | 编译、测试等 | blind / raw / hint / rag / rag2 / agent |
| 迭代上限 | 3 轮 | 单轮 | 显式变化，前 3–4 轮为主 | 5、10（单一设置）、15（ClassEval 三模型） |
| 等调用上限下比较检索策略 | 否 | 否 | 否 | 是（族 A、族 B） |
| 成本核算 | 未作为主要维度 | 提示长度与成本 | 计算成本、运行时间 | 列表价 USD 与 tokens；JSS 版新增等成本回放 |
| 独立留出测试 | 否 | 否 | 未说明 | Original-30 留出测试 |
| 模型数 | 5 | 2 | 多个低成本模型 | 9 |

只有“本研究”一列有仓库数据支撑。其他三列只记录原文明确报告的内容；表中“未说明”或“未作为主要维度”的格子，表示核查时原文没有对应信息，不能写成“该文没有做”。

## 四、v1.4 稿件中需处理的词句（行号对应 `spe_upload` 源码包内的 main.tex）

| 行 | 现有表述 | 问题 | 建议处理（由写作作者定稿） |
|---|---|---|---|
| 717 | “…empirical scope for *Software: Practice and Experience*…”（CRediT） | SPE 残留 | 改为 JSS，或删去期刊名 |
| 407、555、729、731 | “Supporting Information” | 名称应改为 JSS 的叫法 | 统一为 “Supplementary Material” |
| 55、88 | “CangjieBench, the first systematic benchmark…” | 首次性宣称 | 改为转述 CangjieBench 作者的自述，或删去 “first” |
| 274 | “A representative ClassEval direct result…” | “representative” 指单个示例结果；计划里提到的 “representative case study” 在 v1.4 中**不存在** | 可改为 “For example” |
| 61–75 | RQ1–RQ5 与贡献 | 计划要求把贡献收敛为 4 条 | 由写作作者根据 G2 结果决定 |

计划要求删除 “representative case study” 并改写为 “an empirical case study of an emerging low-resource general-purpose programming language”。v1.4 中没有前一个短语。写作作者如果要采用后一种表述，属于新增内容，不是替换。

## 五、定位建议（供第一作者决定）

1. **与 FeedbackEval 的区别**：
   - 本研究在共享第 0 轮代码的前提下，比较一种低资源语言中检索与 agent 策略的修复效果，并在相同调用上限下做比较。
   - 迭代窗口更长（5 / 15 轮）。
   - 不能声称“首次研究反馈形式”。
2. **与 Lalonde 等的关系**：两项工作互相支持“反馈形式的排序随语言和工具链变化”这一观点。本研究提供的是另一种语言（Cangjie，cjc 工具链）的多轮证据。
3. **与 Kiecker 等的关系**：两者都把调用预算当作显式变量。本研究在 15 次上限时仍观察到收益（族 A、族 B），这与“前 3–4 轮贡献大部分收益”并不矛盾，因为两者的累计收益曲线定义不同。是否存在矛盾，要等 G2 的逐轮边际收益结果出来才能判断。

第 3 点须等 G2 的逐轮边际收益结果冻结后再定稿，现在不预设结论。
