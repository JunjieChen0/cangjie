# JSS 投稿就绪清单（G5）

更新日期：2026-11-30。**已于 2026-11-30 通过 Editorial Manager 投稿，稿件号 JSSOFTWARE-S-26-04444。**

✅ 已完成；⏳ 待他人处理；🔒 需第一作者决定或授权。

## 一、G0–G5 各阶段

| 阶段 | 内容 | 状态 | 依据 |
|---|---|---|---|
| G0 | 基线冻结 | ✅ | `baseline_manifest.sha256`；复核结果见 `reproduction_acceptance_report.md` 第二节 |
| G1 | 三篇相关工作的新颖性核查 | ✅ | `novelty_audit.md` |
| G3 前 | 判题与数据审计、cjc 复跑、超时复核 | ✅ | `oracle_audit_report.md`；第一作者决定不做派生修正 |
| G2 | C1 逐轮边际收益、C2 等成本回放（协议先冻结） | ✅ | `cost_analysis_protocol.md`、`results/stats/{marginal_gain,cost_replay}_stats.*` |
| G3 终 | 主张–证据矩阵 | ✅ | `claim_evidence_matrix.md` |
| G4 | elsarticle 改稿 | ✅ 终稿核查通过 | `g4_review.md` 第 8 节 |
| G5 | 数字核对扩展、复现验收、v1.5 打包 | ✅ | `check_numbers.py`、`reproduction_acceptance_report.md` |
| G5 | Zenodo v1.5 发布 | ✅ | 2026-11-29 经第一作者授权发布，DOI 10.5281/zenodo.24651866；概念 DOI 10.5281/zenodo.24358504 已指向 v1.5 |
| G5 | 置换分辨率与留出测试的事后敏感性分析 | ✅ | `resolution_and_heldout_sensitivity.md`；`src/{pooled_resolution,heldout_sensitivity}.py`；截尾比例与共享 R0 补入数据报告（提交 `0a2d4ec`） |
| G5 | Zenodo v1.6 | ✅ | 记录 24668255 已发布，DOI 10.5281/zenodo.24668255 可解析 |
| G5 | DOI 回填 | ✅ | 正文 Data availability、补充材料 README、投稿信均为 v1.6 DOI，已无 GitHub 链接与 v1.5 字样 |
| G5 | 投稿 | ✅ | 2026-11-30 提交，稿件号 JSSOFTWARE-S-26-04444；提交前核对系统生成的 116 页 PDF，正文 80 页与定稿逐页一致 |

## 二、投稿材料

| 材料 | 状态 | 说明 |
|---|---|---|
| 正文源码与 PDF（`main.tex`、`references.bib`、7 幅图） | ✅ | 写作作者在完整 TeX 环境编译交付：80 页，PDF 中无未定义引用 |
| 补充材料（`supplementary_material.md`、29 个数据文件、Supplementary Figure S1） | ✅ | 数据文件与仓库提交 `0a2d4ec` 的输出内容一致（换行符除外） |
| Highlights（5 条） | ✅ | 每条 71–80 字符，不超过 85 |
| 投稿信 | ✅ | 定稿为本目录 `cover_letter.md`（v1.6 DOI） |
| Methods 实验事实复核 | ✅ | 实验作者核对完成，两处差异已改（提交 `3982a5a`） |
| 资助、利益冲突、CRediT、数据可用性声明 | ✅ | 均在正文末尾 |

## 三、复现包 v1.6（已发布）

| 项目 | 状态 | 说明 |
|---|---|---|
| 打包 | ✅ | `cangjie_v1.6-final.zip`：3,183 个文件（跟踪 1,641 + 原始记录 1,542），119,364,077 字节，SHA-256 `6c85ca9b…02af4`；规则与 v1.5 相同 |
| 原始记录不可变 | ✅ | 1,542 个原始文件与 v1.5 包逐字节相同 |
| 离线复现验收 | ✅ | 196 个测试通过；20 个步骤、49 个输出逐字节复现 |
| 安全扫描 | ✅ | 无密钥、令牌；无新增 IP |
| 与提交对应 | ✅ | 包内容对应提交 `9a1f623` 的工作区 |
| Zenodo v1.6 | ✅ | 记录 24668255，2026-11-29 发布；上传 MD5 一致，发布后匿名下载 SHA-256 一致，doi.org 与概念 DOI 均解析到 v1.6；已发布的 v1.5（10.5281/zenodo.24651866）不变 |

## 四、已上传的文件

| 系统中的类型 | 文件 |
|---|---|
| Cover Letter | `jss_submission/Cover_Letter.docx`（内容与 `cover_letter.md` 一致） |
| Highlights (for review) | `jss_submission/Highlights.docx`（内容与 `Highlights.txt` 一致） |
| Manuscript | `jss_submission/JSS_G4_Manuscript.pdf` |
| Supplementary material for on-line publication only | `JSS_G4_Supplementary_Material.zip` 解压后的 32 个文件逐个上传 |
| Declaration of Interest Statement | `jss_submission/declarationStatement.docx`（无利益冲突） |

LaTeX 源码包 `jss_submission/JSS_G4_Source.zip` 首次投稿未上传。`jss_submission/` 在仓库根目录，与 `spe_upload/` 一样通过 `.git/info/exclude` 排除，不进 git；其中文件即投稿时提交的版本，保持不动。

## 五、投稿后

1. 系统中文章类型为 Research Paper，作者顺序为 Junjie Chen、Yuyao Jiang、Youyu Xiao。
2. 进入修改或接收阶段时，按期刊要求上传 LaTeX 源码包（正文、参考文献、图）。
