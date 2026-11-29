# JSS 投稿就绪清单（G5）

更新日期：2026-11-29。✅ 已完成；⏳ 待他人处理；🔒 需第一作者决定或授权。

## 一、G0–G5 各阶段

| 阶段 | 内容 | 状态 | 依据 |
|---|---|---|---|
| G0 | 基线冻结 | ✅ | `baseline_manifest.sha256`；复核结果见 `reproduction_acceptance_report.md` 第二节 |
| G1 | 三篇相关工作的新颖性核查 | ✅ | `novelty_audit.md` |
| G3 前 | 判题与数据审计、cjc 复跑、超时复核 | ✅ | `oracle_audit_report.md`；第一作者决定不做派生修正 |
| G2 | C1 逐轮边际收益、C2 等成本回放（协议先冻结） | ✅ | `cost_analysis_protocol.md`、`results/stats/{marginal_gain,cost_replay}_stats.*` |
| G3 终 | 主张–证据矩阵 | ✅ | `claim_evidence_matrix.md` |
| G4 | elsarticle 改稿 | ✅ 两轮核查通过 | `g4_review.md` |
| G5 | 数字核对扩展、复现验收、v1.5 打包 | ✅ | `check_numbers.py`、`reproduction_acceptance_report.md` |
| G5 | Zenodo v1.5 草稿与发布 | 🔒 | 需第一作者授权 |
| G5 | DOI 回填 | ⏳ | 发布后由写作作者更新 Data availability 与投稿信 |

## 二、投稿材料

| 材料 | 状态 | 说明 |
|---|---|---|
| 正文源码与 PDF（`main.tex`、`references.bib`、6 + 1 幅图） | ✅ | 第二轮核查：78 页，未定义引用 0、Overfull 0 |
| 补充材料（`supplementary_material.md`、25 个数据文件、Supplementary Figure S1） | ✅ | 数据文件与仓库冻结输出内容一致 |
| Highlights（5 条） | ✅ | 每条 71–80 字符，不超过 85 |
| 投稿信 | 🔒 | 方括号内的投稿资格声明待通讯作者填写 |
| Methods 实验事实复核 | ⏳ | 实验作者核对执行环境、主机、日期与服务渠道 |
| 完整 TeX 环境编译 | ⏳ | 本机缺 `collectbox`，核查用替身 `adjustbox`；表格缩放需写作作者在完整环境确认 |

## 三、复现包 v1.5

| 项目 | 状态 | 说明 |
|---|---|---|
| 打包 | ✅ | 3,171 个文件（跟踪 1,629 + 原始记录 1,542），规则与 v1.4 相同，另排除 `jobs.jsonl` |
| 原始记录不可变 | ✅ | 1,542 个原始文件与 v1.4 逐字节相同 |
| 离线复现验收 | ✅ | 185 个测试通过；18 个步骤、45 个输出逐字节复现 |
| 安全扫描 | ✅ | 无密钥、令牌；无新增 IP |
| 与提交对应 | ⏳ | 本清单和验收报告提交后重新打包定稿，并核对包内容与该提交的工作区一致 |
| Zenodo v1.5 | 🔒 | 新版本草稿、元数据和发布均需第一作者授权；已发布的 v1.4（10.5281/zenodo.24640761）不变 |

## 四、投稿前剩余步骤（按顺序）

1. 实验作者完成 Methods 核对；如有改动，写作作者修改后再做一轮数字核对。
2. 第一作者填写投稿信中的投稿资格声明。
3. 第一作者决定是否发布 Zenodo v1.5：
   - 发布：上传定稿 zip，得到新 DOI 后回填正文 Data availability 与投稿信；
   - 不发布：保持引用 v1.4，正文已说明 G2/G3 的新增内容另行标注来源（仓库提交）。
4. 写作作者在完整 TeX 环境出最终 PDF，再做一次编译与数字核对。
