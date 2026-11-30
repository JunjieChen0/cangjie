# 等成本回放（C2，探索性、描述性）

按 `docs/jss_audit/cost_analysis_protocol.md`（已冻结，提交 bc74c9e）。区间为按题 Bootstrap 95% 百分位区间，未做多重校正；不作显著性判定。

## 预设读数点 B*（各单元成本中位数）

截尾 a / 截尾 b：该组题次中用满调用上限、最终失败且累计成本 < B* 的占比（%，分母为该组全部题次 × 重复）。缺失成本按 0 代入；按同组最大成本代入结果不同时写成「0 代入 / 最大值代入」。

| 单元 | 比较 | 维度 | B* | P_a | P_b | 差值 [95% CI] | 截尾 a | 截尾 b |
|---|---|---|---|---|---|---|---|---|
| five:doubao21l_ce_direct | hint-raw | tokens | 54035.0 | 39.68 | 29.37 | +10.32 [+4.37, +16.67] | 16.67 | 25.79 |
| five:doubao21l_ce_direct | hint-raw | usd | 0.014958 | 39.68 | 27.78 | +11.90 [+5.95, +18.25] | 17.46 | 26.98 |
| five:doubao21l_ce_direct | rag-raw | tokens | 54035.0 | 36.90 | 29.37 | +7.54 [+2.38, +13.10] | 7.54 | 25.79 |
| five:doubao21l_ce_direct | rag-raw | usd | 0.014958 | 36.11 | 27.78 | +8.33 [+2.78, +14.29] | 11.90 | 26.98 |
| five:doubao21l_ce_direct | rag-hint | tokens | 54035.0 | 36.90 | 39.68 | -2.78 [-9.13, +3.57] | 7.54 | 16.67 |
| five:doubao21l_ce_direct | rag-hint | usd | 0.014958 | 36.11 | 39.68 | -3.57 [-10.32, +3.17] | 11.90 | 17.46 |
| five:doubao21l_ce_direct | raw-blind | tokens | 54035.0 | 29.37 | 2.78 | +26.59 [+18.65, +35.32] | 25.79 | 24.21 |
| five:doubao21l_ce_direct | raw-blind | usd | 0.014958 | 27.78 | 2.78 | +25.00 [+17.46, +33.33] | 26.98 | 8.73 |
| five:doubao21l_ce_direct | agent-rag | tokens | 54035.0 | 30.56 | 36.90 | -6.35 [-11.51, -1.59] | 50.40 | 7.54 |
| five:doubao21l_ce_direct | agent-rag | usd | 0.014958 | 30.95 | 36.11 | -5.16 [-11.11, +0.40] | 55.95 | 11.90 |
| five:doubao21l_ce_direct | rag2-rag | tokens | 54035.0 | 36.90 | 36.90 | +0.00 [-3.97, +3.97] | 6.35 | 7.54 |
| five:doubao21l_ce_direct | rag2-rag | usd | 0.014958 | 37.70 | 36.11 | +1.59 [-2.78, +5.95] | 11.11 | 11.90 |
| five:doubao21l_ce_syntax | hint-raw | tokens | 69436.0 | 51.98 | 50.40 | +1.59 [-1.98, +5.56] | 9.92 | 15.08 |
| five:doubao21l_ce_syntax | hint-raw | usd | 0.01763 | 52.38 | 50.79 | +1.59 [-1.19, +4.76] | 10.32 | 15.08 |
| five:doubao21l_ce_syntax | rag-raw | tokens | 69436.0 | 48.81 | 50.40 | -1.59 [-5.95, +2.78] | 3.17 | 15.08 |
| five:doubao21l_ce_syntax | rag-raw | usd | 0.01763 | 49.60 | 50.79 | -1.19 [-5.16, +2.78] | 8.33 | 15.08 |
| five:doubao21l_ce_syntax | rag-hint | tokens | 69436.0 | 48.81 | 51.98 | -3.17 [-7.54, +1.19] | 3.17 | 9.92 |
| five:doubao21l_ce_syntax | rag-hint | usd | 0.01763 | 49.60 | 52.38 | -2.78 [-6.75, +1.19] | 8.33 | 10.32 |
| five:doubao21l_ce_syntax | raw-blind | tokens | 69436.0 | 50.40 | 31.75 | +18.65 [+11.90, +25.79] | 15.08 | 20.24 |
| five:doubao21l_ce_syntax | raw-blind | usd | 0.01763 | 50.79 | 30.56 | +20.24 [+13.49, +27.38] | 15.08 | 7.94 |
| five:doubao21l_ce_syntax | agent-rag | tokens | 69436.0 | 50.79 | 48.81 | +1.98 [-1.98, +5.95] | 34.13 | 3.17 |
| five:doubao21l_ce_syntax | agent-rag | usd | 0.01763 | 51.59 | 49.60 | +1.98 [-1.98, +5.56] | 34.92 | 8.33 |
| five:doubao21l_ce_syntax | rag2-rag | tokens | 69436.0 | 51.19 | 48.81 | +2.38 [-1.98, +6.75] | 3.97 | 3.17 |
| five:doubao21l_ce_syntax | rag2-rag | usd | 0.01763 | 51.98 | 49.60 | +2.38 [-1.98, +6.75] | 7.94 | 8.33 |
| five:doubao21l_he_direct | hint-raw | tokens | 14696.0 | 75.00 | 62.80 | +12.20 [+7.93, +16.67] | 0.00 | 0.20 |
| five:doubao21l_he_direct | hint-raw | usd | 0.004649 | 73.17 | 60.77 | +12.40 [+7.72, +17.28] | 0.00 | 0.20 |
| five:doubao21l_he_direct | rag-raw | tokens | 14696.0 | 69.11 | 62.80 | +6.30 [+1.83, +10.77] | 0.00 | 0.20 |
| five:doubao21l_he_direct | rag-raw | usd | 0.004649 | 68.90 | 60.77 | +8.13 [+3.46, +12.60] | 0.00 | 0.20 |
| five:doubao21l_he_direct | rag-hint | tokens | 14696.0 | 69.11 | 75.00 | -5.89 [-10.16, -1.83] | 0.00 | 0.00 |
| five:doubao21l_he_direct | rag-hint | usd | 0.004649 | 68.90 | 73.17 | -4.27 [-8.54, +0.00] | 0.00 | 0.00 |
| five:doubao21l_he_direct | raw-blind | tokens | 14696.0 | 62.80 | 36.79 | +26.02 [+20.33, +31.91] | 0.20 | 0.20 |
| five:doubao21l_he_direct | raw-blind | usd | 0.004649 | 60.77 | 35.16 | +25.61 [+20.12, +31.50] | 0.20 | 0.00 |
| five:doubao21l_he_direct | agent-rag | tokens | 14696.0 | 70.73 | 69.11 | +1.63 [-2.64, +5.89] | 4.88 | 0.00 |
| five:doubao21l_he_direct | agent-rag | usd | 0.004649 | 71.34 | 68.90 | +2.44 [-1.42, +6.30] | 10.16 | 0.00 |
| five:doubao21l_he_direct | rag2-rag | tokens | 14696.0 | 62.60 | 69.11 | -6.50 [-10.57, -2.44] | 0.00 | 0.00 |
| five:doubao21l_he_direct | rag2-rag | usd | 0.004649 | 62.60 | 68.90 | -6.30 [-10.37, -2.24] | 0.00 | 0.00 |
| five:doubao21l_he_syntax | hint-raw | tokens | 14944.0 | 90.45 | 89.02 | +1.42 [-0.81, +3.86] | 0.00 | 0.00 |
| five:doubao21l_he_syntax | hint-raw | usd | 0.004132 | 89.63 | 89.23 | +0.41 [-1.63, +2.64] | 0.00 | 0.00 |
| five:doubao21l_he_syntax | rag-raw | tokens | 14944.0 | 92.68 | 89.02 | +3.66 [+0.81, +6.71] | 0.00 | 0.00 |
| five:doubao21l_he_syntax | rag-raw | usd | 0.004132 | 93.29 | 89.23 | +4.07 [+1.42, +7.32] | 0.00 | 0.00 |
| five:doubao21l_he_syntax | rag-hint | tokens | 14944.0 | 92.68 | 90.45 | +2.24 [-0.61, +5.28] | 0.00 | 0.00 |
| five:doubao21l_he_syntax | rag-hint | usd | 0.004132 | 93.29 | 89.63 | +3.66 [+1.02, +6.71] | 0.00 | 0.00 |
| five:doubao21l_he_syntax | raw-blind | tokens | 14944.0 | 89.02 | 86.18 | +2.85 [+0.61, +5.28] | 0.00 | 0.00 |
| five:doubao21l_he_syntax | raw-blind | usd | 0.004132 | 89.23 | 85.77 | +3.46 [+1.02, +6.10] | 0.00 | 0.00 |
| five:doubao21l_he_syntax | agent-rag | tokens | 14944.0 | 89.84 | 92.68 | -2.85 [-5.89, -0.20] | 0.00 | 0.00 |
| five:doubao21l_he_syntax | agent-rag | usd | 0.004132 | 90.24 | 93.29 | -3.05 [-5.89, -0.61] | 0.00 | 0.00 |
| five:doubao21l_he_syntax | rag2-rag | tokens | 14944.0 | 89.63 | 92.68 | -3.05 [-6.10, -0.20] | 0.00 | 0.00 |
| five:doubao21l_he_syntax | rag2-rag | usd | 0.004132 | 89.63 | 93.29 | -3.66 [-6.91, -0.81] | 0.00 | 0.00 |
| five:doubao21l_or_direct | hint-raw | tokens | 11411.0 | 72.22 | 58.89 | +13.33 [+4.44, +22.22] | 0.00 | 0.00 |
| five:doubao21l_or_direct | hint-raw | usd | 0.003835 | 70.00 | 55.56 | +14.44 [+5.56, +23.33] | 0.00 | 0.00 |
| five:doubao21l_or_direct | rag-raw | tokens | 11411.0 | 56.67 | 58.89 | -2.22 [-8.89, +3.33] | 0.00 | 0.00 |
| five:doubao21l_or_direct | rag-raw | usd | 0.003835 | 58.89 | 55.56 | +3.33 [-1.11, +7.78] | 0.00 | 0.00 |
| five:doubao21l_or_direct | rag-hint | tokens | 11411.0 | 56.67 | 72.22 | -15.56 [-27.78, -4.44] | 0.00 | 0.00 |
| five:doubao21l_or_direct | rag-hint | usd | 0.003835 | 58.89 | 70.00 | -11.11 [-22.22, -1.11] | 0.00 | 0.00 |
| five:doubao21l_or_direct | raw-blind | tokens | 11411.0 | 58.89 | 33.33 | +25.56 [+13.33, +38.89] | 0.00 | 0.00 |
| five:doubao21l_or_direct | raw-blind | usd | 0.003835 | 55.56 | 30.00 | +25.56 [+14.44, +37.78] | 0.00 | 0.00 |
| five:doubao21l_or_direct | agent-rag | tokens | 11411.0 | 62.22 | 56.67 | +5.56 [-4.44, +16.67] | 1.11 | 0.00 |
| five:doubao21l_or_direct | agent-rag | usd | 0.003835 | 65.56 | 58.89 | +6.67 [-2.22, +14.44] | 5.56 | 0.00 |
| five:doubao21l_or_direct | rag2-rag | tokens | 11411.0 | 65.56 | 56.67 | +8.89 [-3.33, +22.22] | 0.00 | 0.00 |
| five:doubao21l_or_direct | rag2-rag | usd | 0.003835 | 64.44 | 58.89 | +5.56 [-5.56, +17.78] | 0.00 | 0.00 |
| five:doubao21l_or_syntax | hint-raw | tokens | 29782.0 | 94.44 | 95.56 | -1.11 [-3.33, +0.00] | 0.00 | 0.00 |
| five:doubao21l_or_syntax | hint-raw | usd | 0.007808 | 94.44 | 94.44 | +0.00 [+0.00, +0.00] | 0.00 | 0.00 |
| five:doubao21l_or_syntax | rag-raw | tokens | 29782.0 | 95.56 | 95.56 | +0.00 [-3.33, +3.33] | 0.00 | 0.00 |
| five:doubao21l_or_syntax | rag-raw | usd | 0.007808 | 94.44 | 94.44 | +0.00 [-3.33, +3.33] | 0.00 | 0.00 |
| five:doubao21l_or_syntax | rag-hint | tokens | 29782.0 | 95.56 | 94.44 | +1.11 [-3.33, +6.67] | 0.00 | 0.00 |
| five:doubao21l_or_syntax | rag-hint | usd | 0.007808 | 94.44 | 94.44 | +0.00 [-3.33, +3.33] | 0.00 | 0.00 |
| five:doubao21l_or_syntax | raw-blind | tokens | 29782.0 | 95.56 | 90.00 | +5.56 [+0.00, +14.44] | 0.00 | 0.00 |
| five:doubao21l_or_syntax | raw-blind | usd | 0.007808 | 94.44 | 88.89 | +5.56 [+0.00, +14.44] | 0.00 | 0.00 |
| five:doubao21l_or_syntax | agent-rag | tokens | 29782.0 | 92.22 | 95.56 | -3.33 [-10.00, +0.00] | 0.00 | 0.00 |
| five:doubao21l_or_syntax | agent-rag | usd | 0.007808 | 92.22 | 94.44 | -2.22 [-6.67, +0.00] | 2.22 | 0.00 |
| five:doubao21l_or_syntax | rag2-rag | tokens | 29782.0 | 92.22 | 95.56 | -3.33 [-10.00, +0.00] | 0.00 | 0.00 |
| five:doubao21l_or_syntax | rag2-rag | usd | 0.007808 | 93.33 | 94.44 | -1.11 [-3.33, +0.00] | 0.00 | 0.00 |
| five:doubao_mini_ce_direct | hint-raw | tokens | 33294.0 | 9.13 | 8.33 | +0.79 [-1.59, +3.57] | 41.27 | 50.79 |
| five:doubao_mini_ce_direct | hint-raw | usd | 0.003407 | 8.73 | 8.33 | +0.40 [-1.59, +2.38] | 40.48 | 45.24 |
| five:doubao_mini_ce_direct | rag-raw | tokens | 33294.0 | 13.49 | 8.33 | +5.16 [+1.19, +9.92] | 15.87 | 50.79 |
| five:doubao_mini_ce_direct | rag-raw | usd | 0.003407 | 13.89 | 8.33 | +5.56 [+1.59, +10.32] | 30.95 | 45.24 |
| five:doubao_mini_ce_direct | rag-hint | tokens | 33294.0 | 13.49 | 9.13 | +4.37 [+0.40, +8.73] | 15.87 | 41.27 |
| five:doubao_mini_ce_direct | rag-hint | usd | 0.003407 | 13.89 | 8.73 | +5.16 [+1.19, +9.52] | 30.95 | 40.48 |
| five:doubao_mini_ce_direct | raw-blind | tokens | 33294.0 | 8.33 | 1.59 | +6.75 [+2.38, +12.30] | 50.79 | 72.62 |
| five:doubao_mini_ce_direct | raw-blind | usd | 0.003407 | 8.33 | 1.19 | +7.14 [+2.38, +12.70] | 45.24 | 34.92 |
| five:doubao_mini_ce_direct † | agent-rag | tokens | 33294.0 | 9.92 | 13.49 | -3.57 [-7.54, +0.00] | 55.95 | 15.87 |
| five:doubao_mini_ce_direct † | agent-rag | usd | 0.003407 | 9.92 | 13.89 | -3.97 [-7.94, -0.40] | 63.49 | 30.95 |
| five:doubao_mini_ce_direct † | rag2-rag | tokens | 33294.0 | 12.30 | 13.49 | -1.19 [-6.75, +3.97] | 12.30 | 15.87 |
| five:doubao_mini_ce_direct † | rag2-rag | usd | 0.003407 | 14.29 | 13.89 | +0.40 [-4.76, +5.56] | 31.75 | 30.95 |
| five:doubao_mini_ce_syntax | hint-raw | tokens | 46103.0 | 27.38 | 25.79 | +1.59 [-1.19, +4.76] | 25.79 | 30.56 |
| five:doubao_mini_ce_syntax | hint-raw | usd | 0.003985 | 26.19 | 25.40 | +0.79 [-2.38, +3.97] | 20.24 | 23.41 |
| five:doubao_mini_ce_syntax | rag-raw | tokens | 46103.0 | 32.54 | 25.79 | +6.75 [+2.78, +11.51] | 8.73 | 30.56 |
| five:doubao_mini_ce_syntax | rag-raw | usd | 0.003985 | 31.75 | 25.40 | +6.35 [+1.98, +11.11] | 17.86 | 23.41 |
| five:doubao_mini_ce_syntax | rag-hint | tokens | 46103.0 | 32.54 | 27.38 | +5.16 [+0.79, +9.92] | 8.73 | 25.79 |
| five:doubao_mini_ce_syntax | rag-hint | usd | 0.003985 | 31.75 | 26.19 | +5.56 [+1.19, +10.32] | 17.86 | 20.24 |
| five:doubao_mini_ce_syntax † | agent-rag | tokens | 46103.0 | 28.17 | 32.54 | -4.37 [-9.13, +0.00] | 43.25 | 8.73 |
| five:doubao_mini_ce_syntax † | agent-rag | usd | 0.003985 | 27.78 | 31.75 | -3.97 [-9.13, +0.79] | 45.63 | 17.86 |
| five:doubao_mini_ce_syntax † | rag2-rag | tokens | 46103.0 | 30.16 | 32.54 | -2.38 [-5.95, +0.40] | 9.52 | 8.73 |
| five:doubao_mini_ce_syntax † | rag2-rag | usd | 0.003985 | 29.37 | 31.75 | -2.38 [-5.16, +0.40] | 14.29 | 17.86 |
| five:doubao_mini_he_direct | hint-raw | tokens | 12335.0 | 46.54 | 33.74 | +12.80 [+8.94, +16.87] | 14.63 | 26.83 |
| five:doubao_mini_he_direct | hint-raw | usd | 0.001754 | 46.14 | 31.91 | +14.23 [+10.16, +18.50] | 16.46 | 21.54 |
| five:doubao_mini_he_direct | rag-raw | tokens | 12335.0 | 34.96 | 33.74 | +1.22 [-2.03, +4.47] | 0.00 | 26.83 |
| five:doubao_mini_he_direct | rag-raw | usd | 0.001754 | 41.87 | 31.91 | +9.96 [+6.50, +13.62] | 6.91 | 21.54 |
| five:doubao_mini_he_direct | rag-hint | tokens | 12335.0 | 34.96 | 46.54 | -11.59 [-16.06, -7.32] | 0.00 | 14.63 |
| five:doubao_mini_he_direct | rag-hint | usd | 0.001754 | 41.87 | 46.14 | -4.27 [-8.33, -0.20] | 6.91 | 16.46 |
| five:doubao_mini_he_direct | raw-blind | tokens | 12335.0 | 33.74 | 13.82 | +19.92 [+14.63, +25.41] | 26.83 | 51.83 |
| five:doubao_mini_he_direct | raw-blind | usd | 0.001754 | 31.91 | 13.01 | +18.90 [+13.62, +24.19] | 21.54 | 21.75 |
| five:doubao_mini_he_direct † | agent-rag | tokens | 12335.0 | 38.01 | 34.96 | +3.05 [-0.41, +6.50] | 35.57 | 0.00 |
| five:doubao_mini_he_direct † | agent-rag | usd | 0.001754 | 37.60 | 41.87 | -4.27 [-7.93, -0.81] | 42.28 | 6.91 |
| five:doubao_mini_he_direct † | rag2-rag | tokens | 12335.0 | 36.79 | 34.96 | +1.83 [-2.24, +5.89] | 0.00 | 0.00 |
| five:doubao_mini_he_direct † | rag2-rag | usd | 0.001754 | 42.48 | 41.87 | +0.61 [-3.46, +4.88] | 10.37 | 6.91 |
| five:doubao_mini_he_syntax | hint-raw | tokens | 15670.0 | 76.83 | 75.41 | +1.42 [-1.22, +4.27] | 0.00 | 0.00 |
| five:doubao_mini_he_syntax | hint-raw | usd | 0.001335 | 74.80 | 74.19 | +0.61 [-2.64, +3.86] | 0.00 | 0.20 |
| five:doubao_mini_he_syntax | rag-raw | tokens | 15670.0 | 76.42 | 75.41 | +1.02 [-2.85, +4.67] | 0.00 | 0.00 |
| five:doubao_mini_he_syntax | rag-raw | usd | 0.001335 | 77.85 | 74.19 | +3.66 [+0.20, +7.52] | 0.00 | 0.20 |
| five:doubao_mini_he_syntax | rag-hint | tokens | 15670.0 | 76.42 | 76.83 | -0.41 [-4.27, +3.46] | 0.00 | 0.00 |
| five:doubao_mini_he_syntax | rag-hint | usd | 0.001335 | 77.85 | 74.80 | +3.05 [-0.81, +7.11] | 0.00 | 0.00 |
| five:doubao_mini_he_syntax | raw-blind | tokens | 15670.0 | 75.41 | 64.63 | +10.77 [+6.50, +15.24] | 0.00 | 0.00 |
| five:doubao_mini_he_syntax | raw-blind | usd | 0.001335 | 74.19 | 61.99 | +12.20 [+7.52, +17.07] | 0.20 | 0.41 |
| five:doubao_mini_he_syntax † | agent-rag | tokens | 15670.0 | 75.41 | 76.42 | -1.02 [-4.88, +2.85] | 0.00 | 0.00 |
| five:doubao_mini_he_syntax † | agent-rag | usd | 0.001335 | 77.03 | 77.85 | -0.81 [-4.47, +2.85] | 2.24 | 0.00 |
| five:doubao_mini_he_syntax † | rag2-rag | tokens | 15670.0 | 77.64 | 76.42 | +1.22 [-1.83, +4.47] | 0.00 | 0.00 |
| five:doubao_mini_he_syntax † | rag2-rag | usd | 0.001335 | 77.64 | 77.85 | -0.20 [-3.46, +3.05] | 0.00 | 0.00 |
| five:doubao_mini_or_direct | hint-raw | tokens | 12919.0 | 38.89 | 25.56 | +13.33 [+5.56, +22.22] | 15.56 | 32.22 |
| five:doubao_mini_or_direct | hint-raw | usd | 0.001823 | 40.00 | 24.44 | +15.56 [+7.78, +24.44] | 12.22 | 24.44 |
| five:doubao_mini_or_direct | rag-raw | tokens | 12919.0 | 25.56 | 25.56 | +0.00 [-6.67, +5.56] | 0.00 | 32.22 |
| five:doubao_mini_or_direct | rag-raw | usd | 0.001823 | 34.44 | 24.44 | +10.00 [+3.33, +17.78] | 12.22 | 24.44 |
| five:doubao_mini_or_direct | rag-hint | tokens | 12919.0 | 25.56 | 38.89 | -13.33 [-24.44, -3.33] | 0.00 | 15.56 |
| five:doubao_mini_or_direct | rag-hint | usd | 0.001823 | 34.44 | 40.00 | -5.56 [-13.33, +2.22] | 12.22 | 12.22 |
| five:doubao_mini_or_direct | raw-blind | tokens | 12919.0 | 25.56 | 3.33 | +22.22 [+8.89, +36.67] | 32.22 | 50.00 |
| five:doubao_mini_or_direct | raw-blind | usd | 0.001823 | 24.44 | 3.33 | +21.11 [+7.78, +35.56] | 24.44 | 16.67 |
| five:doubao_mini_or_direct † | agent-rag | tokens | 12919.0 | 32.22 | 25.56 | +6.67 [+0.00, +13.33] | 43.33 | 0.00 |
| five:doubao_mini_or_direct † | agent-rag | usd | 0.001823 | 32.22 | 34.44 | -2.22 [-7.78, +3.33] | 46.67 | 12.22 |
| five:doubao_mini_or_direct † | rag2-rag | tokens | 12919.0 | 33.33 | 25.56 | +7.78 [+1.11, +14.44] | 0.00 | 0.00 |
| five:doubao_mini_or_direct † | rag2-rag | usd | 0.001823 | 46.67 | 34.44 | +12.22 [+4.44, +21.11] | 6.67 | 12.22 |
| five:doubao_mini_or_syntax | hint-raw | tokens | 19140.0 | 78.89 | 77.78 | +1.11 [-3.33, +5.56] | 0.00 | 0.00 |
| five:doubao_mini_or_syntax | hint-raw | usd | 0.001914 | 76.67 | 77.78 | -1.11 [-5.56, +3.33] | 0.00 | 1.11 |
| five:doubao_mini_or_syntax | rag-raw | tokens | 19140.0 | 80.00 | 77.78 | +2.22 [-6.67, +11.11] | 0.00 | 0.00 |
| five:doubao_mini_or_syntax | rag-raw | usd | 0.001914 | 77.78 | 77.78 | +0.00 [-8.89, +8.89] | 0.00 | 1.11 |
| five:doubao_mini_or_syntax | rag-hint | tokens | 19140.0 | 80.00 | 78.89 | +1.11 [-5.56, +7.78] | 0.00 | 0.00 |
| five:doubao_mini_or_syntax | rag-hint | usd | 0.001914 | 77.78 | 76.67 | +1.11 [-6.67, +8.89] | 0.00 | 0.00 |
| five:doubao_mini_or_syntax | raw-blind | tokens | 19140.0 | 77.78 | 48.89 | +28.89 [+15.56, +42.22] | 0.00 | 0.00 |
| five:doubao_mini_or_syntax | raw-blind | usd | 0.001914 | 77.78 | 47.78 | +30.00 [+16.67, +44.44] | 1.11 | 0.00 |
| five:doubao_mini_or_syntax † | agent-rag | tokens | 19140.0 | 77.78 | 80.00 | -2.22 [-6.67, +2.22] | 0.00 | 0.00 |
| five:doubao_mini_or_syntax † | agent-rag | usd | 0.001914 | 77.78 | 77.78 | +0.00 [-7.78, +7.78] | 2.22 | 0.00 |
| five:doubao_mini_or_syntax † | rag2-rag | tokens | 19140.0 | 76.67 | 80.00 | -3.33 [-13.33, +5.56] | 0.00 | 0.00 |
| five:doubao_mini_or_syntax † | rag2-rag | usd | 0.001914 | 78.89 | 77.78 | +1.11 [-6.67, +8.89] | 0.00 | 0.00 |
| five:ds_v41f_ce_direct | hint-raw | tokens | 56438.0 | 61.90 | 63.49 | -1.59 [-4.76, +1.59] | 1.19 | 0.79 |
| five:ds_v41f_ce_direct | hint-raw | usd | 0.054137 | 61.90 | 63.10 | -1.19 [-4.37, +1.59] | 1.19 | 1.19 |
| five:ds_v41f_ce_direct | rag-raw | tokens | 56438.0 | 64.68 | 63.49 | +1.19 [-1.98, +4.76] | 0.00 | 0.79 |
| five:ds_v41f_ce_direct | rag-raw | usd | 0.054137 | 64.29 | 63.10 | +1.19 [-1.98, +5.16] | 0.40 | 1.19 |
| five:ds_v41f_ce_direct | rag-hint | tokens | 56438.0 | 64.68 | 61.90 | +2.78 [-1.19, +7.14] | 0.00 | 1.19 |
| five:ds_v41f_ce_direct | rag-hint | usd | 0.054137 | 64.29 | 61.90 | +2.38 [-1.59, +7.14] | 0.40 | 1.19 |
| five:ds_v41f_ce_direct | raw-blind | tokens | 56438.0 | 63.49 | 38.49 | +25.00 [+17.06, +33.33] | 0.79 | 2.78 |
| five:ds_v41f_ce_direct | raw-blind | usd | 0.054137 | 63.10 | 38.49 | +24.60 [+16.67, +32.94] | 1.19 | 1.59 |
| five:ds_v41f_ce_direct † | agent-rag | tokens | 56438.0 | 65.08 | 64.68 | +0.40 [-2.78, +3.57] | 13.49 | 0.00 |
| five:ds_v41f_ce_direct † | agent-rag | usd | 0.054137 | 64.68 | 64.29 | +0.40 [-2.78, +3.97] | 14.68 | 0.40 |
| five:ds_v41f_ce_direct † | rag2-rag | tokens | 56438.0 | 61.90 | 64.68 | -2.78 [-6.75, +0.79] | 1.19 | 0.00 |
| five:ds_v41f_ce_direct † | rag2-rag | usd | 0.054137 | 61.90 | 64.29 | -2.38 [-6.35, +1.19] | 1.59 | 0.40 |
| five:ds_v41f_ce_syntax | hint-raw | tokens | 93854.0 | 65.48 | 64.29 | +1.19 [-1.59, +3.97] | 3.57 | 3.17 |
| five:ds_v41f_ce_syntax | hint-raw | usd | 0.085434 | 65.08 | 63.10 | +1.98 [-1.59, +5.95] | 3.17 | 4.37 |
| five:ds_v41f_ce_syntax | rag-raw | tokens | 93854.0 | 64.68 | 64.29 | +0.40 [-3.57, +5.16] | 1.98 | 3.17 |
| five:ds_v41f_ce_syntax | rag-raw | usd | 0.085434 | 64.29 | 63.10 | +1.19 [-2.78, +5.56] | 3.17 | 4.37 |
| five:ds_v41f_ce_syntax | rag-hint | tokens | 93854.0 | 64.68 | 65.48 | -0.79 [-4.37, +2.78] | 1.98 | 3.57 |
| five:ds_v41f_ce_syntax | rag-hint | usd | 0.085434 | 64.29 | 65.08 | -0.79 [-4.76, +3.17] | 3.17 | 3.17 |
| five:ds_v41f_ce_syntax | raw-blind | tokens | 93854.0 | 64.29 | 46.83 | +17.46 [+10.71, +25.00] | 3.17 | 16.67 |
| five:ds_v41f_ce_syntax | raw-blind | usd | 0.085434 | 63.10 | 46.83 | +16.27 [+9.52, +23.81] | 4.37 | 15.87 |
| five:ds_v41f_ce_syntax | agent-rag | tokens | 93854.0 | 63.49 | 64.68 | -1.19 [-5.16, +2.38] | 21.43 | 1.98 |
| five:ds_v41f_ce_syntax | agent-rag | usd | 0.085434 | 63.10 | 64.29 | -1.19 [-5.16, +1.98] | 21.83 | 3.17 |
| five:ds_v41f_ce_syntax | rag2-rag | tokens | 93854.0 | 63.89 | 64.68 | -0.79 [-3.97, +1.98] | 2.38 | 1.98 |
| five:ds_v41f_ce_syntax | rag2-rag | usd | 0.085434 | 62.70 | 64.29 | -1.59 [-5.16, +1.59] | 4.37 | 3.17 |
| five:ds_v41f_he_direct | hint-raw | tokens | 3558.0 | 90.65 | 89.23 | +1.42 [-1.22, +4.27] | 0.00 | 0.00 |
| five:ds_v41f_he_direct | hint-raw | usd | 0.002991 | 90.24 | 88.21 | +2.03 [-0.61, +4.88] | 0.00 | 0.00 |
| five:ds_v41f_he_direct | rag-raw | tokens | 3558.0 | 88.41 | 89.23 | -0.81 [-3.25, +1.63] | 0.00 | 0.00 |
| five:ds_v41f_he_direct | rag-raw | usd | 0.002991 | 88.21 | 88.21 | +0.00 [-2.44, +2.64] | 0.00 | 0.00 |
| five:ds_v41f_he_direct | rag-hint | tokens | 3558.0 | 88.41 | 90.65 | -2.24 [-4.88, +0.20] | 0.00 | 0.00 |
| five:ds_v41f_he_direct | rag-hint | usd | 0.002991 | 88.21 | 90.24 | -2.03 [-4.88, +0.61] | 0.00 | 0.00 |
| five:ds_v41f_he_direct | raw-blind | tokens | 3558.0 | 89.23 | 77.44 | +11.79 [+7.72, +16.26] | 0.00 | 0.00 |
| five:ds_v41f_he_direct | raw-blind | usd | 0.002991 | 88.21 | 76.83 | +11.38 [+7.32, +15.85] | 0.00 | 0.00 |
| five:ds_v41f_he_direct † | agent-rag | tokens | 3558.0 | 90.45 | 88.41 | +2.03 [-1.02, +5.28] | 0.00 | 0.00 |
| five:ds_v41f_he_direct † | agent-rag | usd | 0.002991 | 92.48 | 88.21 | +4.27 [+1.63, +7.32] | 0.00 | 0.00 |
| five:ds_v41f_he_direct † | rag2-rag | tokens | 3558.0 | 88.82 | 88.41 | +0.41 [-2.64, +3.46] | 0.00 | 0.00 |
| five:ds_v41f_he_direct † | rag2-rag | usd | 0.002991 | 89.02 | 88.21 | +0.81 [-2.03, +3.66] | 0.00 | 0.00 |
| five:ds_v41f_he_syntax | hint-raw | tokens | 6964.0 | 94.31 | 95.53 | -1.22 [-3.46, +0.81] | 0.00 | 0.00 |
| five:ds_v41f_he_syntax | hint-raw | usd | 0.004298 | 93.90 | 94.92 | -1.02 [-3.25, +0.81] | 0.00 | 0.00 |
| five:ds_v41f_he_syntax | rag-raw | tokens | 6964.0 | 95.73 | 95.53 | +0.20 [-2.24, +2.85] | 0.00 | 0.00 |
| five:ds_v41f_he_syntax | rag-raw | usd | 0.004298 | 95.12 | 94.92 | +0.20 [-2.03, +2.64] | 0.00 | 0.00 |
| five:ds_v41f_he_syntax | rag-hint | tokens | 6964.0 | 95.73 | 94.31 | +1.42 [-0.20, +3.25] | 0.00 | 0.00 |
| five:ds_v41f_he_syntax | rag-hint | usd | 0.004298 | 95.12 | 93.90 | +1.22 [-0.61, +3.25] | 0.00 | 0.00 |
| five:ds_v41f_he_syntax | raw-blind | tokens | 6964.0 | 95.53 | 91.06 | +4.47 [+1.83, +7.52] | 0.00 | 0.00 |
| five:ds_v41f_he_syntax | raw-blind | usd | 0.004298 | 94.92 | 91.06 | +3.86 [+1.42, +6.71] | 0.00 | 0.00 |
| five:ds_v41f_he_syntax † | agent-rag | tokens | 6964.0 | 95.93 | 95.73 | +0.20 [-1.63, +2.03] | 0.00 | 0.00 |
| five:ds_v41f_he_syntax † | agent-rag | usd | 0.004298 | 97.36 | 95.12 | +2.24 [+0.81, +4.07] | 0.00 | 0.00 |
| five:ds_v41f_he_syntax † | rag2-rag | tokens | 6964.0 | 95.73 | 95.73 | +0.00 [-2.24, +2.03] | 0.00 | 0.00 |
| five:ds_v41f_he_syntax † | rag2-rag | usd | 0.004298 | 95.73 | 95.12 | +0.61 [-1.63, +2.64] | 0.00 | 0.00 |
| five:ds_v41f_or_direct | hint-raw | tokens | 2458.0 | 86.67 | 81.11 | +5.56 [-1.11, +14.44] | 0.00 | 0.00 |
| five:ds_v41f_or_direct | hint-raw | usd | 0.001839 | 85.56 | 80.00 | +5.56 [-2.22, +14.44] | 0.00 | 0.00 |
| five:ds_v41f_or_direct | rag-raw | tokens | 2458.0 | 77.78 | 81.11 | -3.33 [-7.78, +1.11] | 0.00 | 0.00 |
| five:ds_v41f_or_direct | rag-raw | usd | 0.001839 | 77.78 | 80.00 | -2.22 [-8.89, +4.44] | 0.00 | 0.00 |
| five:ds_v41f_or_direct | rag-hint | tokens | 2458.0 | 77.78 | 86.67 | -8.89 [-17.78, -2.22] | 0.00 | 0.00 |
| five:ds_v41f_or_direct | rag-hint | usd | 0.001839 | 77.78 | 85.56 | -7.78 [-17.78, +0.00] | 0.00 | 0.00 |
| five:ds_v41f_or_direct | raw-blind | tokens | 2458.0 | 81.11 | 57.78 | +23.33 [+11.11, +36.67] | 0.00 | 0.00 |
| five:ds_v41f_or_direct | raw-blind | usd | 0.001839 | 80.00 | 56.67 | +23.33 [+11.11, +36.67] | 0.00 | 0.00 |
| five:ds_v41f_or_direct † | agent-rag | tokens | 2458.0 | 84.44 | 77.78 | +6.67 [-1.11, +15.56] | 0.00 | 0.00 |
| five:ds_v41f_or_direct † | agent-rag | usd | 0.001839 | 86.67 | 77.78 | +8.89 [+2.22, +16.67] | 0.00 | 0.00 |
| five:ds_v41f_or_direct † | rag2-rag | tokens | 2458.0 | 72.22 | 77.78 | -5.56 [-14.44, +1.11] | 0.00 | 0.00 |
| five:ds_v41f_or_direct † | rag2-rag | usd | 0.001839 | 73.33 | 77.78 | -4.44 [-13.33, +2.22] | 0.00 | 0.00 |
| five:ds_v41f_or_syntax | hint-raw | tokens | 8526.0 | 96.67 | 95.56 | +1.11 [-2.22, +4.44] | 0.00 | 0.00 |
| five:ds_v41f_or_syntax | hint-raw | usd | 0.006606 | 95.56 | 95.56 | +0.00 [-3.33, +3.33] | 0.00 | 0.00 |
| five:ds_v41f_or_syntax | rag-raw | tokens | 8526.0 | 94.44 | 95.56 | -1.11 [-3.33, +0.00] | 0.00 | 0.00 |
| five:ds_v41f_or_syntax | rag-raw | usd | 0.006606 | 95.56 | 95.56 | +0.00 [-3.33, +3.33] | 0.00 | 0.00 |
| five:ds_v41f_or_syntax | rag-hint | tokens | 8526.0 | 94.44 | 96.67 | -2.22 [-7.78, +2.22] | 0.00 | 0.00 |
| five:ds_v41f_or_syntax | rag-hint | usd | 0.006606 | 95.56 | 95.56 | +0.00 [-3.33, +3.33] | 0.00 | 0.00 |
| five:ds_v41f_or_syntax | raw-blind | tokens | 8526.0 | 95.56 | 92.22 | +3.33 [+0.00, +10.00] | 0.00 | 0.00 |
| five:ds_v41f_or_syntax | raw-blind | usd | 0.006606 | 95.56 | 90.00 | +5.56 [+0.00, +14.44] | 0.00 | 0.00 |
| five:ds_v41f_or_syntax † | agent-rag | tokens | 8526.0 | 96.67 | 94.44 | +2.22 [-2.22, +7.78] | 0.00 | 0.00 |
| five:ds_v41f_or_syntax † | agent-rag | usd | 0.006606 | 97.78 | 95.56 | +2.22 [-2.22, +7.78] | 0.00 | 0.00 |
| five:ds_v41f_or_syntax † | rag2-rag | tokens | 8526.0 | 94.44 | 94.44 | +0.00 [+0.00, +0.00] | 0.00 | 0.00 |
| five:ds_v41f_or_syntax † | rag2-rag | usd | 0.006606 | 95.56 | 95.56 | +0.00 [+0.00, +0.00] | 0.00 | 0.00 |
| five:glm53f_ce_direct | hint-raw | tokens | 155941.0 | 63.89 | 58.73 | +5.16 [+0.79, +9.92] | 1.98 / 0.79 | 1.59 |
| five:glm53f_ce_direct | hint-raw | usd | 0.061756 | 63.89 | 58.73 | +5.16 [+0.79, +9.92] | 2.38 / 1.19 | 1.59 |
| five:glm53f_ce_direct | rag-raw | tokens | 155941.0 | 63.10 | 58.73 | +4.37 [-1.19, +10.32] | 8.33 / 0.00 | 1.59 |
| five:glm53f_ce_direct | rag-raw | usd | 0.061756 | 63.10 | 58.73 | +4.37 [-1.19, +10.32] | 8.33 / 0.00 | 1.59 |
| five:glm53f_ce_direct | rag-hint | tokens | 155941.0 | 63.10 | 63.89 | -0.79 [-5.56, +4.37] | 8.33 / 0.00 | 1.98 / 0.79 |
| five:glm53f_ce_direct | rag-hint | usd | 0.061756 | 63.10 | 63.89 | -0.79 [-5.56, +4.37] | 8.33 / 0.00 | 2.38 / 1.19 |
| five:glm53f_ce_direct | raw-blind | tokens | 155941.0 | 58.73 | 22.22 | +36.51 [+27.78, +45.24] | 1.59 | 0.40 |
| five:glm53f_ce_direct | raw-blind | usd | 0.061756 | 58.73 | 21.83 | +36.90 [+28.17, +45.63] | 1.59 | 0.40 |
| five:glm53f_ce_direct | agent-rag | tokens | 155941.0 | 62.30 | 63.10 | -0.79 [-5.56, +3.57] | 7.94 / 7.14 | 8.33 / 0.00 |
| five:glm53f_ce_direct | agent-rag | usd | 0.061756 | 61.90 | 63.10 | -1.19 [-5.95, +3.17] | 7.94 / 7.14 | 8.33 / 0.00 |
| five:glm53f_ce_direct | rag2-rag | tokens | 155941.0 | 63.89 | 63.10 | +0.79 [-3.57, +5.56] | 1.19 / 0.79 | 8.33 / 0.00 |
| five:glm53f_ce_direct | rag2-rag | usd | 0.061756 | 63.89 | 63.10 | +0.79 [-3.57, +5.56] | 1.19 / 0.79 | 8.33 / 0.00 |
| five:glm53f_ce_syntax | hint-raw | tokens | 161418.0 | 65.08 | 69.44 | -4.37 [-9.13, +0.40] | 2.78 / 2.38 | 1.19 / 0.00 |
| five:glm53f_ce_syntax | hint-raw | usd | 0.061785 | 65.08 | 69.44 | -4.37 [-9.13, +0.40] | 2.38 / 1.98 | 1.59 / 0.40 |
| five:glm53f_ce_syntax | rag-raw | tokens | 161418.0 | 65.87 | 69.44 | -3.57 [-7.54, +0.40] | 3.17 / 1.59 | 1.19 / 0.00 |
| five:glm53f_ce_syntax | rag-raw | usd | 0.061785 | 65.48 | 69.44 | -3.97 [-8.33, +0.40] | 3.57 / 1.98 | 1.59 / 0.40 |
| five:glm53f_ce_syntax | rag-hint | tokens | 161418.0 | 65.87 | 65.08 | +0.79 [-3.17, +4.76] | 3.17 / 1.59 | 2.78 / 2.38 |
| five:glm53f_ce_syntax | rag-hint | usd | 0.061785 | 65.48 | 65.08 | +0.40 [-3.97, +4.76] | 3.57 / 1.98 | 2.38 / 1.98 |
| five:glm53f_ce_syntax | raw-blind | tokens | 161418.0 | 69.44 | 49.21 | +20.24 [+13.10, +27.78] | 1.19 / 0.00 | 0.40 / 0.00 |
| five:glm53f_ce_syntax | raw-blind | usd | 0.061785 | 69.44 | 48.81 | +20.63 [+13.49, +28.17] | 1.59 / 0.40 | 0.40 / 0.00 |
| five:glm53f_ce_syntax | agent-rag | tokens | 161418.0 | 69.84 | 65.87 | +3.97 [-1.19, +9.52] | 5.56 / 5.16 | 3.17 / 1.59 |
| five:glm53f_ce_syntax | agent-rag | usd | 0.061785 | 69.44 | 65.48 | +3.97 [-0.79, +9.13] | 6.35 / 5.95 | 3.57 / 1.98 |
| five:glm53f_ce_syntax | rag2-rag | tokens | 161418.0 | 33.33 | 65.87 | -32.54 [-41.67, -23.81] | 66.67 | 3.17 / 1.59 |
| five:glm53f_ce_syntax | rag2-rag | usd | 0.061785 | 33.33 | 65.48 | -32.14 [-41.27, -23.41] | 66.67 | 3.57 / 1.98 |
| five:glm53f_he_direct | hint-raw | tokens | 3437.0 | 84.15 | 80.49 | +3.66 [+1.22, +6.30] | 0.20 / 0.00 | 0.00 |
| five:glm53f_he_direct | hint-raw | usd | 0.001043 | 83.74 | 79.88 | +3.86 [+1.22, +6.71] | 0.20 / 0.00 | 0.00 |
| five:glm53f_he_direct | rag-raw | tokens | 3437.0 | 82.11 | 80.49 | +1.63 [-0.41, +4.07] | 0.00 | 0.00 |
| five:glm53f_he_direct | rag-raw | usd | 0.001043 | 82.52 | 79.88 | +2.64 [+0.41, +5.28] | 0.00 | 0.00 |
| five:glm53f_he_direct | rag-hint | tokens | 3437.0 | 82.11 | 84.15 | -2.03 [-5.08, +1.02] | 0.00 | 0.20 / 0.00 |
| five:glm53f_he_direct | rag-hint | usd | 0.001043 | 82.52 | 83.74 | -1.22 [-4.47, +1.83] | 0.00 | 0.20 / 0.00 |
| five:glm53f_he_direct | raw-blind | tokens | 3437.0 | 80.49 | 60.77 | +19.72 [+14.23, +25.61] | 0.00 | 0.00 |
| five:glm53f_he_direct | raw-blind | usd | 0.001043 | 79.88 | 60.77 | +19.11 [+13.62, +25.00] | 0.00 | 0.00 |
| five:glm53f_he_direct | agent-rag | tokens | 3437.0 | 85.37 | 82.11 | +3.25 [+0.61, +6.10] | 0.00 | 0.00 |
| five:glm53f_he_direct | agent-rag | usd | 0.001043 | 85.98 | 82.52 | +3.46 [+0.41, +6.71] | 0.00 | 0.00 |
| five:glm53f_he_direct | rag2-rag | tokens | 3437.0 | 84.55 | 82.11 | +2.44 [-0.41, +5.28] | 0.00 | 0.00 |
| five:glm53f_he_direct | rag2-rag | usd | 0.001043 | 84.15 | 82.52 | +1.63 [-1.22, +4.47] | 0.00 | 0.00 |
| five:glm53f_he_syntax | hint-raw | tokens | 11001.0 | 96.75 | 96.34 | +0.41 [-0.61, +1.63] | 0.00 | 0.00 |
| five:glm53f_he_syntax | hint-raw | usd | 0.003594 | 96.54 | 95.93 | +0.61 [-0.41, +1.83] | 0.00 | 0.00 |
| five:glm53f_he_syntax | rag-raw | tokens | 11001.0 | 96.54 | 96.34 | +0.20 [-1.63, +2.03] | 0.00 | 0.00 |
| five:glm53f_he_syntax | rag-raw | usd | 0.003594 | 96.54 | 95.93 | +0.61 [-1.42, +2.64] | 0.00 | 0.00 |
| five:glm53f_he_syntax | rag-hint | tokens | 11001.0 | 96.54 | 96.75 | -0.20 [-1.83, +1.42] | 0.00 | 0.00 |
| five:glm53f_he_syntax | rag-hint | usd | 0.003594 | 96.54 | 96.54 | +0.00 [-1.63, +1.83] | 0.00 | 0.00 |
| five:glm53f_he_syntax | raw-blind | tokens | 11001.0 | 96.34 | 93.29 | +3.05 [+1.02, +5.69] | 0.00 | 0.00 |
| five:glm53f_he_syntax | raw-blind | usd | 0.003594 | 95.93 | 93.29 | +2.64 [+0.81, +4.88] | 0.00 | 0.00 |
| five:glm53f_he_syntax | agent-rag | tokens | 11001.0 | 98.17 | 96.54 | +1.63 [-0.20, +3.66] | 0.00 | 0.00 |
| five:glm53f_he_syntax | agent-rag | usd | 0.003594 | 98.37 | 96.54 | +1.83 [+0.00, +3.86] | 0.00 | 0.00 |
| five:glm53f_he_syntax | rag2-rag | tokens | 11001.0 | 96.95 | 96.54 | +0.41 [-1.02, +2.03] | 0.00 | 0.00 |
| five:glm53f_he_syntax | rag2-rag | usd | 0.003594 | 97.36 | 96.54 | +0.81 [-0.81, +2.44] | 0.00 | 0.00 |
| five:glm53f_or_direct | hint-raw | tokens | 2312.0 | 74.44 | 66.67 | +7.78 [+0.00, +17.78] | 0.00 | 0.00 |
| five:glm53f_or_direct | hint-raw | usd | 0.000675 | 74.44 | 65.56 | +8.89 [+1.11, +18.89] | 0.00 | 0.00 |
| five:glm53f_or_direct | rag-raw | tokens | 2312.0 | 58.89 | 66.67 | -7.78 [-18.89, +2.22] | 0.00 | 0.00 |
| five:glm53f_or_direct | rag-raw | usd | 0.000675 | 61.11 | 65.56 | -4.44 [-12.22, +3.33] | 0.00 | 0.00 |
| five:glm53f_or_direct | rag-hint | tokens | 2312.0 | 58.89 | 74.44 | -15.56 [-27.78, -4.44] | 0.00 | 0.00 |
| five:glm53f_or_direct | rag-hint | usd | 0.000675 | 61.11 | 74.44 | -13.33 [-25.56, -2.22] | 0.00 | 0.00 |
| five:glm53f_or_direct | raw-blind | tokens | 2312.0 | 66.67 | 23.33 | +43.33 [+26.67, +60.00] | 0.00 | 0.00 |
| five:glm53f_or_direct | raw-blind | usd | 0.000675 | 65.56 | 23.33 | +42.22 [+25.56, +58.89] | 0.00 | 0.00 |
| five:glm53f_or_direct | agent-rag | tokens | 2312.0 | 75.56 | 58.89 | +16.67 [+5.56, +28.89] | 0.00 | 0.00 |
| five:glm53f_or_direct | agent-rag | usd | 0.000675 | 74.44 | 61.11 | +13.33 [+4.44, +24.44] | 0.00 | 0.00 |
| five:glm53f_or_direct | rag2-rag | tokens | 2312.0 | 71.11 | 58.89 | +12.22 [+3.33, +23.33] | 0.00 | 0.00 |
| five:glm53f_or_direct | rag2-rag | usd | 0.000675 | 71.11 | 61.11 | +10.00 [+2.22, +20.00] | 0.00 | 0.00 |
| five:glm53f_or_syntax | hint-raw | tokens | 14504.0 | 93.33 | 95.56 | -2.22 [-5.56, +0.00] | 0.00 | 0.00 |
| five:glm53f_or_syntax | hint-raw | usd | 0.004716 | 93.33 | 96.67 | -3.33 [-8.89, +0.00] | 0.00 | 0.00 |
| five:glm53f_or_syntax | rag-raw | tokens | 14504.0 | 96.67 | 95.56 | +1.11 [-2.22, +4.44] | 0.00 | 0.00 |
| five:glm53f_or_syntax | rag-raw | usd | 0.004716 | 96.67 | 96.67 | +0.00 [-3.33, +3.33] | 0.00 | 0.00 |
| five:glm53f_or_syntax | rag-hint | tokens | 14504.0 | 96.67 | 93.33 | +3.33 [+0.00, +8.89] | 0.00 | 0.00 |
| five:glm53f_or_syntax | rag-hint | usd | 0.004716 | 96.67 | 93.33 | +3.33 [+0.00, +8.89] | 0.00 | 0.00 |
| five:glm53f_or_syntax | raw-blind | tokens | 14504.0 | 95.56 | 92.22 | +3.33 [+0.00, +7.78] | 0.00 | 0.00 |
| five:glm53f_or_syntax | raw-blind | usd | 0.004716 | 96.67 | 92.22 | +4.44 [+0.00, +10.00] | 0.00 | 0.00 |
| five:glm53f_or_syntax | agent-rag | tokens | 14504.0 | 96.67 | 96.67 | +0.00 [+0.00, +0.00] | 0.00 | 0.00 |
| five:glm53f_or_syntax | agent-rag | usd | 0.004716 | 96.67 | 96.67 | +0.00 [+0.00, +0.00] | 0.00 | 0.00 |
| five:glm53f_or_syntax | rag2-rag | tokens | 14504.0 | 95.56 | 96.67 | -1.11 [-3.33, +0.00] | 0.00 | 0.00 |
| five:glm53f_or_syntax | rag2-rag | usd | 0.004716 | 94.44 | 96.67 | -2.22 [-6.67, +0.00] | 0.00 | 0.00 |
| five:gpt6l_ce_direct | hint-raw | tokens | 22792.0 | 57.54 | 56.75 | +0.79 [-1.19, +3.17] | 6.75 | 6.75 |
| five:gpt6l_ce_direct | hint-raw | usd | 0.005452 | 57.54 | 56.75 | +0.79 [-1.19, +3.17] | 7.94 | 6.35 |
| five:gpt6l_ce_direct | rag-raw | tokens | 22792.0 | 57.54 | 56.75 | +0.79 [-4.37, +5.95] | 0.40 | 6.75 |
| five:gpt6l_ce_direct | rag-raw | usd | 0.005452 | 57.94 | 56.75 | +1.19 [-3.57, +6.35] | 1.59 | 6.35 |
| five:gpt6l_ce_direct | rag-hint | tokens | 22792.0 | 57.54 | 57.54 | +0.00 [-4.37, +4.37] | 0.40 | 6.75 |
| five:gpt6l_ce_direct | rag-hint | usd | 0.005452 | 57.94 | 57.54 | +0.40 [-3.57, +4.76] | 1.59 | 7.94 |
| five:gpt6l_ce_direct | raw-blind | tokens | 22792.0 | 56.75 | 37.30 | +19.44 [+12.30, +26.98] | 6.75 | 22.62 |
| five:gpt6l_ce_direct | raw-blind | usd | 0.005452 | 56.75 | 37.30 | +19.44 [+12.30, +26.98] | 6.35 | 13.10 |
| five:gpt6l_ce_direct | agent-rag | tokens | 22792.0 | 59.92 | 57.54 | +2.38 [-0.79, +6.35] | 11.90 | 0.40 |
| five:gpt6l_ce_direct | agent-rag | usd | 0.005452 | 60.71 | 57.94 | +2.78 [-0.40, +6.75] | 16.67 | 1.59 |
| five:gpt6l_ce_direct | rag2-rag | tokens | 22792.0 | 55.56 | 57.54 | -1.98 [-5.95, +1.59] | 0.79 | 0.40 |
| five:gpt6l_ce_direct | rag2-rag | usd | 0.005452 | 55.95 | 57.94 | -1.98 [-5.56, +0.79] | 2.38 | 1.59 |
| five:gpt6l_ce_syntax | hint-raw | tokens | 34183.0 | 60.32 | 61.11 | -0.79 [-3.97, +1.59] | 6.35 | 9.52 |
| five:gpt6l_ce_syntax | hint-raw | usd | 0.006402 | 59.92 | 60.71 | -0.79 [-3.97, +1.59] | 6.75 | 9.92 |
| five:gpt6l_ce_syntax | rag-raw | tokens | 34183.0 | 59.13 | 61.11 | -1.98 [-4.76, +0.40] | 0.00 | 9.52 |
| five:gpt6l_ce_syntax | rag-raw | usd | 0.006402 | 59.13 | 60.71 | -1.59 [-4.37, +0.79] | 1.59 | 9.92 |
| five:gpt6l_ce_syntax | rag-hint | tokens | 34183.0 | 59.13 | 60.32 | -1.19 [-4.76, +2.38] | 0.00 | 6.35 |
| five:gpt6l_ce_syntax | rag-hint | usd | 0.006402 | 59.13 | 59.92 | -0.79 [-5.16, +3.17] | 1.59 | 6.75 |
| five:gpt6l_ce_syntax | raw-blind | tokens | 34183.0 | 61.11 | 40.08 | +21.03 [+13.10, +29.76] | 9.52 | 18.25 |
| five:gpt6l_ce_syntax | raw-blind | usd | 0.006402 | 60.71 | 39.68 | +21.03 [+12.70, +29.76] | 9.92 | 12.30 |
| five:gpt6l_ce_syntax | agent-rag | tokens | 34183.0 | 60.71 | 59.13 | +1.59 [-0.79, +3.97] | 12.30 | 0.00 |
| five:gpt6l_ce_syntax | agent-rag | usd | 0.006402 | 60.32 | 59.13 | +1.19 [-1.59, +4.37] | 14.68 | 1.59 |
| five:gpt6l_ce_syntax | rag2-rag | tokens | 34183.0 | 57.94 | 59.13 | -1.19 [-3.97, +1.19] | 0.00 | 0.00 |
| five:gpt6l_ce_syntax | rag2-rag | usd | 0.006402 | 58.33 | 59.13 | -0.79 [-3.57, +1.98] | 2.38 | 1.59 |
| five:gpt6l_he_direct | hint-raw | tokens | 2005.0 | 86.38 | 83.33 | +3.05 [+1.22, +5.28] | 0.00 | 0.00 |
| five:gpt6l_he_direct | hint-raw | usd | 0.00054 | 86.79 | 82.11 | +4.67 [+2.24, +7.72] | 0.00 | 0.00 |
| five:gpt6l_he_direct | rag-raw | tokens | 2005.0 | 79.47 | 83.33 | -3.86 [-6.91, -1.02] | 0.00 | 0.00 |
| five:gpt6l_he_direct | rag-raw | usd | 0.00054 | 80.69 | 82.11 | -1.42 [-3.66, +0.61] | 0.00 | 0.00 |
| five:gpt6l_he_direct | rag-hint | tokens | 2005.0 | 79.47 | 86.38 | -6.91 [-10.57, -3.46] | 0.00 | 0.00 |
| five:gpt6l_he_direct | rag-hint | usd | 0.00054 | 80.69 | 86.79 | -6.10 [-9.96, -2.64] | 0.00 | 0.00 |
| five:gpt6l_he_direct | raw-blind | tokens | 2005.0 | 83.33 | 68.09 | +15.24 [+10.37, +20.53] | 0.00 | 0.00 |
| five:gpt6l_he_direct | raw-blind | usd | 0.00054 | 82.11 | 65.24 | +16.87 [+11.79, +22.56] | 0.00 | 0.00 |
| five:gpt6l_he_direct | agent-rag | tokens | 2005.0 | 83.33 | 79.47 | +3.86 [+0.61, +7.11] | 0.00 | 0.00 |
| five:gpt6l_he_direct | agent-rag | usd | 0.00054 | 83.13 | 80.69 | +2.44 [+0.00, +5.08] | 0.00 | 0.00 |
| five:gpt6l_he_direct | rag2-rag | tokens | 2005.0 | 80.69 | 79.47 | +1.22 [-0.81, +3.46] | 0.00 | 0.00 |
| five:gpt6l_he_direct | rag2-rag | usd | 0.00054 | 83.13 | 80.69 | +2.44 [+0.41, +4.88] | 0.00 | 0.00 |
| five:gpt6l_he_syntax | hint-raw | tokens | 3810.0 | 95.73 | 95.33 | +0.41 [-0.41, +1.42] | 0.00 | 0.00 |
| five:gpt6l_he_syntax | hint-raw | usd | 0.000683 | 94.92 | 93.90 | +1.02 [+0.00, +2.44] | 0.00 | 0.00 |
| five:gpt6l_he_syntax | rag-raw | tokens | 3810.0 | 92.28 | 95.33 | -3.05 [-5.89, -0.81] | 0.00 | 0.00 |
| five:gpt6l_he_syntax | rag-raw | usd | 0.000683 | 94.51 | 93.90 | +0.61 [-1.42, +2.64] | 0.00 | 0.00 |
| five:gpt6l_he_syntax | rag-hint | tokens | 3810.0 | 92.28 | 95.73 | -3.46 [-6.50, -1.02] | 0.00 | 0.00 |
| five:gpt6l_he_syntax | rag-hint | usd | 0.000683 | 94.51 | 94.92 | -0.41 [-2.24, +1.42] | 0.00 | 0.00 |
| five:gpt6l_he_syntax | raw-blind | tokens | 3810.0 | 95.33 | 92.48 | +2.85 [+0.61, +5.49] | 0.00 | 0.00 |
| five:gpt6l_he_syntax | raw-blind | usd | 0.000683 | 93.90 | 91.67 | +2.24 [+0.41, +4.47] | 0.00 | 0.00 |
| five:gpt6l_he_syntax | agent-rag | tokens | 3810.0 | 93.90 | 92.28 | +1.63 [-1.22, +4.67] | 0.00 | 0.00 |
| five:gpt6l_he_syntax | agent-rag | usd | 0.000683 | 93.70 | 94.51 | -0.81 [-3.25, +1.22] | 0.00 | 0.00 |
| five:gpt6l_he_syntax | rag2-rag | tokens | 3810.0 | 93.70 | 92.28 | +1.42 [-0.20, +3.46] | 0.00 | 0.00 |
| five:gpt6l_he_syntax | rag2-rag | usd | 0.000683 | 94.72 | 94.51 | +0.20 [-0.81, +1.22] | 0.00 | 0.00 |
| five:gpt6l_or_direct | hint-raw | tokens | 2042.0 | 86.67 | 83.33 | +3.33 [-2.22, +11.11] | 0.00 | 0.00 |
| five:gpt6l_or_direct | hint-raw | usd | 0.000578 | 88.89 | 82.22 | +6.67 [+0.00, +15.56] | 0.00 | 0.00 |
| five:gpt6l_or_direct | rag-raw | tokens | 2042.0 | 80.00 | 83.33 | -3.33 [-7.78, +0.00] | 0.00 | 0.00 |
| five:gpt6l_or_direct | rag-raw | usd | 0.000578 | 80.00 | 82.22 | -2.22 [-6.67, +0.00] | 0.00 | 0.00 |
| five:gpt6l_or_direct | rag-hint | tokens | 2042.0 | 80.00 | 86.67 | -6.67 [-15.56, +0.00] | 0.00 | 0.00 |
| five:gpt6l_or_direct | rag-hint | usd | 0.000578 | 80.00 | 88.89 | -8.89 [-20.00, +0.00] | 0.00 | 0.00 |
| five:gpt6l_or_direct | raw-blind | tokens | 2042.0 | 83.33 | 68.89 | +14.44 [+4.44, +26.67] | 0.00 | 0.00 |
| five:gpt6l_or_direct | raw-blind | usd | 0.000578 | 82.22 | 66.67 | +15.56 [+3.33, +28.89] | 0.00 | 0.00 |
| five:gpt6l_or_direct | agent-rag | tokens | 2042.0 | 80.00 | 80.00 | +0.00 [+0.00, +0.00] | 0.00 | 0.00 |
| five:gpt6l_or_direct | agent-rag | usd | 0.000578 | 81.11 | 80.00 | +1.11 [+0.00, +3.33] | 0.00 | 0.00 |
| five:gpt6l_or_direct | rag2-rag | tokens | 2042.0 | 81.11 | 80.00 | +1.11 [+0.00, +3.33] | 0.00 | 0.00 |
| five:gpt6l_or_direct | rag2-rag | usd | 0.000578 | 81.11 | 80.00 | +1.11 [+0.00, +3.33] | 0.00 | 0.00 |
| five:gpt6l_or_syntax | hint-raw | tokens | 11451.0 | 97.78 | 100.00 | -2.22 [-6.67, +0.00] | 0.00 | 0.00 |
| five:gpt6l_or_syntax | hint-raw | usd | 0.002069 | 97.78 | 97.78 | +0.00 [+0.00, +0.00] | 0.00 | 0.00 |
| five:gpt6l_or_syntax | rag-raw | tokens | 11451.0 | 100.00 | 100.00 | +0.00 [+0.00, +0.00] | 0.00 | 0.00 |
| five:gpt6l_or_syntax | rag-raw | usd | 0.002069 | 100.00 | 97.78 | +2.22 [+0.00, +6.67] | 0.00 | 0.00 |
| five:gpt6l_or_syntax | rag-hint | tokens | 11451.0 | 100.00 | 97.78 | +2.22 [+0.00, +6.67] | 0.00 | 0.00 |
| five:gpt6l_or_syntax | rag-hint | usd | 0.002069 | 100.00 | 97.78 | +2.22 [+0.00, +6.67] | 0.00 | 0.00 |
| five:gpt6l_or_syntax | raw-blind | tokens | 11451.0 | 100.00 | 96.67 | +3.33 [+0.00, +10.00] | 0.00 | 0.00 |
| five:gpt6l_or_syntax | raw-blind | usd | 0.002069 | 97.78 | 96.67 | +1.11 [+0.00, +3.33] | 0.00 | 0.00 |
| five:gpt6l_or_syntax | agent-rag | tokens | 11451.0 | 97.78 | 100.00 | -2.22 [-6.67, +0.00] | 0.00 | 0.00 |
| five:gpt6l_or_syntax | agent-rag | usd | 0.002069 | 100.00 | 100.00 | +0.00 [+0.00, +0.00] | 0.00 | 0.00 |
| five:gpt6l_or_syntax | rag2-rag | tokens | 11451.0 | 97.78 | 100.00 | -2.22 [-6.67, +0.00] | 0.00 | 0.00 |
| five:gpt6l_or_syntax | rag2-rag | usd | 0.002069 | 97.78 | 100.00 | -2.22 [-6.67, +0.00] | 0.00 | 0.00 |
| five:haiku55_ce_direct | hint-raw | tokens | 44004.0 | 63.10 | 61.11 | +1.98 [-0.79, +5.16] | 2.78 | 3.17 |
| five:haiku55_ce_direct | hint-raw | usd | 0.009678 | 63.10 | 61.11 | +1.98 [-0.40, +4.76] | 3.17 | 2.78 |
| five:haiku55_ce_direct | rag-raw | tokens | 44004.0 | 62.30 | 61.11 | +1.19 [-2.38, +4.76] | 0.79 | 3.17 |
| five:haiku55_ce_direct | rag-raw | usd | 0.009678 | 62.70 | 61.11 | +1.59 [-1.59, +4.76] | 1.19 | 2.78 |
| five:haiku55_ce_direct | rag-hint | tokens | 44004.0 | 62.30 | 63.10 | -0.79 [-3.17, +1.59] | 0.79 | 2.78 |
| five:haiku55_ce_direct | rag-hint | usd | 0.009678 | 62.70 | 63.10 | -0.40 [-2.78, +1.98] | 1.19 | 3.17 |
| five:haiku55_ce_direct | raw-blind | tokens | 44004.0 | 61.11 | 34.52 | +26.59 [+18.65, +34.92] | 3.17 | 15.87 |
| five:haiku55_ce_direct | raw-blind | usd | 0.009678 | 61.11 | 34.52 | +26.59 [+18.25, +34.92] | 2.78 | 11.11 |
| five:haiku55_ce_direct | agent-rag | tokens | 44004.0 | 61.51 | 62.30 | -0.79 [-4.37, +2.78] | 7.14 | 0.79 |
| five:haiku55_ce_direct | agent-rag | usd | 0.009678 | 61.51 | 62.70 | -1.19 [-4.76, +2.38] | 9.92 | 1.19 |
| five:haiku55_ce_direct | rag2-rag | tokens | 44004.0 | 62.30 | 62.30 | +0.00 [-2.38, +2.78] | 0.40 | 0.79 |
| five:haiku55_ce_direct | rag2-rag | usd | 0.009678 | 62.30 | 62.70 | -0.40 [-2.78, +1.98] | 1.59 | 1.19 |
| five:haiku55_ce_syntax | hint-raw | tokens | 67062.0 | 63.49 | 63.10 | +0.40 [-2.38, +3.57] | 9.13 | 9.13 |
| five:haiku55_ce_syntax | hint-raw | usd | 0.012883 | 63.49 | 62.70 | +0.79 [-1.59, +3.57] | 9.13 | 7.14 |
| five:haiku55_ce_syntax | rag-raw | tokens | 67062.0 | 63.10 | 63.10 | +0.00 [-1.98, +1.98] | 0.79 | 9.13 |
| five:haiku55_ce_syntax | rag-raw | usd | 0.012883 | 63.10 | 62.70 | +0.40 [-1.59, +2.38] | 2.38 | 7.14 |
| five:haiku55_ce_syntax | rag-hint | tokens | 67062.0 | 63.10 | 63.49 | -0.40 [-3.17, +2.38] | 0.79 | 9.13 |
| five:haiku55_ce_syntax | rag-hint | usd | 0.012883 | 63.10 | 63.49 | -0.40 [-3.17, +2.38] | 2.38 | 9.13 |
| five:haiku55_ce_syntax | raw-blind | tokens | 67062.0 | 63.10 | 50.00 | +13.10 [+7.14, +19.84] | 9.13 | 17.86 |
| five:haiku55_ce_syntax | raw-blind | usd | 0.012883 | 62.70 | 49.60 | +13.10 [+7.14, +19.84] | 7.14 | 13.10 |
| five:haiku55_ce_syntax | agent-rag | tokens | 67062.0 | 62.70 | 63.10 | -0.40 [-2.78, +1.98] | 14.29 | 0.79 |
| five:haiku55_ce_syntax | agent-rag | usd | 0.012883 | 62.70 | 63.10 | -0.40 [-2.78, +1.98] | 17.46 | 2.38 |
| five:haiku55_ce_syntax | rag2-rag | tokens | 67062.0 | 62.70 | 63.10 | -0.40 [-1.98, +1.19] | 1.59 | 0.79 |
| five:haiku55_ce_syntax | rag2-rag | usd | 0.012883 | 62.70 | 63.10 | -0.40 [-1.98, +1.19] | 4.37 | 2.38 |
| five:haiku55_he_direct | hint-raw | tokens | 3056.0 | 94.51 | 93.29 | +1.22 [-0.81, +3.46] | 0.00 | 0.00 |
| five:haiku55_he_direct | hint-raw | usd | 0.000803 | 91.87 | 89.84 | +2.03 [-0.41, +4.47] | 0.00 | 0.00 |
| five:haiku55_he_direct | rag-raw | tokens | 3056.0 | 84.76 | 93.29 | -8.54 [-12.80, -4.47] | 0.00 | 0.00 |
| five:haiku55_he_direct | rag-raw | usd | 0.000803 | 89.23 | 89.84 | -0.61 [-4.07, +2.64] | 0.00 | 0.00 |
| five:haiku55_he_direct | rag-hint | tokens | 3056.0 | 84.76 | 94.51 | -9.76 [-14.23, -5.69] | 0.00 | 0.00 |
| five:haiku55_he_direct | rag-hint | usd | 0.000803 | 89.23 | 91.87 | -2.64 [-5.89, +0.41] | 0.00 | 0.00 |
| five:haiku55_he_direct | raw-blind | tokens | 3056.0 | 93.29 | 83.33 | +9.96 [+6.10, +14.23] | 0.00 | 0.00 |
| five:haiku55_he_direct | raw-blind | usd | 0.000803 | 89.84 | 81.71 | +8.13 [+4.67, +11.79] | 0.00 | 0.00 |
| five:haiku55_he_direct | agent-rag | tokens | 3056.0 | 90.85 | 84.76 | +6.10 [+2.24, +10.37] | 0.00 | 0.00 |
| five:haiku55_he_direct | agent-rag | usd | 0.000803 | 89.23 | 89.23 | +0.00 [-3.05, +3.05] | 0.00 | 0.00 |
| five:haiku55_he_direct | rag2-rag | tokens | 3056.0 | 85.57 | 84.76 | +0.81 [-2.24, +3.86] | 0.00 | 0.00 |
| five:haiku55_he_direct | rag2-rag | usd | 0.000803 | 90.45 | 89.23 | +1.22 [-1.63, +4.27] | 0.00 | 0.00 |
| five:haiku55_he_syntax | hint-raw | tokens | 6321.0 | 97.76 | 97.76 | +0.00 [-1.42, +1.63] | 0.00 | 0.00 |
| five:haiku55_he_syntax | hint-raw | usd | 0.001235 | 97.36 | 97.15 | +0.20 [-0.81, +1.22] | 0.00 | 0.00 |
| five:haiku55_he_syntax | rag-raw | tokens | 6321.0 | 94.51 | 97.76 | -3.25 [-5.89, -1.22] | 0.00 | 0.00 |
| five:haiku55_he_syntax | rag-raw | usd | 0.001235 | 95.53 | 97.15 | -1.63 [-3.25, -0.41] | 0.00 | 0.00 |
| five:haiku55_he_syntax | rag-hint | tokens | 6321.0 | 94.51 | 97.76 | -3.25 [-5.89, -1.02] | 0.00 | 0.00 |
| five:haiku55_he_syntax | rag-hint | usd | 0.001235 | 95.53 | 97.36 | -1.83 [-3.66, -0.41] | 0.00 | 0.00 |
| five:haiku55_he_syntax | raw-blind | tokens | 6321.0 | 97.76 | 95.53 | +2.24 [+0.41, +4.47] | 0.00 | 0.00 |
| five:haiku55_he_syntax | raw-blind | usd | 0.001235 | 97.15 | 94.31 | +2.85 [+0.81, +5.49] | 0.00 | 0.00 |
| five:haiku55_he_syntax | agent-rag | tokens | 6321.0 | 97.56 | 94.51 | +3.05 [+1.02, +5.69] | 0.00 | 0.00 |
| five:haiku55_he_syntax | agent-rag | usd | 0.001235 | 97.15 | 95.53 | +1.63 [+0.41, +3.25] | 0.00 | 0.00 |
| five:haiku55_he_syntax | rag2-rag | tokens | 6321.0 | 96.75 | 94.51 | +2.24 [+0.00, +4.88] | 0.00 | 0.00 |
| five:haiku55_he_syntax | rag2-rag | usd | 0.001235 | 98.37 | 95.53 | +2.85 [+0.81, +5.49] | 0.00 | 0.00 |
| five:haiku55_or_direct | hint-raw | tokens | 2946.0 | 90.00 | 93.33 | -3.33 [-11.11, +2.22] | 0.00 | 0.00 |
| five:haiku55_or_direct | hint-raw | usd | 0.000889 | 90.00 | 91.11 | -1.11 [-7.78, +4.44] | 0.00 | 0.00 |
| five:haiku55_or_direct | rag-raw | tokens | 2946.0 | 82.22 | 93.33 | -11.11 [-22.22, -2.22] | 0.00 | 0.00 |
| five:haiku55_or_direct | rag-raw | usd | 0.000889 | 85.56 | 91.11 | -5.56 [-14.44, +1.11] | 0.00 | 0.00 |
| five:haiku55_or_direct | rag-hint | tokens | 2946.0 | 82.22 | 90.00 | -7.78 [-16.67, -1.11] | 0.00 | 0.00 |
| five:haiku55_or_direct | rag-hint | usd | 0.000889 | 85.56 | 90.00 | -4.44 [-11.11, +0.00] | 0.00 | 0.00 |
| five:haiku55_or_direct | raw-blind | tokens | 2946.0 | 93.33 | 77.78 | +15.56 [+4.44, +28.89] | 0.00 | 0.00 |
| five:haiku55_or_direct | raw-blind | usd | 0.000889 | 91.11 | 77.78 | +13.33 [+3.33, +25.56] | 0.00 | 0.00 |
| five:haiku55_or_direct | agent-rag | tokens | 2946.0 | 90.00 | 82.22 | +7.78 [+1.11, +16.67] | 0.00 | 0.00 |
| five:haiku55_or_direct | agent-rag | usd | 0.000889 | 88.89 | 85.56 | +3.33 [-2.22, +11.11] | 0.00 | 0.00 |
| five:haiku55_or_direct | rag2-rag | tokens | 2946.0 | 86.67 | 82.22 | +4.44 [+0.00, +12.22] | 0.00 | 0.00 |
| five:haiku55_or_direct | rag2-rag | usd | 0.000889 | 86.67 | 85.56 | +1.11 [-3.33, +6.67] | 0.00 | 0.00 |
| five:haiku55_or_syntax | hint-raw | tokens | 15354.0 | 96.67 | 97.78 | -1.11 [-3.33, +0.00] | 0.00 | 0.00 |
| five:haiku55_or_syntax | hint-raw | usd | 0.002996 | 96.67 | 96.67 | +0.00 [+0.00, +0.00] | 0.00 | 0.00 |
| five:haiku55_or_syntax | rag-raw | tokens | 15354.0 | 96.67 | 97.78 | -1.11 [-3.33, +0.00] | 0.00 | 0.00 |
| five:haiku55_or_syntax | rag-raw | usd | 0.002996 | 96.67 | 96.67 | +0.00 [+0.00, +0.00] | 0.00 | 0.00 |
| five:haiku55_or_syntax | rag-hint | tokens | 15354.0 | 96.67 | 96.67 | +0.00 [+0.00, +0.00] | 0.00 | 0.00 |
| five:haiku55_or_syntax | rag-hint | usd | 0.002996 | 96.67 | 96.67 | +0.00 [+0.00, +0.00] | 0.00 | 0.00 |
| five:haiku55_or_syntax | raw-blind | tokens | 15354.0 | 97.78 | 95.56 | +2.22 [+0.00, +5.56] | 0.00 | 0.00 |
| five:haiku55_or_syntax | raw-blind | usd | 0.002996 | 96.67 | 95.56 | +1.11 [+0.00, +3.33] | 0.00 | 0.00 |
| five:haiku55_or_syntax | agent-rag | tokens | 15354.0 | 96.67 | 96.67 | +0.00 [+0.00, +0.00] | 0.00 | 0.00 |
| five:haiku55_or_syntax | agent-rag | usd | 0.002996 | 96.67 | 96.67 | +0.00 [+0.00, +0.00] | 0.00 | 0.00 |
| five:haiku55_or_syntax | rag2-rag | tokens | 15354.0 | 96.67 | 96.67 | +0.00 [+0.00, +0.00] | 0.00 | 0.00 |
| five:haiku55_or_syntax | rag2-rag | usd | 0.002996 | 97.78 | 96.67 | +1.11 [+0.00, +3.33] | 0.00 | 0.00 |
| five:kimik31p_ce_direct | hint-raw | tokens | 28320.0 | 70.63 | 69.44 | +1.19 [-0.79, +3.17] | 0.00 | 0.00 |
| five:kimik31p_ce_direct | hint-raw | usd | 0.208798 | 70.24 | 69.44 | +0.79 [-1.19, +2.78] | 0.00 | 0.00 |
| five:kimik31p_ce_direct | rag-raw | tokens | 28320.0 | 73.81 | 69.44 | +4.37 [+0.79, +8.73] | 0.00 | 0.00 |
| five:kimik31p_ce_direct | rag-raw | usd | 0.208798 | 73.41 | 69.44 | +3.97 [+0.79, +7.54] | 0.00 | 0.00 |
| five:kimik31p_ce_direct | rag-hint | tokens | 28320.0 | 73.81 | 70.63 | +3.17 [-0.40, +7.14] | 0.00 | 0.00 |
| five:kimik31p_ce_direct | rag-hint | usd | 0.208798 | 73.41 | 70.24 | +3.17 [-0.40, +7.14] | 0.00 | 0.00 |
| five:kimik31p_ce_direct | raw-blind | tokens | 28320.0 | 69.44 | 48.02 | +21.43 [+13.89, +29.37] | 0.00 | 0.00 |
| five:kimik31p_ce_direct | raw-blind | usd | 0.208798 | 69.44 | 46.43 | +23.02 [+15.08, +31.35] | 0.00 | 0.00 |
| five:kimik31p_ce_direct | agent-rag | tokens | 28320.0 | 69.44 | 73.81 | -4.37 [-8.33, -0.79] | 5.56 | 0.00 |
| five:kimik31p_ce_direct | agent-rag | usd | 0.208798 | 70.24 | 73.41 | -3.17 [-7.54, +0.79] | 6.75 | 0.00 |
| five:kimik31p_ce_direct | rag2-rag | tokens | 28320.0 | 70.24 | 73.81 | -3.57 [-6.35, -1.19] | 0.00 | 0.00 |
| five:kimik31p_ce_direct | rag2-rag | usd | 0.208798 | 70.63 | 73.41 | -2.78 [-5.95, +0.00] | 0.00 | 0.00 |
| five:kimik31p_ce_syntax | hint-raw | tokens | 37911.0 | 73.02 | 69.44 | +3.57 [+0.00, +7.54] | 0.40 | 0.00 |
| five:kimik31p_ce_syntax | hint-raw | usd | 0.256927 | 72.22 | 69.44 | +2.78 [-0.40, +6.35] | 0.79 | 0.40 |
| five:kimik31p_ce_syntax | rag-raw | tokens | 37911.0 | 72.62 | 69.44 | +3.17 [+0.00, +6.75] | 0.00 | 0.00 |
| five:kimik31p_ce_syntax | rag-raw | usd | 0.256927 | 72.62 | 69.44 | +3.17 [-0.40, +7.14] | 0.00 | 0.40 |
| five:kimik31p_ce_syntax | rag-hint | tokens | 37911.0 | 72.62 | 73.02 | -0.40 [-3.17, +2.78] | 0.00 | 0.40 |
| five:kimik31p_ce_syntax | rag-hint | usd | 0.256927 | 72.62 | 72.22 | +0.40 [-2.78, +3.57] | 0.00 | 0.79 |
| five:kimik31p_ce_syntax | raw-blind | tokens | 37911.0 | 69.44 | 51.98 | +17.46 [+10.32, +25.40] | 0.00 | 0.00 |
| five:kimik31p_ce_syntax | raw-blind | usd | 0.256927 | 69.44 | 51.59 | +17.86 [+10.71, +25.79] | 0.40 | 0.40 |
| five:kimik31p_ce_syntax | agent-rag | tokens | 37911.0 | 73.41 | 72.62 | +0.79 [-2.78, +4.37] | 1.59 | 0.00 |
| five:kimik31p_ce_syntax | agent-rag | usd | 0.256927 | 73.02 | 72.62 | +0.40 [-3.17, +3.97] | 3.57 | 0.00 |
| five:kimik31p_ce_syntax | rag2-rag | tokens | 37911.0 | 71.83 | 72.62 | -0.79 [-3.97, +1.98] | 0.00 | 0.00 |
| five:kimik31p_ce_syntax | rag2-rag | usd | 0.256927 | 70.24 | 72.62 | -2.38 [-5.56, +0.40] | 0.00 | 0.00 |
| five:kimik31p_he_direct | hint-raw | tokens | 2804.0 | 91.67 | 88.41 | +3.25 [+0.61, +6.30] | 0.00 | 0.00 |
| five:kimik31p_he_direct | hint-raw | usd | 0.018884 | 90.24 | 87.40 | +2.85 [+0.20, +5.69] | 0.00 | 0.00 |
| five:kimik31p_he_direct | rag-raw | tokens | 2804.0 | 89.43 | 88.41 | +1.02 [-1.42, +3.66] | 0.00 | 0.00 |
| five:kimik31p_he_direct | rag-raw | usd | 0.018884 | 89.43 | 87.40 | +2.03 [-0.41, +4.88] | 0.00 | 0.00 |
| five:kimik31p_he_direct | rag-hint | tokens | 2804.0 | 89.43 | 91.67 | -2.24 [-5.08, +0.41] | 0.00 | 0.00 |
| five:kimik31p_he_direct | rag-hint | usd | 0.018884 | 89.43 | 90.24 | -0.81 [-3.05, +1.63] | 0.00 | 0.00 |
| five:kimik31p_he_direct | raw-blind | tokens | 2804.0 | 88.41 | 78.46 | +9.96 [+5.69, +14.43] | 0.00 | 0.00 |
| five:kimik31p_he_direct | raw-blind | usd | 0.018884 | 87.40 | 77.44 | +9.96 [+5.89, +14.43] | 0.00 | 0.00 |
| five:kimik31p_he_direct | agent-rag | tokens | 2804.0 | 89.02 | 89.43 | -0.41 [-3.46, +2.24] | 0.00 | 0.00 |
| five:kimik31p_he_direct | agent-rag | usd | 0.018884 | 90.85 | 89.43 | +1.42 [-1.22, +4.07] | 0.00 | 0.00 |
| five:kimik31p_he_direct | rag2-rag | tokens | 2804.0 | 88.21 | 89.43 | -1.22 [-4.07, +1.42] | 0.00 | 0.00 |
| five:kimik31p_he_direct | rag2-rag | usd | 0.018884 | 89.63 | 89.43 | +0.20 [-2.44, +3.05] | 0.00 | 0.00 |
| five:kimik31p_he_syntax | hint-raw | tokens | 5182.0 | 97.36 | 96.95 | +0.41 [-1.22, +2.24] | 0.00 | 0.00 |
| five:kimik31p_he_syntax | hint-raw | usd | 0.025266 | 97.15 | 95.73 | +1.42 [-0.41, +3.46] | 0.00 | 0.00 |
| five:kimik31p_he_syntax | rag-raw | tokens | 5182.0 | 96.95 | 96.95 | +0.00 [-2.03, +2.03] | 0.00 | 0.00 |
| five:kimik31p_he_syntax | rag-raw | usd | 0.025266 | 96.95 | 95.73 | +1.22 [-1.02, +3.66] | 0.00 | 0.00 |
| five:kimik31p_he_syntax | rag-hint | tokens | 5182.0 | 96.95 | 97.36 | -0.41 [-2.44, +1.63] | 0.00 | 0.00 |
| five:kimik31p_he_syntax | rag-hint | usd | 0.025266 | 96.95 | 97.15 | -0.20 [-1.83, +1.63] | 0.00 | 0.00 |
| five:kimik31p_he_syntax | raw-blind | tokens | 5182.0 | 96.95 | 94.51 | +2.44 [+0.61, +4.88] | 0.00 | 0.00 |
| five:kimik31p_he_syntax | raw-blind | usd | 0.025266 | 95.73 | 94.11 | +1.63 [+0.20, +3.46] | 0.00 | 0.00 |
| five:kimik31p_he_syntax | agent-rag | tokens | 5182.0 | 94.72 | 96.95 | -2.24 [-5.08, +0.20] | 0.00 | 0.00 |
| five:kimik31p_he_syntax | agent-rag | usd | 0.025266 | 96.34 | 96.95 | -0.61 [-2.44, +1.02] | 0.00 | 0.00 |
| five:kimik31p_he_syntax | rag2-rag | tokens | 5182.0 | 96.95 | 96.95 | +0.00 [-0.81, +1.02] | 0.00 | 0.00 |
| five:kimik31p_he_syntax | rag2-rag | usd | 0.025266 | 97.15 | 96.95 | +0.20 [-0.61, +1.22] | 0.00 | 0.00 |
| five:kimik31p_or_direct | hint-raw | tokens | 2138.0 | 91.11 | 88.89 | +2.22 [-3.33, +10.00] | 0.00 | 0.00 |
| five:kimik31p_or_direct | hint-raw | usd | 0.012147 | 87.78 | 85.56 | +2.22 [-3.33, +8.89] | 0.00 | 0.00 |
| five:kimik31p_or_direct | rag-raw | tokens | 2138.0 | 78.89 | 88.89 | -10.00 [-21.11, -1.11] | 0.00 | 0.00 |
| five:kimik31p_or_direct | rag-raw | usd | 0.012147 | 83.33 | 85.56 | -2.22 [-7.78, +2.22] | 0.00 | 0.00 |
| five:kimik31p_or_direct | rag-hint | tokens | 2138.0 | 78.89 | 91.11 | -12.22 [-24.44, -2.22] | 0.00 | 0.00 |
| five:kimik31p_or_direct | rag-hint | usd | 0.012147 | 83.33 | 87.78 | -4.44 [-11.11, +1.11] | 0.00 | 0.00 |
| five:kimik31p_or_direct | raw-blind | tokens | 2138.0 | 88.89 | 70.00 | +18.89 [+6.67, +32.22] | 0.00 | 0.00 |
| five:kimik31p_or_direct | raw-blind | usd | 0.012147 | 85.56 | 67.78 | +17.78 [+6.67, +31.11] | 0.00 | 0.00 |
| five:kimik31p_or_direct | agent-rag | tokens | 2138.0 | 86.67 | 78.89 | +7.78 [+0.00, +17.78] | 0.00 | 0.00 |
| five:kimik31p_or_direct | agent-rag | usd | 0.012147 | 88.89 | 83.33 | +5.56 [+1.11, +11.11] | 0.00 | 0.00 |
| five:kimik31p_or_direct | rag2-rag | tokens | 2138.0 | 84.44 | 78.89 | +5.56 [-1.11, +14.44] | 0.00 | 0.00 |
| five:kimik31p_or_direct | rag2-rag | usd | 0.012147 | 86.67 | 83.33 | +3.33 [+0.00, +7.78] | 0.00 | 0.00 |
| five:kimik31p_or_syntax | hint-raw | tokens | 11502.0 | 100.00 | 97.78 | +2.22 [+0.00, +6.67] | 0.00 | 0.00 |
| five:kimik31p_or_syntax | hint-raw | usd | 0.08732 | 100.00 | 97.78 | +2.22 [+0.00, +6.67] | 0.00 | 0.00 |
| five:kimik31p_or_syntax | rag-raw | tokens | 11502.0 | 97.78 | 97.78 | +0.00 [+0.00, +0.00] | 0.00 | 0.00 |
| five:kimik31p_or_syntax | rag-raw | usd | 0.08732 | 97.78 | 97.78 | +0.00 [+0.00, +0.00] | 0.00 | 0.00 |
| five:kimik31p_or_syntax | rag-hint | tokens | 11502.0 | 97.78 | 100.00 | -2.22 [-6.67, +0.00] | 0.00 | 0.00 |
| five:kimik31p_or_syntax | rag-hint | usd | 0.08732 | 97.78 | 100.00 | -2.22 [-6.67, +0.00] | 0.00 | 0.00 |
| five:kimik31p_or_syntax | raw-blind | tokens | 11502.0 | 97.78 | 98.89 | -1.11 [-3.33, +0.00] | 0.00 | 0.00 |
| five:kimik31p_or_syntax | raw-blind | usd | 0.08732 | 97.78 | 98.89 | -1.11 [-3.33, +0.00] | 0.00 | 0.00 |
| five:kimik31p_or_syntax | agent-rag | tokens | 11502.0 | 98.89 | 97.78 | +1.11 [+0.00, +3.33] | 0.00 | 0.00 |
| five:kimik31p_or_syntax | agent-rag | usd | 0.08732 | 98.89 | 97.78 | +1.11 [+0.00, +3.33] | 0.00 | 0.00 |
| five:kimik31p_or_syntax | rag2-rag | tokens | 11502.0 | 96.67 | 97.78 | -1.11 [-3.33, +0.00] | 0.00 | 0.00 |
| five:kimik31p_or_syntax | rag2-rag | usd | 0.08732 | 96.67 | 97.78 | -1.11 [-3.33, +0.00] | 0.00 | 0.00 |
| five:mm31f_ce_direct | hint-raw | tokens | 51262.0 | 60.32 | 59.92 | +0.40 [-2.38, +3.17] | 1.59 | 2.38 |
| five:mm31f_ce_direct | hint-raw | usd | 0.023375 | 60.71 | 59.13 | +1.59 [-1.59, +4.76] | 1.59 | 2.38 |
| five:mm31f_ce_direct | rag-raw | tokens | 51262.0 | 59.13 | 59.92 | -0.79 [-3.97, +2.78] | 0.40 | 2.38 |
| five:mm31f_ce_direct | rag-raw | usd | 0.023375 | 58.33 | 59.13 | -0.79 [-3.57, +2.38] | 0.79 | 2.38 |
| five:mm31f_ce_direct | rag-hint | tokens | 51262.0 | 59.13 | 60.32 | -1.19 [-4.76, +2.78] | 0.40 | 1.59 |
| five:mm31f_ce_direct | rag-hint | usd | 0.023375 | 58.33 | 60.71 | -2.38 [-6.35, +1.98] | 0.79 | 1.59 |
| five:mm31f_ce_direct | raw-blind | tokens | 51262.0 | 59.92 | 43.25 | +16.67 [+9.52, +24.21] | 2.38 | 1.19 |
| five:mm31f_ce_direct | raw-blind | usd | 0.023375 | 59.13 | 42.86 | +16.27 [+9.52, +23.81] | 2.38 | 0.79 |
| five:mm31f_ce_direct | agent-rag | tokens | 51262.0 | 53.97 | 59.13 | -5.16 [-10.32, -0.79] | 36.90 | 0.40 |
| five:mm31f_ce_direct | agent-rag | usd | 0.023375 | 53.97 | 58.33 | -4.37 [-9.13, -0.40] | 38.10 | 0.79 |
| five:mm31f_ce_direct | rag2-rag | tokens | 51262.0 | 58.73 | 59.13 | -0.40 [-3.17, +1.98] | 0.79 | 0.40 |
| five:mm31f_ce_direct | rag2-rag | usd | 0.023375 | 59.13 | 58.33 | +0.79 [-1.59, +3.17] | 0.79 | 0.79 |
| five:mm31f_ce_syntax | hint-raw | tokens | 70088.0 | 64.68 | 63.10 | +1.59 [-1.19, +4.76] | 3.57 | 3.17 |
| five:mm31f_ce_syntax | hint-raw | usd | 0.028603 | 63.49 | 61.51 | +1.98 [-1.19, +5.56] | 3.57 | 3.97 |
| five:mm31f_ce_syntax | rag-raw | tokens | 70088.0 | 63.89 | 63.10 | +0.79 [-3.57, +5.56] | 0.79 | 3.17 |
| five:mm31f_ce_syntax | rag-raw | usd | 0.028603 | 63.89 | 61.51 | +2.38 [-1.59, +7.14] | 1.19 | 3.97 |
| five:mm31f_ce_syntax | rag-hint | tokens | 70088.0 | 63.89 | 64.68 | -0.79 [-3.97, +2.38] | 0.79 | 3.57 |
| five:mm31f_ce_syntax | rag-hint | usd | 0.028603 | 63.89 | 63.49 | +0.40 [-1.98, +3.17] | 1.19 | 3.57 |
| five:mm31f_ce_syntax | raw-blind | tokens | 70088.0 | 63.10 | 47.62 | +15.48 [+9.52, +22.22] | 3.17 | 5.56 |
| five:mm31f_ce_syntax | raw-blind | usd | 0.028603 | 61.51 | 46.83 | +14.68 [+8.33, +21.83] | 3.97 | 3.97 |
| five:mm31f_ce_syntax | agent-rag | tokens | 70088.0 | 61.90 | 63.89 | -1.98 [-5.16, +0.40] | 31.35 | 0.79 |
| five:mm31f_ce_syntax | agent-rag | usd | 0.028603 | 61.90 | 63.89 | -1.98 [-5.16, +0.40] | 34.13 | 1.19 |
| five:mm31f_ce_syntax | rag2-rag | tokens | 70088.0 | 63.10 | 63.89 | -0.79 [-5.16, +3.57] | 1.98 | 0.79 |
| five:mm31f_ce_syntax | rag2-rag | usd | 0.028603 | 63.10 | 63.89 | -0.79 [-4.76, +3.17] | 3.17 | 1.19 |
| five:mm31f_he_direct | hint-raw | tokens | 5260.0 | 88.82 | 86.79 | +2.03 [-0.41, +4.67] | 0.00 | 0.00 |
| five:mm31f_he_direct | hint-raw | usd | 0.002356 | 88.21 | 86.59 | +1.63 [-1.02, +4.27] | 0.00 | 0.00 |
| five:mm31f_he_direct | rag-raw | tokens | 5260.0 | 84.96 | 86.79 | -1.83 [-4.27, +0.61] | 0.00 | 0.00 |
| five:mm31f_he_direct | rag-raw | usd | 0.002356 | 85.16 | 86.59 | -1.42 [-3.86, +1.02] | 0.00 | 0.00 |
| five:mm31f_he_direct | rag-hint | tokens | 5260.0 | 84.96 | 88.82 | -3.86 [-6.71, -1.22] | 0.00 | 0.00 |
| five:mm31f_he_direct | rag-hint | usd | 0.002356 | 85.16 | 88.21 | -3.05 [-6.10, -0.20] | 0.00 | 0.00 |
| five:mm31f_he_direct | raw-blind | tokens | 5260.0 | 86.79 | 76.22 | +10.57 [+6.50, +15.04] | 0.00 | 0.00 |
| five:mm31f_he_direct | raw-blind | usd | 0.002356 | 86.59 | 74.80 | +11.79 [+7.52, +16.46] | 0.00 | 0.00 |
| five:mm31f_he_direct | agent-rag | tokens | 5260.0 | 88.01 | 84.96 | +3.05 [+0.81, +5.69] | 0.00 | 0.00 |
| five:mm31f_he_direct | agent-rag | usd | 0.002356 | 89.43 | 85.16 | +4.27 [+2.03, +6.91] | 0.00 | 0.00 |
| five:mm31f_he_direct | rag2-rag | tokens | 5260.0 | 85.57 | 84.96 | +0.61 [-2.24, +3.46] | 0.00 | 0.00 |
| five:mm31f_he_direct | rag2-rag | usd | 0.002356 | 86.18 | 85.16 | +1.02 [-2.03, +4.07] | 0.00 | 0.00 |
| five:mm31f_he_syntax | hint-raw | tokens | 8218.0 | 92.07 | 91.87 | +0.20 [-1.02, +1.63] | 0.00 | 0.00 |
| five:mm31f_he_syntax | hint-raw | usd | 0.002846 | 91.46 | 91.26 | +0.20 [-1.02, +1.42] | 0.00 | 0.00 |
| five:mm31f_he_syntax | rag-raw | tokens | 8218.0 | 94.31 | 91.87 | +2.44 [+0.41, +4.88] | 0.00 | 0.00 |
| five:mm31f_he_syntax | rag-raw | usd | 0.002846 | 93.90 | 91.26 | +2.64 [+0.41, +5.28] | 0.00 | 0.00 |
| five:mm31f_he_syntax | rag-hint | tokens | 8218.0 | 94.31 | 92.07 | +2.24 [+0.00, +4.88] | 0.00 | 0.00 |
| five:mm31f_he_syntax | rag-hint | usd | 0.002846 | 93.90 | 91.46 | +2.44 [+0.20, +4.88] | 0.00 | 0.00 |
| five:mm31f_he_syntax | raw-blind | tokens | 8218.0 | 91.87 | 89.84 | +2.03 [+0.41, +4.07] | 0.00 | 0.00 |
| five:mm31f_he_syntax | raw-blind | usd | 0.002846 | 91.26 | 88.82 | +2.44 [+0.61, +4.47] | 0.00 | 0.00 |
| five:mm31f_he_syntax | agent-rag | tokens | 8218.0 | 93.70 | 94.31 | -0.61 [-2.85, +1.63] | 0.00 | 0.00 |
| five:mm31f_he_syntax | agent-rag | usd | 0.002846 | 96.14 | 93.90 | +2.24 [+0.41, +4.47] | 0.00 | 0.00 |
| five:mm31f_he_syntax | rag2-rag | tokens | 8218.0 | 94.31 | 94.31 | +0.00 [-1.83, +2.03] | 0.00 | 0.00 |
| five:mm31f_he_syntax | rag2-rag | usd | 0.002846 | 94.51 | 93.90 | +0.61 [-1.42, +2.85] | 0.00 | 0.00 |
| five:mm31f_or_direct | hint-raw | tokens | 6656.0 | 82.22 | 84.44 | -2.22 [-7.78, +2.22] | 0.00 | 0.00 |
| five:mm31f_or_direct | hint-raw | usd | 0.003293 | 82.22 | 83.33 | -1.11 [-3.33, +0.00] | 0.00 | 0.00 |
| five:mm31f_or_direct | rag-raw | tokens | 6656.0 | 83.33 | 84.44 | -1.11 [-4.44, +2.22] | 0.00 | 0.00 |
| five:mm31f_or_direct | rag-raw | usd | 0.003293 | 83.33 | 83.33 | +0.00 [-3.33, +3.33] | 0.00 | 0.00 |
| five:mm31f_or_direct | rag-hint | tokens | 6656.0 | 83.33 | 82.22 | +1.11 [-2.22, +4.44] | 0.00 | 0.00 |
| five:mm31f_or_direct | rag-hint | usd | 0.003293 | 83.33 | 82.22 | +1.11 [+0.00, +3.33] | 0.00 | 0.00 |
| five:mm31f_or_direct | raw-blind | tokens | 6656.0 | 84.44 | 75.56 | +8.89 [+2.22, +17.78] | 0.00 | 0.00 |
| five:mm31f_or_direct | raw-blind | usd | 0.003293 | 83.33 | 74.44 | +8.89 [+1.11, +18.89] | 0.00 | 0.00 |
| five:mm31f_or_direct | agent-rag | tokens | 6656.0 | 84.44 | 83.33 | +1.11 [-2.22, +4.44] | 0.00 | 0.00 |
| five:mm31f_or_direct | agent-rag | usd | 0.003293 | 84.44 | 83.33 | +1.11 [-2.22, +4.44] | 0.00 | 0.00 |
| five:mm31f_or_direct | rag2-rag | tokens | 6656.0 | 80.00 | 83.33 | -3.33 [-8.89, +0.00] | 0.00 | 0.00 |
| five:mm31f_or_direct | rag2-rag | usd | 0.003293 | 82.22 | 83.33 | -1.11 [-3.33, +0.00] | 0.00 | 0.00 |
| five:mm31f_or_syntax | hint-raw | tokens | 6096.0 | 87.78 | 91.11 | -3.33 [-7.78, +0.00] | 0.00 | 0.00 |
| five:mm31f_or_syntax | hint-raw | usd | 0.002136 | 85.56 | 90.00 | -4.44 [-11.11, +1.11] | 0.00 | 0.00 |
| five:mm31f_or_syntax | rag-raw | tokens | 6096.0 | 93.33 | 91.11 | +2.22 [-2.22, +7.78] | 0.00 | 0.00 |
| five:mm31f_or_syntax | rag-raw | usd | 0.002136 | 93.33 | 90.00 | +3.33 [-2.22, +11.11] | 0.00 | 0.00 |
| five:mm31f_or_syntax | rag-hint | tokens | 6096.0 | 93.33 | 87.78 | +5.56 [+0.00, +12.22] | 0.00 | 0.00 |
| five:mm31f_or_syntax | rag-hint | usd | 0.002136 | 93.33 | 85.56 | +7.78 [+0.00, +17.78] | 0.00 | 0.00 |
| five:mm31f_or_syntax | raw-blind | tokens | 6096.0 | 91.11 | 85.56 | +5.56 [+1.11, +11.11] | 0.00 | 0.00 |
| five:mm31f_or_syntax | raw-blind | usd | 0.002136 | 90.00 | 85.56 | +4.44 [+0.00, +10.00] | 0.00 | 0.00 |
| five:mm31f_or_syntax | agent-rag | tokens | 6096.0 | 91.11 | 93.33 | -2.22 [-7.78, +2.22] | 0.00 | 0.00 |
| five:mm31f_or_syntax | agent-rag | usd | 0.002136 | 94.44 | 93.33 | +1.11 [+0.00, +3.33] | 0.00 | 0.00 |
| five:mm31f_or_syntax | rag2-rag | tokens | 6096.0 | 91.11 | 93.33 | -2.22 [-6.67, +0.00] | 0.00 | 0.00 |
| five:mm31f_or_syntax | rag2-rag | usd | 0.002136 | 91.11 | 93.33 | -2.22 [-6.67, +0.00] | 0.00 | 0.00 |
| five:u2f_ce_direct | hint-raw | tokens | 50570.0 | 58.33 | 57.54 | +0.79 [-3.17, +4.76] | 3.57 | 1.98 |
| five:u2f_ce_direct | hint-raw | usd | 0.012909 | 58.33 | 57.54 | +0.79 [-3.17, +4.76] | 3.97 | 2.78 |
| five:u2f_ce_direct | rag-raw | tokens | 50570.0 | 57.54 | 57.54 | +0.00 [-3.97, +3.97] | 0.00 | 1.98 |
| five:u2f_ce_direct | rag-raw | usd | 0.012909 | 56.35 | 57.54 | -1.19 [-5.16, +2.78] | 0.40 | 2.78 |
| five:u2f_ce_direct | rag-hint | tokens | 50570.0 | 57.54 | 58.33 | -0.79 [-4.37, +2.78] | 0.00 | 3.57 |
| five:u2f_ce_direct | rag-hint | usd | 0.012909 | 56.35 | 58.33 | -1.98 [-5.56, +1.59] | 0.40 | 3.97 |
| five:u2f_ce_direct | raw-blind | tokens | 50570.0 | 57.54 | 27.78 | +29.76 [+21.83, +38.10] | 1.98 | 5.95 |
| five:u2f_ce_direct | raw-blind | usd | 0.012909 | 57.54 | 27.78 | +29.76 [+21.83, +38.10] | 2.78 | 5.16 |
| five:u2f_ce_direct | agent-rag | tokens | 50570.0 | 59.92 | 57.54 | +2.38 [-1.59, +6.75] | 11.51 | 0.00 |
| five:u2f_ce_direct | agent-rag | usd | 0.012909 | 59.52 | 56.35 | +3.17 [-1.19, +7.54] | 11.51 | 0.40 |
| five:u2f_ce_direct | rag2-rag | tokens | 50570.0 | 57.54 | 57.54 | +0.00 [-3.17, +3.17] | 0.79 | 0.00 |
| five:u2f_ce_direct | rag2-rag | usd | 0.012909 | 57.94 | 56.35 | +1.59 [-1.59, +4.76] | 1.19 | 0.40 |
| five:u2f_ce_syntax | hint-raw | tokens | 63832.0 | 60.71 | 59.92 | +0.79 [-3.57, +5.16] | 1.59 | 1.98 |
| five:u2f_ce_syntax | hint-raw | usd | 0.015379 | 60.32 | 60.32 | +0.00 [-4.37, +3.97] | 1.98 | 1.98 |
| five:u2f_ce_syntax | rag-raw | tokens | 63832.0 | 60.71 | 59.92 | +0.79 [-2.78, +4.37] | 0.79 | 1.98 |
| five:u2f_ce_syntax | rag-raw | usd | 0.015379 | 60.71 | 60.32 | +0.40 [-3.17, +3.97] | 0.79 | 1.98 |
| five:u2f_ce_syntax | rag-hint | tokens | 63832.0 | 60.71 | 60.71 | +0.00 [-3.57, +3.57] | 0.79 | 1.59 |
| five:u2f_ce_syntax | rag-hint | usd | 0.015379 | 60.71 | 60.32 | +0.40 [-3.17, +3.57] | 0.79 | 1.98 |
| five:u2f_ce_syntax | raw-blind | tokens | 63832.0 | 59.92 | 46.43 | +13.49 [+7.54, +19.84] | 1.98 | 6.35 |
| five:u2f_ce_syntax | raw-blind | usd | 0.015379 | 60.32 | 46.03 | +14.29 [+7.94, +21.03] | 1.98 | 6.75 |
| five:u2f_ce_syntax | agent-rag | tokens | 63832.0 | 64.29 | 60.71 | +3.57 [+0.00, +7.14] | 7.94 | 0.79 |
| five:u2f_ce_syntax | agent-rag | usd | 0.015379 | 63.10 | 60.71 | +2.38 [-0.79, +5.56] | 8.33 | 0.79 |
| five:u2f_ce_syntax | rag2-rag | tokens | 63832.0 | 60.32 | 60.71 | -0.40 [-3.97, +3.57] | 0.40 | 0.79 |
| five:u2f_ce_syntax | rag2-rag | usd | 0.015379 | 60.32 | 60.71 | -0.40 [-3.97, +3.57] | 0.79 | 0.79 |
| five:u2f_he_direct | hint-raw | tokens | 3787.0 | 73.98 | 73.17 | +0.81 [-2.85, +4.47] | 0.00 | 0.00 |
| five:u2f_he_direct | hint-raw | usd | 0.000884 | 73.98 | 72.36 | +1.63 [-2.24, +5.49] | 0.00 | 0.00 |
| five:u2f_he_direct | rag-raw | tokens | 3787.0 | 71.54 | 73.17 | -1.63 [-5.49, +2.03] | 0.00 | 0.00 |
| five:u2f_he_direct | rag-raw | usd | 0.000884 | 72.97 | 72.36 | +0.61 [-3.05, +4.27] | 0.00 | 0.00 |
| five:u2f_he_direct | rag-hint | tokens | 3787.0 | 71.54 | 73.98 | -2.44 [-6.10, +1.22] | 0.00 | 0.00 |
| five:u2f_he_direct | rag-hint | usd | 0.000884 | 72.97 | 73.98 | -1.02 [-4.67, +2.64] | 0.00 | 0.00 |
| five:u2f_he_direct | raw-blind | tokens | 3787.0 | 73.17 | 66.87 | +6.30 [+2.24, +10.77] | 0.00 | 0.00 |
| five:u2f_he_direct | raw-blind | usd | 0.000884 | 72.36 | 64.02 | +8.33 [+4.07, +12.80] | 0.00 | 0.00 |
| five:u2f_he_direct | agent-rag | tokens | 3787.0 | 79.88 | 71.54 | +8.33 [+4.67, +12.20] | 0.00 | 0.00 |
| five:u2f_he_direct | agent-rag | usd | 0.000884 | 80.08 | 72.97 | +7.11 [+3.66, +10.77] | 0.00 | 0.00 |
| five:u2f_he_direct | rag2-rag | tokens | 3787.0 | 73.37 | 71.54 | +1.83 [-2.03, +5.69] | 0.00 | 0.00 |
| five:u2f_he_direct | rag2-rag | usd | 0.000884 | 75.41 | 72.97 | +2.44 [-1.42, +6.30] | 0.00 | 0.00 |
| five:u2f_he_syntax | hint-raw | tokens | 5413.0 | 80.28 | 76.83 | +3.46 [+0.00, +6.91] | 0.00 | 0.00 |
| five:u2f_he_syntax | hint-raw | usd | 0.001094 | 80.28 | 76.83 | +3.46 [+0.20, +6.71] | 0.00 | 0.00 |
| five:u2f_he_syntax | rag-raw | tokens | 5413.0 | 77.24 | 76.83 | +0.41 [-3.25, +4.07] | 0.00 | 0.00 |
| five:u2f_he_syntax | rag-raw | usd | 0.001094 | 78.05 | 76.83 | +1.22 [-2.24, +4.88] | 0.00 | 0.00 |
| five:u2f_he_syntax | rag-hint | tokens | 5413.0 | 77.24 | 80.28 | -3.05 [-6.91, +0.81] | 0.00 | 0.00 |
| five:u2f_he_syntax | rag-hint | usd | 0.001094 | 78.05 | 80.28 | -2.24 [-5.69, +1.22] | 0.00 | 0.00 |
| five:u2f_he_syntax | raw-blind | tokens | 5413.0 | 76.83 | 79.67 | -2.85 [-6.50, +0.81] | 0.00 | 0.00 |
| five:u2f_he_syntax | raw-blind | usd | 0.001094 | 76.83 | 77.64 | -0.81 [-4.47, +2.85] | 0.00 | 0.00 |
| five:u2f_he_syntax | agent-rag | tokens | 5413.0 | 79.47 | 77.24 | +2.24 [-1.63, +6.30] | 0.00 | 0.00 |
| five:u2f_he_syntax | agent-rag | usd | 0.001094 | 80.28 | 78.05 | +2.24 [-1.22, +5.89] | 0.00 | 0.00 |
| five:u2f_he_syntax | rag2-rag | tokens | 5413.0 | 78.46 | 77.24 | +1.22 [-2.24, +4.88] | 0.00 | 0.00 |
| five:u2f_he_syntax | rag2-rag | usd | 0.001094 | 78.86 | 78.05 | +0.81 [-2.64, +4.27] | 0.00 | 0.00 |
| five:u2f_or_direct | hint-raw | tokens | 2389.0 | 73.33 | 73.33 | +0.00 [-4.44, +4.44] | 0.00 | 0.00 |
| five:u2f_or_direct | hint-raw | usd | 0.000546 | 73.33 | 74.44 | -1.11 [-5.56, +3.33] | 0.00 | 0.00 |
| five:u2f_or_direct | rag-raw | tokens | 2389.0 | 68.89 | 73.33 | -4.44 [-13.33, +4.44] | 0.00 | 0.00 |
| five:u2f_or_direct | rag-raw | usd | 0.000546 | 70.00 | 74.44 | -4.44 [-15.56, +5.56] | 0.00 | 0.00 |
| five:u2f_or_direct | rag-hint | tokens | 2389.0 | 68.89 | 73.33 | -4.44 [-12.22, +3.33] | 0.00 | 0.00 |
| five:u2f_or_direct | rag-hint | usd | 0.000546 | 70.00 | 73.33 | -3.33 [-11.11, +4.44] | 0.00 | 0.00 |
| five:u2f_or_direct | raw-blind | tokens | 2389.0 | 73.33 | 50.00 | +23.33 [+10.00, +36.67] | 0.00 | 0.00 |
| five:u2f_or_direct | raw-blind | usd | 0.000546 | 74.44 | 46.67 | +27.78 [+13.33, +43.33] | 0.00 | 0.00 |
| five:u2f_or_direct | agent-rag | tokens | 2389.0 | 75.56 | 68.89 | +6.67 [-1.11, +15.56] | 0.00 | 0.00 |
| five:u2f_or_direct | agent-rag | usd | 0.000546 | 75.56 | 70.00 | +5.56 [-2.22, +14.44] | 0.00 | 0.00 |
| five:u2f_or_direct | rag2-rag | tokens | 2389.0 | 68.89 | 68.89 | +0.00 [-6.67, +6.67] | 0.00 | 0.00 |
| five:u2f_or_direct | rag2-rag | usd | 0.000546 | 70.00 | 70.00 | +0.00 [-7.78, +7.78] | 0.00 | 0.00 |
| five:u2f_or_syntax | hint-raw | tokens | 5462.0 | 92.22 | 88.89 | +3.33 [-1.11, +10.00] | 0.00 | 0.00 |
| five:u2f_or_syntax | hint-raw | usd | 0.001155 | 92.22 | 90.00 | +2.22 [-2.22, +7.78] | 0.00 | 0.00 |
| five:u2f_or_syntax | rag-raw | tokens | 5462.0 | 90.00 | 88.89 | +1.11 [-2.22, +4.44] | 0.00 | 0.00 |
| five:u2f_or_syntax | rag-raw | usd | 0.001155 | 90.00 | 90.00 | +0.00 [-4.44, +4.44] | 0.00 | 0.00 |
| five:u2f_or_syntax | rag-hint | tokens | 5462.0 | 90.00 | 92.22 | -2.22 [-5.56, +0.00] | 0.00 | 0.00 |
| five:u2f_or_syntax | rag-hint | usd | 0.001155 | 90.00 | 92.22 | -2.22 [-5.56, +0.00] | 0.00 | 0.00 |
| five:u2f_or_syntax | raw-blind | tokens | 5462.0 | 88.89 | 91.11 | -2.22 [-10.00, +3.33] | 0.00 | 0.00 |
| five:u2f_or_syntax | raw-blind | usd | 0.001155 | 90.00 | 90.00 | +0.00 [-8.89, +7.78] | 0.00 | 0.00 |
| five:u2f_or_syntax | agent-rag | tokens | 5462.0 | 88.89 | 90.00 | -1.11 [-4.44, +2.22] | 0.00 | 0.00 |
| five:u2f_or_syntax | agent-rag | usd | 0.001155 | 88.89 | 90.00 | -1.11 [-4.44, +2.22] | 0.00 | 0.00 |
| five:u2f_or_syntax | rag2-rag | tokens | 5462.0 | 88.89 | 90.00 | -1.11 [-4.44, +2.22] | 0.00 | 0.00 |
| five:u2f_or_syntax | rag2-rag | usd | 0.001155 | 88.89 | 90.00 | -1.11 [-4.44, +2.22] | 0.00 | 0.00 |
| main:doubao21l_ce_direct † | agent15-raw15 | tokens | 136916.0 | 52.78 | 44.84 | +7.94 [+1.19, +15.48] | 3.17 | 0.40 |
| main:doubao21l_ce_direct † | agent15-raw15 | usd | 0.029016 | 53.97 | 42.06 | +11.90 [+5.56, +18.65] | 6.35 | 0.00 |
| main:doubao21l_ce_direct † | agent15-rag15 | tokens | 136916.0 | 52.78 | 52.38 | +0.40 [-4.76, +5.56] | 3.17 | 0.00 |
| main:doubao21l_ce_direct † | agent15-rag15 | usd | 0.029016 | 53.97 | 51.19 | +2.78 [-1.98, +7.94] | 6.35 | 0.00 |
| main:doubao21l_ce_direct | rag15-raw15 | tokens | 136916.0 | 52.38 | 44.84 | +7.54 [+1.98, +13.49] | 0.00 | 0.40 |
| main:doubao21l_ce_direct | rag15-raw15 | usd | 0.029016 | 51.19 | 42.06 | +9.13 [+3.97, +15.08] | 0.00 | 0.00 |
| main:ds_v41f_ce_direct † | agent15-raw15 | tokens | 40356.0 | 64.29 | 59.92 | +4.37 [+0.00, +9.52] | 0.00 | 0.00 |
| main:ds_v41f_ce_direct † | agent15-raw15 | usd | 0.037905 | 64.68 | 59.92 | +4.76 [+0.79, +9.52] | 0.00 | 0.00 |
| main:ds_v41f_ce_direct † | agent15-rag15 | tokens | 40356.0 | 64.29 | 63.49 | +0.79 [-2.38, +4.37] | 0.00 | 0.00 |
| main:ds_v41f_ce_direct † | agent15-rag15 | usd | 0.037905 | 64.68 | 63.10 | +1.59 [-1.19, +5.16] | 0.00 | 0.00 |
| main:ds_v41f_ce_direct | rag15-raw15 | tokens | 40356.0 | 63.49 | 59.92 | +3.57 [+0.00, +7.54] | 0.00 | 0.00 |
| main:ds_v41f_ce_direct | rag15-raw15 | usd | 0.037905 | 63.10 | 59.92 | +3.17 [-0.40, +7.14] | 0.00 | 0.00 |
| main:gpt6l_ce_direct | agent15-raw15 | tokens | 80007.0 | 62.30 | 61.51 | +0.79 [-3.17, +5.16] | 1.19 | 1.98 |
| main:gpt6l_ce_direct | agent15-raw15 | usd | 0.011876 | 62.30 | 61.51 | +0.79 [-3.57, +5.56] | 1.98 | 1.19 |
| main:gpt6l_ce_direct | agent15-rag15 | tokens | 80007.0 | 62.30 | 59.92 | +2.38 [-1.59, +7.14] | 1.19 | 0.00 |
| main:gpt6l_ce_direct | agent15-rag15 | usd | 0.011876 | 62.30 | 59.92 | +2.38 [-1.98, +7.14] | 1.98 | 0.00 |
| main:gpt6l_ce_direct | rag15-raw15 | tokens | 80007.0 | 59.92 | 61.51 | -1.59 [-5.16, +1.98] | 0.00 | 1.98 |
| main:gpt6l_ce_direct | rag15-raw15 | usd | 0.011876 | 59.92 | 61.51 | -1.59 [-5.16, +1.98] | 0.00 | 1.19 |

