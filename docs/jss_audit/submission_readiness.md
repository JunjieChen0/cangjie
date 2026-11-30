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
| G4 | elsarticle 改稿 | ✅ 终稿核查通过 | `g4_review.md` 第 8 节 |
| G5 | 数字核对扩展、复现验收、v1.5 打包 | ✅ | `check_numbers.py`、`reproduction_acceptance_report.md` |
| G5 | Zenodo v1.5 发布 | ✅ | 2026-11-29 经第一作者授权发布，DOI 10.5281/zenodo.24651866；概念 DOI 10.5281/zenodo.24358504 已指向 v1.5 |
| G5 | 置换分辨率与留出测试的事后敏感性分析 | ✅ | `resolution_and_heldout_sensitivity.md`；`src/{pooled_resolution,heldout_sensitivity}.py`；截尾比例与共享 R0 补入数据报告（提交 `0a2d4ec`） |
| G5 | Zenodo v1.6 | 🔒 | 草稿 24668255 已预留 DOI 10.5281/zenodo.24668255，未上传、未发布；发布前需第一作者授权 |
| G5 | DOI 回填 | ✅ | 正文 Data availability、补充材料 README、投稿信均为 v1.6 预留 DOI，已无 GitHub 链接与 v1.5 字样 |

## 二、投稿材料

| 材料 | 状态 | 说明 |
|---|---|---|
| 正文源码与 PDF（`main.tex`、`references.bib`、7 幅图） | ✅ | 写作作者在完整 TeX 环境编译交付：80 页，PDF 中无未定义引用 |
| 补充材料（`supplementary_material.md`、29 个数据文件、Supplementary Figure S1） | ✅ | 数据文件与仓库提交 `0a2d4ec` 的输出内容一致（换行符除外） |
| Highlights（5 条） | ✅ | 每条 71–80 字符，不超过 85 |
| 投稿信 | ✅ | 定稿为本目录 `cover_letter.md`（v1.6 预留 DOI） |
| Methods 实验事实复核 | ✅ | 实验作者核对完成，两处差异已改（提交 `3982a5a`） |
| 资助、利益冲突、CRediT、数据可用性声明 | ✅ | 均在正文末尾 |

## 三、复现包 v1.5（已发布；v1.6 待发布）

| 项目 | 状态 | 说明 |
|---|---|---|
| 打包 | ✅ | `cangjie_v1.5-final.zip`：3,173 个文件（跟踪 1,631 + 原始记录 1,542），119,342,942 字节，SHA-256 `2a24ad20…d2d3`；规则与 v1.4 相同，另排除 `jobs.jsonl` |
| 原始记录不可变 | ✅ | 1,542 个原始文件与 v1.4 逐字节相同 |
| 离线复现验收 | ✅ | 185 个测试通过；18 个步骤、45 个输出逐字节复现 |
| 安全扫描 | ✅ | 无密钥、令牌；无新增 IP |
| 与提交对应 | ✅ | 包内容对应标签 `v1.5-final`（`bb36113`）的工作区 |
| Zenodo v1.5 | ✅ | 记录 24651866；上传 MD5 一致，发布后匿名下载 SHA-256 一致，doi.org 可解析；已发布的 v1.4（10.5281/zenodo.24640761）不变 |

## 四、投稿材料位置

| 上传项 | 文件 |
|---|---|
| 正文 PDF | `jss_submission/JSS_G4_Manuscript.pdf` |
| LaTeX 源码（正文、参考文献、图） | `jss_submission/JSS_G4_Source.zip`（只含 `main.tex`、`references.bib`、7 幅图） |
| Highlights | `jss_submission/Highlights.txt`（取自上一版源码包，内容未变） |
| 补充材料 | `jss_submission/JSS_G4_Supplementary_Material.zip` |
| 投稿信 | 本仓库 `docs/jss_audit/cover_letter.md` |

`jss_submission/` 在仓库根目录，与 `spe_upload/` 一样通过 `.git/info/exclude` 排除，不进 git。现为写作作者 2026-11-29 18:40 交回的版本：含两项事后敏感性分析、截尾比例与共享 R0 的同步，复现包链接均为 v1.6 预留 DOI。v1.6 发布、DOI 可解析后即可投稿。

## 五、投稿系统中需第一作者填写

1. 两位合作者的姓名、单位、邮箱，文章类型选 Research article。
2. 系统如要求单独填写利益冲突声明表或其他表单，按页面要求填写。
