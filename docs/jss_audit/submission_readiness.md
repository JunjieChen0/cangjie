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
| G5 | DOI 回填 | ✅ | 正文 Data availability、补充材料 README、投稿信均为 v1.5 DOI |

## 二、投稿材料

| 材料 | 状态 | 说明 |
|---|---|---|
| 正文源码与 PDF（`main.tex`、`references.bib`、7 幅图） | ✅ | 写作作者在完整 TeX 环境编译交付：78 页，未定义引用 0、Overfull 0，无页脚残留 |
| 补充材料（`supplementary_material.md`、25 个数据文件、Supplementary Figure S1） | ✅ | 数据文件与仓库冻结输出内容一致 |
| Highlights（5 条） | ✅ | 每条 71–80 字符，不超过 85 |
| 投稿信 | ✅ | 定稿为本目录 `cover_letter.md`（提交 `5c56971`）；源码包内的 `attachments/Cover_Letter.md` 是旧稿，不要上传 |
| Methods 实验事实复核 | ✅ | 实验作者核对完成，两处差异已改（提交 `3982a5a`） |
| 资助、利益冲突、CRediT、数据可用性声明 | ✅ | 均在正文末尾 |

## 三、复现包 v1.5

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
| LaTeX 源码（正文、参考文献、图） | `jss_submission/JSS_G4_Source.zip`（上传时去掉 `attachments/` 下的文件） |
| Highlights | 上述源码包内 `attachments/Highlights.txt` |
| 补充材料 | `jss_submission/JSS_G4_Supplementary_Material.zip` |
| 投稿信 | 本仓库 `docs/jss_audit/cover_letter.md` |

`jss_submission/` 在仓库根目录，与 `spe_upload/` 一样通过 `.git/info/exclude` 排除，不进 git。两个压缩包移入时去掉了文件名中的 “(1)”；`D:\Download` 下同名的 `JSS_G4_Source.zip`、`JSS_G4_Supplementary_Material.zip` 是上一轮版本，不要上传。`attachments/Cost_Replay_Figure_Guide.md` 是作图说明，不属于投稿材料。

## 五、投稿系统中需第一作者填写

1. 两位合作者的姓名、单位、邮箱，文章类型选 Research article。
2. 系统如要求单独填写利益冲突声明表或其他表单，按页面要求填写。