† 两组来自不同结果目录（可能跨操作系统，见审计报告 §八）。

## 终点处每解一题的全流程 USD（补充）

| 单元 | 组 | 均值 | SD |
|---|---|---|---|
| five:doubao21l_ce_direct | agent | 0.0419 | 0.0026 |
| five:doubao21l_ce_direct | blind | 0.7222 | 0.2558 |
| five:doubao21l_ce_direct | hint | 0.0387 | 0.0015 |
| five:doubao21l_ce_direct | rag | 0.0453 | 0.0033 |
| five:doubao21l_ce_direct | rag2 | 0.0460 | 0.0026 |
| five:doubao21l_ce_direct | raw | 0.0568 | 0.0012 |
| five:doubao21l_ce_syntax | agent | 0.0239 | 0.0019 |
| five:doubao21l_ce_syntax | blind | 0.0581 | 0.0035 |
| five:doubao21l_ce_syntax | hint | 0.0317 | 0.0008 |
| five:doubao21l_ce_syntax | rag | 0.0350 | 0.0022 |
| five:doubao21l_ce_syntax | rag2 | 0.0345 | 0.0017 |
| five:doubao21l_ce_syntax | raw | 0.0312 | 0.0013 |
| five:doubao21l_he_direct | agent | 0.0052 | 0.0001 |
| five:doubao21l_he_direct | blind | 0.0223 | 0.0007 |
| five:doubao21l_he_direct | hint | 0.0056 | 0.0002 |
| five:doubao21l_he_direct | rag | 0.0071 | 0.0002 |
| five:doubao21l_he_direct | rag2 | 0.0079 | 0.0002 |
| five:doubao21l_he_direct | raw | 0.0082 | 0.0006 |
| five:doubao21l_he_syntax | agent | 0.0033 | 0.0001 |
| five:doubao21l_he_syntax | blind | 0.0047 | 0.0002 |
| five:doubao21l_he_syntax | hint | 0.0037 | 0.0001 |
| five:doubao21l_he_syntax | rag | 0.0033 | 0.0001 |
| five:doubao21l_he_syntax | rag2 | 0.0037 | 0.0001 |
| five:doubao21l_he_syntax | raw | 0.0037 | 0.0001 |
| five:doubao21l_or_direct | agent | 0.0060 | 0.0003 |
| five:doubao21l_or_direct | blind | 0.0240 | 0.0062 |
| five:doubao21l_or_direct | hint | 0.0055 | 0.0003 |
| five:doubao21l_or_direct | rag | 0.0099 | 0.0006 |
| five:doubao21l_or_direct | rag2 | 0.0081 | 0.0011 |
| five:doubao21l_or_direct | raw | 0.0096 | 0.0008 |
| five:doubao21l_or_syntax | agent | 0.0030 | 0.0001 |
| five:doubao21l_or_syntax | blind | 0.0043 | 0.0008 |
| five:doubao21l_or_syntax | hint | 0.0029 | 0.0002 |
| five:doubao21l_or_syntax | rag | 0.0031 | 0.0001 |
| five:doubao21l_or_syntax | rag2 | 0.0032 | 0.0000 |
| five:doubao21l_or_syntax | raw | 0.0029 | 0.0001 |
| five:doubao_mini_ce_direct | agent | 0.0422 | 0.0064 |
| five:doubao_mini_ce_direct | blind | 0.3785 | 0.1341 |
| five:doubao_mini_ce_direct | hint | 0.0479 | 0.0036 |
| five:doubao_mini_ce_direct | rag | 0.0291 | 0.0012 |
| five:doubao_mini_ce_direct | rag2 | 0.0410 | 0.0065 |
| five:doubao_mini_ce_direct | raw | 0.0581 | 0.0080 |
| five:doubao_mini_ce_syntax | agent | 0.0170 | 0.0005 |
| five:doubao_mini_ce_syntax | hint | 0.0202 | 0.0019 |
| five:doubao_mini_ce_syntax | rag | 0.0164 | 0.0004 |
| five:doubao_mini_ce_syntax | rag2 | 0.0211 | 0.0010 |
| five:doubao_mini_ce_syntax | raw | 0.0206 | 0.0022 |
| five:doubao_mini_he_direct | agent | 0.0048 | 0.0003 |
| five:doubao_mini_he_direct | blind | 0.0220 | 0.0025 |
| five:doubao_mini_he_direct | hint | 0.0043 | 0.0001 |
| five:doubao_mini_he_direct | rag | 0.0051 | 0.0002 |
| five:doubao_mini_he_direct | rag2 | 0.0071 | 0.0001 |
| five:doubao_mini_he_direct | raw | 0.0067 | 0.0004 |
| five:doubao_mini_he_syntax | agent | 0.0019 | 0.0001 |
| five:doubao_mini_he_syntax | blind | 0.0035 | 0.0000 |
| five:doubao_mini_he_syntax | hint | 0.0021 | 0.0001 |
| five:doubao_mini_he_syntax | rag | 0.0020 | 0.0001 |
| five:doubao_mini_he_syntax | rag2 | 0.0023 | 0.0001 |
| five:doubao_mini_he_syntax | raw | 0.0021 | 0.0000 |
| five:doubao_mini_or_direct | agent | 0.0069 | 0.0002 |
| five:doubao_mini_or_direct | blind | 0.0949 | 0.0349 |
| five:doubao_mini_or_direct | hint | 0.0065 | 0.0010 |
| five:doubao_mini_or_direct | rag | 0.0075 | 0.0013 |
| five:doubao_mini_or_direct | rag2 | 0.0076 | 0.0003 |
| five:doubao_mini_or_direct | raw | 0.0106 | 0.0017 |
| five:doubao_mini_or_syntax | agent | 0.0023 | 0.0001 |
| five:doubao_mini_or_syntax | blind | 0.0061 | 0.0007 |
| five:doubao_mini_or_syntax | hint | 0.0023 | 0.0002 |
| five:doubao_mini_or_syntax | rag | 0.0024 | 0.0002 |
| five:doubao_mini_or_syntax | rag2 | 0.0031 | 0.0005 |
| five:doubao_mini_or_syntax | raw | 0.0026 | 0.0003 |
| five:ds_v41f_ce_direct | agent | 0.0658 | 0.0034 |
| five:ds_v41f_ce_direct | blind | 0.1869 | 0.0148 |
| five:ds_v41f_ce_direct | hint | 0.1014 | 0.0129 |
| five:ds_v41f_ce_direct | rag | 0.0950 | 0.0065 |
| five:ds_v41f_ce_direct | rag2 | 0.1038 | 0.0111 |
| five:ds_v41f_ce_direct | raw | 0.1075 | 0.0037 |
| five:ds_v41f_ce_syntax | agent | 0.0727 | 0.0080 |
| five:ds_v41f_ce_syntax | blind | 0.1481 | 0.0028 |
| five:ds_v41f_ce_syntax | hint | 0.0999 | 0.0087 |
| five:ds_v41f_ce_syntax | rag | 0.1037 | 0.0088 |
| five:ds_v41f_ce_syntax | rag2 | 0.1089 | 0.0062 |
| five:ds_v41f_ce_syntax | raw | 0.1076 | 0.0029 |
| five:ds_v41f_he_direct | agent | 0.0065 | 0.0005 |
| five:ds_v41f_he_direct | blind | 0.0117 | 0.0004 |
| five:ds_v41f_he_direct | hint | 0.0068 | 0.0002 |
| five:ds_v41f_he_direct | rag | 0.0072 | 0.0008 |
| five:ds_v41f_he_direct | rag2 | 0.0078 | 0.0003 |
| five:ds_v41f_he_direct | raw | 0.0070 | 0.0007 |
| five:ds_v41f_he_syntax | agent | 0.0047 | 0.0001 |
| five:ds_v41f_he_syntax | blind | 0.0062 | 0.0001 |
| five:ds_v41f_he_syntax | hint | 0.0053 | 0.0003 |
| five:ds_v41f_he_syntax | rag | 0.0049 | 0.0001 |
| five:ds_v41f_he_syntax | rag2 | 0.0051 | 0.0005 |
| five:ds_v41f_he_syntax | raw | 0.0052 | 0.0001 |
| five:ds_v41f_or_direct | agent | 0.0074 | 0.0004 |
| five:ds_v41f_or_direct | blind | 0.0168 | 0.0024 |
| five:ds_v41f_or_direct | hint | 0.0075 | 0.0003 |
| five:ds_v41f_or_direct | rag | 0.0088 | 0.0009 |
| five:ds_v41f_or_direct | rag2 | 0.0086 | 0.0007 |
| five:ds_v41f_or_direct | raw | 0.0087 | 0.0011 |
| five:ds_v41f_or_syntax | agent | 0.0055 | 0.0001 |
| five:ds_v41f_or_syntax | blind | 0.0074 | 0.0009 |
| five:ds_v41f_or_syntax | hint | 0.0058 | 0.0003 |
| five:ds_v41f_or_syntax | rag | 0.0059 | 0.0002 |
| five:ds_v41f_or_syntax | rag2 | 0.0059 | 0.0003 |
| five:ds_v41f_or_syntax | raw | 0.0057 | 0.0001 |
| five:glm53f_ce_direct | agent | 0.0762 | 0.0061 |
| five:glm53f_ce_direct | blind | 0.5665 | 0.0915 |
| five:glm53f_ce_direct | hint | 0.0857 | 0.0092 |
| five:glm53f_ce_direct | rag | 0.0873 | 0.0181 |
| five:glm53f_ce_direct | rag2 | 0.1084 | 0.0224 |
| five:glm53f_ce_direct | raw | 0.1148 | 0.0200 |
| five:glm53f_ce_syntax | agent | 0.0877 | 0.0107 |
| five:glm53f_ce_syntax | blind | 0.1981 | 0.0149 |
| five:glm53f_ce_syntax | hint | 0.1007 | 0.0049 |
| five:glm53f_ce_syntax | rag | 0.1042 | 0.0096 |
| five:glm53f_ce_syntax | rag2 | 0.0709 | 0.0000 |
| five:glm53f_ce_syntax | raw | 0.0989 | 0.0089 |
| five:glm53f_he_direct | agent | 0.0041 | 0.0003 |
| five:glm53f_he_direct | blind | 0.0291 | 0.0087 |
| five:glm53f_he_direct | hint | 0.0051 | 0.0004 |
| five:glm53f_he_direct | rag | 0.0073 | 0.0011 |
| five:glm53f_he_direct | rag2 | 0.0052 | 0.0003 |
| five:glm53f_he_direct | raw | 0.0061 | 0.0010 |
| five:glm53f_he_syntax | agent | 0.0029 | 0.0002 |
| five:glm53f_he_syntax | blind | 0.0033 | 0.0004 |
| five:glm53f_he_syntax | hint | 0.0028 | 0.0001 |
| five:glm53f_he_syntax | rag | 0.0028 | 0.0002 |
| five:glm53f_he_syntax | rag2 | 0.0028 | 0.0001 |
| five:glm53f_he_syntax | raw | 0.0029 | 0.0002 |
| five:glm53f_or_direct | agent | 0.0070 | 0.0013 |
| five:glm53f_or_direct | blind | 0.0396 | 0.0028 |
| five:glm53f_or_direct | hint | 0.0075 | 0.0007 |
| five:glm53f_or_direct | rag | 0.0067 | 0.0004 |
| five:glm53f_or_direct | rag2 | 0.0129 | 0.0014 |
| five:glm53f_or_direct | raw | 0.0088 | 0.0031 |
| five:glm53f_or_syntax | agent | 0.0032 | 0.0000 |
| five:glm53f_or_syntax | blind | 0.0041 | 0.0002 |
| five:glm53f_or_syntax | hint | 0.0037 | 0.0001 |
| five:glm53f_or_syntax | rag | 0.0032 | 0.0001 |
| five:glm53f_or_syntax | rag2 | 0.0037 | 0.0005 |
| five:glm53f_or_syntax | raw | 0.0034 | 0.0004 |
| five:gpt6l_ce_direct | agent | 0.0068 | 0.0003 |
| five:gpt6l_ce_direct | blind | 0.0157 | 0.0004 |
| five:gpt6l_ce_direct | hint | 0.0081 | 0.0004 |
| five:gpt6l_ce_direct | rag | 0.0084 | 0.0001 |
| five:gpt6l_ce_direct | rag2 | 0.0100 | 0.0004 |
| five:gpt6l_ce_direct | raw | 0.0082 | 0.0002 |
| five:gpt6l_ce_syntax | agent | 0.0077 | 0.0003 |
| five:gpt6l_ce_syntax | blind | 0.0153 | 0.0005 |
| five:gpt6l_ce_syntax | hint | 0.0085 | 0.0002 |
| five:gpt6l_ce_syntax | rag | 0.0092 | 0.0001 |
| five:gpt6l_ce_syntax | rag2 | 0.0100 | 0.0002 |
| five:gpt6l_ce_syntax | raw | 0.0083 | 0.0003 |
| five:gpt6l_he_direct | agent | 0.0009 | 0.0001 |
| five:gpt6l_he_direct | blind | 0.0022 | 0.0001 |
| five:gpt6l_he_direct | hint | 0.0009 | 0.0000 |
| five:gpt6l_he_direct | rag | 0.0011 | 0.0001 |
| five:gpt6l_he_direct | rag2 | 0.0012 | 0.0001 |
| five:gpt6l_he_direct | raw | 0.0011 | 0.0000 |
| five:gpt6l_he_syntax | agent | 0.0008 | 0.0000 |
| five:gpt6l_he_syntax | blind | 0.0009 | 0.0000 |
| five:gpt6l_he_syntax | hint | 0.0008 | 0.0000 |
| five:gpt6l_he_syntax | rag | 0.0008 | 0.0000 |
| five:gpt6l_he_syntax | rag2 | 0.0009 | 0.0001 |
| five:gpt6l_he_syntax | raw | 0.0007 | 0.0000 |
| five:gpt6l_or_direct | agent | 0.0010 | 0.0000 |
| five:gpt6l_or_direct | blind | 0.0024 | 0.0001 |
| five:gpt6l_or_direct | hint | 0.0010 | 0.0000 |
| five:gpt6l_or_direct | rag | 0.0011 | 0.0001 |
| five:gpt6l_or_direct | rag2 | 0.0012 | 0.0001 |
| five:gpt6l_or_direct | raw | 0.0011 | 0.0001 |
| five:gpt6l_or_syntax | agent | 0.0007 | 0.0000 |
| five:gpt6l_or_syntax | blind | 0.0010 | 0.0000 |
| five:gpt6l_or_syntax | hint | 0.0007 | 0.0000 |
| five:gpt6l_or_syntax | rag | 0.0007 | 0.0000 |
| five:gpt6l_or_syntax | rag2 | 0.0008 | 0.0000 |
| five:gpt6l_or_syntax | raw | 0.0007 | 0.0000 |
| five:haiku55_ce_direct | agent | 0.0115 | 0.0003 |
| five:haiku55_ce_direct | blind | 0.0309 | 0.0023 |
| five:haiku55_ce_direct | hint | 0.0124 | 0.0004 |
| five:haiku55_ce_direct | rag | 0.0139 | 0.0008 |
| five:haiku55_ce_direct | rag2 | 0.0144 | 0.0003 |
| five:haiku55_ce_direct | raw | 0.0129 | 0.0012 |
| five:haiku55_ce_syntax | agent | 0.0131 | 0.0001 |
| five:haiku55_ce_syntax | blind | 0.0212 | 0.0008 |
| five:haiku55_ce_syntax | hint | 0.0143 | 0.0002 |
| five:haiku55_ce_syntax | rag | 0.0156 | 0.0002 |
| five:haiku55_ce_syntax | rag2 | 0.0164 | 0.0001 |
| five:haiku55_ce_syntax | raw | 0.0144 | 0.0002 |
| five:haiku55_he_direct | agent | 0.0007 | 0.0000 |
| five:haiku55_he_direct | blind | 0.0012 | 0.0000 |
| five:haiku55_he_direct | hint | 0.0007 | 0.0000 |
| five:haiku55_he_direct | rag | 0.0007 | 0.0000 |
| five:haiku55_he_direct | rag2 | 0.0008 | 0.0000 |
| five:haiku55_he_direct | raw | 0.0007 | 0.0000 |
| five:haiku55_he_syntax | agent | 0.0010 | 0.0000 |
| five:haiku55_he_syntax | blind | 0.0011 | 0.0000 |
| five:haiku55_he_syntax | hint | 0.0010 | 0.0000 |
| five:haiku55_he_syntax | rag | 0.0010 | 0.0000 |
| five:haiku55_he_syntax | rag2 | 0.0010 | 0.0000 |
| five:haiku55_he_syntax | raw | 0.0010 | 0.0000 |
| five:haiku55_or_direct | agent | 0.0008 | 0.0000 |
| five:haiku55_or_direct | blind | 0.0018 | 0.0002 |
| five:haiku55_or_direct | hint | 0.0008 | 0.0000 |
| five:haiku55_or_direct | rag | 0.0009 | 0.0000 |
| five:haiku55_or_direct | rag2 | 0.0010 | 0.0001 |
| five:haiku55_or_direct | raw | 0.0009 | 0.0001 |
| five:haiku55_or_syntax | agent | 0.0011 | 0.0000 |
| five:haiku55_or_syntax | blind | 0.0015 | 0.0002 |
| five:haiku55_or_syntax | hint | 0.0012 | 0.0000 |
| five:haiku55_or_syntax | rag | 0.0011 | 0.0000 |
| five:haiku55_or_syntax | rag2 | 0.0012 | 0.0000 |
| five:haiku55_or_syntax | raw | 0.0011 | 0.0000 |
| five:kimik31p_ce_direct | agent | 0.2614 | 0.0287 |
| five:kimik31p_ce_direct | blind | 0.6240 | 0.0561 |
| five:kimik31p_ce_direct | hint | 0.3740 | 0.0088 |
| five:kimik31p_ce_direct | rag | 0.3384 | 0.0265 |
| five:kimik31p_ce_direct | rag2 | 0.4061 | 0.0384 |
| five:kimik31p_ce_direct | raw | 0.4161 | 0.0245 |
| five:kimik31p_ce_syntax | agent | 0.2617 | 0.0067 |
| five:kimik31p_ce_syntax | blind | 0.5571 | 0.0273 |
| five:kimik31p_ce_syntax | hint | 0.3636 | 0.0235 |
| five:kimik31p_ce_syntax | rag | 0.3828 | 0.0090 |
| five:kimik31p_ce_syntax | rag2 | 0.4011 | 0.0200 |
| five:kimik31p_ce_syntax | raw | 0.4050 | 0.0435 |
| five:kimik31p_he_direct | agent | 0.0274 | 0.0003 |
| five:kimik31p_he_direct | blind | 0.0451 | 0.0027 |
| five:kimik31p_he_direct | hint | 0.0289 | 0.0012 |
| five:kimik31p_he_direct | rag | 0.0285 | 0.0008 |
| five:kimik31p_he_direct | rag2 | 0.0288 | 0.0005 |
| five:kimik31p_he_direct | raw | 0.0294 | 0.0010 |
| five:kimik31p_he_syntax | agent | 0.0247 | 0.0004 |
| five:kimik31p_he_syntax | blind | 0.0283 | 0.0007 |
| five:kimik31p_he_syntax | hint | 0.0240 | 0.0003 |
| five:kimik31p_he_syntax | rag | 0.0249 | 0.0006 |
| five:kimik31p_he_syntax | rag2 | 0.0255 | 0.0010 |
| five:kimik31p_he_syntax | raw | 0.0247 | 0.0004 |
| five:kimik31p_or_direct | agent | 0.0278 | 0.0008 |
| five:kimik31p_or_direct | blind | 0.0654 | 0.0064 |
| five:kimik31p_or_direct | hint | 0.0273 | 0.0006 |
| five:kimik31p_or_direct | rag | 0.0302 | 0.0007 |
| five:kimik31p_or_direct | rag2 | 0.0280 | 0.0003 |
| five:kimik31p_or_direct | raw | 0.0285 | 0.0001 |
| five:kimik31p_or_syntax | agent | 0.0284 | 0.0031 |
| five:kimik31p_or_syntax | blind | 0.0279 | 0.0008 |
| five:kimik31p_or_syntax | hint | 0.0273 | 0.0007 |
| five:kimik31p_or_syntax | rag | 0.0295 | 0.0034 |
| five:kimik31p_or_syntax | rag2 | 0.0346 | 0.0106 |
| five:kimik31p_or_syntax | raw | 0.0298 | 0.0040 |
| five:mm31f_ce_direct | agent | 0.0295 | 0.0010 |
| five:mm31f_ce_direct | blind | 0.0752 | 0.0015 |
| five:mm31f_ce_direct | hint | 0.0474 | 0.0028 |
| five:mm31f_ce_direct | rag | 0.0532 | 0.0037 |
| five:mm31f_ce_direct | rag2 | 0.0507 | 0.0031 |
| five:mm31f_ce_direct | raw | 0.0471 | 0.0026 |
| five:mm31f_ce_syntax | agent | 0.0250 | 0.0012 |
| five:mm31f_ce_syntax | blind | 0.0640 | 0.0043 |
| five:mm31f_ce_syntax | hint | 0.0429 | 0.0010 |
| five:mm31f_ce_syntax | rag | 0.0449 | 0.0027 |
| five:mm31f_ce_syntax | rag2 | 0.0443 | 0.0013 |
| five:mm31f_ce_syntax | raw | 0.0432 | 0.0001 |
| five:mm31f_he_direct | agent | 0.0033 | 0.0001 |
| five:mm31f_he_direct | blind | 0.0072 | 0.0005 |
| five:mm31f_he_direct | hint | 0.0040 | 0.0004 |
| five:mm31f_he_direct | rag | 0.0038 | 0.0001 |
| five:mm31f_he_direct | rag2 | 0.0039 | 0.0001 |
| five:mm31f_he_direct | raw | 0.0041 | 0.0002 |
| five:mm31f_he_syntax | agent | 0.0028 | 0.0001 |
| five:mm31f_he_syntax | blind | 0.0044 | 0.0003 |
| five:mm31f_he_syntax | hint | 0.0031 | 0.0000 |
| five:mm31f_he_syntax | rag | 0.0032 | 0.0002 |
| five:mm31f_he_syntax | rag2 | 0.0031 | 0.0001 |
| five:mm31f_he_syntax | raw | 0.0033 | 0.0003 |
| five:mm31f_or_direct | agent | 0.0040 | 0.0002 |
| five:mm31f_or_direct | blind | 0.0091 | 0.0019 |
| five:mm31f_or_direct | hint | 0.0048 | 0.0004 |
| five:mm31f_or_direct | rag | 0.0049 | 0.0002 |
| five:mm31f_or_direct | rag2 | 0.0057 | 0.0007 |
| five:mm31f_or_direct | raw | 0.0046 | 0.0004 |
| five:mm31f_or_syntax | agent | 0.0033 | 0.0001 |
| five:mm31f_or_syntax | blind | 0.0050 | 0.0004 |
| five:mm31f_or_syntax | hint | 0.0044 | 0.0002 |
| five:mm31f_or_syntax | rag | 0.0040 | 0.0004 |
| five:mm31f_or_syntax | rag2 | 0.0043 | 0.0001 |
| five:mm31f_or_syntax | raw | 0.0044 | 0.0000 |
| five:u2f_ce_direct | agent | 0.0198 | 0.0007 |
| five:u2f_ce_direct | blind | 0.0746 | 0.0099 |
| five:u2f_ce_direct | hint | 0.0270 | 0.0038 |
| five:u2f_ce_direct | rag | 0.0317 | 0.0014 |
| five:u2f_ce_direct | rag2 | 0.0313 | 0.0042 |
| five:u2f_ce_direct | raw | 0.0283 | 0.0056 |
| five:u2f_ce_syntax | agent | 0.0209 | 0.0006 |
| five:u2f_ce_syntax | blind | 0.0389 | 0.0025 |
| five:u2f_ce_syntax | hint | 0.0288 | 0.0034 |
| five:u2f_ce_syntax | rag | 0.0304 | 0.0055 |
| five:u2f_ce_syntax | rag2 | 0.0339 | 0.0019 |
| five:u2f_ce_syntax | raw | 0.0293 | 0.0023 |
| five:u2f_he_direct | agent | 0.0019 | 0.0001 |
| five:u2f_he_direct | blind | 0.0047 | 0.0004 |
| five:u2f_he_direct | hint | 0.0023 | 0.0003 |
| five:u2f_he_direct | rag | 0.0026 | 0.0004 |
| five:u2f_he_direct | rag2 | 0.0027 | 0.0002 |
| five:u2f_he_direct | raw | 0.0025 | 0.0001 |
| five:u2f_he_syntax | agent | 0.0017 | 0.0000 |
| five:u2f_he_syntax | blind | 0.0022 | 0.0001 |
| five:u2f_he_syntax | hint | 0.0018 | 0.0000 |
| five:u2f_he_syntax | rag | 0.0020 | 0.0002 |
| five:u2f_he_syntax | rag2 | 0.0021 | 0.0003 |
| five:u2f_he_syntax | raw | 0.0019 | 0.0002 |
| five:u2f_or_direct | agent | 0.0018 | 0.0002 |
| five:u2f_or_direct | blind | 0.0068 | 0.0009 |
| five:u2f_or_direct | hint | 0.0023 | 0.0001 |
| five:u2f_or_direct | rag | 0.0020 | 0.0001 |
| five:u2f_or_direct | rag2 | 0.0020 | 0.0001 |
| five:u2f_or_direct | raw | 0.0019 | 0.0003 |
| five:u2f_or_syntax | agent | 0.0015 | 0.0001 |
| five:u2f_or_syntax | blind | 0.0020 | 0.0005 |
| five:u2f_or_syntax | hint | 0.0017 | 0.0001 |
| five:u2f_or_syntax | rag | 0.0018 | 0.0004 |
| five:u2f_or_syntax | rag2 | 0.0019 | 0.0003 |
| five:u2f_or_syntax | raw | 0.0018 | 0.0000 |
| main:doubao21l_ce_direct | agent15 | 0.0497 | 0.0042 |
| main:doubao21l_ce_direct | rag15 | 0.0773 | 0.0054 |
| main:doubao21l_ce_direct | raw15 | 0.0832 | 0.0051 |
| main:ds_v41f_ce_direct | agent15 | 0.1072 | 0.0056 |
| main:ds_v41f_ce_direct | rag15 | 0.2922 | 0.0819 |
| main:ds_v41f_ce_direct | raw15 | 0.2463 | 0.0358 |
| main:gpt6l_ce_direct | agent15 | 0.0157 | 0.0012 |
| main:gpt6l_ce_direct | rag15 | 0.0215 | 0.0004 |
| main:gpt6l_ce_direct | raw15 | 0.0165 | 0.0010 |
