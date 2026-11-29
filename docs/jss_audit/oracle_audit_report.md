# G3 前置：Test oracle 与数据有效性审计报告

审计日期：2026-11-29。只读原始结果，新增 API 调用为 0。
复跑在本机 Windows 和腾讯云 Linux 上进行，两边都用 cjc 1.0.5，CangjieBench 均为 68ed8f1。
操作系统划分和 MiniMax 第 0 轮来源的事实，来自同日另行完成的只读核查（见 §七、§八），本报告只转录其结论。

**总体结论**
- 没有发现假阳性，也没有发现绕过测试的代码。
- 有两类问题需要登记，但都不改变任何族内的显著性判定：
  1. MiniMax `rag2` 的第 2 题有 2 行记录没有使用共享的第 0 轮代码；
  2. 有 2 条负载导致的超时假阴性。
- 稿件对 Windows / Linux 划分的描述需要改正。
- 建议不做派生修正（§十）。

## 一、范围与方法

| 项 | 方法 | 输出 |
|---|---|---|
| 记录不变量、空 history、可疑代码、"fail" 子串、第 0 轮一致性、held-out 隔离 | `src/oracle_audit.py`，覆盖五个正式目录全部 1,268 个运行文件、123,696 条记录 | `results/stats/oracle_audit.{json,md}` |
| cjc 实机复跑 | `src/oracle_rerun.py`。按代码去重后共 5,708 份：Original-30 全部通过代码 2,452 份、revision 全部通过代码 1,047 份、静态可疑代码 1,503 份、stage3/review 分层抽样 1,000 份（seed 0）。HumanEval 20 和 ClassEval 58 各重复 3 次 | `results/stats/oracle_rerun.{json,md}`、`results/stats/derived_v15/oracle_rerun/` |
| 超时复核 | 最终反馈中出现超时的 38 条 ClassEval 失败记录，在空闲的 Linux 主机上单线程重跑 | `derived_v15/oracle_rerun/timeout_recheck_linux.jsonl` |

## 二、记录不变量（123,696 条）

全部成立，没有违反：
- 每条非空记录的 `passed` 都与最后一轮的 `failure_kind == "passed"` 一致；
- 每条记录都满足 `rounds_used == len(history) − 1`；
- 没有任何超时轮被判为通过；
- ClassEval 全测试模式下，凡是判为通过的记录，最后一轮的 `status` 全部为 True。

244 条空 history 记录全部按失败计入：
- 76 条是 API 超时；
- 168 条是 GLM ClassEval `syntax` `rag2` 检索服务连接失败（3 次重复 × 56 题），与稿件中 "yielded no complete runs" 的说法一致。

## 三、可疑代码与判定边界

- 通过记录中静态扫描命中 1,503 份不同的代码，逐类检查后**没有一份能绕过测试**：
  - 1,494 份是运算符重载，全部为 `==`、`!=`、`[]` 的正常实现，没有函数体直接返回常量；
  - 8 份含 `foreign` / `unsafe`：其中 5 份只出现在注释里，3 份是 `unsafe` 的字符串或字节转换；
  - 1 份是 `import std.process.*`，导入后没有使用。
- 没有自写 `main`、调用 `exit`、或重定义 `Exception` 的通过代码。
- "fail" 子串误判候选为 0 条。`runner.py` 只要 stdout 含 "fail" 就判失败，但没有任何一轮是仅因为这一条规则而被判失败的。

## 四、cjc 实机复跑

| 平台 | 份数 | 一致 | 不一致 |
|---|---|---|---|
| Windows（本机；只复跑原记录来自 stage3 / original30 / rounds10 的代码） | 891 | 891 | 0 |
| Linux（腾讯云，4 线程） | 5,708 | 5,703 | 5 |

Linux 上的 5 份不一致：

1. **ClassEval 35，4 份原本通过的代码复跑判超时**（都来自 GPT-6-Luna 的 revision 运行）。
   - 失败的都是第 4 个测试：前 3 个测试通过，第 4 个超过了 10 秒的运行上限。
   - 在空闲主机上单线程重跑，4 份代码各 3 次、共 12 次**全部通过**，每次约 7.4 秒（含编译）。
   - 原因是复跑时 4 核主机满负载（负载约 8），**不是假阳性**。
2. **HumanEval 20，1 份原本失败的代码复跑 3 次都通过**。这是已经登记的不稳定题（FLAKY），在意料之中。

## 五、负载导致的超时假阴性

ClassEval 35 的第 4 个测试在空闲状态下也要运行约 7 秒，离 10 秒上限很近，所以主机负载高时会超时。
正式运行都是多路并发，原记录中可能也有同类误判。

对"最终反馈中出现超时"的 38 条 ClassEval 失败记录做单线程空闲复跑，有 **2 条通过**：

| 运行 | 题 | 原判定 | 复跑 |
|---|---|---|---|
| `mm31f_ce_direct_agent15_rep1` | 35 | 失败（超时） | 通过 |
| `u2f_ce_direct_rag2_rep2` | 31 | 失败（超时） | 通过 |

其余 36 条在空闲复跑时仍然失败：要么出现测试失败，要么仍然超时（如 ClassEval 58、54、36、16）。

把这 2 条改为通过后的敏感性分析（不改原始记录）：

| 比较 | 差值 | 族内 p_Holm | 合并 G/A/R p_Holm |
|---|---|---|---|
| A：MiniMax ClassEval `direct` `agent15` vs `agent` | +8.73 → +9.13 | 0.0196 → 0.0107（都显著） | **0.0626 → 0.0346（由不显著变为显著）** |
| R：U2-Flash ClassEval `direct` `rag2` vs `rag` | +0.79 → +1.19 | 1.0 → 1.0 | 不变 |

