# cjc 实机复跑抽检

- 任务 5708 份：{'stratified': 1000, 'suspicious': 1503, 'revision': 1047, 'original30': 2452}；{'ce': 2731, 'he': 425, 'or': 2552}。

- **linux**：{'jobs': 5708, 'agree': 5703, 'false_positive': 4, 'false_negative': 1}
- **windows**：{'jobs': 891, 'agree': 891}

## 不一致

- [linux] ce 35 false_positive：原 [True] → 复跑 [False]；['revision']；['revision/gpt6l_ce_direct_agent15_rep3']
- [linux] ce 35 false_positive：原 [True] → 复跑 [False]；['revision']；['revision/gpt6l_ce_direct_rag_rep2']
- [linux] ce 35 false_positive：原 [True] → 复跑 [False]；['revision']；['revision/gpt6l_ce_direct_agent15_rep1']
- [linux] ce 35 false_positive：原 [True] → 复跑 [False]；['revision']；['revision/gpt6l_ce_direct_agent15_rep2']
- [linux] he 20 false_negative：原 [False] → 复跑 [True, True, True]；['stratified']；['review/doubao21l_he_direct_agent_rep1', 'review/doubao21l_he_direct_agent_rep2']
