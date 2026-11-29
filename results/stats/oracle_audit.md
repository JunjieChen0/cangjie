# Test oracle 与数据有效性审计（只读）

- 运行文件 1268 个，记录 123,696 条，其中通过 102,169 条。
- 不变量违反：无。
- 空 history（按失败计入）：{'empty_history:APITimeoutError': 76, 'empty_history:URLError': 168}。

## 可疑代码（通过记录，按代码去重）

- 不同代码 1503 份；按模式：{'operator_overload': 1494, 'foreign_or_unsafe': 8, 'process_api': 1}。

## "fail" 子串误判候选

- 涉及记录 0 条。

## 第 0 轮与正式 r0 不一致的运行

- glm53f_ce_syntax_agent15_rep1（review，对照 review）：74/79 题，已登记 R0_SPLIT；题号 ['1', '3', '4', '5', '6', '7', '9', '10', '11', '12']
- glm53f_ce_syntax_agent15_rep2（review，对照 review）：76/80 题，已登记 R0_SPLIT；题号 ['0', '3', '4', '5', '6', '7', '9', '10', '11', '12']
- glm53f_ce_syntax_agent15_rep3（review，对照 review）：75/80 题，已登记 R0_SPLIT；题号 ['0', '3', '4', '5', '6', '7', '9', '10', '11', '12']
- mm31f_ce_direct_rag2_rep1（review，对照 review）：1/84 题，**未登记**；题号 ['2']
- mm31f_ce_direct_rag2_rep2（review，对照 review）：1/84 题，**未登记**；题号 ['2']

## Held-out 隔离

- SHA-256 `311567ce46a5330f90ac16890dd578f05c009b3730e68103c1f73731a1542bd2`；30 题、300 条断言。
- 引用它的源码：heldout_eval.py, oracle_audit.py。
- 与反馈测试重合的断言：无。
- 出现在题面中的断言：无。
- 出现在已记录反馈中的断言（按题计次）：无。
