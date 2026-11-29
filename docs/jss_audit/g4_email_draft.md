主题：JSS G4 稿件核查结果与待改事项（附回放主图）

Yuyao：

你好！G4 源码包和补充材料都已核查完毕，整体质量很好，辛苦了。结果和需要改的地方如下，完整报告见仓库 `docs/jss_audit/g4_review.md`（已推送到 GitHub）。

一、核查通过的部分

1. 编译：pdflatex + bibtex 三遍通过，未定义引用 0、Overfull 0；`elsarticle [preprint,12pt,review]`、连续行号、`elsarticle-num` 均符合要求。
2. 数字：正文和补充材料里的数字全部能对应到冻结输出。脚本自动核对之外，每千题成本、C1 的一位小数百分比、C2 的区间位置计数等也已逐项人工对过。
3. 补充材料的 25 个数据文件与仓库冻结输出内容一致。
4. Highlights 5 条，每条 71–80 字符，未超过 85 字符上限，数字与正文一致。
5. 证据矩阵要求的限定大多已写进正文：GPT 换渠道后 B1/B3 反转、合并 Holm 后 A 族 16 → 9、等调用与等成本分开写、日期与时区、FeedbackEval / Lalonde / Kiecker 的措辞等。

二、需要修改的地方（行号指 `main.tex` 源码行）

1. 操作系统描述（第 222 行，另见第 710 行）
   - “approximately 247 Windows runs” 请改为精确划分：全程 Windows 247 组、组内跨系统 7 组、全程 Linux 811 组，合计 1,065。247 不是近似值，而是“217 组有 Windows 痕迹 + 132 组无痕迹中按 summary 路径判定为 Windows 的 30 组”。
   - 跨系统格子目前只写了 17/54（新运行内）。请同时写出完整配对矩阵口径的 19/54（加入复用的 Doubao-Seed-2.0-mini ClassEval `direct` / `syntax` 基线后）。
2. 段落标题双句号：有 21 个 `\paragraph{…}` 标题以句号结尾，elsarticle 会自动再加一个，PDF 里出现 24 处 “..”（如 “Pre-submission follow-up..”）。请删掉 `\paragraph{}` 花括号内末尾的句号。
3. 页脚：`\ps@pprintTitle` 被重定义为 “JSS working draft for internal review”，投稿前请删除这段重定义。
4. 回放主图：我已按你的制图指南生成，见附件 `cost_replay_main.pdf`（仓库路径 `results/figures/`）。放进 `figures/` 后编译正常，是 Figure 5。还有两点需要你处理：
   - 图注写的是 “† marks the … agent arms”，但图里的 † 标在 Doubao、DeepSeek 两列的面板标题上。请把图注改成类似 “† in panel titles: \texttt{agent15} comes from a different results directory than the fixed arms”。
   - review 版式下这张图浮动到了第 44 页，离 C2 正文较远，可以调整浮动参数，或在小节末加 `\FloatBarrier`。
   - 指南 §7 的补充差值图也已生成（附件 `cost_replay_diff.pdf`），是否放进 S30 由你决定。
5. 编译环境：我本机缺 `adjustbox` 的依赖 `collectbox`，核查时用的是替身包。请你在完整的 TeX 环境里再看一眼 10 个 `adjustbox` 表格的缩放效果。
6. 投稿信：方括号里的投稿资格声明需要通讯作者确认后填写。复现包 DOI 目前是 v1.4，如果之后发布 v1.5，投稿信和 Data availability 要一起更新，到时我会通知你。

三、接下来

- 请改完后把新的源码包和补充材料发给我，我会再做一轮数字核对和编译检查。
- Methods 中的实验事实（执行环境、主机、日期）我会另请 Youyu 核对。

谢谢！

Junjie

附件：
- `cost_replay_main.pdf`（回放主图）
- `cost_replay_diff.pdf`（补充差值图，可选）
- `g4_review.md`（核查报告）