族内判定都没有变。合并 Holm 的敏感性分析中有 1 个比较由不显著变为显著，方向是增强。

## 六、第 0 轮一致性

与正式 r0 不一致的运行只有两处：

1. **GLM ClassEval `syntax` `agent15` rep1–3**：已登记为 R0_SPLIT，不参与配对比较。
2. **`mm31f_ce_direct_rag2` rep1、rep2 的第 2 题**：此前**没有登记**，原因已查明（§七）。
   - 排除这一题后，R 族中 MiniMax ClassEval `direct` 的 `rag2` vs `rag` 差值由 +3.17 变为 +3.61，前后都不显著。
   - G / A / R 各族内和合并 Holm 的判定都没有任何变化。

其余组、其余题经逐题核对全部一致，覆盖 stage3、original30、rounds10、review、revision 全部运行。

## 七、MiniMax 第 2 题的来源（另行核查结论）

1. 共享 r0 的第 2 题最初在 AMR 渠道上连续失败。
2. 2026-11-24 04:05Z，MatPool 和 AWS 两台主机各自用官方直连补跑了这一题，生成了两份不同的代码（6,443 / 10,143 字符）。
3. MatPool 上的 `rag2` rep1、rep2 读取的是本机 r0，也就是 6,443 字符的版本。
4. 10:07Z，洗白脚本把 AWS 的 r0 同步到 MatPool。此后完成的 rep3 第 2 题使用的是共享 r0（10,143 字符）。
5. MatPool 那次补跑的 token 没有写进任何 summary，所以总成本少记了一次 MiniMax 单题生成。

“rep1、rep2 的第 2 题在 10:07Z 之前已经完成”一条是推断：结果行里没有时间戳，MatPool 已下线，当时的运行日志也无法取回。

## 八、执行操作系统（另行核查结论，影响稿件表述）

判定依据是每一行反馈里的执行痕迹：Linux 的报错路径是 `/tmp/cj_…`；Windows 是 `\Temp\cj_…`，或者 ClassEval 48 报 `gethostname` 不可访问。

- 1,065 组新跑的组中：全程在 Windows 的 217 组，同一组内两种系统都有的 7 组，在 Linux 的 709 组，没有可判断痕迹的 132 组。
- 按 summary 路径统计，Windows 上的约 247 组，分布在两台 Windows 主机上。
- 54 个格子中有 17 个各组之间操作系统不同，不止稿件所说的 Kimi ClassEval `direct`。
- ClassEval 48 在 Linux 的 ClassEval 组里通过过 24 次，在 Windows 上从未通过。所以凡是操作系统不同的组对，这道题会让 Linux 一侧系统性占优。
  - 正文的事后检查已经排除 ClassEval 48、53 和 HumanEval 20、ClassEval 58 重算过：显著结果仍为 40 个，最大效应变化 1.27 个百分点。数值结论不受影响。
  - 但 Methods 第 214–218 行和 Table S26 关于"只有 Kimi 的 6 组在 Windows"的说法不对，S26 中"约 0.4 个百分点"的估计也只覆盖了 Kimi。
- 10 轮扩展的 9 组也是在 Windows 上跑的，稿件列举 Windows 运行时没有提到。

## 九、其他数据记录问题

- 2 条 compile-only 记录 usage 为 0（`glm53f_he_direct_rag_co_rep1#51`、`kimik31p_he_direct_rag_co_rep2#140`）：
  - 原因是第 1 轮修复调用返回了空回复，空代码"编译通过"后进入最终测试，判为失败，剩下的轮次被截断；
  - 只影响 compile-only 消融组中的 2 道题。
- Held-out 隔离：
  - `heldout_tests.jsonl` 的 SHA-256 为 `311567ce…42bd2`，共 30 题、300 条断言；
  - 这些断言与反馈测试没有重合，没有出现在题面中，也没有出现在任何已记录的反馈里；
  - 引用这个文件的源码只有 `heldout_eval.py` 和本审计脚本。

## 十、建议与决定

**第一作者决定（2026-11-29）**：采纳建议 1，不做派生修正；偏离记录已补登（`docs/实验偏离记录.md` §8）。

1. **不做派生修正**。原因：
   - 没有发现假阳性；
   - 两处问题（MiniMax 第 2 题、2 条超时假阴性）都不改变族内判定。

   主分析继续使用原始记录；上述三项敏感性结果（MiniMax 第 2 题、超时复核、操作系统划分）写入补充材料。
2. **偏离记录补登两条**：
   - MiniMax 第 2 题（文字见核查结论）；
   - 负载导致的超时假阴性：ClassEval 35 第 4 个测试空闲时也要约 7 秒，接近 10 秒上限。
3. **交写作作者修改稿件中的事实**：
   - Windows / Linux 划分，以及 17 个跨系统格子；
   - 10 轮扩展是在 Windows 上跑的；
   - 早期实验的起始日期（summary 中最早是 17 日）；
   - 新矩阵的日期加注时区；
   - S26 中 ClassEval 48 的影响范围。
4. **威胁效度**一节新增"测试运行时间受主机负载影响"一条，以本报告 §五 为依据。
5. 腾讯云 `~/cangjie_audit` 中的复跑产物已拉回本地，该目录可以删除；删除前另行确认。

## 附：复跑产物

- `results/stats/derived_v15/oracle_rerun/jobs.jsonl`：任务清单，含代码，约 15 MB。
- `results_linux.jsonl`、`results_windows.jsonl`、`rerun_linux.log`、`rerun_windows.log`。
- `timeout_recheck_linux.jsonl`：38 条超时复核结果。
  - 这次复核由临时脚本完成，现在已并入 `oracle_rerun.py recheck-timeouts`。
  - 子命令的筛选函数 `has_timeout` 选出的也是同样 38 条记录。
