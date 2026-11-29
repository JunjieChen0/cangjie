# 复现验收报告（G5，复现包 v1.5）

验收日期：2026-11-29。验收对象：候选复现包 `cangjie_v1.5-final.zip`（打包规则见第一节）。结论：**通过**。在全新解压的目录中，按 README 获取 CangjieBench 后，185 个测试全部通过；`reproduce_offline.py` 的 18 个步骤全部成功，45 个统计与图表输出逐字节复现。

## 一、复现包内容

| 部分 | 文件数 | 说明 |
|---|---|---|
| git 跟踪的全部文件 | 1,629 | 代码、测试、文档（含 `docs/jss_audit/`）、`*.summary.json`、统计输出、图 |
| 原始任务级记录 | 1,542 | v1.4 包内被 git 忽略的 `*.jsonl` / `*.json` / `*.npy`；打包时逐字节核对与 v1.4 相同 |
| 合计 | 3,171 | 约 119 MB |

- 与 v1.4 一样，不包含：`external/CangjieBench/`（按 README 第 0 步获取，提交 `68ed8f1`）、`.env`、日志、pilot 原始记录、`results/snapshot_*`、服务器打包文件、`spe_upload/`。
- 新增排除 `results/stats/derived_v15/oracle_rerun/jobs.jsonl`（约 15 MB，含全部待复跑代码，可用 `python src/oracle_rerun.py build` 重新生成）。
- 文本文件取工作区字节（与 v1.4 相同），条目按路径排序、时间戳固定为 2026-11-29 00:00。
- 安全扫描：无 API key、私钥或令牌；IP 形式的字符串只出现在 ClassEval 题目数据中，且 v1.4 已有，非 jsonl 文件中没有新增。

## 二、基线未被改动（G0 清单复核）

`docs/jss_audit/baseline_manifest.sha256` 共 2,726 条（其中 2 条是压缩包内文件，不在磁盘上直接校验），其余 2,724 条复核：

- 2,719 条与 G0 基线一致，包括 `spe_upload/`、v1.4 压缩包、全部原始记录与 summary。
- 5 条按计划修改的代码与测试：`src/check_numbers.py`、`src/plot_figures.py`、`src/reproduce_offline.py`、`tests/test_check_numbers.py`、`tests/test_plot_figures.py`（G2 / G5 的扩展，提交见 Git 历史）。

## 三、验收步骤

1. 把候选包解压到一个全新的空目录。
2. 按 README 第 0 步获取 CangjieBench 并检出 `68ed8f1cd96d5139a10de8da55561dcf7fd82dc3`。
3. 运行 `python -m pytest tests`。
4. 运行 `python src/reproduce_offline.py`：清空 API key、把服务地址指向本机不可用端口，依次重建全部统计输出，再与包内文件逐字节比对。

第一次运行时漏做第 2 步，`case_examples.py` 和 1 个测试因找不到 CangjieBench 失败；重新解压覆盖全部文件、补做第 2 步后，结果如下。

## 四、结果

| 项目 | 结果 |
|---|---|
| 单元测试 | 185 passed |
| 离线复现步骤 | 18 / 18 成功（stage3、original30、rounds10、residual、extra、token_cost、manual_check、review、revision、sensitivity、robustness、posthoc、case_examples、heldout stats、oracle_audit、cost_replay analyze、marginal_gain、plot_figures） |
| 输出比对 | 一致 45 个；不一致 0 个；缺失 0 个；新生成 0 个（PNG 也逐字节一致） |

## 五、环境

Windows 11（10.0.26200）、Python 3.11.15、numpy 2.3.5、scipy 1.15.3、matplotlib 3.11.0。验收全程不调用任何模型 API，不需要 `cjc`。

## 六、局限

- 只在 Windows 上验收，未在 Linux 上验收。包内文本输出带 CRLF（Windows 生成）；在 Linux 上重新生成时预计为 LF，逐字节比对会报不一致，需先统一换行符再比较。
- 不同版本的 matplotlib 可能使 PNG 元数据不同；脚本对 PNG 只报告、不作判定。
- 需要 `cjc` 或 API 的步骤（实验本身、`oracle_rerun.py run`、`heldout_eval.py run`）不在离线验收范围内。
