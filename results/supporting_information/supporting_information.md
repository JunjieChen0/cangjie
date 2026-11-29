# Supporting Information

The accompanying file index identifies the archived source for each table. Tables S1–S16 retain the initial-study numbering; Tables S17–S29 cover the expanded analyses, audits, run deviations, revision experiments, held-out test, and post hoc analyses. Machine-readable analysis outputs accompany this document.

Feedback arms: `blind` = told only that the program failed; `raw` = raw compiler / test output; `hint` = raw output plus rule-based repair hints; `rag` = raw output plus documentation snippets retrieved with the error text (BM25); a `(compile-only)` label means that tests are not run during repair. Initial prompts: `direct` = task only; `syntax` = task plus a Cangjie syntax reference. R0 = pass rate of the shared initial generation; R5 / R10 = pass rate after at most 5 / 10 repair rounds. Pass rates are percentages.

## Table S1. Main controlled study: pass rates and cost per configuration

HumanEval-Cangjie (164 problems) and ClassEval-Cangjie (84 problems). All listed costs are USD list-price equivalents; see Table S15 for rates and limitations.

| Model | Benchmark | Prompt | Feedback | Reps | R0 | R5 mean ± SD | Mean pass rate per round (R0→R5) | USD per pass (repair only) | USD per solved problem (incl. R0) |
|---|---|---|---|---|---|---|---|---|---|
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | direct | blind | 3 | 1.19 | 1.59 ± 0.69 | 1.2 → 1.2 → 1.2 → 1.2 → 1.2 → 1.6 | 0.2548 | 0.3398 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | direct | hint | 3 | 1.19 | 10.31 ± 0.69 | 1.2 → 2.8 → 6.0 → 7.9 → 8.7 → 10.3 | 0.0347 | 0.0478 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | direct | rag | 3 | 1.19 | 17.07 ± 0.69 | 1.2 → 4.8 → 9.1 → 11.5 → 13.5 → 17.1 | 0.0211 | 0.0291 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | direct | raw | 3 | 1.19 | 8.33 ± 1.19 | 1.2 → 2.8 → 6.7 → 7.1 → 7.9 → 8.3 | 0.0412 | 0.0574 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | syntax | hint | 3 | 4.76 | 28.57 ± 2.38 | 4.8 → 11.9 → 20.2 → 24.6 → 27.0 → 28.6 | 0.0147 | 0.0201 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | syntax | rag | 3 | 4.76 | 35.31 ± 1.37 | 4.8 → 11.5 → 20.2 → 29.4 → 32.1 → 35.3 | 0.0120 | 0.0164 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | syntax | raw | 3 | 4.76 | 27.38 ± 3.15 | 4.8 → 12.7 → 18.3 → 23.8 → 25.4 → 27.4 | 0.0148 | 0.0204 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | blind | 3 | 10.98 | 14.02 ± 1.61 | 11.0 → 11.6 → 12.2 → 12.8 → 13.4 → 14.0 | 0.0166 | 0.0218 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | hint | 3 | 10.98 | 51.63 ± 1.86 | 11.0 → 19.3 → 31.9 → 38.0 → 44.7 → 51.6 | 0.0029 | 0.0043 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | hint (compile-only) | 3 | 10.98 | 47.97 ± 2.14 | 11.0 → 18.9 → 31.3 → 36.0 → 42.3 → 48.0 | 0.0025 | 0.0040 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | rag | 3 | 10.98 | 49.59 ± 1.86 | 11.0 → 16.9 → 25.6 → 36.0 → 42.7 → 49.6 | 0.0036 | 0.0051 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | rag (compile-only) | 3 | 10.98 | 45.93 ± 1.27 | 11.0 → 17.1 → 24.8 → 33.3 → 40.0 → 45.9 | 0.0032 | 0.0048 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | raw | 3 | 10.98 | 35.77 ± 1.76 | 11.0 → 14.8 → 22.1 → 26.2 → 32.1 → 35.8 | 0.0047 | 0.0067 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | raw (compile-only) | 3 | 10.98 | 33.54 ± 1.22 | 11.0 → 15.7 → 21.1 → 24.4 → 29.1 → 33.5 | 0.0043 | 0.0065 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | syntax | blind | 3 | 48.78 | 66.66 ± 0.35 | 48.8 → 57.5 → 62.2 → 64.8 → 65.8 → 66.7 | 0.0021 | 0.0035 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | syntax | hint | 3 | 48.78 | 83.74 ± 1.86 | 48.8 → 63.8 → 74.8 → 78.9 → 82.1 → 83.7 | 0.0010 | 0.0021 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | syntax | rag | 3 | 48.78 | 88.01 ± 1.26 | 48.8 → 67.3 → 75.8 → 81.9 → 85.6 → 88.0 | 0.0009 | 0.0020 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | syntax | raw | 3 | 48.78 | 82.52 ± 0.70 | 48.8 → 63.6 → 72.4 → 77.2 → 79.9 → 82.5 | 0.0010 | 0.0021 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | direct | blind | 3 | 25.00 | 42.86 ± 2.38 | 25.0 → 32.9 → 37.3 → 40.1 → 42.5 → 42.9 | 0.1480 | 0.1863 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | direct | hint | 3 | 25.00 | 69.45 ± 2.99 | 25.0 → 52.0 → 60.7 → 65.1 → 65.9 → 69.5 | 0.0775 | 0.1011 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | direct | rag | 3 | 25.00 | 72.22 ± 2.48 | 25.0 → 53.2 → 62.7 → 66.3 → 70.6 → 72.2 | 0.0721 | 0.0949 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | direct | raw | 3 | 25.00 | 68.26 ± 1.82 | 25.0 → 51.2 → 62.7 → 64.7 → 66.7 → 68.3 | 0.0834 | 0.1074 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | blind | 3 | 75.00 | 96.75 ± 0.70 | 75.0 → 86.8 → 92.3 → 94.3 → 95.3 → 96.8 | 0.0065 | 0.0117 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | hint | 3 | 75.00 | 99.80 ± 0.35 | 75.0 → 95.9 → 97.8 → 99.0 → 99.6 → 99.8 | 0.0017 | 0.0068 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | hint (compile-only) | 3 | 75.00 | 94.71 ± 1.27 | 75.0 → 92.7 → 94.1 → 94.3 → 94.7 → 94.7 | 0.0009 | 0.0063 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | rag | 3 | 75.00 | 99.80 ± 0.35 | 75.0 → 96.1 → 98.4 → 98.6 → 99.4 → 99.8 | 0.0022 | 0.0072 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | rag (compile-only) | 3 | 75.00 | 94.51 ± 0.61 | 75.0 → 91.5 → 93.9 → 94.3 → 94.3 → 94.5 | 0.0011 | 0.0064 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | raw | 3 | 75.00 | 99.80 ± 0.35 | 75.0 → 95.1 → 97.2 → 98.8 → 99.0 → 99.8 | 0.0020 | 0.0070 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | raw (compile-only) | 3 | 75.00 | 94.71 ± 0.35 | 75.0 → 91.7 → 93.3 → 94.1 → 94.3 → 94.7 | 0.0012 | 0.0065 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | syntax | blind | 3 | 89.63 | 98.37 ± 0.35 | 89.6 → 94.3 → 96.8 → 97.2 → 97.8 → 98.4 | 0.0023 | 0.0062 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | syntax | hint | 3 | 89.02 | 100.00 ± 0.00 | 89.0 → 97.0 → 98.4 → 99.0 → 99.6 → 100.0 | 0.0014 | 0.0053 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | syntax | rag | 3 | 89.02 | 100.00 ± 0.00 | 89.4 → 98.2 → 99.4 → 99.4 → 100.0 → 100.0 | 0.0010 | 0.0049 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | syntax | raw | 3 | 89.63 | 100.00 ± 0.00 | 89.6 → 97.2 → 98.2 → 99.6 → 99.6 → 100.0 | 0.0014 | 0.0052 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | direct | hint | 1 | 35.71 | 78.57 ± 0.00 | 35.7 → 65.5 → 72.6 → 77.4 → 78.6 → 78.6 | 0.1371 | 0.2264 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | direct | raw | 1 | 35.71 | 82.14 ± 0.00 | 35.7 → 65.5 → 76.2 → 78.6 → 79.8 → 82.1 | 0.0920 | 0.1774 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | direct | hint | 3 | 77.44 | 99.80 ± 0.35 | 77.6 → 97.8 → 99.6 → 99.8 → 99.8 → 99.8 | 0.0054 | 0.0262 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | direct | raw | 3 | 77.44 | 99.19 ± 0.35 | 77.6 → 96.1 → 99.2 → 99.2 → 99.2 → 99.2 | 0.0058 | 0.0267 |

## Table S2. Main controlled study: all 33 pairwise comparisons

Difference = A − B in percentage points, computed on per-problem means over repetitions; 95% CI from a per-problem bootstrap; p from a per-problem sign-flip permutation test; p (Holm) is corrected over all 33 comparisons in this table (the pre-specified family). McNemar p values per repetition are uncorrected and given for robustness only.

| Model | Benchmark | Prompt | A vs B | Problems | Discordant | Diff. [95% CI] | p | p (Holm) | McNemar p per repetition |
|---|---|---|---|---|---|---|---|---|---|
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | direct | hint vs raw | 84 | 8 | +1.98 [-0.40, +4.76] | 0.2332 | 1.0000 | 1.0000, 1.0000, 0.2500 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | direct | rag vs raw | 84 | 15 | +8.73 [+3.97, +14.29] | 0.0002 | 0.0052 | 0.0703, 0.0215, 0.0078 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | direct | rag vs hint | 84 | 15 | +6.75 [+1.98, +12.30] | 0.0131 | 0.2620 | 0.0625, 0.0391, 0.2266 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | direct | raw vs blind | 84 | 8 | +6.75 [+2.38, +11.90] | 0.0076 | 0.1596 | 0.0312, 0.0312, 0.0625 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | syntax | hint vs raw | 84 | 9 | +1.19 [-1.59, +4.37] | 0.6092 | 1.0000 | 1.0000, 0.7266, 0.2188 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | syntax | rag vs raw | 84 | 17 | +7.94 [+3.57, +13.10] | 0.0011 | 0.0275 | 0.0215, 0.1797, 0.0391 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | syntax | rag vs hint | 84 | 14 | +6.75 [+2.38, +11.90] | 0.0056 | 0.1288 | 0.0391, 0.0391, 0.4531 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | hint vs raw | 164 | 59 | +15.85 [+11.59, +20.12] | <0.0001 | 0.0033 | <0.0001, 0.0008, <0.0001 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | rag vs raw | 164 | 60 | +13.82 [+9.35, +18.50] | <0.0001 | 0.0033 | 0.0003, 0.0003, <0.0001 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | rag vs hint | 164 | 68 | -2.03 [-7.11, +3.05] | 0.4850 | 1.0000 | 0.4408, 0.8679, 0.4408 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | raw vs blind | 164 | 61 | +21.75 [+16.46, +27.24] | <0.0001 | 0.0033 | <0.0001, <0.0001, <0.0001 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | hint (compile-only) vs raw (compile-only) | 164 | 49 | +14.43 [+10.16, +18.90] | <0.0001 | 0.0033 | <0.0001, 0.0003, <0.0001 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | rag (compile-only) vs raw (compile-only) | 164 | 55 | +12.40 [+7.93, +16.87] | <0.0001 | 0.0033 | 0.0002, 0.0009, 0.0003 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | syntax | hint vs raw | 164 | 14 | +1.22 [-0.41, +3.05] | 0.2661 | 1.0000 | 0.7744, 0.2188, 0.1250 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | syntax | rag vs raw | 164 | 25 | +5.49 [+1.83, +9.55] | 0.0061 | 0.1342 | 0.1796, 0.0042, 0.0636 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | syntax | rag vs hint | 164 | 26 | +4.27 [+1.02, +7.72] | 0.0193 | 0.3667 | 0.0768, 0.0963, 0.3018 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | syntax | raw vs blind | 164 | 40 | +15.85 [+10.98, +21.14] | <0.0001 | 0.0033 | <0.0001, <0.0001, <0.0001 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | direct | hint vs raw | 84 | 10 | +1.19 [-1.98, +4.76] | 0.6557 | 1.0000 | 0.6250, 0.3877, 0.4531 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | direct | rag vs raw | 84 | 12 | +3.97 [+0.40, +7.94] | 0.0759 | 1.0000 | 0.2891, 0.7539, 0.3438 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | direct | rag vs hint | 84 | 10 | +2.78 [-1.19, +7.14] | 0.2630 | 1.0000 | 0.7266, 0.7539, 0.0156 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | direct | raw vs blind | 84 | 37 | +25.40 [+17.86, +32.94] | <0.0001 | 0.0033 | <0.0001, <0.0001, <0.0001 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | hint vs raw | 164 | 2 | +0.00 [-0.61, +0.61] | 1.0000 | 1.0000 | 1.0000, 1.0000, 1.0000 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | rag vs raw | 164 | 2 | +0.00 [-0.61, +0.61] | 1.0000 | 1.0000 | 1.0000, 1.0000, 1.0000 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | rag vs hint | 164 | 2 | +0.00 [-0.61, +0.61] | 1.0000 | 1.0000 | 1.0000, 1.0000, 1.0000 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | raw vs blind | 164 | 9 | +3.05 [+1.22, +5.28] | 0.0046 | 0.1104 | 0.2500, 0.0312, 0.0312 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | hint (compile-only) vs raw (compile-only) | 164 | 3 | -0.00 [-0.81, +1.02] | 1.0000 | 1.0000 | 0.5000, 0.5000, 1.0000 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | rag (compile-only) vs raw (compile-only) | 164 | 1 | -0.20 [-0.61, +0.00] | 1.0000 | 1.0000 | 1.0000, 1.0000, 1.0000 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | syntax | hint vs raw | 164 | 0 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000, 1.0000, 1.0000 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | syntax | rag vs raw | 164 | 0 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000, 1.0000, 1.0000 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | syntax | rag vs hint | 164 | 0 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000, 1.0000, 1.0000 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | syntax | raw vs blind | 164 | 4 | +1.63 [+0.20, +3.46] | 0.1211 | 1.0000 | 0.2500, 0.2500, 0.5000 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | direct | hint vs raw | 84 | 3 | -3.57 [-8.33, +0.00] | 0.2515 | 1.0000 | 0.2500 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | direct | hint vs raw | 164 | 2 | +0.61 [+0.00, +1.63] | 0.5069 | 1.0000 | 1.0000, 1.0000, 1.0000 |

## Table S3. Main controlled study: sensitivity analysis excluding unstable and timed-out problems

Same comparisons after removing problems whose reference solution is judged inconsistently across repeated runs, and problems on which either arm hit an API timeout.

| Model | Benchmark | Prompt | A vs B | Problems | Discordant | Diff. [95% CI] | p | p (Holm) | McNemar p per repetition |
|---|---|---|---|---|---|---|---|---|---|
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | direct | hint vs raw | 83 | 8 | +2.01 [-0.40, +4.82] | 0.2384 | 1.0000 | 1.0000, 1.0000, 0.2500 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | direct | rag vs raw | 83 | 15 | +8.84 [+4.02, +14.46] | 0.0008 | 0.0208 | 0.0703, 0.0215, 0.0078 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | direct | rag vs hint | 83 | 15 | +6.83 [+2.01, +12.45] | 0.0130 | 0.2600 | 0.0625, 0.0391, 0.2266 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | direct | raw vs blind | 83 | 8 | +6.83 [+2.41, +12.45] | 0.0073 | 0.1540 | 0.0312, 0.0312, 0.0625 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | syntax | hint vs raw | 83 | 9 | +1.20 [-1.61, +4.42] | 0.6094 | 1.0000 | 1.0000, 0.7266, 0.2188 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | syntax | rag vs raw | 83 | 17 | +8.03 [+3.61, +13.25] | 0.0011 | 0.0275 | 0.0215, 0.1797, 0.0391 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | syntax | rag vs hint | 83 | 14 | +6.83 [+2.41, +12.05] | 0.0070 | 0.1540 | 0.0391, 0.0391, 0.4531 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | hint vs raw | 163 | 58 | +15.75 [+11.66, +20.04] | <0.0001 | 0.0033 | <0.0001, 0.0008, <0.0001 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | rag vs raw | 163 | 59 | +13.70 [+9.20, +18.40] | <0.0001 | 0.0033 | 0.0003, 0.0003, <0.0001 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | rag vs hint | 163 | 68 | -2.04 [-7.16, +3.07] | 0.4821 | 1.0000 | 0.4408, 0.8679, 0.4408 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | raw vs blind | 163 | 61 | +21.88 [+16.56, +27.61] | <0.0001 | 0.0033 | <0.0001, <0.0001, <0.0001 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | hint (compile-only) vs raw (compile-only) | 163 | 49 | +14.52 [+10.22, +19.22] | <0.0001 | 0.0033 | <0.0001, 0.0003, <0.0001 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | rag (compile-only) vs raw (compile-only) | 163 | 54 | +11.86 [+7.57, +16.36] | <0.0001 | 0.0033 | 0.0002, 0.0009, 0.0003 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | syntax | hint vs raw | 163 | 14 | +1.23 [-0.41, +3.07] | 0.2717 | 1.0000 | 0.7744, 0.2188, 0.1250 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | syntax | rag vs raw | 163 | 25 | +5.52 [+1.84, +9.41] | 0.0059 | 0.1357 | 0.1796, 0.0042, 0.0636 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | syntax | rag vs hint | 163 | 26 | +4.29 [+0.82, +7.77] | 0.0198 | 0.3762 | 0.0768, 0.0963, 0.3018 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | syntax | raw vs blind | 163 | 39 | +15.34 [+10.63, +20.45] | <0.0001 | 0.0033 | <0.0001, <0.0001, <0.0001 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | direct | hint vs raw | 83 | 9 | +1.61 [-1.61, +4.82] | 0.4924 | 1.0000 | 0.6250, 0.3877, 0.4531 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | direct | rag vs raw | 83 | 11 | +4.42 [+0.80, +8.84] | 0.0384 | 0.6911 | 0.2891, 0.7539, 0.3438 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | direct | rag vs hint | 83 | 10 | +2.81 [-0.80, +7.23] | 0.2603 | 1.0000 | 0.7266, 0.7539, 0.0156 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | direct | raw vs blind | 83 | 36 | +24.90 [+17.67, +32.93] | <0.0001 | 0.0033 | <0.0001, <0.0001, <0.0001 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | hint vs raw | 163 | 2 | +0.00 [-0.61, +0.61] | 1.0000 | 1.0000 | 1.0000, 1.0000, 1.0000 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | rag vs raw | 163 | 2 | +0.00 [-0.61, +0.61] | 1.0000 | 1.0000 | 1.0000, 1.0000, 1.0000 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | rag vs hint | 163 | 2 | +0.00 [-0.61, +0.61] | 1.0000 | 1.0000 | 1.0000, 1.0000, 1.0000 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | raw vs blind | 163 | 9 | +3.07 [+1.23, +5.32] | 0.0045 | 0.1080 | 0.2500, 0.0312, 0.0312 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | hint (compile-only) vs raw (compile-only) | 163 | 3 | -0.00 [-0.82, +1.02] | 1.0000 | 1.0000 | 0.5000, 0.5000, 1.0000 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | rag (compile-only) vs raw (compile-only) | 163 | 1 | -0.20 [-0.61, +0.00] | 1.0000 | 1.0000 | 1.0000, 1.0000, 1.0000 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | syntax | hint vs raw | 163 | 0 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000, 1.0000, 1.0000 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | syntax | rag vs raw | 163 | 0 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000, 1.0000, 1.0000 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | syntax | rag vs hint | 163 | 0 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000, 1.0000, 1.0000 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | syntax | raw vs blind | 163 | 4 | +1.64 [+0.20, +3.48] | 0.1254 | 1.0000 | 0.2500, 0.2500, 0.5000 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | direct | hint vs raw | 71 | 2 | -2.82 [-7.04, +0.00] | 0.5025 | 1.0000 | 0.2500 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | direct | hint vs raw | 161 | 0 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000, 1.0000, 1.0000 |

## Table S4. Main controlled study: alternative Holm families (post hoc, not the main analysis)

Variant A drops comparisons with no discordant problem (they cannot reach significance); variant B corrects separately within each comparison type (hint vs raw, rag vs raw, rag vs hint, raw vs blind; compile-only arms merged into their type).

| Model | Benchmark | Prompt | A vs B | p (Holm, main family) | Variant A: informative comparisons only | Variant B: per comparison type |
|---|---|---|---|---|---|---|
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | direct | hint vs raw | 1.0000 | 1.0000 | 1.0000 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | direct | rag vs raw | 0.0052 | 0.0046 | 0.0014 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | direct | rag vs hint | 0.2620 | 0.2227 | 0.0786 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | direct | raw vs blind | 0.1596 | 0.1368 | 0.0152 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | syntax | hint vs raw | 1.0000 | 1.0000 | 1.0000 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | syntax | rag vs raw | 0.0275 | 0.0242 | 0.0066 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | syntax | rag vs hint | 0.1288 | 0.1120 | 0.0392 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | hint vs raw | 0.0033 | 0.0030 | 0.0011 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | rag vs raw | 0.0033 | 0.0030 | 0.0009 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | rag vs hint | 1.0000 | 1.0000 | 1.0000 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | raw vs blind | 0.0033 | 0.0030 | 0.0006 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | hint (compile-only) vs raw (compile-only) | 0.0033 | 0.0030 | 0.0011 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | rag (compile-only) vs raw (compile-only) | 0.0033 | 0.0030 | 0.0009 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | syntax | hint vs raw | 1.0000 | 1.0000 | 1.0000 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | syntax | rag vs raw | 0.1342 | 0.1159 | 0.0305 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | syntax | rag vs hint | 0.3667 | 0.3088 | 0.0965 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | syntax | raw vs blind | 0.0033 | 0.0030 | 0.0006 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | direct | hint vs raw | 1.0000 | 1.0000 | 1.0000 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | direct | rag vs raw | 1.0000 | 1.0000 | 0.3036 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | direct | rag vs hint | 1.0000 | 1.0000 | 1.0000 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | direct | raw vs blind | 0.0033 | 0.0030 | 0.0006 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | hint vs raw | 1.0000 | 1.0000 | 1.0000 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | rag vs raw | 1.0000 | 1.0000 | 1.0000 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | rag vs hint | 1.0000 | 1.0000 | 1.0000 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | raw vs blind | 0.1104 | 0.0966 | 0.0138 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | hint (compile-only) vs raw (compile-only) | 1.0000 | 1.0000 | 1.0000 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | rag (compile-only) vs raw (compile-only) | 1.0000 | 1.0000 | 1.0000 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | syntax | hint vs raw | 1.0000 | excluded (no discordant problem) | 1.0000 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | syntax | rag vs raw | 1.0000 | excluded (no discordant problem) | 1.0000 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | syntax | rag vs hint | 1.0000 | excluded (no discordant problem) | 1.0000 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | syntax | raw vs blind | 1.0000 | 1.0000 | 0.1211 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | direct | hint vs raw | 1.0000 | 1.0000 | 1.0000 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | direct | hint vs raw | 1.0000 | 1.0000 | 1.0000 |

## Table S5. Original-30: pass rates and cost per configuration

Original-30: 30 new hand-written function-level problems (contamination control). All listed costs are USD list-price equivalents; see Table S15 for rates and limitations.

| Model | Benchmark | Prompt | Feedback | Reps | R0 | R5 mean ± SD | Mean pass rate per round (R0→R5) | USD per pass (repair only) | USD per solved problem (incl. R0) |
|---|---|---|---|---|---|---|---|---|---|
| Doubao-Seed-2.0-mini | Original-30 | direct | blind | 3 | 0.00 | 4.44 ± 1.93 | 0.0 → 0.0 → 1.1 → 4.4 → 4.4 → 4.4 | 0.0627 | 0.0848 |
| Doubao-Seed-2.0-mini | Original-30 | direct | hint | 3 | 0.00 | 44.44 ± 7.70 | 0.0 → 10.0 → 21.1 → 33.3 → 37.8 → 44.4 | 0.0041 | 0.0064 |
| Doubao-Seed-2.0-mini | Original-30 | direct | rag | 3 | 0.00 | 41.11 ± 7.70 | 0.0 → 10.0 → 17.8 → 26.7 → 33.3 → 41.1 | 0.0050 | 0.0074 |
| Doubao-Seed-2.0-mini | Original-30 | direct | raw | 3 | 0.00 | 27.78 ± 5.09 | 0.0 → 8.9 → 17.8 → 18.9 → 22.2 → 27.8 | 0.0069 | 0.0105 |
| Doubao-Seed-2.0-mini | Original-30 | syntax | blind | 3 | 46.67 | 51.11 ± 5.09 | 46.7 → 47.8 → 48.9 → 48.9 → 50.0 → 51.1 | 0.0039 | 0.0060 |
| Doubao-Seed-2.0-mini | Original-30 | syntax | hint | 3 | 46.67 | 90.00 ± 3.33 | 46.7 → 58.9 → 72.2 → 78.9 → 86.7 → 90.0 | 0.0011 | 0.0023 |
| Doubao-Seed-2.0-mini | Original-30 | syntax | rag | 3 | 46.67 | 87.78 ± 1.92 | 46.7 → 62.2 → 74.4 → 82.2 → 84.4 → 87.8 | 0.0012 | 0.0024 |
| Doubao-Seed-2.0-mini | Original-30 | syntax | raw | 3 | 46.67 | 82.22 ± 6.94 | 46.7 → 56.7 → 70.0 → 78.9 → 81.1 → 82.2 | 0.0013 | 0.0026 |
| DeepSeek-V4.1-Flash | Original-30 | direct | blind | 3 | 53.33 | 93.33 ± 0.00 | 53.3 → 74.4 → 90.0 → 93.3 → 93.3 → 93.3 | 0.0100 | 0.0168 |
| DeepSeek-V4.1-Flash | Original-30 | direct | hint | 3 | 53.33 | 100.00 ± 0.00 | 53.3 → 95.6 → 97.8 → 98.9 → 100.0 → 100.0 | 0.0011 | 0.0075 |
| DeepSeek-V4.1-Flash | Original-30 | direct | rag | 3 | 53.33 | 100.00 ± 0.00 | 53.3 → 91.1 → 96.7 → 98.9 → 100.0 → 100.0 | 0.0024 | 0.0088 |
| DeepSeek-V4.1-Flash | Original-30 | direct | raw | 3 | 53.33 | 98.89 ± 1.92 | 53.3 → 94.4 → 97.8 → 97.8 → 98.9 → 98.9 | 0.0023 | 0.0087 |
| DeepSeek-V4.1-Flash | Original-30 | syntax | blind | 3 | 90.00 | 100.00 ± 0.00 | 90.0 → 97.8 → 97.8 → 97.8 → 98.9 → 100.0 | 0.0024 | 0.0074 |
| DeepSeek-V4.1-Flash | Original-30 | syntax | hint | 3 | 90.00 | 100.00 ± 0.00 | 90.0 → 100.0 → 100.0 → 100.0 → 100.0 → 100.0 | 0.0007 | 0.0058 |
| DeepSeek-V4.1-Flash | Original-30 | syntax | rag | 3 | 90.00 | 100.00 ± 0.00 | 90.0 → 98.9 → 98.9 → 100.0 → 100.0 → 100.0 | 0.0009 | 0.0059 |
| DeepSeek-V4.1-Flash | Original-30 | syntax | raw | 3 | 90.00 | 100.00 ± 0.00 | 90.0 → 100.0 → 100.0 → 100.0 → 100.0 → 100.0 | 0.0007 | 0.0057 |
| Kimi-K3.1-Pro | Original-30 | direct | hint | 3 | 70.00 | 98.89 ± 1.92 | 70.0 → 90.0 → 96.7 → 97.8 → 98.9 → 98.9 | 0.0118 | 0.0336 |
| Kimi-K3.1-Pro | Original-30 | direct | raw | 3 | 70.00 | 100.00 ± 0.00 | 70.0 → 88.9 → 98.9 → 100.0 → 100.0 → 100.0 | 0.0114 | 0.0330 |

## Table S6. Original-30: all 17 pairwise comparisons

Difference = A − B in percentage points, computed on per-problem means over repetitions; 95% CI from a per-problem bootstrap; p from a per-problem sign-flip permutation test; p (Holm) is corrected over all 17 comparisons in this table (the pre-specified family). McNemar p values per repetition are uncorrected and given for robustness only.

| Model | Benchmark | Prompt | A vs B | Problems | Discordant | Diff. [95% CI] | p | p (Holm) | McNemar p per repetition |
|---|---|---|---|---|---|---|---|---|---|
| Doubao-Seed-2.0-mini | Original-30 | direct | hint vs raw | 30 | 10 | +16.67 [+7.78, +26.67] | 0.0012 | 0.0192 | 0.7266, 0.1250, 0.0039 |
| Doubao-Seed-2.0-mini | Original-30 | direct | rag vs raw | 30 | 10 | +13.33 [+3.33, +25.56] | 0.0484 | 0.6775 | 1.0000, 0.2500, 0.0078 |
| Doubao-Seed-2.0-mini | Original-30 | direct | rag vs hint | 30 | 11 | -3.33 [-13.33, +7.78] | 0.7057 | 1.0000 | 1.0000, 1.0000, 1.0000 |
| Doubao-Seed-2.0-mini | Original-30 | direct | raw vs blind | 30 | 11 | +23.33 [+10.00, +37.78] | 0.0038 | 0.0570 | 0.0117, 0.0156, 0.1250 |
| Doubao-Seed-2.0-mini | Original-30 | syntax | hint vs raw | 30 | 7 | +7.78 [+1.11, +15.56] | 0.0930 | 1.0000 | 0.3750, 0.1250, 1.0000 |
| Doubao-Seed-2.0-mini | Original-30 | syntax | rag vs raw | 30 | 6 | +5.56 [-2.22, +15.56] | 0.3711 | 1.0000 | 0.2500, 0.6250, 1.0000 |
| Doubao-Seed-2.0-mini | Original-30 | syntax | rag vs hint | 30 | 6 | -2.22 [-12.22, +7.78] | 0.8093 | 1.0000 | 1.0000, 0.6250, 1.0000 |
| Doubao-Seed-2.0-mini | Original-30 | syntax | raw vs blind | 30 | 13 | +31.11 [+17.78, +45.56] | 0.0006 | 0.0102 | 0.0078, 0.0156, 0.0002 |
| DeepSeek-V4.1-Flash | Original-30 | direct | hint vs raw | 30 | 1 | +1.11 [+0.00, +3.33] | 1.0000 | 1.0000 | 1.0000, 1.0000, 1.0000 |
| DeepSeek-V4.1-Flash | Original-30 | direct | rag vs raw | 30 | 1 | +1.11 [+0.00, +3.33] | 1.0000 | 1.0000 | 1.0000, 1.0000, 1.0000 |
| DeepSeek-V4.1-Flash | Original-30 | direct | rag vs hint | 30 | 0 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000, 1.0000, 1.0000 |
| DeepSeek-V4.1-Flash | Original-30 | direct | raw vs blind | 30 | 2 | +5.56 [+0.00, +14.44] | 0.4991 | 1.0000 | 1.0000, 0.5000, 0.5000 |
| DeepSeek-V4.1-Flash | Original-30 | syntax | hint vs raw | 30 | 0 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000, 1.0000, 1.0000 |
| DeepSeek-V4.1-Flash | Original-30 | syntax | rag vs raw | 30 | 0 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000, 1.0000, 1.0000 |
| DeepSeek-V4.1-Flash | Original-30 | syntax | rag vs hint | 30 | 0 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000, 1.0000, 1.0000 |
| DeepSeek-V4.1-Flash | Original-30 | syntax | raw vs blind | 30 | 0 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000, 1.0000, 1.0000 |
| Kimi-K3.1-Pro | Original-30 | direct | hint vs raw | 30 | 1 | -1.11 [-3.33, +0.00] | 1.0000 | 1.0000 | 1.0000, 1.0000, 1.0000 |

## Table S7. Original-30: sensitivity analysis excluding unstable and timed-out problems

Same comparisons after removing problems whose reference solution is judged inconsistently across repeated runs, and problems on which either arm hit an API timeout.

| Model | Benchmark | Prompt | A vs B | Problems | Discordant | Diff. [95% CI] | p | p (Holm) | McNemar p per repetition |
|---|---|---|---|---|---|---|---|---|---|
| Doubao-Seed-2.0-mini | Original-30 | direct | hint vs raw | 30 | 10 | +16.67 [+7.78, +26.67] | 0.0012 | 0.0192 | 0.7266, 0.1250, 0.0039 |
| Doubao-Seed-2.0-mini | Original-30 | direct | rag vs raw | 30 | 10 | +13.33 [+3.33, +25.56] | 0.0484 | 0.6775 | 1.0000, 0.2500, 0.0078 |
| Doubao-Seed-2.0-mini | Original-30 | direct | rag vs hint | 30 | 11 | -3.33 [-13.33, +7.78] | 0.7057 | 1.0000 | 1.0000, 1.0000, 1.0000 |
| Doubao-Seed-2.0-mini | Original-30 | direct | raw vs blind | 30 | 11 | +23.33 [+10.00, +37.78] | 0.0038 | 0.0570 | 0.0117, 0.0156, 0.1250 |
| Doubao-Seed-2.0-mini | Original-30 | syntax | hint vs raw | 30 | 7 | +7.78 [+1.11, +15.56] | 0.0930 | 1.0000 | 0.3750, 0.1250, 1.0000 |
| Doubao-Seed-2.0-mini | Original-30 | syntax | rag vs raw | 30 | 6 | +5.56 [-2.22, +15.56] | 0.3711 | 1.0000 | 0.2500, 0.6250, 1.0000 |
| Doubao-Seed-2.0-mini | Original-30 | syntax | rag vs hint | 30 | 6 | -2.22 [-12.22, +7.78] | 0.8093 | 1.0000 | 1.0000, 0.6250, 1.0000 |
| Doubao-Seed-2.0-mini | Original-30 | syntax | raw vs blind | 30 | 13 | +31.11 [+17.78, +45.56] | 0.0006 | 0.0102 | 0.0078, 0.0156, 0.0002 |
| DeepSeek-V4.1-Flash | Original-30 | direct | hint vs raw | 30 | 1 | +1.11 [+0.00, +3.33] | 1.0000 | 1.0000 | 1.0000, 1.0000, 1.0000 |
| DeepSeek-V4.1-Flash | Original-30 | direct | rag vs raw | 30 | 1 | +1.11 [+0.00, +3.33] | 1.0000 | 1.0000 | 1.0000, 1.0000, 1.0000 |
| DeepSeek-V4.1-Flash | Original-30 | direct | rag vs hint | 30 | 0 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000, 1.0000, 1.0000 |
| DeepSeek-V4.1-Flash | Original-30 | direct | raw vs blind | 30 | 2 | +5.56 [+0.00, +14.44] | 0.4991 | 1.0000 | 1.0000, 0.5000, 0.5000 |
| DeepSeek-V4.1-Flash | Original-30 | syntax | hint vs raw | 30 | 0 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000, 1.0000, 1.0000 |
| DeepSeek-V4.1-Flash | Original-30 | syntax | rag vs raw | 30 | 0 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000, 1.0000, 1.0000 |
| DeepSeek-V4.1-Flash | Original-30 | syntax | rag vs hint | 30 | 0 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000, 1.0000, 1.0000 |
| DeepSeek-V4.1-Flash | Original-30 | syntax | raw vs blind | 30 | 0 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000, 1.0000, 1.0000 |
| Kimi-K3.1-Pro | Original-30 | direct | hint vs raw | 29 | 0 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000, 1.0000, 1.0000 |

## Table S8. Original-30: alternative Holm families (post hoc, not the main analysis)

Variant A drops comparisons with no discordant problem (they cannot reach significance); variant B corrects separately within each comparison type (hint vs raw, rag vs raw, rag vs hint, raw vs blind; compile-only arms merged into their type).

| Model | Benchmark | Prompt | A vs B | p (Holm, main family) | Variant A: informative comparisons only | Variant B: per comparison type |
|---|---|---|---|---|---|---|
| Doubao-Seed-2.0-mini | Original-30 | direct | hint vs raw | 0.0192 | 0.0132 | 0.0060 |
| Doubao-Seed-2.0-mini | Original-30 | direct | rag vs raw | 0.6775 | 0.4356 | 0.1936 |
| Doubao-Seed-2.0-mini | Original-30 | direct | rag vs hint | 1.0000 | 1.0000 | 1.0000 |
| Doubao-Seed-2.0-mini | Original-30 | direct | raw vs blind | 0.0570 | 0.0380 | 0.0114 |
| Doubao-Seed-2.0-mini | Original-30 | syntax | hint vs raw | 1.0000 | 0.7439 | 0.3720 |
| Doubao-Seed-2.0-mini | Original-30 | syntax | rag vs raw | 1.0000 | 1.0000 | 1.0000 |
| Doubao-Seed-2.0-mini | Original-30 | syntax | rag vs hint | 1.0000 | 1.0000 | 1.0000 |
| Doubao-Seed-2.0-mini | Original-30 | syntax | raw vs blind | 0.0102 | 0.0072 | 0.0024 |
| DeepSeek-V4.1-Flash | Original-30 | direct | hint vs raw | 1.0000 | 1.0000 | 1.0000 |
| DeepSeek-V4.1-Flash | Original-30 | direct | rag vs raw | 1.0000 | 1.0000 | 1.0000 |
| DeepSeek-V4.1-Flash | Original-30 | direct | rag vs hint | 1.0000 | excluded (no discordant problem) | 1.0000 |
| DeepSeek-V4.1-Flash | Original-30 | direct | raw vs blind | 1.0000 | 1.0000 | 0.9981 |
| DeepSeek-V4.1-Flash | Original-30 | syntax | hint vs raw | 1.0000 | excluded (no discordant problem) | 1.0000 |
| DeepSeek-V4.1-Flash | Original-30 | syntax | rag vs raw | 1.0000 | excluded (no discordant problem) | 1.0000 |
| DeepSeek-V4.1-Flash | Original-30 | syntax | rag vs hint | 1.0000 | excluded (no discordant problem) | 1.0000 |
| DeepSeek-V4.1-Flash | Original-30 | syntax | raw vs blind | 1.0000 | excluded (no discordant problem) | 1.0000 |
| Kimi-K3.1-Pro | Original-30 | direct | hint vs raw | 1.0000 | 1.0000 | 1.0000 |

## Table S9. 10-round extension: pass rate per round

Doubao-Seed-2.0-mini, HumanEval-Cangjie, `direct` prompt, starting from the main-study shared R0, at most 10 repair rounds, temperature 0.3, 3 repetitions per arm. Runs were re-sampled, so rounds 1–5 differ from Table S1.

| Feedback | Reps | R0 | R5 mean ± SD | R10 mean ± SD | Mean pass rate per round (R0→R10) | Gain per round |
|---|---|---|---|---|---|---|
| hint | 3 | 10.98 | 53.86 ± 1.27 | 70.73 ± 2.20 | 11.0 → 18.3 → 31.9 → 40.4 → 47.6 → 53.9 → 57.5 → 62.0 → 65.2 → 68.7 → 70.7 | +7.31, +13.62, +8.53, +7.12, +6.30, +3.66, +4.47, +3.25, +3.46, +2.03 |
| rag | 3 | 10.98 | 50.20 ± 2.47 | 69.10 ± 2.14 | 11.0 → 16.9 → 27.0 → 34.6 → 43.1 → 50.2 → 55.7 → 60.2 → 62.6 → 66.3 → 69.1 | +5.89, +10.16, +7.53, +8.53, +7.11, +5.49, +4.47, +2.44, +3.66, +2.84 |
| raw | 3 | 10.98 | 38.01 ± 0.93 | 51.42 ± 3.47 | 11.0 → 15.0 → 22.4 → 28.9 → 34.8 → 38.0 → 40.2 → 42.7 → 46.5 → 49.4 → 51.4 | +4.06, +7.32, +6.50, +5.90, +3.25, +2.23, +2.44, +3.86, +2.85, +2.03 |

## Table S10. 10-round extension: comparisons at round 10

Method as in Table S2; p (Holm) is corrected over the 3 comparisons in this table.

| Model | Benchmark | Prompt | A vs B | Problems | Discordant | Diff. [95% CI] | p | p (Holm) | McNemar p per repetition |
|---|---|---|---|---|---|---|---|---|---|
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | hint vs raw | 164 | 70 | +19.31 [+14.63, +24.19] | <0.0001 | 0.0003 | <0.0001, <0.0001, <0.0001 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | rag vs raw | 164 | 77 | +17.68 [+13.01, +22.56] | <0.0001 | 0.0003 | <0.0001, 0.0015, <0.0001 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | rag vs hint | 164 | 56 | -1.63 [-5.89, +2.64] | 0.5291 | 0.5291 | 1.0000, 0.1755, 1.0000 |

## Table S11. ClassEval-Cangjie: problem-runs still failing after 5 repair rounds

A problem-run is one problem in one repetition. Near miss = exactly one test still failing. Always failing = failed in every repetition of that arm.

| Model | Prompt | Feedback | Reps | Failing problem-runs | Test failures | Near misses | API timeouts | Compile / other | Always-failing problems |
|---|---|---|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash | direct | blind | 3 | 144 | 41 | 14 (34%) | 0 | 103 | 40 |
| DeepSeek-V4.1-Flash | direct | hint | 3 | 77 | 66 | 48 (73%) | 0 | 11 | 20 |
| DeepSeek-V4.1-Flash | direct | rag | 3 | 70 | 63 | 48 (76%) | 0 | 7 | 17 |
| DeepSeek-V4.1-Flash | direct | raw | 3 | 80 | 64 | 44 (69%) | 0 | 16 | 19 |
| Kimi-K3.1-Pro | direct | hint | 1 | 18 | 8 | 8 (100%) | 7 | 3 | 18 |
| Kimi-K3.1-Pro | direct | raw | 1 | 15 | 3 | 2 (67%) | 11 | 1 | 15 |

## Table S12. Fixed hard problems and their coding

Problems that failed in every repetition of raw, hint and rag (`direct` prompt). Repair feedback names the failing test functions only; it does not show assertions or expected values. One author independently assigned the failure categories, and another independently reviewed and revised the assignments. When a problem is on both lists, the coding follows the DeepSeek failure; Kimi-only failures are coded from Kimi's trajectory (for problem 67, Kimi fails earlier with the compile error `undeclared type name 'Dish'`).

### DeepSeek-V4.1-Flash (16 problems)

Counts: specification ambiguity: unspecified functional behavior 8; specification ambiguity: boundary or invalid-input convention 3; misread explicit specification: translation convention 1; Cangjie-specific semantic trap: integer overflow 1; benchmark defect: non-executable test 1; benchmark defect: statement contradicts reference solution 1; misread explicit specification: cross-method state dependency 1

| ID | Class | Final failure kinds | Tests passed (first non-timeout record) | Category | Subtype |
|---|---|---|---|---|---|
| 0 | AccessGatewayFilter | foreign_syntax, test_failure | ✗✗✗✗ | specification ambiguity | unspecified functional behavior |
| 4 | AssessmentSystem | test_failure | ✓✓✓✓✗✓✓ | misread explicit specification | translation convention |
| 16 | Calculator | api_or_undeclared, test_failure | ✗✓✓✓ | specification ambiguity | unspecified functional behavior |
| 17 | CalendarUtil | test_failure | ✓✓✓✓✗✓✓ | specification ambiguity | unspecified functional behavior |
| 23 | CombinationCalculator | api_or_undeclared, runtime_exception, test_failure | ✗✗✗✗✗✗ | Cangjie-specific semantic trap | integer overflow |
| 36 | EmailClient | api_or_undeclared, other_compile, test_failure | ✗✗✗✗✗✗ | specification ambiguity | unspecified functional behavior |
| 39 | ExpressionCalculator | api_or_undeclared, test_failure | ✗✗✓✗✓✗✗ | specification ambiguity | unspecified functional behavior |
| 43 | HRManagementSystem | foreign_syntax, test_failure, type_or_mutability | ✓✓✗✓✓✓ | specification ambiguity | unspecified functional behavior |
| 48 | IpUtil | api_or_undeclared, foreign_syntax, test_failure | ✓✓✗✗ | benchmark defect | non-executable test |
| 53 | LongestWord | api_or_undeclared, test_failure | ✓✗ | benchmark defect | statement contradicts reference solution |
| 57 | MetricsCalculator2 | api_or_undeclared, foreign_syntax, test_failure | ✗✗✓ | specification ambiguity | boundary or invalid-input convention |
| 61 | MusicPlayer | test_failure | ✓✓✗✓✓✓✓✓✓ | specification ambiguity | unspecified functional behavior |
| 65 | NumberWordFormatter | test_failure | ✗✗✓✓✓✓ | specification ambiguity | unspecified functional behavior |
| 66 | NumericEntityUnescaper | api_or_undeclared, test_failure | ✗✓✓ | specification ambiguity | boundary or invalid-input convention |
| 67 | Order | test_failure | ✗✓✓✓ | misread explicit specification | cross-method state dependency |
| 74 | Server | api_or_undeclared, test_failure, type_or_mutability | ✓✓✗✓✓✓ | specification ambiguity | boundary or invalid-input convention |

### Kimi-K3.1-Pro (15 problems)

Counts: timeout 6; specification ambiguity: boundary or invalid-input convention 3; specification ambiguity: unspecified functional behavior 2; Cangjie-specific semantic trap: integer overflow 1; benchmark defect: non-executable test 1; benchmark defect: statement contradicts reference solution 1; misread explicit specification: cross-method state dependency 1

| ID | Class | Final failure kinds | Tests passed (first non-timeout record) | Category | Subtype |
|---|---|---|---|---|---|
| 0 | AccessGatewayFilter | api_timeout, test_failure | ✗✓✓✓ | specification ambiguity | unspecified functional behavior |
| 1 |  | api_timeout |  | timeout | API timeout, no code produced |
| 23 | CombinationCalculator | api_timeout, test_failure | ✓✗✓✓✓✓ | Cangjie-specific semantic trap | integer overflow |
| 36 | EmailClient | api_timeout |  | timeout | API timeout, no code produced |
| 39 | ExpressionCalculator | api_timeout |  | timeout | API timeout, no code produced |
| 48 | IpUtil | api_or_undeclared | ✓✓✗✓ | benchmark defect | non-executable test |
| 49 |  | api_timeout |  | timeout | API timeout, no code produced |
| 53 | LongestWord | api_timeout, test_failure | ✓✗ | benchmark defect | statement contradicts reference solution |
| 54 |  | api_timeout |  | timeout | API timeout, no code produced |
| 57 | MetricsCalculator2 | runtime_exception, test_failure | ✗✓✓ | specification ambiguity | boundary or invalid-input convention |
| 61 | MusicPlayer | api_timeout, test_failure | ✓✓✗✓✓✓✓✓✓ | specification ambiguity | unspecified functional behavior |
| 66 | NumericEntityUnescaper | api_timeout |  | timeout | API timeout, no code produced |
| 67 | Order | api_or_undeclared, api_timeout | ✗✗✗✗ | misread explicit specification | cross-method state dependency |
| 74 | Server | test_failure | ✓✓✗✓✓✓ | specification ambiguity | boundary or invalid-input convention |
| 81 | Statistics3 | test_failure | ✓✓✓✓✗✓✓✗ | specification ambiguity | boundary or invalid-input convention |

## Table S13. Evidence for each coded problem

| ID | Class | Category | Subtype | Evidence |
|---|---|---|---|---|
| 0 | AccessGatewayFilter | specification ambiguity | unspecified functional behavior | The reference implementation lets requests whose path starts with /api or /login through without a JWT, and logs the user only when level > 2; the model required authentication for every request except login, so the test_filter_* tests kept failing. |
| 4 | AssessmentSystem | misread explicit specification | translation convention | The statement's Tip for get_course_average says that a missing score is -1 (None in the Python original) and must be skipped when averaging; the model still followed Python None semantics, i.e. it did not follow the explicit requirement, and the get_course_average tests kept failing. |
| 16 | Calculator | specification ambiguity | unspecified functional behavior | The reference implementation ignores characters that are neither digits nor operators; test_calculate_8 expects "1+2?" to evaluate to 3.0, whereas the model returned None for invalid characters. |
| 17 | CalendarUtil | specification ambiguity | unspecified functional behavior | The reference implementation enumerates the day's available slots in fixed 60-minute steps (23 slots expected); the model returned merged free intervals, so test_get_available_slots_2 kept failing. |
| 23 | CombinationCalculator | Cangjie-specific semantic trap | integer overflow | count_all must use bit shifts, return Int64.Max for n = 63 and Int64.Min for invalid input; the model computed 2^n - 1 directly, which throws on Int64 overflow (Cangjie integer overflow raises an exception instead of wrapping around), and the Int64.Min convention is not stated. |
| 36 | EmailClient | specification ambiguity | unspecified functional behavior | In the reference implementation clear_inbox does nothing for an empty address and deletes messages in arrival order (ignoring the time field) from the first one until enough space is freed; the model picked the earliest message by its time field, checked capacity differently and did not handle empty addresses, so test_clear_inbox kept failing. |
| 39 | ExpressionCalculator | specification ambiguity | unspecified functional behavior | transform must strip whitespace and a trailing "=" and rewrite unary minus as "~", and compare treats % like /; none of these conventions is stated, and several compare / transform / calculate tests failed. |
| 43 | HRManagementSystem | specification ambiguity | unspecified functional behavior | update_employee must return false for a key outside name/position/department/salary (e.g. "Name"); the model silently ignored unknown keys, so test_update_employee_6 kept failing. |
| 48 | IpUtil | benchmark defect | non-executable test | test_get_hostname_3 calls gethostname(), which does not exist in the Cangjie standard library, and the other tests depend on the local network and DNS; the official reference solution itself fails this problem (it passes 82 of 84 problems). |
| 53 | LongestWord | benchmark defect | statement contradicts reference solution | The statement says "Words are strictly case sensitive", yet the reference implementation lower-cases the text (toAsciiLower) before matching; test_find_longest_word_4 expects "Apple is red." to match "apple", so a model that follows the statement fails. |
| 57 | MetricsCalculator2 | specification ambiguity | boundary or invalid-input convention | mrr / map must return (0.0, [0.0]) for empty input; this is not stated, and test_mrr_7 and test_map_7 kept failing. |
| 61 | MusicPlayer | specification ambiguity | unspecified functional behavior | The reference implementation returns playlist[0] whenever current_song is non-empty, without checking that the current song is in the playlist; test_play_4 sets current_song = "song3" (not in the playlist) and still expects "song1", which the statement does not specify (the "False" string convention itself is stated). |
| 65 | NumberWordFormatter | specification ambiguity | unspecified functional behavior | format("1.23") must produce the reference-specific "ONE AND CENTS TWENTY THREE ONLY"; this output format can only be inferred from the reference implementation, so format_4 and format_string_4 kept failing. |
| 66 | NumericEntityUnescaper | specification ambiguity | boundary or invalid-input convention | On an incomplete entity such as a lone "&#" the reference implementation returns what has been parsed so far, so replace("&#") should give an empty string; test_replace_6 kept failing. |
| 67 | Order | misread explicit specification | cross-method state dependency | The statement explicitly requires updating the dish's count in menu after a successful add; the model did not implement this cross-method state update, and test_add_dish_1 then checks the menu count. Coding follows the DeepSeek failure; Kimi fails earlier on this problem with the compile error undeclared type name 'Dish'. |
| 74 | Server | specification ambiguity | boundary or invalid-input convention | recv must return -1 and leave the state unchanged when the input is empty or lacks addr / content; the model returned false, so test_recv_3 kept failing. |
| 81 | Statistics3 | specification ambiguity | boundary or invalid-input convention | With a single data row the standard deviation is undefined and the reference implementation sets the correlation to 0.0; test_correlation_matrix_3 expects an all-zero matrix (including the diagonal), whereas the model fixed the diagonal at 1.0. |

## Table S14. Feedback truncation check

Feedback shown to the model (all rounds except the last) is stored truncated to 1500 characters; the model itself saw up to 3000 characters. Stored feedback shorter than 1500 characters cannot have been truncated; feedback stored at 1500 characters was re-executed to recover its full length. Error lines are lines starting with `error:`; kept = the line starts within the first 3000 characters. cjc output varies slightly between runs, so re-executed counts may differ by about one.

| Model | Failure kind | Below 1500 (not truncated) | At 1500 (re-executed) | Over 3000 | Error lines kept / total | Lost all error lines | Full length median / p90 / max |
|---|---|---|---|---|---|---|---|
| Doubao-Seed-2.0-mini | compile_error | 4340 | 1496 | 330 | 4232 / 7311 | 0 | 1983 / 5016 / 13882 |
| Doubao-Seed-2.0-mini | runtime_exception | 44 | 1 | 0 | 0 / 0 | 0 | 1019 / 1019 / 1019 |
| Doubao-Seed-2.0-mini | test_failure | 757 | 3 | 0 | 0 / 0 | 0 | 1780 / 1780 / 2442 |
| Doubao-Seed-2.0-mini | timeout | 2 | 0 | — | — | — | — |
| DeepSeek-V4.1-Flash | compile_error | 531 | 150 | 48 | 625 / 988 | 0 | 2109 / 6698 / 16973 |
| DeepSeek-V4.1-Flash | runtime_exception | 19 | 1 | 0 | 0 / 0 | 0 | 2595 / 2595 / 2595 |
| DeepSeek-V4.1-Flash | test_failure | 1020 | 1 | 0 | 0 / 0 | 0 | 1728 / 1728 / 1728 |
| Kimi-K3.1-Pro | compile_error | 65 | 13 | 3 | 46 / 60 | 0 | 2026 / 3412 / 4386 |
| Kimi-K3.1-Pro | runtime_exception | 5 | 1 | 0 | 0 / 0 | 0 | 1949 / 1949 / 1949 |
| Kimi-K3.1-Pro | test_failure | 105 | 0 | — | — | — | — |
| Kimi-K3.1-Pro | timeout | 2 | 0 | — | — | — | — |

## Table S15. Token usage and list-price equivalents in USD

CNY list rates (2026-11-19, DeepSeek peak) were converted at 6.67 CNY/USD (2026-11-17). Three models use official USD rates dated 2026-11-23. The amounts are list-price equivalents and exclude cache discounts and requests without a recorded summary. The experiments ran under subscription plans, so these are equivalent list-price costs, not actual spending.

The expanded evaluation comprises 1,108 runs with recorded token usage, including three superseded runs retained for archival purposes. Three runs that started inadvertently and made no successful API calls are excluded. Query rewriting for `rag2` is included in the cost at the rewriter’s rates and excluded from the run counts. The $1,600.97 total includes approximately $10.79 in list-price equivalent cost for the three superseded runs (the GLM ClassEval `syntax` round-0 run and two `syntax` + `rag` repetitions; Table S26). The pre-submission revision experiments add 33 runs and $229.11, giving a formal-experiment subtotal of 1,325 runs and $1,955.85. Including the pilot runs and early exploration, all recorded experiments total 1,532 runs and $1,992.61. The revised token report (`data/token_cost_stats.json`, with its Markdown companion) is reproduced from the authors' final statistics snapshot and replaces the earlier token file.

| Model | Input (USD per million tokens) | Output (USD per million tokens) | Source |
| --- | --- | --- | --- |
| Doubao-Seed-2.0-mini | $0.0300 | $0.2999 | Volcano Engine Ark list price, prompt length [0, 32K] |
| DeepSeek-V4.1-Flash | $0.2999 | $1.1994 | Volcano Engine Ark list price, peak hours |
| Kimi-K3.1-Pro | $1.9490 | $10.1949 | Volcano Engine Ark list price |
| GLM-5.3-Flash | $0.1199 | $0.4198 | Volcano Engine Ark list price |
| Doubao-Seed-2.1-lite | $0.1199 | $0.4048 | Volcano Engine Ark list price, prompt length [0, 1024K] |
| U2-Flash | $0.1499 | $0.2999 | Unisound MaaS list price (before promotional discount) |
| Claude-Haiku-5.5 | $0.1000 | $0.5000 | Anthropic official USD list price, prompts up to 100K tokens |
| GPT-6-Luna | $0.1000 | $0.5000 | OpenAI official USD list price, Standard tier, short context |
| MiniMax-M3.1-Flash | $0.1500 | $0.6000 | MiniMax official USD pay-as-you-go list price |

| Phase | Model | Runs | Input tokens | Output tokens | Equivalent USD |
| --- | --- | ---: | ---: | ---: | ---: |
| Initial controlled study | Doubao-Seed-2.0-mini | 58 | 85,173,296 | 41,044,562 | $14.86 |
| Initial controlled study | DeepSeek-V4.1-Flash | 48 | 13,869,037 | 55,150,688 | $70.31 |
| Initial controlled study | Kimi-K3.1-Pro | 10 | 965,612 | 2,776,393 | $30.19 |
| Initial controlled study | All models | 116 | 100,007,945 | 98,971,643 | $115.35 |
| Original-30 initial study | Doubao-Seed-2.0-mini | 26 | 5,713,867 | 3,729,398 | $1.29 |
| Original-30 initial study | DeepSeek-V4.1-Flash | 26 | 529,172 | 1,643,508 | $2.13 |
| Original-30 initial study | Kimi-K3.1-Pro | 7 | 85,478 | 250,810 | $2.72 |
| Original-30 initial study | All models | 59 | 6,328,517 | 5,623,716 | $6.14 |
| Ten-round study | Doubao-Seed-2.0-mini | 9 | 29,236,286 | 11,331,079 | $4.27 |
| Ten-round study | All models | 9 | 29,236,286 | 11,331,079 | $4.27 |
| Expanded evaluation | Doubao-Seed-2.0-mini | 54 | 157,363,835 | 46,858,318 | $18.77 |
| Expanded evaluation | DeepSeek-V4.1-Flash | 67 | 62,023,908 | 106,190,474 | $145.96 |
| Expanded evaluation | Kimi-K3.1-Pro | 141 | 46,544,580 | 75,736,589 | $862.84 |
| Expanded evaluation | GLM-5.3-Flash | 141 | 61,847,755 | 628,249,321 | $271.15 |
| Expanded evaluation | Doubao-Seed-2.1-lite | 141 | 154,663,592 | 167,352,471 | $86.29 |
| Expanded evaluation | U2-Flash | 141 | 84,344,643 | 193,561,055 | $70.68 |
| Expanded evaluation | Claude-Haiku-5.5 | 141 | 134,834,705 | 38,101,100 | $32.53 |
| Expanded evaluation | GPT-6-Luna | 141 | 85,403,352 | 27,505,185 | $22.29 |
| Expanded evaluation | MiniMax-M3.1-Flash | 141 | 85,948,650 | 129,234,247 | $90.43 |
| Expanded evaluation | All models | 1,108 | 872,975,020 | 1,412,788,760 | $1,600.97 |
| Pre-submission revision | DeepSeek-V4.1-Flash | 6 | 27,373,131 | 75,150,890 | $98.34 |
| Pre-submission revision | Kimi-K3.1-Pro | 6 | 4,082,734 | 9,008,759 | $99.80 |
| Pre-submission revision | Doubao-Seed-2.1-lite | 6 | 58,871,084 | 36,715,526 | $21.92 |
| Pre-submission revision | GPT-6-Luna | 15 | 56,459,806 | 6,797,463 | $9.04 |
| Pre-submission revision | All models | 33 | 146,786,755 | 127,672,638 | $229.11 |
| Pilot runs | Doubao-Seed-2.0-mini | 85 | 8,157,037 | 3,584,702 | $1.32 |
| Pilot runs | DeepSeek-V4.1-Flash | 51 | 1,248,795 | 3,801,383 | $4.93 |
| Pilot runs | Kimi-K3.1-Pro | 20 | 206,658 | 535,387 | $5.86 |
| Pilot runs | GLM-5.3-Flash | 3 | 27,820 | 57,904 | $0.03 |
| Pilot runs | Doubao-Seed-2.1-lite | 2 | 27,076 | 49,646 | $0.02 |
| Pilot runs | U2-Flash | 7 | 101,738 | 217,397 | $0.08 |
| Pilot runs | All models | 168 | 9,769,124 | 8,246,419 | $12.25 |
| Early exploration | Doubao-Seed-2.0-mini | 26 | 22,566,834 | 21,010,644 | $6.98 |
| Early exploration | DeepSeek-V4.1-Flash | 9 | 1,568,206 | 7,112,484 | $9.00 |
| Early exploration | Kimi-K3.1-Pro | 3 | 176,710 | 803,435 | $8.54 |
| Early exploration | GLM-5.3-Flash | 1 | 2,274 | 13,134 | $0.01 |
| Early exploration | All models | 39 | 24,314,024 | 28,939,697 | $24.52 |
| Formal experiments, subtotal | All models | 1,325 | 1,155,334,523 | 1,656,387,836 | $1,955.85 |
| All recorded experiments | Doubao-Seed-2.0-mini | 258 | 308,211,155 | 127,558,703 | $47.49 |
| All recorded experiments | DeepSeek-V4.1-Flash | 207 | 106,612,249 | 249,049,427 | $330.68 |
| All recorded experiments | Kimi-K3.1-Pro | 187 | 52,061,772 | 89,111,373 | $1,009.95 |
| All recorded experiments | GLM-5.3-Flash | 145 | 61,877,849 | 628,320,359 | $271.18 |
| All recorded experiments | Doubao-Seed-2.1-lite | 149 | 213,561,752 | 204,117,643 | $108.24 |
| All recorded experiments | U2-Flash | 148 | 84,446,381 | 193,778,452 | $70.77 |
| All recorded experiments | Claude-Haiku-5.5 | 141 | 134,834,705 | 38,101,100 | $32.53 |
| All recorded experiments | GPT-6-Luna | 156 | 141,863,158 | 34,302,648 | $31.34 |
| All recorded experiments | MiniMax-M3.1-Flash | 141 | 85,948,650 | 129,234,247 | $90.43 |
| All recorded experiments | All models | 1,532 | 1,189,417,671 | 1,693,573,952 | $1,992.61 |

## Table S16. Rule base of the `hint` feedback

The 16 hand-curated rules, frozen before the formal experiments. A rule fires when its regular expression matches the compiler output; at most three matching hints are appended to the raw error.

| # | Rule | Error pattern (regular expression) | Hint shown to the model |
|---|---|---|---|
| 1 | `if_while_parens` | `expected '\(' after '(if\|while)'\|expected '\(', found` | Conditions MUST be in parentheses: `if (x > 0) { ... }`, `while (i < n) { ... }`. `if` is an expression; braces are always required. |
| 2 | `for_in` | `for-in expression\|expected '\(', found\|expected pattern, found keyword '(var\|let)'` | Loop syntax is `for (x in xs) { ... }`, `for (i in 0..n) { ... }`, `for ((i, x) in enumerate(...))` is NOT available; do not write `for var`/`for let`, no C-style `for (;;)`. |
| 3 | `range` | `expected expression after '\.\.'\|\.\.<` | Ranges: `0..n` is exclusive, `0..=n` is inclusive, step with `0..n : 2`. There is no `..<` operator. |
| 4 | `let_mut` | `after 'let', found keyword 'mut'\|cannot assign to immutable` | Use `var` for mutable variables and `let` for immutable ones; there is no `let mut`. Function parameters are immutable — copy into a `var` before modifying. |
| 5 | `lambda` | `lambda expression\|trailing closure\|expected ';' or '<NL>', found '=>'` | Lambda syntax: `{ a: Int64, b: Int64 => a + b }` or `{ x => x * 2 }` when the type is inferable. Trailing closure: `list.forEach { x => println(x) }` only after a named function/method call. |
| 6 | `else_return_braces` | `found keyword 'else'\|expected '\{', found keyword '(return\|if)'` | Every `if`/`else` branch needs braces: `if (c) { return 1 } else { return 2 }`. `else if` is fine. |
| 7 | `ternary_question` | `after '\?'\|found '\?'` | Cangjie has NO `a ? b : c` ternary. Use `if (cond) { a } else { b }` as an expression. `?` is only for Option types (e.g. `Option<Int64>` / `?Int64`). |
| 8 | `not_operator` | `found '!'` | Logical not is `!cond`, and it must be inside parentheses of `if`: `if (!found) { ... }`. |
| 9 | `type_annotation_brackets` | `expected type name after ':', found '\['` | Array types are written `Array<Int64>` / `ArrayList<Int64>`, not `[Int64]` or `Int64[]`. |
| 10 | `number_suffix` | `unknown suffix .* for number literal` | Numeric literal suffixes are like `1i64`, `2u8`, `3.0f64`; `1L`, `2f`, `3.0d` are invalid. |
| 11 | `duplicate_main` | `multiple 'main's\|function 'main' has overload conflicts` | Do NOT define `main()`. The test harness already provides it. |
| 12 | `string_char_compare` | `on type '(UInt8\|Rune)' and 'Struct-String'` | Character literals are written `r'a'` (type Rune); `'a'` and "a" are both String. `s[i]` returns a UInt8 byte; compare with `b'a'`. Iterate chars with `for (c in s.runes())` or `s.toRuneArray()`. |
| 13 | `string_member` | `is not a member of struct 'String'` | String has no Python/Java-style helpers like `substring`, `charAt`, `length`. Use `s.size`, slicing `s[a..b]`, `s.split(",")`, `s.contains(...)`, `s.startsWith(...)`, `s.toRuneArray()`, `s.toAsciiUpper()`/`s.toAsciiLower()`, `s.trimAscii()`. |
| 14 | `arraylist_member` | `is not a member of class 'ArrayList` | ArrayList API (Cangjie 1.0): `list.size`, `list.add(x)`, `list.add(x, at: i)`, `list.remove(at: i)`, `list[i]`, `list.clear()`, `list.toArray()`; there is no `append`, `insert`, `push`, `length`, `len()`. Sorting: `import std.sort.*` then `sort(arr)` (sorts an Array in place). |
| 15 | `undeclared` | `undeclared (identifier\|type name)\|can not find package` | This identifier/package does not exist in Cangjie. Do not invent APIs from other languages. Common imports: `import std.collection.*`, `import std.math.*`, `import std.sort.*`, `import std.convert.*`. |
| 16 | `type_mismatch` | `mismatched types\|type incompatible\|no matching function for operator` | No implicit numeric conversion: use `Float64(x)`, `Int64(y)`. Integer literals are Int64 by default. Calling an object like a function `x()` is invalid unless it is a function type. |

## Table S17. Expanded evaluation: configuration outcomes and costs

Final budget: up to five repair calls, or fifteen for the longer-budget agent. R0 in this table is the first repetition’s re-evaluation of the initial code. The first point of each mean curve averages the repetitions. The main-text ClassEval cost table instead reports R0 from the shared initial-generation summaries. Rates are percentages; ≥ denotes a timeout-inclusive pass rate, with standard deviation from the recorded repeats. Input and output tokens are repair-model totals across the repetitions, excluding shared round 0 and any rewriting calls; USD columns are per 1,000 solved tasks. The prices for the revised retriever include query rewriting. The GLM ClassEval syntax revised-retrieval cell is missing. † marks the GLM ClassEval syntax fifteen-step agent that used another initial solution: the reported cost field uses the common initial-generation cost for that cell, so we omit the full-pipeline equivalent for this row and leave the source file unchanged.

| Model | Benchmark | Prompt | Arm | Reps | Timeouts | R0 | Final mean ± SD | Input tokens (repair) | Output tokens (repair) | USD/1k (repair) | USD/1k (incl. R0) | Mean curve |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Doubao-Seed-2.1-lite | ClassEval-Cangjie | direct | Agent (5 steps) | 3 | 0 | 2.38 | 31.74 ± 1.82 | 4,917,491 | 4,255,910 | 28.91 | 41.84 | 2.38 → 11.50 → 15.48 → 20.24 → 25.79 → 31.74 |
| Doubao-Seed-2.1-lite | ClassEval-Cangjie | direct | Agent (15 steps) | 3 | 0 | 2.38 | 57.54 ± 4.18 | 23,713,063 | 8,133,385 | 42.32 | 49.46 | 2.38 → 9.92 → 15.08 → 18.65 → 24.60 → 28.97 → 32.93 → 36.90 → 41.27 → 44.45 → 47.62 → 50.40 → 52.78 → 54.36 → 55.55 → 57.54 |
| Doubao-Seed-2.1-lite | ClassEval-Cangjie | direct | blind | 3 | 0 | 2.38 | 3.57 ± 1.19 | 4,951,727 | 10,794,318 | 551.49 | 666.48 | 2.38 → 2.78 → 2.78 → 3.17 → 3.17 → 3.57 |
| Doubao-Seed-2.1-lite | ClassEval-Cangjie | direct | hint | 3 | 0 | 2.38 | 45.24 ± 1.19 | 5,113,822 | 6,814,672 | 29.58 | 38.66 | 2.38 → 12.30 → 19.05 → 26.19 → 35.32 → 45.24 |
| Doubao-Seed-2.1-lite | ClassEval-Cangjie | direct | rag | 3 | 0 | 2.38 | 42.07 ± 3.64 | 6,633,814 | 7,277,906 | 35.30 | 45.06 | 2.38 → 13.49 → 20.64 → 29.76 → 37.30 → 42.07 |
| Doubao-Seed-2.1-lite | ClassEval-Cangjie | direct | rag2 | 3 | 0 | 2.38 | 42.86 ± 2.38 | 6,552,093 | 7,088,725 | 36.31 | 45.90 | 2.38 → 13.10 → 23.81 → 29.76 → 37.30 → 42.86 |
| Doubao-Seed-2.1-lite | ClassEval-Cangjie | direct | raw | 3 | 0 | 2.38 | 31.74 ± 0.69 | 5,152,135 | 7,143,482 | 43.87 | 56.81 | 2.38 → 10.31 → 14.69 → 20.64 → 26.59 → 31.74 |
| Doubao-Seed-2.1-lite | ClassEval-Cangjie | syntax | Agent (5 steps) | 3 | 0 | 23.81 | 53.57 ± 3.15 | 5,911,814 | 3,853,656 | 16.81 | 23.84 | 23.81 → 27.38 → 36.11 → 42.46 → 47.22 → 53.57 |
| Doubao-Seed-2.1-lite | ClassEval-Cangjie | syntax | Agent (15 steps) | 3 | 0 | 23.81 | 64.68 ± 2.48 | 23,630,531 | 8,566,909 | 38.66 | 44.49 | 23.81 → 28.57 → 38.10 → 44.05 → 48.02 → 50.79 → 52.38 → 53.57 → 55.16 → 57.54 → 58.33 → 60.32 → 61.51 → 62.30 → 64.29 → 64.68 |
| Doubao-Seed-2.1-lite | ClassEval-Cangjie | syntax | blind | 3 | 0 | 23.81 | 33.73 ± 1.82 | 6,065,148 | 8,031,264 | 46.81 | 57.98 | 23.81 → 26.98 → 29.36 → 30.16 → 31.35 → 33.73 |
| Doubao-Seed-2.1-lite | ClassEval-Cangjie | syntax | hint | 3 | 0 | 23.81 | 53.57 ± 1.19 | 5,986,009 | 6,462,883 | 24.70 | 31.73 | 23.81 → 29.36 → 39.29 → 47.22 → 50.79 → 53.57 |
| Doubao-Seed-2.1-lite | ClassEval-Cangjie | syntax | rag | 3 | 0 | 23.81 | 51.19 ± 2.38 | 7,516,039 | 6,568,561 | 27.60 | 34.96 | 23.81 → 29.76 → 38.10 → 45.64 → 49.60 → 51.19 |
| Doubao-Seed-2.1-lite | ClassEval-Cangjie | syntax | rag2 | 3 | 0 | 23.81 | 52.78 ± 1.37 | 7,285,904 | 6,322,009 | 27.31 | 34.45 | 23.81 → 28.57 → 37.70 → 48.02 → 50.79 → 52.78 |
| Doubao-Seed-2.1-lite | ClassEval-Cangjie | syntax | raw | 3 | 0 | 23.81 | 53.17 ± 1.37 | 5,974,328 | 6,207,127 | 24.10 | 31.19 | 23.81 → 27.78 → 37.30 → 44.45 → 49.21 → 53.17 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | direct | Agent (5 steps) | 3 | 0 | 27.44 | 79.27 ± 1.22 | 1,805,473 | 2,483,283 | 3.13 | 5.15 | 27.44 → 45.93 → 54.68 → 65.04 → 73.17 → 79.27 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | direct | Agent (15 steps) | 3 | 0 | 27.44 | 94.51 ± 1.22 | 5,491,103 | 2,807,703 | 3.86 | 5.55 | 27.44 → 47.56 → 56.10 → 63.01 → 70.12 → 74.19 → 77.03 → 81.10 → 83.34 → 85.37 → 87.60 → 90.24 → 91.66 → 93.29 → 94.10 → 94.51 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | direct | blind | 3 | 0 | 27.44 | 47.56 ± 1.22 | 1,540,960 | 10,477,835 | 18.92 | 22.28 | 27.44 → 31.51 → 37.81 → 41.46 → 45.32 → 47.56 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | direct | hint | 3 | 0 | 27.44 | 90.85 ± 0.61 | 1,214,117 | 3,832,492 | 3.80 | 5.56 | 27.44 → 55.69 → 69.51 → 82.52 → 88.01 → 90.85 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | direct | hint (compile-only) | 3 | 0 | 27.44 | 85.98 ± 0.61 | 1,017,660 | 3,263,453 | 3.41 | 5.27 | 27.44 → 53.66 → 70.12 → 78.25 → 83.74 → 85.98 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | direct | rag | 3 | 0 | 27.44 | 88.82 ± 0.35 | 2,479,964 | 4,995,143 | 5.31 | 7.11 | 27.44 → 55.29 → 70.32 → 79.27 → 84.56 → 88.82 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | direct | rag2 | 3 | 0 | 27.44 | 88.41 ± 1.22 | 2,638,761 | 5,148,781 | 6.07 | 7.88 | 27.44 → 51.02 → 65.65 → 78.46 → 83.95 → 88.41 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | direct | rag (compile-only) | 3 | 0 | 27.44 | 82.93 ± 1.83 | 1,989,744 | 3,811,511 | 4.37 | 6.30 | 27.44 → 55.29 → 68.70 → 77.03 → 81.71 → 82.93 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | direct | raw | 3 | 0 | 27.44 | 81.10 ± 4.27 | 1,431,756 | 5,730,103 | 6.24 | 8.22 | 27.44 → 47.36 → 59.15 → 70.32 → 76.63 → 81.10 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | direct | raw (compile-only) | 3 | 0 | 27.44 | 76.63 ± 1.41 | 1,225,536 | 4,871,316 | 5.62 | 7.71 | 27.44 → 45.73 → 57.73 → 68.49 → 73.58 → 76.63 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | syntax | Agent (5 steps) | 3 | 0 | 79.27 | 96.34 ± 0.00 | 1,046,430 | 1,131,805 | 1.23 | 3.33 | 79.27 → 88.41 → 91.26 → 92.07 → 94.71 → 96.34 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | syntax | Agent (15 steps) | 3 | 0 | 79.27 | 98.78 ± 0.00 | 1,842,552 | 1,446,968 | 1.66 | 3.71 | 79.27 → 89.43 → 91.46 → 93.09 → 94.31 → 95.73 → 96.14 → 96.75 → 97.56 → 98.17 → 98.17 → 98.37 → 98.58 → 98.78 → 98.78 → 98.78 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | syntax | blind | 3 | 0 | 79.27 | 91.87 ± 0.93 | 1,147,616 | 2,416,176 | 2.47 | 4.67 | 79.27 → 85.78 → 86.99 → 90.04 → 91.05 → 91.87 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | syntax | hint | 3 | 0 | 79.27 | 96.75 ± 1.27 | 958,550 | 1,575,306 | 1.58 | 3.67 | 79.27 → 89.63 → 92.07 → 93.70 → 94.71 → 96.75 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | syntax | rag | 3 | 0 | 79.27 | 97.76 ± 0.35 | 873,699 | 1,147,689 | 1.18 | 3.26 | 79.27 → 92.48 → 96.14 → 97.15 → 97.76 → 97.76 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | syntax | rag2 | 3 | 0 | 79.27 | 97.15 ± 0.35 | 1,147,844 | 1,482,188 | 1.66 | 3.74 | 79.27 → 89.43 → 93.09 → 95.12 → 96.34 → 97.15 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | syntax | raw | 3 | 0 | 79.27 | 95.93 ± 1.41 | 898,450 | 1,542,683 | 1.55 | 3.66 | 79.27 → 88.62 → 92.48 → 94.51 → 95.53 → 95.93 |
| Doubao-Seed-2.1-lite | Original-30 | direct | Agent (5 steps) | 3 | 0 | 16.67 | 74.44 ± 5.09 | 388,145 | 493,759 | 3.68 | 6.02 | 16.67 → 41.11 → 54.45 → 61.11 → 67.78 → 74.44 |
| Doubao-Seed-2.1-lite | Original-30 | direct | Agent (15 steps) | 3 | 0 | 16.67 | 88.89 ± 1.92 | 1,537,032 | 696,401 | 5.83 | 7.79 | 16.67 → 40.00 → 56.67 → 62.22 → 66.67 → 68.89 → 72.22 → 74.44 → 76.67 → 78.89 → 82.22 → 83.33 → 85.56 → 86.67 → 88.89 → 88.89 |
| Doubao-Seed-2.1-lite | Original-30 | direct | blind | 3 | 0 | 16.67 | 51.11 ± 8.39 | 306,205 | 2,174,065 | 19.93 | 23.35 | 16.67 → 25.55 → 44.45 → 47.78 → 50.00 → 51.11 |
| Doubao-Seed-2.1-lite | Original-30 | direct | hint | 3 | 0 | 16.67 | 91.11 ± 1.92 | 253,912 | 644,889 | 3.55 | 5.47 | 16.67 → 53.33 → 76.67 → 82.22 → 86.67 → 91.11 |
| Doubao-Seed-2.1-lite | Original-30 | direct | rag | 3 | 0 | 16.67 | 80.00 ± 0.00 | 610,638 | 1,189,651 | 7.71 | 9.89 | 16.67 → 52.22 → 67.78 → 71.11 → 74.44 → 80.00 |
| Doubao-Seed-2.1-lite | Original-30 | direct | rag2 | 3 | 0 | 16.67 | 83.33 ± 5.77 | 536,896 | 812,795 | 5.92 | 8.02 | 16.67 → 53.33 → 71.11 → 76.67 → 82.22 → 83.33 |
| Doubao-Seed-2.1-lite | Original-30 | direct | raw | 3 | 0 | 16.67 | 74.45 ± 3.85 | 313,266 | 1,098,334 | 7.20 | 9.54 | 16.67 → 52.22 → 64.44 → 70.00 → 71.11 → 74.45 |
| Doubao-Seed-2.1-lite | Original-30 | syntax | Agent (5 steps) | 3 | 0 | 86.67 | 95.56 ± 1.93 | 226,039 | 140,025 | 0.97 | 2.97 | 86.67 → 86.67 → 87.78 → 87.78 → 94.44 → 95.56 |
| Doubao-Seed-2.1-lite | Original-30 | syntax | Agent (15 steps) | 3 | 0 | 86.67 | 97.78 ± 1.92 | 569,358 | 179,635 | 1.60 | 3.56 | 86.67 → 86.67 → 87.78 → 91.11 → 93.33 → 94.44 → 95.56 → 96.67 → 96.67 → 96.67 → 96.67 → 96.67 → 96.67 → 96.67 → 96.67 → 97.78 |
| Doubao-Seed-2.1-lite | Original-30 | syntax | blind | 3 | 0 | 86.67 | 94.45 ± 3.85 | 182,320 | 412,767 | 2.22 | 4.25 | 86.67 → 87.78 → 90.00 → 92.22 → 92.22 → 94.45 |
| Doubao-Seed-2.1-lite | Original-30 | syntax | hint | 3 | 0 | 86.67 | 96.67 ± 0.00 | 143,323 | 162,760 | 0.95 | 2.93 | 86.67 → 92.22 → 94.44 → 95.56 → 96.67 → 96.67 |
| Doubao-Seed-2.1-lite | Original-30 | syntax | rag | 3 | 0 | 86.67 | 96.67 ± 0.00 | 180,619 | 195,878 | 1.16 | 3.14 | 86.67 → 91.11 → 94.44 → 96.67 → 96.67 → 96.67 |
| Doubao-Seed-2.1-lite | Original-30 | syntax | rag2 | 3 | 0 | 86.67 | 97.78 ± 1.92 | 210,824 | 194,149 | 1.27 | 3.23 | 86.67 → 88.89 → 92.22 → 95.56 → 96.67 → 97.78 |
| Doubao-Seed-2.1-lite | Original-30 | syntax | raw | 3 | 0 | 86.67 | 96.67 ± 0.00 | 129,684 | 170,668 | 0.97 | 2.95 | 86.67 → 93.33 → 94.44 → 96.67 → 96.67 → 96.67 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | direct | Agent (5 steps) | 3 | 0 | 1.19 | 9.92 ± 1.37 | 5,848,359 | 1,747,081 | 27.97 | 41.57 | 1.19 → 3.17 → 7.54 → 8.33 → 8.33 → 9.92 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | direct | Agent (15 steps) | 3 | 0 | 1.19 | 18.65 ± 4.51 | 38,487,058 | 5,006,909 | 56.50 | 63.73 | 1.19 → 3.57 → 6.35 → 7.93 → 8.33 → 9.12 → 10.31 → 11.51 → 12.70 → 13.89 → 15.48 → 15.87 → 16.67 → 17.46 → 17.46 → 18.65 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | direct | blind | 3 | 0 | 1.19 | 1.59 ± 0.69 | 4,334,226 | 2,965,218 | 254.77 | 339.80 | 1.19 → 1.19 → 1.19 → 1.19 → 1.19 → 1.59 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | direct | hint | 3 | 0 | 1.19 | 10.31 ± 0.69 | 6,055,972 | 2,401,192 | 34.68 | 47.76 | 1.19 → 2.78 → 5.95 → 7.93 → 8.73 → 10.31 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | direct | rag | 3 | 0 | 1.19 | 17.07 ± 0.69 | 7,858,934 | 2,247,016 | 21.15 | 29.06 | 1.19 → 4.76 → 9.12 → 11.51 → 13.49 → 17.07 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | direct | rag2 | 3 | 0 | 1.19 | 15.48 ± 2.06 | 8,147,879 | 2,281,715 | 31.69 | 40.41 | 1.19 → 5.16 → 8.33 → 8.73 → 11.51 → 15.48 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | direct | raw | 3 | 0 | 1.19 | 8.33 ± 1.19 | 5,784,801 | 2,305,994 | 41.19 | 57.38 | 1.19 → 2.78 → 6.74 → 7.14 → 7.93 → 8.33 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | syntax | Agent (5 steps) | 3 | 0 | 4.76 | 28.17 ± 0.69 | 7,256,731 | 1,996,572 | 11.50 | 16.97 | 4.76 → 12.70 → 17.46 → 23.41 → 25.40 → 28.17 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | syntax | Agent (15 steps) | 3 | 0 | 4.76 | 36.11 ± 1.37 | 35,891,638 | 5,363,516 | 29.50 | 33.77 | 4.76 → 12.70 → 16.27 → 21.83 → 24.21 → 25.79 → 26.98 → 30.16 → 31.35 → 33.33 → 34.12 → 34.12 → 34.52 → 35.31 → 36.11 → 36.11 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | syntax | hint | 3 | 0 | 4.76 | 28.57 ± 2.38 | 7,405,714 | 2,790,944 | 14.71 | 20.11 | 4.76 → 11.90 → 20.24 → 24.60 → 26.98 → 28.57 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | syntax | rag | 3 | 0 | 4.76 | 35.31 ± 1.37 | 8,922,287 | 2,675,721 | 12.02 | 16.39 | 4.76 → 11.51 → 20.24 → 29.36 → 32.14 → 35.31 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | syntax | rag2 | 3 | 0 | 4.76 | 32.54 ± 1.37 | 8,902,280 | 2,737,348 | 16.30 | 21.04 | 4.76 → 14.29 → 19.84 → 26.98 → 30.55 → 32.54 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | syntax | raw | 3 | 0 | 4.76 | 27.38 ± 3.15 | 7,251,115 | 2,683,670 | 14.81 | 20.45 | 4.76 → 12.70 → 18.26 → 23.81 → 25.40 → 27.38 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | Agent (5 steps) | 3 | 0 | 10.98 | 39.23 ± 1.76 | 2,848,995 | 1,642,455 | 2.99 | 4.83 | 10.98 → 16.46 → 23.37 → 29.47 → 34.76 → 39.23 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | Agent (15 steps) | 3 | 0 | 10.98 | 62.40 ± 1.26 | 14,666,320 | 3,554,203 | 4.90 | 6.06 | 10.98 → 15.65 → 22.56 → 27.03 → 33.13 → 36.79 → 41.26 → 43.90 → 47.56 → 50.81 → 52.24 → 55.69 → 56.91 → 58.34 → 60.98 → 62.40 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | blind | 3 | 0 | 10.98 | 14.02 ± 1.61 | 2,001,649 | 3,627,069 | 16.63 | 21.76 | 10.98 → 11.59 → 12.20 → 12.80 → 13.41 → 14.02 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | hint | 3 | 0 | 10.98 | 51.63 ± 1.86 | 2,758,777 | 2,179,168 | 2.90 | 4.29 | 10.98 → 19.31 → 31.91 → 38.01 → 44.71 → 51.63 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | hint (compile-only) | 3 | 0 | 10.98 | 47.97 ± 2.14 | 2,430,476 | 1,733,745 | 2.51 | 4.01 | 10.98 → 18.90 → 31.30 → 35.98 → 42.27 → 47.97 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | rag | 3 | 0 | 10.98 | 49.59 ± 1.86 | 5,905,502 | 2,367,019 | 3.63 | 5.08 | 10.98 → 16.87 → 25.61 → 35.98 → 42.68 → 49.59 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | rag2 | 3 | 0 | 10.98 | 48.58 ± 0.93 | 5,889,185 | 2,231,038 | 5.58 | 7.06 | 10.98 → 18.70 → 30.90 → 36.59 → 42.07 → 48.58 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | rag (compile-only) | 3 | 0 | 10.98 | 45.93 ± 1.27 | 5,221,306 | 1,908,549 | 3.22 | 4.79 | 10.98 → 17.07 → 24.80 → 33.34 → 40.04 → 45.93 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | raw | 3 | 0 | 10.98 | 35.77 ± 1.76 | 2,691,323 | 2,479,542 | 4.68 | 6.69 | 10.98 → 14.83 → 22.15 → 26.22 → 32.12 → 35.77 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | raw (compile-only) | 3 | 0 | 10.98 | 33.54 ± 1.22 | 2,487,430 | 2,143,899 | 4.35 | 6.49 | 10.98 → 15.65 → 21.14 → 24.39 → 29.07 → 33.54 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | syntax | Agent (5 steps) | 3 | 0 | 48.78 | 82.73 ± 1.54 | 3,277,208 | 791,342 | 0.82 | 1.94 | 48.78 → 62.20 → 68.90 → 75.61 → 78.46 → 82.73 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | syntax | Agent (15 steps) | 3 | 0 | 48.78 | 89.22 ± 1.27 | 8,230,437 | 1,379,956 | 1.50 | 2.54 | 48.78 → 61.18 → 72.56 → 77.85 → 80.29 → 83.34 → 84.35 → 84.76 → 86.18 → 86.99 → 87.81 → 88.41 → 88.82 → 88.82 → 89.02 → 89.22 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | syntax | blind | 3 | 0 | 48.78 | 66.66 ± 0.35 | 3,534,707 | 1,917,454 | 2.08 | 3.46 | 48.78 → 57.52 → 62.19 → 64.83 → 65.85 → 66.66 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | syntax | hint | 3 | 0 | 48.78 | 83.74 ± 1.86 | 2,960,499 | 1,036,121 | 0.97 | 2.07 | 48.78 → 63.82 → 74.80 → 78.86 → 82.12 → 83.74 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | syntax | rag | 3 | 0 | 48.78 | 88.01 ± 1.26 | 3,752,652 | 945,125 | 0.91 | 1.96 | 48.78 → 67.27 → 75.81 → 81.91 → 85.57 → 88.01 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | syntax | rag2 | 3 | 0 | 48.78 | 88.61 ± 0.93 | 3,689,436 | 876,927 | 1.23 | 2.27 | 48.78 → 65.85 → 77.03 → 82.52 → 85.78 → 88.61 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | syntax | raw | 3 | 0 | 48.78 | 82.52 ± 0.70 | 2,978,930 | 1,013,319 | 0.97 | 2.09 | 48.78 → 63.61 → 72.36 → 77.24 → 79.88 → 82.52 |
| Doubao-Seed-2.0-mini | Original-30 | direct | Agent (5 steps) | 3 | 0 | 0.00 | 33.33 ± 0.00 | 615,655 | 337,876 | 3.99 | 6.94 | 0.00 → 8.89 → 14.44 → 20.00 → 27.78 → 33.33 |
| Doubao-Seed-2.0-mini | Original-30 | direct | Agent (15 steps) | 3 | 0 | 0.00 | 64.44 ± 1.93 | 3,268,894 | 692,856 | 5.27 | 6.80 | 0.00 → 8.89 → 11.11 → 20.00 → 25.55 → 31.11 → 32.22 → 34.45 → 36.67 → 42.22 → 47.78 → 54.45 → 56.67 → 62.22 → 63.33 → 64.44 |
| Doubao-Seed-2.0-mini | Original-30 | direct | blind | 3 | 0 | 0.00 | 4.44 ± 1.93 | 447,103 | 791,568 | 62.69 | 84.79 | 0.00 → 0.00 → 1.11 → 4.44 → 4.44 → 4.44 |
| Doubao-Seed-2.0-mini | Original-30 | direct | hint | 3 | 0 | 0.00 | 44.44 ± 7.70 | 591,055 | 493,437 | 4.14 | 6.35 | 0.00 → 10.00 → 21.11 → 33.33 → 37.78 → 44.44 |
| Doubao-Seed-2.0-mini | Original-30 | direct | rag | 3 | 0 | 0.00 | 41.11 ± 7.70 | 1,222,191 | 493,605 | 4.99 | 7.38 | 0.00 → 10.00 → 17.78 → 26.67 → 33.33 → 41.11 |
| Doubao-Seed-2.0-mini | Original-30 | direct | rag2 | 3 | 0 | 0.00 | 52.22 ± 1.92 | 1,210,397 | 432,055 | 5.73 | 7.61 | 0.00 → 10.00 → 17.78 → 33.33 → 43.33 → 52.22 |
| Doubao-Seed-2.0-mini | Original-30 | direct | raw | 3 | 0 | 0.00 | 27.78 ± 5.09 | 579,810 | 518,636 | 6.92 | 10.45 | 0.00 → 8.89 → 17.78 → 18.89 → 22.22 → 27.78 |
| Doubao-Seed-2.0-mini | Original-30 | syntax | Agent (5 steps) | 3 | 0 | 46.67 | 81.11 ± 5.09 | 621,045 | 177,860 | 0.99 | 2.33 | 46.67 → 60.00 → 72.22 → 77.78 → 80.00 → 81.11 |
| Doubao-Seed-2.0-mini | Original-30 | syntax | Agent (15 steps) | 3 | 0 | 46.67 | 90.00 ± 0.00 | 1,708,169 | 268,504 | 1.63 | 2.84 | 46.67 → 54.44 → 65.55 → 76.67 → 82.22 → 84.44 → 85.55 → 85.55 → 87.78 → 88.89 → 88.89 → 88.89 → 88.89 → 88.89 → 90.00 → 90.00 |
| Doubao-Seed-2.0-mini | Original-30 | syntax | blind | 3 | 0 | 46.67 | 51.11 ± 5.09 | 828,600 | 512,520 | 3.88 | 6.01 | 46.67 → 47.78 → 48.89 → 48.89 → 50.00 → 51.11 |
| Doubao-Seed-2.0-mini | Original-30 | syntax | hint | 3 | 0 | 46.67 | 90.00 ± 3.33 | 588,952 | 237,244 | 1.10 | 2.31 | 46.67 → 58.89 → 72.22 → 78.89 → 86.67 → 90.00 |
| Doubao-Seed-2.0-mini | Original-30 | syntax | rag | 3 | 0 | 46.67 | 87.78 ± 1.92 | 766,368 | 228,846 | 1.16 | 2.40 | 46.67 → 62.22 → 74.44 → 82.22 → 84.44 → 87.78 |
| Doubao-Seed-2.0-mini | Original-30 | syntax | rag2 | 3 | 0 | 46.67 | 83.33 ± 6.67 | 839,526 | 236,228 | 1.75 | 3.06 | 46.67 → 61.11 → 72.22 → 78.89 → 80.00 → 83.33 |
| Doubao-Seed-2.0-mini | Original-30 | syntax | raw | 3 | 0 | 46.67 | 82.22 ± 6.94 | 603,918 | 254,754 | 1.28 | 2.60 | 46.67 → 56.67 → 70.00 → 78.89 → 81.11 → 82.22 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | direct | Agent (5 steps) | 3 | 0 | 25.00 | 67.46 ± 0.69 | 2,520,560 | 5,248,748 | 41.48 | 65.83 | 25.00 → 40.08 → 51.98 → 60.31 → 65.48 → 67.46 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | direct | Agent (15 steps) | 3 | 0 | 25.00 | 76.19 ± 1.19 | 13,365,552 | 10,362,035 | 85.60 | 107.17 | 25.00 → 39.29 → 50.79 → 58.73 → 63.50 → 66.67 → 69.45 → 70.64 → 71.83 → 73.02 → 73.41 → 73.81 → 75.00 → 75.40 → 76.19 → 76.19 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | direct | blind | 3 | 0 | 25.00 | 42.86 ± 2.38 | 2,906,961 | 12,598,900 | 147.99 | 186.32 | 25.00 → 32.93 → 37.30 → 40.08 → 42.46 → 42.86 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | direct | hint | 3 | 0 | 25.00 | 69.45 ± 2.99 | 2,484,522 | 10,680,713 | 77.46 | 101.12 | 25.00 → 51.98 → 60.71 → 65.08 → 65.88 → 69.45 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | direct | rag | 3 | 0 | 25.00 | 72.22 ± 2.48 | 3,257,284 | 10,132,824 | 72.14 | 94.89 | 25.00 → 53.17 → 62.70 → 66.27 → 70.64 → 72.22 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | direct | rag2 | 3 | 0 | 25.00 | 71.03 ± 3.64 | 3,310,087 | 11,028,299 | 80.28 | 103.41 | 25.00 → 50.40 → 59.52 → 63.49 → 67.46 → 71.03 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | direct | raw | 3 | 0 | 25.00 | 68.26 ± 1.82 | 2,370,848 | 11,361,209 | 83.36 | 107.43 | 25.00 → 51.19 → 62.70 → 64.69 → 66.67 → 68.26 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | syntax | Agent (5 steps) | 3 | 0 | 39.29 | 65.08 ± 3.64 | 3,645,738 | 6,163,995 | 51.75 | 72.42 | 39.29 → 50.40 → 56.74 → 59.92 → 62.70 → 65.08 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | syntax | Agent (15 steps) | 3 | 0 | 39.29 | 75.00 ± 1.19 | 16,645,919 | 12,911,863 | 108.35 | 126.29 | 39.29 → 52.78 → 59.92 → 62.30 → 63.89 → 65.08 → 65.08 → 67.46 → 68.65 → 69.84 → 69.84 → 72.22 → 73.41 → 74.21 → 74.60 → 75.00 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | syntax | blind | 3 | 0 | 39.29 | 47.62 ± 0.00 | 4,148,867 | 10,948,818 | 119.80 | 148.05 | 39.29 → 42.86 → 45.24 → 45.64 → 47.22 → 47.62 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | syntax | hint | 3 | 0 | 39.29 | 69.84 ± 1.82 | 3,529,212 | 10,934,270 | 80.53 | 99.79 | 39.29 → 52.38 → 60.31 → 65.48 → 67.46 → 69.84 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | syntax | rag | 3 | 0 | 39.29 | 68.26 ± 2.75 | 4,486,798 | 10,900,875 | 83.84 | 103.55 | 39.29 → 53.17 → 60.71 → 64.69 → 67.07 → 68.26 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | syntax | rag2 | 3 | 0 | 39.29 | 68.65 ± 1.82 | 4,369,439 | 11,661,056 | 89.21 | 108.80 | 39.29 → 52.78 → 59.92 → 63.50 → 66.67 → 68.65 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | syntax | raw | 3 | 0 | 39.29 | 67.46 ± 1.37 | 3,567,996 | 11,529,239 | 87.64 | 107.58 | 39.29 → 52.78 → 58.73 → 63.50 → 65.88 → 67.46 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | Agent (5 steps) | 3 | 0 | 75.00 | 98.98 ± 0.93 | 260,498 | 509,516 | 1.42 | 6.52 | 75.00 → 85.98 → 94.71 → 97.36 → 98.58 → 98.98 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | Agent (15 steps) | 3 | 0 | 75.00 | 100.00 ± 0.00 | 382,548 | 566,932 | 1.62 | 6.66 | 75.00 → 86.79 → 95.32 → 97.56 → 98.58 → 98.78 → 99.19 → 99.19 → 99.19 → 99.39 → 99.80 → 99.80 → 99.80 → 99.80 → 100.00 → 100.00 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | blind | 3 | 0 | 75.00 | 96.75 ± 0.70 | 242,463 | 2,503,112 | 6.46 | 11.68 | 75.00 → 86.79 → 92.27 → 94.31 → 95.32 → 96.75 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | hint | 3 | 0 | 75.00 | 99.80 ± 0.35 | 141,614 | 671,150 | 1.73 | 6.79 | 75.00 → 95.93 → 97.76 → 98.98 → 99.59 → 99.80 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | hint (compile-only) | 3 | 0 | 75.00 | 94.71 ± 1.27 | 109,865 | 335,751 | 0.93 | 6.27 | 75.00 → 92.68 → 94.10 → 94.31 → 94.71 → 94.71 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | rag | 3 | 0 | 75.00 | 99.80 ± 0.35 | 268,604 | 823,615 | 2.18 | 7.24 | 75.00 → 96.14 → 98.37 → 98.58 → 99.39 → 99.80 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | rag2 | 3 | 0 | 75.00 | 99.80 ± 0.35 | 245,240 | 1,036,253 | 2.75 | 7.81 | 75.00 → 96.54 → 98.58 → 99.19 → 99.39 → 99.80 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | rag (compile-only) | 3 | 0 | 75.00 | 94.51 ± 0.61 | 198,524 | 377,575 | 1.10 | 6.44 | 75.00 → 91.46 → 93.90 → 94.31 → 94.31 → 94.51 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | raw | 3 | 0 | 75.00 | 99.80 ± 0.35 | 155,841 | 760,793 | 1.95 | 7.01 | 75.00 → 95.12 → 97.15 → 98.78 → 98.98 → 99.80 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | raw (compile-only) | 3 | 0 | 75.00 | 94.71 ± 0.35 | 112,135 | 439,576 | 1.20 | 6.54 | 75.00 → 91.66 → 93.29 → 94.10 → 94.31 → 94.71 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | syntax | Agent (5 steps) | 3 | 0 | 89.63 | 99.39 ± 0.00 | 284,761 | 282,415 | 0.87 | 4.72 | 89.63 → 94.31 → 98.98 → 99.19 → 99.39 → 99.39 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | syntax | Agent (15 steps) | 3 | 0 | 89.02 | 100.00 ± 0.00 | 388,356 | 441,987 | 1.31 | 5.15 | 89.43 → 93.29 → 97.97 → 98.98 → 99.39 → 99.39 → 99.59 → 99.80 → 99.80 → 99.80 → 99.80 → 99.80 → 100.00 → 100.00 → 100.00 → 100.00 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | syntax | blind | 3 | 0 | 89.63 | 98.37 ± 0.35 | 361,845 | 853,634 | 2.34 | 6.24 | 89.63 → 94.31 → 96.75 → 97.15 → 97.76 → 98.37 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | syntax | hint | 3 | 0 | 89.02 | 100.00 ± 0.00 | 262,171 | 521,512 | 1.43 | 5.27 | 89.02 → 96.95 → 98.37 → 98.98 → 99.59 → 100.00 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | syntax | rag | 3 | 0 | 89.02 | 100.00 ± 0.00 | 252,272 | 356,932 | 1.02 | 4.86 | 89.43 → 98.17 → 99.39 → 99.39 → 100.00 → 100.00 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | syntax | rag2 | 3 | 0 | 89.02 | 99.59 ± 0.35 | 249,008 | 432,327 | 1.24 | 5.09 | 89.02 → 98.58 → 99.59 → 99.59 → 99.59 → 99.59 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | syntax | raw | 3 | 0 | 89.63 | 100.00 ± 0.00 | 230,883 | 496,436 | 1.35 | 5.18 | 89.63 → 97.15 → 98.17 → 99.59 → 99.59 → 100.00 |
| DeepSeek-V4.1-Flash | Original-30 | direct | Agent (5 steps) | 3 | 0 | 53.33 | 98.89 ± 1.92 | 81,252 | 48,468 | 0.93 | 7.41 | 53.33 → 84.45 → 93.33 → 96.67 → 97.78 → 98.89 |
| DeepSeek-V4.1-Flash | Original-30 | direct | Agent (15 steps) | 3 | 0 | 53.33 | 100.00 ± 0.00 | 85,519 | 51,057 | 0.97 | 7.37 | 53.33 → 81.11 → 90.00 → 96.67 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 |
| DeepSeek-V4.1-Flash | Original-30 | direct | blind | 3 | 0 | 53.33 | 93.33 ± 0.00 | 71,605 | 681,231 | 9.98 | 16.85 | 53.33 → 74.44 → 90.00 → 93.33 → 93.33 → 93.33 |
| DeepSeek-V4.1-Flash | Original-30 | direct | hint | 3 | 0 | 53.33 | 100.00 ± 0.00 | 50,257 | 73,002 | 1.14 | 7.55 | 53.33 → 95.56 → 97.78 → 98.89 → 100.00 → 100.00 |
| DeepSeek-V4.1-Flash | Original-30 | direct | rag | 3 | 0 | 53.33 | 100.00 ± 0.00 | 104,999 | 153,077 | 2.39 | 8.80 | 53.33 → 91.11 → 96.67 → 98.89 → 100.00 → 100.00 |
| DeepSeek-V4.1-Flash | Original-30 | direct | rag2 | 3 | 0 | 53.33 | 100.00 ± 0.00 | 74,218 | 135,852 | 2.18 | 8.59 | 53.33 → 93.33 → 100.00 → 100.00 → 100.00 → 100.00 |
| DeepSeek-V4.1-Flash | Original-30 | direct | raw | 3 | 0 | 53.33 | 98.89 ± 1.92 | 53,801 | 153,740 | 2.25 | 8.73 | 53.33 → 94.44 → 97.78 → 97.78 → 98.89 → 98.89 |
| DeepSeek-V4.1-Flash | Original-30 | syntax | Agent (5 steps) | 3 | 0 | 90.00 | 100.00 ± 0.00 | 31,563 | 31,273 | 0.52 | 5.53 | 90.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 |
| DeepSeek-V4.1-Flash | Original-30 | syntax | Agent (15 steps) | 3 | 0 | 90.00 | 100.00 ± 0.00 | 47,407 | 33,032 | 0.60 | 5.60 | 90.00 → 97.78 → 97.78 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 |
| DeepSeek-V4.1-Flash | Original-30 | syntax | blind | 3 | 0 | 90.00 | 100.00 ± 0.00 | 58,567 | 168,237 | 2.44 | 7.44 | 90.00 → 97.78 → 97.78 → 97.78 → 98.89 → 100.00 |
| DeepSeek-V4.1-Flash | Original-30 | syntax | hint | 3 | 0 | 90.00 | 100.00 ± 0.00 | 31,881 | 47,995 | 0.75 | 5.75 | 90.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 |
| DeepSeek-V4.1-Flash | Original-30 | syntax | rag | 3 | 0 | 90.00 | 100.00 ± 0.00 | 47,778 | 54,186 | 0.88 | 5.89 | 90.00 → 98.89 → 98.89 → 100.00 → 100.00 → 100.00 |
| DeepSeek-V4.1-Flash | Original-30 | syntax | rag2 | 3 | 0 | 90.00 | 100.00 ± 0.00 | 47,603 | 53,909 | 0.89 | 5.90 | 90.00 → 98.89 → 98.89 → 100.00 → 100.00 → 100.00 |
| DeepSeek-V4.1-Flash | Original-30 | syntax | raw | 3 | 0 | 90.00 | 100.00 ± 0.00 | 31,194 | 46,353 | 0.72 | 5.73 | 90.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 |
| GLM-5.3-Flash | ClassEval-Cangjie | direct | Agent (5 steps) | 3 | 2 | 16.67 | ≥69.45 ± 2.48 | 2,621,757 | 22,873,090 | 56.66 | 76.08 | 16.67 → 39.29 → 51.98 → 59.52 → 64.29 → 69.45 |
| GLM-5.3-Flash | ClassEval-Cangjie | direct | Agent (15 steps) | 3 | 1 | 16.67 | ≥83.33 ± 0.00 | 9,306,275 | 61,851,795 | 128.96 | 145.14 | 16.67 → 38.89 → 50.40 → 57.54 → 62.70 → 66.67 → 68.65 → 71.83 → 73.41 → 75.00 → 77.38 → 78.97 → 80.16 → 81.35 → 82.14 → 83.33 |
| GLM-5.3-Flash | ClassEval-Cangjie | direct | blind | 3 | 0 | 16.67 | 27.78 ± 3.64 | 3,072,155 | 84,196,947 | 510.19 | 558.73 | 16.67 → 20.64 → 23.81 → 25.40 → 26.59 → 27.78 |
| GLM-5.3-Flash | ClassEval-Cangjie | direct | hint | 3 | 3 | 16.67 | ≥73.41 ± 1.82 | 2,658,113 | 28,849,488 | 67.19 | 85.55 | 16.67 → 41.67 → 56.74 → 63.49 → 69.84 → 73.41 |
| GLM-5.3-Flash | ClassEval-Cangjie | direct | rag | 3 | 21 | 16.67 | ≥71.83 ± 1.82 | 2,967,174 | 28,552,414 | 68.19 | 86.96 | 16.67 → 44.05 → 55.95 → 64.69 → 68.26 → 71.83 |
| GLM-5.3-Flash | ClassEval-Cangjie | direct | rag2 | 3 | 1 | 16.67 | ≥72.62 ± 4.29 | 3,364,338 | 37,474,930 | 88.97 | 107.54 | 16.67 → 44.45 → 59.13 → 65.48 → 70.24 → 72.62 |
| GLM-5.3-Flash | ClassEval-Cangjie | direct | raw | 3 | 0 | 16.67 | 70.64 ± 3.44 | 2,601,603 | 39,576,389 | 95.09 | 114.18 | 16.67 → 40.88 → 56.35 → 63.50 → 67.86 → 70.64 |
| GLM-5.3-Flash | ClassEval-Cangjie | syntax | Agent (5 steps) | 3 | 1 | 28.57 | ≥74.21 ± 4.18 | 3,059,298 | 23,845,077 | 55.49 | 87.36 | 30.16 → 55.95 → 66.27 → 70.24 → 71.43 → 74.21 |
| GLM-5.3-Flash | ClassEval-Cangjie | syntax | Agent (15 steps)† | 3 | 13 | 38.10 | ≥80.55 ± 1.82 | 9,450,431 | 54,798,155 | 118.90 | — | 38.10 → 50.79 → 61.11 → 64.29 → 67.07 → 70.64 → 72.62 → 73.02 → 75.79 → 76.98 → 77.38 → 77.78 → 78.57 → 79.36 → 79.76 → 80.55 |
| GLM-5.3-Flash | ClassEval-Cangjie | syntax | blind | 3 | 1 | 33.33 | ≥57.54 ± 1.82 | 3,564,798 | 53,120,840 | 156.74 | 197.84 | 33.33 → 44.84 → 51.19 → 54.76 → 56.35 → 57.54 |
| GLM-5.3-Flash | ClassEval-Cangjie | syntax | hint | 3 | 1 | 29.76 | ≥76.59 ± 1.82 | 3,288,415 | 31,156,991 | 69.81 | 100.69 | 32.14 → 52.78 → 62.30 → 69.84 → 73.41 → 76.59 |
| GLM-5.3-Flash | ClassEval-Cangjie | syntax | rag | 3 | 4 | 33.33 | ≥73.41 ± 0.69 | 3,660,488 | 30,665,558 | 71.96 | 104.17 | 33.33 → 51.59 → 63.49 → 69.45 → 71.43 → 73.41 |
| GLM-5.3-Flash | ClassEval-Cangjie | syntax | raw | 3 | 3 | 33.33 | ≥77.38 ± 0.00 | 3,058,417 | 30,850,851 | 68.30 | 98.86 | 32.14 → 57.14 → 67.86 → 72.22 → 74.60 → 77.38 |
| GLM-5.3-Flash | HumanEval-Cangjie | direct | Agent (5 steps) | 3 | 0 | 59.15 | 99.80 ± 0.35 | 283,800 | 1,326,994 | 1.20 | 4.13 | 59.15 → 91.05 → 95.53 → 97.97 → 98.98 → 99.80 |
| GLM-5.3-Flash | HumanEval-Cangjie | direct | Agent (15 steps) | 3 | 0 | 59.15 | 100.00 ± 0.00 | 315,024 | 1,361,836 | 1.24 | 4.16 | 59.15 → 90.04 → 96.14 → 98.58 → 98.98 → 99.19 → 99.59 → 99.80 → 99.80 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 |
| GLM-5.3-Flash | HumanEval-Cangjie | direct | blind | 3 | 0 | 59.15 | 90.65 ± 2.47 | 646,143 | 27,095,244 | 25.68 | 28.90 | 59.15 → 71.14 → 77.44 → 82.73 → 87.20 → 90.65 |
| GLM-5.3-Flash | HumanEval-Cangjie | direct | hint | 3 | 1 | 59.15 | ≥99.80 ± 0.35 | 206,260 | 2,489,722 | 2.18 | 5.11 | 59.15 → 93.49 → 98.98 → 99.39 → 99.80 → 99.80 |
| GLM-5.3-Flash | HumanEval-Cangjie | direct | hint (compile-only) | 3 | 0 | 59.15 | 97.15 ± 0.70 | 204,303 | 1,421,497 | 1.30 | 4.31 | 59.15 → 92.07 → 96.34 → 97.15 → 97.15 → 97.15 |
| GLM-5.3-Flash | HumanEval-Cangjie | direct | rag | 3 | 0 | 59.15 | 99.19 ± 0.35 | 400,463 | 4,884,341 | 4.30 | 7.25 | 59.15 → 94.10 → 98.37 → 99.19 → 99.19 → 99.19 |
| GLM-5.3-Flash | HumanEval-Cangjie | direct | rag2 | 3 | 0 | 59.15 | 99.59 ± 0.35 | 354,578 | 2,444,692 | 2.28 | 5.22 | 59.15 → 94.51 → 98.17 → 99.59 → 99.59 → 99.59 |
| GLM-5.3-Flash | HumanEval-Cangjie | direct | rag (compile-only) | 3 | 0 | 59.15 | 96.75 ± 1.27 | 312,913 | 1,579,456 | 1.47 | 4.49 | 59.15 → 92.88 → 96.54 → 96.75 → 96.75 → 96.75 |
| GLM-5.3-Flash | HumanEval-Cangjie | direct | raw | 3 | 0 | 59.15 | 99.39 ± 0.00 | 207,711 | 3,624,262 | 3.16 | 6.10 | 59.15 → 93.49 → 97.76 → 98.98 → 99.19 → 99.39 |
| GLM-5.3-Flash | HumanEval-Cangjie | direct | raw (compile-only) | 3 | 0 | 59.15 | 97.15 ± 0.35 | 189,131 | 1,284,638 | 1.18 | 4.19 | 59.15 → 92.07 → 95.93 → 96.95 → 97.15 → 97.15 |
| GLM-5.3-Flash | HumanEval-Cangjie | syntax | Agent (5 steps) | 3 | 0 | 92.68 | 100.00 ± 0.00 | 133,871 | 563,573 | 0.51 | 2.86 | 92.68 → 98.58 → 99.59 → 99.80 → 99.80 → 100.00 |
| GLM-5.3-Flash | HumanEval-Cangjie | syntax | Agent (15 steps) | 3 | 0 | 92.68 | 100.00 ± 0.00 | 182,702 | 502,661 | 0.47 | 2.82 | 92.68 → 97.56 → 98.98 → 99.80 → 99.80 → 99.80 → 99.80 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 |
| GLM-5.3-Flash | HumanEval-Cangjie | syntax | blind | 3 | 0 | 92.68 | 100.00 ± 0.00 | 133,586 | 1,045,970 | 0.93 | 3.28 | 92.68 → 97.76 → 99.80 → 100.00 → 100.00 → 100.00 |
| GLM-5.3-Flash | HumanEval-Cangjie | syntax | hint | 3 | 0 | 92.68 | 100.00 ± 0.00 | 127,895 | 548,390 | 0.50 | 2.85 | 92.68 → 98.78 → 99.80 → 100.00 → 100.00 → 100.00 |
| GLM-5.3-Flash | HumanEval-Cangjie | syntax | rag | 3 | 0 | 92.68 | 100.00 ± 0.00 | 150,394 | 459,622 | 0.43 | 2.78 | 92.68 → 98.78 → 100.00 → 100.00 → 100.00 → 100.00 |
| GLM-5.3-Flash | HumanEval-Cangjie | syntax | rag2 | 3 | 0 | 92.68 | 100.00 ± 0.00 | 148,623 | 440,615 | 0.43 | 2.78 | 92.68 → 98.58 → 100.00 → 100.00 → 100.00 → 100.00 |
| GLM-5.3-Flash | HumanEval-Cangjie | syntax | raw | 3 | 0 | 92.68 | 100.00 ± 0.00 | 144,196 | 572,885 | 0.52 | 2.87 | 92.68 → 97.97 → 99.19 → 100.00 → 100.00 → 100.00 |
| GLM-5.3-Flash | Original-30 | direct | Agent (5 steps) | 3 | 0 | 23.33 | 95.56 ± 1.93 | 125,998 | 727,734 | 3.73 | 7.00 | 23.33 → 88.89 → 88.89 → 90.00 → 94.44 → 95.56 |
| GLM-5.3-Flash | Original-30 | direct | Agent (15 steps) | 3 | 0 | 23.33 | 100.00 ± 0.00 | 149,153 | 1,516,553 | 7.27 | 10.40 | 23.33 → 84.44 → 90.00 → 91.11 → 94.44 → 97.78 → 97.78 → 98.89 → 98.89 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 |
| GLM-5.3-Flash | Original-30 | direct | blind | 3 | 0 | 23.33 | 82.22 ± 5.09 | 229,705 | 6,227,261 | 35.70 | 39.50 | 23.33 → 43.33 → 62.22 → 75.56 → 80.00 → 82.22 |
| GLM-5.3-Flash | Original-30 | direct | hint | 3 | 0 | 23.33 | 98.89 ± 1.92 | 102,847 | 882,645 | 4.30 | 7.46 | 23.33 → 87.78 → 93.33 → 96.67 → 96.67 → 98.89 |
| GLM-5.3-Flash | Original-30 | direct | rag | 3 | 0 | 23.33 | 100.00 ± 0.00 | 153,235 | 714,224 | 3.54 | 6.66 | 23.33 → 84.45 → 94.44 → 100.00 → 100.00 → 100.00 |
| GLM-5.3-Flash | Original-30 | direct | rag2 | 3 | 0 | 23.33 | 96.67 ± 3.34 | 191,863 | 1,887,507 | 9.60 | 12.83 | 23.33 → 85.56 → 92.22 → 95.56 → 95.56 → 96.67 |
| GLM-5.3-Flash | Original-30 | direct | raw | 3 | 0 | 23.33 | 100.00 ± 0.00 | 91,455 | 1,188,080 | 5.66 | 8.79 | 23.33 → 87.78 → 92.22 → 95.56 → 100.00 → 100.00 |
| GLM-5.3-Flash | Original-30 | syntax | Agent (5 steps) | 3 | 0 | 90.00 | 100.00 ± 0.00 | 42,240 | 95,912 | 0.50 | 3.21 | 90.00 → 96.67 → 100.00 → 100.00 → 100.00 → 100.00 |
| GLM-5.3-Flash | Original-30 | syntax | Agent (15 steps) | 3 | 0 | 90.00 | 100.00 ± 0.00 | 42,146 | 72,151 | 0.39 | 3.10 | 90.00 → 96.67 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 |
| GLM-5.3-Flash | Original-30 | syntax | blind | 3 | 0 | 90.00 | 100.00 ± 0.00 | 36,265 | 297,610 | 1.44 | 4.15 | 90.00 → 97.78 → 100.00 → 100.00 → 100.00 → 100.00 |
| GLM-5.3-Flash | Original-30 | syntax | hint | 3 | 0 | 90.00 | 100.00 ± 0.00 | 54,757 | 186,630 | 0.94 | 3.65 | 90.00 → 94.44 → 98.89 → 100.00 → 100.00 → 100.00 |
| GLM-5.3-Flash | Original-30 | syntax | rag | 3 | 0 | 90.00 | 100.00 ± 0.00 | 52,828 | 98,117 | 0.53 | 3.24 | 90.00 → 95.56 → 100.00 → 100.00 → 100.00 → 100.00 |
| GLM-5.3-Flash | Original-30 | syntax | rag2 | 3 | 0 | 90.00 | 100.00 ± 0.00 | 67,043 | 189,346 | 1.01 | 3.72 | 90.00 → 95.56 → 97.78 → 100.00 → 100.00 → 100.00 |
| GLM-5.3-Flash | Original-30 | syntax | raw | 3 | 0 | 90.00 | 100.00 ± 0.00 | 49,995 | 128,042 | 0.66 | 3.37 | 90.00 → 95.55 → 98.89 → 100.00 → 100.00 → 100.00 |
| GPT-6-Luna | ClassEval-Cangjie | direct | Agent (5 steps) | 3 | 0 | 25.00 | 61.90 ± 2.39 | 2,493,232 | 1,026,571 | 4.89 | 6.83 | 24.60 → 43.65 → 50.79 → 55.95 → 58.33 → 61.90 |
| GPT-6-Luna | ClassEval-Cangjie | direct | Agent (15 steps) | 3 | 0 | 25.00 | 71.43 ± 2.06 | 12,522,012 | 2,776,085 | 14.67 | 16.35 | 25.00 → 42.07 → 50.40 → 57.14 → 59.52 → 62.70 → 64.69 → 66.27 → 67.46 → 69.05 → 69.45 → 69.84 → 70.64 → 70.64 → 71.03 → 71.43 |
| GPT-6-Luna | ClassEval-Cangjie | direct | blind | 3 | 0 | 25.00 | 37.30 ± 2.48 | 2,726,377 | 1,797,796 | 12.46 | 15.69 | 25.00 → 32.93 → 35.71 → 36.51 → 36.91 → 37.30 |
| GPT-6-Luna | ClassEval-Cangjie | direct | hint | 3 | 0 | 25.00 | 59.52 ± 1.19 | 2,605,389 | 1,315,930 | 6.12 | 8.15 | 25.00 → 42.07 → 51.19 → 56.74 → 57.93 → 59.52 |
| GPT-6-Luna | ClassEval-Cangjie | direct | rag | 3 | 0 | 25.00 | 61.90 ± 1.20 | 3,580,027 | 1,302,325 | 6.47 | 8.41 | 24.60 → 43.26 → 52.78 → 56.74 → 60.31 → 61.90 |
| GPT-6-Luna | ClassEval-Cangjie | direct | rag2 | 3 | 0 | 25.00 | 59.12 ± 0.69 | 3,601,119 | 1,295,540 | 7.94 | 9.97 | 24.60 → 43.26 → 50.00 → 54.36 → 57.54 → 59.12 |
| GPT-6-Luna | ClassEval-Cangjie | direct | raw | 3 | 0 | 23.81 | 59.52 ± 2.06 | 2,547,065 | 1,353,112 | 6.21 | 8.23 | 24.21 → 42.07 → 51.59 → 55.95 → 58.33 → 59.52 |
| GPT-6-Luna | ClassEval-Cangjie | syntax | Agent (5 steps) | 3 | 0 | 28.57 | 62.70 ± 1.38 | 4,128,198 | 1,000,314 | 5.78 | 7.65 | 28.57 → 41.67 → 48.81 → 54.76 → 58.73 → 62.70 |
| GPT-6-Luna | ClassEval-Cangjie | syntax | Agent (15 steps) | 3 | 0 | 28.57 | 68.26 ± 1.82 | 17,183,605 | 2,956,628 | 18.59 | 20.31 | 28.57 → 41.67 → 47.22 → 53.97 → 58.33 → 61.51 → 62.30 → 63.49 → 64.29 → 65.88 → 66.27 → 66.27 → 67.86 → 68.26 → 68.26 → 68.26 |
| GPT-6-Luna | ClassEval-Cangjie | syntax | blind | 3 | 0 | 28.57 | 40.48 ± 1.19 | 4,474,361 | 1,623,403 | 12.34 | 15.25 | 28.57 → 35.71 → 37.70 → 39.29 → 39.69 → 40.48 |
| GPT-6-Luna | ClassEval-Cangjie | syntax | hint | 3 | 0 | 28.57 | 61.90 ± 1.20 | 4,166,029 | 1,223,535 | 6.59 | 8.49 | 28.57 → 41.67 → 49.60 → 55.95 → 60.31 → 61.90 |
| GPT-6-Luna | ClassEval-Cangjie | syntax | rag | 3 | 0 | 28.57 | 61.90 ± 0.00 | 5,295,875 | 1,222,636 | 7.31 | 9.21 | 28.57 → 41.67 → 48.81 → 55.95 → 60.31 → 61.90 |
| GPT-6-Luna | ClassEval-Cangjie | syntax | rag2 | 3 | 0 | 28.57 | 62.30 ± 1.38 | 5,126,900 | 1,203,530 | 8.09 | 9.97 | 28.57 → 43.26 → 50.00 → 54.36 → 60.31 → 62.30 |
| GPT-6-Luna | ClassEval-Cangjie | syntax | raw | 3 | 0 | 28.57 | 61.90 ± 1.20 | 4,024,740 | 1,183,174 | 6.37 | 8.27 | 28.57 → 42.46 → 49.60 → 55.95 → 60.71 → 61.90 |
| GPT-6-Luna | HumanEval-Cangjie | direct | Agent (5 steps) | 3 | 0 | 60.37 | 94.51 ± 2.11 | 533,988 | 269,019 | 0.40 | 0.95 | 60.37 → 85.37 → 89.02 → 91.87 → 93.29 → 94.51 |
| GPT-6-Luna | HumanEval-Cangjie | direct | Agent (15 steps) | 3 | 0 | 60.37 | 97.76 ± 1.54 | 1,419,056 | 492,090 | 0.81 | 1.33 | 60.37 → 84.15 → 87.80 → 90.65 → 93.09 → 93.49 → 94.51 → 95.12 → 96.14 → 96.14 → 96.54 → 96.95 → 96.95 → 97.56 → 97.76 → 97.76 |
| GPT-6-Luna | HumanEval-Cangjie | direct | blind | 3 | 0 | 60.37 | 80.08 ± 0.93 | 668,924 | 1,069,464 | 1.53 | 2.17 | 60.37 → 70.53 → 75.00 → 77.64 → 78.46 → 80.08 |
| GPT-6-Luna | HumanEval-Cangjie | direct | hint | 3 | 0 | 60.37 | 97.15 ± 0.35 | 353,820 | 327,976 | 0.42 | 0.95 | 60.37 → 89.83 → 93.09 → 94.71 → 96.54 → 97.15 |
| GPT-6-Luna | HumanEval-Cangjie | direct | hint (compile-only) | 3 | 0 | 60.37 | 94.10 ± 0.35 | 256,881 | 179,446 | 0.25 | 0.79 | 60.37 → 87.40 → 91.46 → 93.09 → 93.90 → 94.10 |
| GPT-6-Luna | HumanEval-Cangjie | direct | rag | 3 | 0 | 60.37 | 96.14 ± 0.70 | 718,265 | 379,230 | 0.55 | 1.09 | 60.37 → 87.60 → 92.27 → 95.12 → 95.73 → 96.14 |
| GPT-6-Luna | HumanEval-Cangjie | direct | rag2 | 3 | 0 | 60.37 | 95.93 ± 0.93 | 668,569 | 347,034 | 0.67 | 1.21 | 60.37 → 88.00 → 93.90 → 95.53 → 95.73 → 95.93 |
| GPT-6-Luna | HumanEval-Cangjie | direct | rag (compile-only) | 3 | 0 | 60.37 | 93.09 ± 0.70 | 414,565 | 203,300 | 0.31 | 0.86 | 60.37 → 85.37 → 89.43 → 92.27 → 93.09 → 93.09 |
| GPT-6-Luna | HumanEval-Cangjie | direct | raw | 3 | 0 | 60.37 | 95.73 ± 0.61 | 364,988 | 421,422 | 0.52 | 1.06 | 60.37 → 87.20 → 91.87 → 93.90 → 95.32 → 95.73 |
| GPT-6-Luna | HumanEval-Cangjie | direct | raw (compile-only) | 3 | 0 | 60.37 | 92.88 ± 1.27 | 256,846 | 243,603 | 0.32 | 0.87 | 60.37 → 85.78 → 89.02 → 91.26 → 92.88 → 92.88 |
| GPT-6-Luna | HumanEval-Cangjie | syntax | Agent (5 steps) | 3 | 0 | 87.80 | 98.58 ± 0.35 | 414,895 | 115,706 | 0.20 | 0.77 | 87.80 → 95.73 → 96.75 → 97.36 → 97.97 → 98.58 |
| GPT-6-Luna | HumanEval-Cangjie | syntax | Agent (15 steps) | 3 | 0 | 87.80 | 98.78 ± 0.00 | 884,800 | 250,956 | 0.44 | 1.00 | 87.80 → 96.14 → 96.95 → 98.17 → 98.37 → 98.37 → 98.37 → 98.37 → 98.37 → 98.58 → 98.58 → 98.58 → 98.58 → 98.58 → 98.78 → 98.78 |
| GPT-6-Luna | HumanEval-Cangjie | syntax | blind | 3 | 0 | 87.80 | 95.32 ± 0.70 | 566,519 | 218,130 | 0.35 | 0.94 | 87.80 → 93.29 → 94.51 → 95.12 → 95.32 → 95.32 |
| GPT-6-Luna | HumanEval-Cangjie | syntax | hint | 3 | 0 | 87.80 | 97.76 ± 0.35 | 383,278 | 129,727 | 0.21 | 0.78 | 87.80 → 96.54 → 97.76 → 97.76 → 97.76 → 97.76 |
| GPT-6-Luna | HumanEval-Cangjie | syntax | rag | 3 | 0 | 87.80 | 98.98 ± 0.35 | 407,092 | 127,616 | 0.21 | 0.78 | 87.80 → 97.15 → 98.37 → 98.58 → 98.78 → 98.98 |
| GPT-6-Luna | HumanEval-Cangjie | syntax | rag2 | 3 | 0 | 87.80 | 98.17 ± 0.61 | 498,443 | 130,086 | 0.29 | 0.86 | 87.80 → 96.75 → 97.36 → 97.97 → 98.17 → 98.17 |
| GPT-6-Luna | HumanEval-Cangjie | syntax | raw | 3 | 0 | 87.80 | 98.98 ± 0.70 | 303,107 | 117,826 | 0.18 | 0.75 | 87.80 → 97.36 → 98.58 → 98.78 → 98.78 → 98.98 |
| GPT-6-Luna | Original-30 | direct | Agent (5 steps) | 3 | 0 | 60.00 | 98.89 ± 1.92 | 98,750 | 36,842 | 0.32 | 0.98 | 60.00 → 83.33 → 88.89 → 91.11 → 95.56 → 98.89 |
| GPT-6-Luna | Original-30 | direct | Agent (15 steps) | 3 | 0 | 60.00 | 100.00 ± 0.00 | 182,154 | 45,677 | 0.46 | 1.11 | 60.00 → 83.33 → 87.78 → 88.89 → 91.11 → 96.67 → 97.78 → 97.78 → 97.78 → 97.78 → 98.89 → 98.89 → 98.89 → 100.00 → 100.00 → 100.00 |
| GPT-6-Luna | Original-30 | direct | blind | 3 | 0 | 60.00 | 74.44 ± 1.93 | 130,787 | 172,062 | 1.48 | 2.36 | 60.00 → 68.89 → 71.11 → 73.33 → 74.44 → 74.44 |
| GPT-6-Luna | Original-30 | direct | hint | 3 | 0 | 60.00 | 100.00 ± 0.00 | 62,204 | 45,334 | 0.32 | 0.98 | 60.00 → 90.00 → 96.67 → 96.67 → 100.00 → 100.00 |
| GPT-6-Luna | Original-30 | direct | rag | 3 | 0 | 60.00 | 100.00 ± 0.00 | 110,388 | 53,783 | 0.42 | 1.08 | 60.00 → 86.67 → 95.56 → 97.78 → 100.00 → 100.00 |
| GPT-6-Luna | Original-30 | direct | rag2 | 3 | 0 | 60.00 | 100.00 ± 0.00 | 93,034 | 46,848 | 0.51 | 1.16 | 60.00 → 84.44 → 95.55 → 98.89 → 100.00 → 100.00 |
| GPT-6-Luna | Original-30 | direct | raw | 3 | 0 | 60.00 | 97.78 ± 1.92 | 65,683 | 60,913 | 0.42 | 1.09 | 60.00 → 88.89 → 95.56 → 97.78 → 97.78 → 97.78 |
| GPT-6-Luna | Original-30 | syntax | Agent (5 steps) | 3 | 0 | 96.67 | 100.00 ± 0.00 | 27,558 | 6,824 | 0.07 | 0.74 | 96.67 → 96.67 → 100.00 → 100.00 → 100.00 → 100.00 |
| GPT-6-Luna | Original-30 | syntax | Agent (15 steps) | 3 | 0 | 96.67 | 100.00 ± 0.00 | 27,558 | 6,775 | 0.07 | 0.74 | 96.67 → 96.67 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 |
| GPT-6-Luna | Original-30 | syntax | blind | 3 | 0 | 96.67 | 96.67 ± 0.00 | 95,709 | 39,812 | 0.34 | 1.03 | 96.67 → 96.67 → 96.67 → 96.67 → 96.67 → 96.67 |
| GPT-6-Luna | Original-30 | syntax | hint | 3 | 0 | 96.67 | 100.00 ± 0.00 | 27,573 | 6,874 | 0.07 | 0.74 | 96.67 → 96.67 → 100.00 → 100.00 → 100.00 → 100.00 |
| GPT-6-Luna | Original-30 | syntax | rag | 3 | 0 | 96.67 | 100.00 ± 0.00 | 13,566 | 4,168 | 0.04 | 0.71 | 96.67 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 |
| GPT-6-Luna | Original-30 | syntax | rag2 | 3 | 0 | 96.67 | 100.00 ± 0.00 | 27,511 | 6,087 | 0.08 | 0.75 | 96.67 → 97.78 → 100.00 → 100.00 → 100.00 → 100.00 |
| GPT-6-Luna | Original-30 | syntax | raw | 3 | 0 | 96.67 | 100.00 ± 0.00 | 21,952 | 5,993 | 0.06 | 0.73 | 96.67 → 97.78 → 100.00 → 100.00 → 100.00 → 100.00 |
| Claude-Haiku-5.5 | ClassEval-Cangjie | direct | Agent (5 steps) | 3 | 0 | 25.00 | 65.48 ± 0.00 | 4,894,253 | 1,902,010 | 8.73 | 11.49 | 25.00 → 45.64 → 53.17 → 58.73 → 62.70 → 65.48 |
| Claude-Haiku-5.5 | ClassEval-Cangjie | direct | Agent (15 steps) | 3 | 0 | 25.00 | 67.46 ± 0.69 | 25,034,572 | 3,767,303 | 25.81 | 28.49 | 25.00 → 44.05 → 55.95 → 59.92 → 63.10 → 65.08 → 65.48 → 66.27 → 66.67 → 67.07 → 67.07 → 67.07 → 67.46 → 67.46 → 67.46 → 67.46 |
| Claude-Haiku-5.5 | ClassEval-Cangjie | direct | blind | 3 | 0 | 25.00 | 34.52 ± 2.38 | 6,400,215 | 3,173,300 | 25.59 | 30.83 | 25.00 → 30.16 → 31.35 → 33.33 → 34.12 → 34.52 |
| Claude-Haiku-5.5 | ClassEval-Cangjie | direct | hint | 3 | 0 | 25.00 | 65.08 ± 1.82 | 4,926,618 | 2,182,158 | 9.66 | 12.44 | 25.00 → 44.84 → 55.55 → 62.30 → 64.69 → 65.08 |
| Claude-Haiku-5.5 | ClassEval-Cangjie | direct | rag | 3 | 0 | 25.00 | 64.29 ± 1.19 | 6,551,287 | 2,287,363 | 11.10 | 13.92 | 25.00 → 46.43 → 55.95 → 61.91 → 63.49 → 64.29 |
| Claude-Haiku-5.5 | ClassEval-Cangjie | direct | rag2 | 3 | 0 | 25.00 | 65.48 ± 1.19 | 6,328,912 | 2,255,054 | 11.62 | 14.38 | 25.00 → 46.43 → 56.35 → 61.90 → 64.69 → 65.48 |
| Claude-Haiku-5.5 | ClassEval-Cangjie | direct | raw | 3 | 0 | 25.00 | 64.29 ± 3.58 | 5,011,581 | 2,253,256 | 10.05 | 12.86 | 25.00 → 45.24 → 53.97 → 59.92 → 63.09 → 64.29 |
| Claude-Haiku-5.5 | ClassEval-Cangjie | syntax | Agent (5 steps) | 3 | 0 | 39.29 | 63.10 ± 0.00 | 6,053,138 | 1,676,367 | 9.08 | 13.10 | 39.29 → 51.19 → 58.33 → 61.11 → 61.90 → 63.10 |
| Claude-Haiku-5.5 | ClassEval-Cangjie | syntax | Agent (15 steps) | 3 | 0 | 39.29 | 66.27 ± 1.82 | 27,674,233 | 3,475,925 | 26.98 | 30.81 | 39.29 → 53.57 → 59.12 → 62.70 → 63.89 → 64.69 → 65.08 → 65.08 → 65.08 → 65.48 → 65.88 → 65.88 → 66.27 → 66.27 → 66.27 → 66.27 |
| Claude-Haiku-5.5 | ClassEval-Cangjie | syntax | blind | 3 | 0 | 39.29 | 50.00 ± 1.19 | 7,138,478 | 2,626,925 | 16.09 | 21.16 | 39.29 → 44.84 → 47.62 → 49.21 → 50.00 → 50.00 |
| Claude-Haiku-5.5 | ClassEval-Cangjie | syntax | hint | 3 | 0 | 39.29 | 64.29 ± 1.19 | 6,335,098 | 2,071,649 | 10.30 | 14.25 | 39.29 → 52.78 → 59.52 → 62.70 → 63.49 → 64.29 |
| Claude-Haiku-5.5 | ClassEval-Cangjie | syntax | rag | 3 | 0 | 39.29 | 63.89 ± 0.69 | 7,895,901 | 2,168,254 | 11.64 | 15.61 | 39.29 → 55.16 → 59.92 → 62.70 → 63.50 → 63.89 |
| Claude-Haiku-5.5 | ClassEval-Cangjie | syntax | rag2 | 3 | 0 | 39.29 | 63.50 ± 0.69 | 7,735,962 | 2,145,457 | 12.41 | 16.41 | 39.29 → 53.57 → 58.73 → 62.70 → 63.50 → 63.50 |
| Claude-Haiku-5.5 | ClassEval-Cangjie | syntax | raw | 3 | 0 | 39.29 | 64.69 ± 0.69 | 6,334,795 | 2,157,874 | 10.51 | 14.43 | 39.29 → 53.57 → 58.33 → 61.90 → 63.50 → 64.69 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | direct | Agent (5 steps) | 3 | 0 | 77.44 | 100.00 ± 0.00 | 255,215 | 178,261 | 0.23 | 0.74 | 77.44 → 92.07 → 96.95 → 99.59 → 100.00 → 100.00 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | direct | Agent (15 steps) | 3 | 0 | 77.44 | 100.00 ± 0.00 | 218,521 | 171,080 | 0.22 | 0.72 | 77.44 → 94.31 → 97.56 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | direct | blind | 3 | 0 | 77.44 | 92.68 ± 1.22 | 534,408 | 493,049 | 0.66 | 1.20 | 77.44 → 84.15 → 88.01 → 90.85 → 91.87 → 92.68 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | direct | hint | 3 | 0 | 77.44 | 100.00 ± 0.00 | 187,759 | 145,554 | 0.19 | 0.69 | 77.44 → 96.34 → 98.98 → 99.80 → 100.00 → 100.00 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | direct | hint (compile-only) | 3 | 0 | 77.44 | 99.39 ± 0.00 | 194,653 | 148,734 | 0.19 | 0.70 | 77.44 → 94.51 → 98.58 → 99.39 → 99.39 → 99.39 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | direct | rag | 3 | 0 | 77.44 | 100.00 ± 0.00 | 343,162 | 154,607 | 0.23 | 0.73 | 77.44 → 96.54 → 99.19 → 99.59 → 100.00 → 100.00 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | direct | rag2 | 3 | 0 | 77.44 | 100.00 ± 0.00 | 269,297 | 128,315 | 0.25 | 0.75 | 77.44 → 97.97 → 99.80 → 100.00 → 100.00 → 100.00 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | direct | rag (compile-only) | 3 | 0 | 77.44 | 99.19 ± 0.35 | 310,116 | 142,643 | 0.21 | 0.72 | 77.44 → 95.93 → 98.58 → 99.19 → 99.19 → 99.19 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | direct | raw | 3 | 0 | 77.44 | 100.00 ± 0.00 | 194,718 | 173,518 | 0.22 | 0.72 | 77.44 → 94.51 → 98.78 → 99.80 → 100.00 → 100.00 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | direct | raw (compile-only) | 3 | 0 | 77.44 | 98.98 ± 0.70 | 181,273 | 163,517 | 0.21 | 0.71 | 77.44 → 93.70 → 97.97 → 98.98 → 98.98 → 98.98 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | syntax | Agent (5 steps) | 3 | 0 | 93.29 | 99.80 ± 0.35 | 232,307 | 64,281 | 0.11 | 1.01 | 93.29 → 97.76 → 99.39 → 99.59 → 99.80 → 99.80 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | syntax | Agent (15 steps) | 3 | 0 | 93.29 | 100.00 ± 0.00 | 221,680 | 57,436 | 0.10 | 1.00 | 93.29 → 97.56 → 99.59 → 99.80 → 99.80 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | syntax | blind | 3 | 0 | 93.29 | 99.19 ± 0.35 | 352,253 | 137,812 | 0.21 | 1.11 | 93.29 → 95.73 → 97.56 → 98.98 → 99.19 → 99.19 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | syntax | hint | 3 | 0 | 93.29 | 100.00 ± 0.00 | 204,258 | 63,260 | 0.11 | 1.00 | 93.29 → 97.97 → 99.59 → 100.00 → 100.00 → 100.00 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | syntax | rag | 3 | 0 | 93.29 | 99.80 ± 0.35 | 254,865 | 76,248 | 0.13 | 1.02 | 93.29 → 98.58 → 99.59 → 99.80 → 99.80 → 99.80 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | syntax | rag2 | 3 | 0 | 93.29 | 100.00 ± 0.00 | 195,728 | 44,064 | 0.10 | 0.99 | 93.29 → 99.19 → 100.00 → 100.00 → 100.00 → 100.00 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | syntax | raw | 3 | 0 | 93.29 | 100.00 ± 0.00 | 185,340 | 65,730 | 0.10 | 1.00 | 93.29 → 98.37 → 99.59 → 100.00 → 100.00 → 100.00 |
| Claude-Haiku-5.5 | Original-30 | direct | Agent (5 steps) | 3 | 0 | 73.33 | 100.00 ± 0.00 | 46,025 | 35,829 | 0.25 | 0.85 | 73.33 → 91.11 → 98.89 → 100.00 → 100.00 → 100.00 |
| Claude-Haiku-5.5 | Original-30 | direct | Agent (15 steps) | 3 | 0 | 73.33 | 100.00 ± 0.00 | 45,375 | 35,709 | 0.25 | 0.85 | 73.33 → 93.33 → 97.78 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 |
| Claude-Haiku-5.5 | Original-30 | direct | blind | 3 | 0 | 73.33 | 90.00 ± 3.33 | 183,417 | 144,560 | 1.12 | 1.78 | 73.33 → 78.89 → 81.11 → 87.78 → 88.89 → 90.00 |
| Claude-Haiku-5.5 | Original-30 | direct | hint | 3 | 0 | 73.33 | 100.00 ± 0.00 | 36,283 | 31,060 | 0.21 | 0.81 | 73.33 → 96.67 → 100.00 → 100.00 → 100.00 → 100.00 |
| Claude-Haiku-5.5 | Original-30 | direct | rag | 3 | 0 | 73.33 | 100.00 ± 0.00 | 66,074 | 34,757 | 0.27 | 0.87 | 73.33 → 95.56 → 100.00 → 100.00 → 100.00 → 100.00 |
| Claude-Haiku-5.5 | Original-30 | direct | rag2 | 3 | 0 | 73.33 | 100.00 ± 0.00 | 82,959 | 34,153 | 0.35 | 0.95 | 73.33 → 95.56 → 98.89 → 98.89 → 100.00 → 100.00 |
| Claude-Haiku-5.5 | Original-30 | direct | raw | 3 | 0 | 73.33 | 100.00 ± 0.00 | 56,072 | 41,429 | 0.29 | 0.89 | 73.33 → 95.56 → 97.78 → 97.78 → 98.89 → 100.00 |
| Claude-Haiku-5.5 | Original-30 | syntax | Agent (5 steps) | 3 | 0 | 93.33 | 100.00 ± 0.00 | 46,664 | 16,809 | 0.15 | 1.14 | 93.33 → 96.67 → 100.00 → 100.00 → 100.00 → 100.00 |
| Claude-Haiku-5.5 | Original-30 | syntax | Agent (15 steps) | 3 | 0 | 93.33 | 100.00 ± 0.00 | 46,694 | 19,141 | 0.16 | 1.15 | 93.33 → 96.67 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 |
| Claude-Haiku-5.5 | Original-30 | syntax | blind | 3 | 0 | 93.33 | 97.78 ± 1.92 | 132,863 | 53,529 | 0.46 | 1.47 | 93.33 → 95.56 → 95.56 → 95.56 → 96.67 → 97.78 |
| Claude-Haiku-5.5 | Original-30 | syntax | hint | 3 | 0 | 93.33 | 100.00 ± 0.00 | 55,112 | 18,054 | 0.16 | 1.16 | 93.33 → 96.67 → 98.89 → 100.00 → 100.00 → 100.00 |
| Claude-Haiku-5.5 | Original-30 | syntax | rag | 3 | 0 | 93.33 | 100.00 ± 0.00 | 58,782 | 15,115 | 0.15 | 1.14 | 93.33 → 96.67 → 100.00 → 100.00 → 100.00 → 100.00 |
| Claude-Haiku-5.5 | Original-30 | syntax | rag2 | 3 | 0 | 93.33 | 100.00 ± 0.00 | 59,229 | 14,360 | 0.17 | 1.16 | 93.33 → 96.67 → 100.00 → 100.00 → 100.00 → 100.00 |
| Claude-Haiku-5.5 | Original-30 | syntax | raw | 3 | 0 | 93.33 | 100.00 ± 0.00 | 46,066 | 16,444 | 0.14 | 1.14 | 93.33 → 96.67 → 100.00 → 100.00 → 100.00 → 100.00 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | direct | Agent (5 steps) | 3 | 0 | 35.71 | 75.79 ± 2.99 | 1,854,716 | 2,735,216 | 164.92 | 260.66 | 35.71 → 52.78 → 61.11 → 64.68 → 70.24 → 75.79 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | direct | Agent (15 steps) | 3 | 0 | 35.71 | 92.86 ± 3.15 | 5,983,327 | 3,705,630 | 211.28 | 289.43 | 35.71 → 50.00 → 61.11 → 68.26 → 71.83 → 75.79 → 77.38 → 79.76 → 80.95 → 82.54 → 84.12 → 85.71 → 87.70 → 90.48 → 91.67 → 92.86 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | direct | blind | 3 | 0 | 35.71 | 56.74 ± 2.48 | 2,270,469 | 6,504,896 | 494.70 | 622.58 | 35.71 → 44.45 → 48.02 → 51.98 → 55.95 → 56.74 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | direct | hint | 3 | 0 | 35.71 | 78.57 ± 2.38 | 1,677,346 | 5,147,723 | 281.56 | 373.92 | 35.71 → 57.54 → 69.05 → 75.40 → 78.17 → 78.57 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | direct | rag | 3 | 0 | 35.71 | 80.16 ± 0.69 | 2,173,280 | 4,493,418 | 247.75 | 338.28 | 35.71 → 58.73 → 73.02 → 76.98 → 79.36 → 80.16 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | direct | rag2 | 3 | 0 | 35.71 | 77.78 ± 1.82 | 2,202,406 | 5,571,987 | 312.31 | 405.61 | 35.71 → 59.12 → 69.45 → 75.40 → 76.98 → 77.78 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | direct | raw | 3 | 0 | 35.71 | 77.38 ± 2.06 | 1,746,937 | 5,824,040 | 321.95 | 415.73 | 35.71 → 56.74 → 67.86 → 71.83 → 75.00 → 77.38 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | syntax | Agent (5 steps) | 3 | 0 | 38.10 | 81.35 ± 0.69 | 2,674,477 | 3,019,102 | 175.57 | 261.69 | 38.10 → 56.74 → 65.48 → 72.22 → 76.19 → 81.35 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | syntax | Agent (15 steps) | 3 | 0 | 38.10 | 92.46 ± 1.37 | 6,715,852 | 4,168,808 | 238.58 | 314.36 | 38.10 → 59.52 → 64.68 → 71.03 → 76.98 → 79.36 → 81.74 → 84.52 → 86.11 → 86.11 → 87.30 → 89.29 → 90.08 → 90.48 → 91.27 → 92.46 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | syntax | blind | 3 | 0 | 38.10 | 59.12 ± 1.37 | 3,518,302 | 5,731,697 | 438.20 | 556.69 | 38.10 → 46.03 → 50.79 → 53.97 → 56.35 → 59.12 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | syntax | hint | 3 | 0 | 38.10 | 82.14 ± 2.38 | 2,401,457 | 5,182,067 | 277.83 | 363.12 | 38.10 → 61.91 → 71.83 → 77.38 → 79.76 → 82.14 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | syntax | rag | 3 | 0 | 38.10 | 81.35 ± 1.82 | 3,038,979 | 5,383,462 | 296.62 | 382.74 | 38.10 → 61.11 → 71.83 → 76.98 → 79.76 → 81.35 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | syntax | rag2 | 3 | 0 | 38.10 | 79.76 ± 3.15 | 3,122,586 | 5,558,993 | 312.77 | 400.61 | 38.10 → 60.31 → 68.65 → 74.21 → 78.17 → 79.76 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | syntax | raw | 3 | 0 | 38.10 | 80.55 ± 2.99 | 2,538,858 | 5,828,258 | 317.08 | 404.05 | 38.10 → 62.30 → 67.46 → 73.41 → 78.57 → 80.55 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | direct | Agent (5 steps) | 3 | 0 | 75.00 | 99.80 ± 0.35 | 338,064 | 187,902 | 5.24 | 27.37 | 75.00 → 88.61 → 92.68 → 96.34 → 98.17 → 99.80 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | direct | Agent (15 steps) | 3 | 0 | 75.00 | 100.00 ± 0.00 | 403,131 | 175,522 | 5.23 | 27.31 | 75.00 → 88.01 → 94.10 → 96.75 → 97.97 → 98.98 → 99.19 → 99.19 → 99.19 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | direct | blind | 3 | 0 | 75.00 | 99.39 ± 0.00 | 191,774 | 1,061,459 | 22.89 | 45.11 | 75.00 → 90.24 → 96.95 → 98.37 → 98.98 → 99.39 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | direct | hint | 3 | 0 | 75.00 | 100.00 ± 0.00 | 120,733 | 306,872 | 6.84 | 28.91 | 75.00 → 98.78 → 99.80 → 100.00 → 100.00 → 100.00 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | direct | hint (compile-only) | 3 | 0 | 75.00 | 98.17 ± 0.61 | 115,690 | 203,192 | 4.76 | 27.24 | 75.00 → 96.95 → 98.17 → 98.17 → 98.17 → 98.17 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | direct | rag | 3 | 0 | 75.00 | 100.00 ± 0.00 | 219,217 | 267,464 | 6.41 | 28.49 | 75.00 → 97.56 → 99.59 → 100.00 → 100.00 → 100.00 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | direct | rag2 | 3 | 0 | 75.00 | 100.00 ± 0.00 | 209,531 | 282,650 | 6.74 | 28.82 | 75.00 → 98.17 → 99.59 → 100.00 → 100.00 → 100.00 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | direct | rag (compile-only) | 3 | 0 | 75.00 | 98.37 ± 0.35 | 170,352 | 215,076 | 5.22 | 27.66 | 75.00 → 97.56 → 98.37 → 98.37 → 98.37 → 98.37 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | direct | raw | 3 | 0 | 75.00 | 100.00 ± 0.00 | 135,344 | 326,313 | 7.30 | 29.38 | 75.00 → 96.95 → 99.39 → 100.00 → 100.00 → 100.00 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | direct | raw (compile-only) | 3 | 0 | 75.00 | 97.76 ± 0.35 | 125,731 | 256,574 | 5.95 | 28.53 | 75.00 → 94.31 → 96.75 → 97.76 → 97.76 → 97.76 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | syntax | Agent (5 steps) | 3 | 0 | 92.07 | 99.80 ± 0.35 | 248,752 | 88,900 | 2.83 | 24.69 | 92.27 → 95.53 → 98.78 → 99.59 → 99.59 → 99.80 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | syntax | Agent (15 steps) | 3 | 0 | 92.68 | 100.00 ± 0.00 | 172,846 | 71,852 | 2.17 | 23.99 | 92.68 → 97.15 → 99.59 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | syntax | blind | 3 | 0 | 92.68 | 99.59 ± 0.35 | 190,329 | 272,398 | 6.42 | 28.33 | 92.68 → 97.97 → 99.19 → 99.59 → 99.59 → 99.59 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | syntax | hint | 3 | 0 | 92.68 | 100.00 ± 0.00 | 123,566 | 80,136 | 2.15 | 23.97 | 92.68 → 99.39 → 100.00 → 100.00 → 100.00 → 100.00 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | syntax | rag | 3 | 0 | 92.68 | 100.00 ± 0.00 | 174,174 | 117,452 | 3.12 | 24.94 | 92.27 → 98.98 → 100.00 → 100.00 → 100.00 → 100.00 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | syntax | rag2 | 3 | 0 | 92.07 | 100.00 ± 0.00 | 168,530 | 145,431 | 3.70 | 25.51 | 92.27 → 99.19 → 99.80 → 100.00 → 100.00 → 100.00 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | syntax | raw | 3 | 0 | 92.68 | 100.00 ± 0.00 | 127,103 | 115,788 | 2.90 | 24.72 | 92.68 → 98.98 → 100.00 → 100.00 → 100.00 → 100.00 |
| Kimi-K3.1-Pro | Original-30 | direct | Agent (5 steps) | 3 | 0 | 66.67 | 100.00 ± 0.00 | 79,404 | 36,020 | 5.80 | 27.84 | 66.67 → 86.67 → 92.22 → 92.22 → 95.56 → 100.00 |
| Kimi-K3.1-Pro | Original-30 | direct | Agent (15 steps) | 3 | 0 | 66.67 | 100.00 ± 0.00 | 66,140 | 31,936 | 5.05 | 27.09 | 66.67 → 88.89 → 95.56 → 96.67 → 96.67 → 97.78 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 |
| Kimi-K3.1-Pro | Original-30 | direct | blind | 3 | 0 | 66.67 | 95.55 ± 3.85 | 64,095 | 344,088 | 42.24 | 65.30 | 66.67 → 85.55 → 92.22 → 93.33 → 95.55 → 95.55 |
| Kimi-K3.1-Pro | Original-30 | direct | hint | 3 | 0 | 66.67 | 100.00 ± 0.00 | 24,963 | 41,596 | 5.25 | 27.29 | 66.67 → 97.78 → 100.00 → 100.00 → 100.00 → 100.00 |
| Kimi-K3.1-Pro | Original-30 | direct | rag | 3 | 0 | 66.67 | 100.00 ± 0.00 | 55,893 | 61,033 | 8.12 | 30.16 | 66.67 → 94.44 → 98.89 → 100.00 → 100.00 → 100.00 |
| Kimi-K3.1-Pro | Original-30 | direct | rag2 | 3 | 0 | 66.67 | 100.00 ± 0.00 | 43,258 | 44,074 | 6.01 | 28.05 | 66.67 → 97.78 → 100.00 → 100.00 → 100.00 → 100.00 |
| Kimi-K3.1-Pro | Original-30 | direct | raw | 3 | 0 | 66.67 | 100.00 ± 0.00 | 25,838 | 52,073 | 6.46 | 28.50 | 66.67 → 96.67 → 100.00 → 100.00 → 100.00 → 100.00 |
| Kimi-K3.1-Pro | Original-30 | syntax | Agent (5 steps) | 3 | 0 | 96.67 | 98.89 ± 1.92 | 31,764 | 20,429 | 3.04 | 28.41 | 96.67 → 98.89 → 98.89 → 98.89 → 98.89 → 98.89 |
| Kimi-K3.1-Pro | Original-30 | syntax | Agent (15 steps) | 3 | 0 | 96.67 | 100.00 ± 0.00 | 49,974 | 27,577 | 4.21 | 29.30 | 96.67 → 97.78 → 98.89 → 98.89 → 98.89 → 98.89 → 98.89 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 |
| Kimi-K3.1-Pro | Original-30 | syntax | blind | 3 | 0 | 96.67 | 100.00 ± 0.00 | 10,062 | 23,192 | 2.85 | 27.94 | 96.67 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 |
| Kimi-K3.1-Pro | Original-30 | syntax | hint | 3 | 0 | 96.67 | 100.00 ± 0.00 | 10,259 | 17,448 | 2.20 | 27.29 | 96.67 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 |
| Kimi-K3.1-Pro | Original-30 | syntax | rag | 3 | 0 | 96.67 | 100.00 ± 0.00 | 17,561 | 35,921 | 4.45 | 29.54 | 96.67 → 98.89 → 100.00 → 100.00 → 100.00 → 100.00 |
| Kimi-K3.1-Pro | Original-30 | syntax | rag2 | 3 | 0 | 96.67 | 100.00 ± 0.00 | 22,589 | 79,195 | 9.47 | 34.56 | 96.67 → 98.89 → 98.89 → 100.00 → 100.00 → 100.00 |
| Kimi-K3.1-Pro | Original-30 | syntax | raw | 3 | 0 | 96.67 | 100.00 ± 0.00 | 14,659 | 38,948 | 4.73 | 29.82 | 96.67 → 98.89 → 100.00 → 100.00 → 100.00 → 100.00 |
| MiniMax-M3.1-Flash | ClassEval-Cangjie | direct | Agent (5 steps) | 3 | 0 | 26.19 | 54.76 ± 2.06 | 2,921,816 | 2,975,885 | 16.11 | 29.44 | 26.19 → 37.70 → 42.46 → 46.03 → 47.62 → 54.76 |
| MiniMax-M3.1-Flash | ClassEval-Cangjie | direct | Agent (15 steps) | 3 | 0 | 26.19 | 63.49 ± 1.82 | 13,960,164 | 5,193,633 | 32.56 | 44.06 | 26.19 → 37.30 → 44.05 → 45.64 → 46.83 → 48.02 → 49.21 → 50.00 → 51.98 → 52.78 → 54.36 → 55.55 → 56.74 → 58.33 → 60.31 → 63.49 |
| MiniMax-M3.1-Flash | ClassEval-Cangjie | direct | blind | 3 | 0 | 26.19 | 45.64 ± 0.69 | 3,148,746 | 10,557,672 | 59.19 | 75.18 | 26.19 → 38.89 → 42.07 → 43.65 → 44.45 → 45.64 |
| MiniMax-M3.1-Flash | ClassEval-Cangjie | direct | hint | 3 | 0 | 26.19 | 65.08 ± 1.82 | 2,799,714 | 9,176,331 | 36.13 | 47.35 | 26.19 → 46.83 → 57.93 → 60.31 → 63.10 → 65.08 |
| MiniMax-M3.1-Flash | ClassEval-Cangjie | direct | rag | 3 | 0 | 26.19 | 61.90 ± 2.39 | 3,897,910 | 9,769,935 | 41.32 | 53.12 | 26.19 → 44.05 → 56.74 → 60.31 → 61.51 → 61.90 |
| MiniMax-M3.1-Flash | ClassEval-Cangjie | direct | rag2 | 3 | 0 | 26.19 | 65.08 ± 2.48 | 3,598,330 | 9,621,077 | 39.44 | 50.65 | 26.19 → 46.03 → 56.74 → 62.30 → 64.29 → 65.08 |
| MiniMax-M3.1-Flash | ClassEval-Cangjie | direct | raw | 3 | 0 | 26.19 | 65.08 ± 1.37 | 2,783,808 | 9,112,825 | 35.89 | 47.10 | 26.19 → 46.83 → 57.14 → 58.33 → 62.70 → 65.08 |
| MiniMax-M3.1-Flash | ClassEval-Cangjie | syntax | Agent (5 steps) | 3 | 0 | 36.90 | 62.30 ± 1.82 | 3,840,820 | 2,625,729 | 13.70 | 24.97 | 36.90 → 46.43 → 53.57 → 55.55 → 56.74 → 62.30 |
| MiniMax-M3.1-Flash | ClassEval-Cangjie | syntax | Agent (15 steps) | 3 | 0 | 36.90 | 66.67 ± 1.19 | 15,779,517 | 4,693,797 | 30.85 | 41.38 | 36.90 → 47.62 → 52.78 → 54.36 → 55.16 → 55.95 → 58.73 → 59.12 → 59.52 → 60.71 → 60.71 → 61.50 → 61.90 → 63.10 → 63.10 → 66.67 |
| MiniMax-M3.1-Flash | ClassEval-Cangjie | syntax | blind | 3 | 0 | 36.90 | 50.79 ± 1.37 | 4,199,989 | 9,639,646 | 50.11 | 63.93 | 36.90 → 44.05 → 45.64 → 47.62 → 50.00 → 50.79 |
| MiniMax-M3.1-Flash | ClassEval-Cangjie | syntax | hint | 3 | 0 | 36.90 | 66.27 ± 0.69 | 3,738,579 | 8,054,936 | 32.30 | 42.89 | 36.90 → 52.78 → 61.11 → 63.89 → 65.48 → 66.27 |
| MiniMax-M3.1-Flash | ClassEval-Cangjie | syntax | rag | 3 | 0 | 36.90 | 66.67 ± 1.19 | 4,477,450 | 8,507,018 | 34.38 | 44.91 | 36.90 → 54.76 → 61.50 → 63.50 → 65.88 → 66.67 |
| MiniMax-M3.1-Flash | ClassEval-Cangjie | syntax | rag2 | 3 | 0 | 36.90 | 67.07 ± 0.69 | 4,484,476 | 8,178,955 | 33.81 | 44.28 | 36.90 → 54.36 → 59.52 → 62.30 → 65.88 → 67.07 |
| MiniMax-M3.1-Flash | ClassEval-Cangjie | syntax | raw | 3 | 0 | 36.90 | 66.67 ± 1.19 | 3,817,619 | 8,196,416 | 32.68 | 43.21 | 36.90 → 52.78 → 57.93 → 61.51 → 64.29 → 66.67 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | direct | Agent (5 steps) | 3 | 0 | 70.12 | 96.34 ± 0.00 | 561,937 | 495,606 | 0.81 | 3.34 | 70.12 → 84.35 → 88.82 → 90.85 → 92.27 → 96.34 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | direct | Agent (15 steps) | 3 | 0 | 70.12 | 98.58 ± 0.35 | 1,584,652 | 621,717 | 1.26 | 3.74 | 70.12 → 83.74 → 88.41 → 91.46 → 92.68 → 93.70 → 94.31 → 95.53 → 95.93 → 96.34 → 96.75 → 96.95 → 97.36 → 97.97 → 98.17 → 98.58 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | direct | blind | 3 | 0 | 70.12 | 92.07 ± 1.61 | 440,083 | 3,319,147 | 4.54 | 7.20 | 70.12 → 81.30 → 86.59 → 89.02 → 90.04 → 92.07 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | direct | hint | 3 | 0 | 70.12 | 98.58 ± 0.35 | 326,672 | 1,139,787 | 1.51 | 3.99 | 70.12 → 91.46 → 94.92 → 96.54 → 97.56 → 98.58 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | direct | hint (compile-only) | 3 | 0 | 70.12 | 91.46 ± 0.61 | 227,038 | 650,719 | 0.94 | 3.62 | 70.12 → 86.39 → 89.63 → 90.24 → 90.85 → 91.46 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | direct | rag | 3 | 0 | 70.12 | 99.39 ± 0.00 | 430,035 | 1,021,461 | 1.39 | 3.84 | 70.12 → 89.83 → 96.34 → 98.58 → 99.19 → 99.39 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | direct | rag2 | 3 | 0 | 70.12 | 99.39 ± 0.00 | 475,536 | 954,813 | 1.43 | 3.89 | 70.12 → 90.04 → 96.14 → 97.76 → 98.58 → 99.39 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | direct | rag (compile-only) | 3 | 0 | 70.12 | 92.48 ± 0.70 | 340,102 | 616,019 | 0.92 | 3.57 | 70.12 → 86.59 → 89.83 → 91.26 → 92.48 → 92.48 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | direct | raw | 3 | 0 | 70.12 | 97.36 ± 0.35 | 320,915 | 1,217,828 | 1.63 | 4.14 | 70.12 → 89.02 → 93.90 → 95.73 → 96.54 → 97.36 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | direct | raw (compile-only) | 3 | 0 | 70.12 | 89.83 ± 1.54 | 226,255 | 851,589 | 1.23 | 3.95 | 70.12 → 84.15 → 86.38 → 88.41 → 89.43 → 89.83 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | syntax | Agent (5 steps) | 3 | 0 | 85.37 | 98.37 ± 0.35 | 577,611 | 298,881 | 0.55 | 2.78 | 85.37 → 91.26 → 95.32 → 97.15 → 97.76 → 98.37 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | syntax | Agent (15 steps) | 3 | 0 | 85.37 | 99.19 ± 0.35 | 983,594 | 407,919 | 0.80 | 3.02 | 85.37 → 91.87 → 96.14 → 97.36 → 97.56 → 98.37 → 98.58 → 98.98 → 98.98 → 98.98 → 98.98 → 98.98 → 99.19 → 99.19 → 99.19 → 99.19 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | syntax | blind | 3 | 0 | 85.37 | 95.53 ± 0.70 | 611,547 | 1,520,385 | 2.14 | 4.44 | 85.37 → 92.27 → 94.10 → 94.92 → 95.32 → 95.53 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | syntax | hint | 3 | 0 | 85.37 | 99.39 ± 0.00 | 371,337 | 642,116 | 0.90 | 3.11 | 85.37 → 94.71 → 97.56 → 99.39 → 99.39 → 99.39 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | syntax | rag | 3 | 0 | 85.37 | 98.98 ± 0.35 | 480,433 | 665,515 | 0.97 | 3.19 | 85.37 → 95.73 → 97.97 → 98.58 → 98.78 → 98.98 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | syntax | rag2 | 3 | 0 | 85.37 | 99.19 ± 0.35 | 428,692 | 578,867 | 0.89 | 3.11 | 85.37 → 96.54 → 98.37 → 98.78 → 98.98 → 99.19 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | syntax | raw | 3 | 0 | 85.37 | 98.78 ± 1.06 | 406,109 | 734,542 | 1.03 | 3.26 | 85.37 → 93.90 → 97.36 → 98.58 → 98.58 → 98.78 |
| MiniMax-M3.1-Flash | Original-30 | direct | Agent (5 steps) | 3 | 0 | 63.33 | 88.89 ± 1.92 | 162,425 | 150,516 | 1.43 | 3.97 | 63.33 → 75.55 → 85.56 → 85.56 → 85.56 → 88.89 |
| MiniMax-M3.1-Flash | Original-30 | direct | Agent (15 steps) | 3 | 0 | 63.33 | 95.56 ± 1.93 | 703,348 | 198,205 | 2.61 | 4.97 | 63.33 → 77.78 → 82.22 → 84.44 → 86.67 → 87.78 → 87.78 → 88.89 → 90.00 → 92.22 → 92.22 → 92.22 → 93.33 → 93.33 → 93.33 → 95.56 |
| MiniMax-M3.1-Flash | Original-30 | direct | blind | 3 | 0 | 63.33 | 87.78 ± 3.85 | 124,720 | 825,421 | 6.51 | 9.07 | 63.33 → 76.67 → 82.22 → 84.45 → 85.56 → 87.78 |
| MiniMax-M3.1-Flash | Original-30 | direct | hint | 3 | 0 | 63.33 | 97.78 ± 1.92 | 100,448 | 338,569 | 2.48 | 4.78 | 63.33 → 81.11 → 91.11 → 95.56 → 96.67 → 97.78 |
| MiniMax-M3.1-Flash | Original-30 | direct | rag | 3 | 0 | 63.33 | 96.67 ± 0.00 | 166,144 | 328,591 | 2.55 | 4.88 | 63.33 → 82.22 → 90.00 → 94.44 → 96.67 → 96.67 |
| MiniMax-M3.1-Flash | Original-30 | direct | rag2 | 3 | 0 | 63.33 | 96.67 ± 0.00 | 156,716 | 427,405 | 3.38 | 5.71 | 63.33 → 85.55 → 91.11 → 93.33 → 94.45 → 96.67 |
| MiniMax-M3.1-Flash | Original-30 | direct | raw | 3 | 0 | 63.33 | 96.67 ± 0.00 | 83,768 | 300,960 | 2.22 | 4.55 | 63.33 → 85.56 → 93.33 → 94.44 → 96.67 → 96.67 |
| MiniMax-M3.1-Flash | Original-30 | syntax | Agent (5 steps) | 3 | 0 | 80.00 | 96.67 ± 0.00 | 122,458 | 69,400 | 0.69 | 3.26 | 80.00 → 93.33 → 96.67 → 96.67 → 96.67 → 96.67 |
| MiniMax-M3.1-Flash | Original-30 | syntax | Agent (15 steps) | 3 | 0 | 80.00 | 96.67 ± 0.00 | 430,792 | 113,339 | 1.52 | 4.09 | 80.00 → 90.00 → 94.44 → 94.44 → 96.67 → 96.67 → 96.67 → 96.67 → 96.67 → 96.67 → 96.67 → 96.67 → 96.67 → 96.67 → 96.67 → 96.67 |
| MiniMax-M3.1-Flash | Original-30 | syntax | blind | 3 | 0 | 80.00 | 95.56 ± 1.93 | 153,341 | 305,399 | 2.40 | 5.00 | 80.00 → 94.44 → 95.56 → 95.56 → 95.56 → 95.56 |
| MiniMax-M3.1-Flash | Original-30 | syntax | hint | 3 | 0 | 80.00 | 96.67 ± 0.00 | 141,678 | 236,310 | 1.87 | 4.44 | 80.00 → 94.45 → 96.67 → 96.67 → 96.67 → 96.67 |
| MiniMax-M3.1-Flash | Original-30 | syntax | rag | 3 | 0 | 80.00 | 97.78 ± 1.92 | 143,656 | 179,354 | 1.47 | 4.01 | 80.00 → 96.67 → 96.67 → 97.78 → 97.78 → 97.78 |
| MiniMax-M3.1-Flash | Original-30 | syntax | rag2 | 3 | 0 | 80.00 | 96.67 ± 0.00 | 151,421 | 204,613 | 1.75 | 4.31 | 80.00 → 95.56 → 96.67 → 96.67 → 96.67 → 96.67 |
| MiniMax-M3.1-Flash | Original-30 | syntax | raw | 3 | 0 | 80.00 | 96.67 ± 0.00 | 133,365 | 238,719 | 1.88 | 4.45 | 80.00 → 95.56 → 96.67 → 96.67 → 96.67 → 96.67 |
| U2-Flash | ClassEval-Cangjie | direct | Agent (5 steps) | 3 | 0 | 14.29 | 65.08 ± 3.83 | 2,818,704 | 6,557,307 | 14.57 | 19.73 | 14.29 → 31.35 → 45.24 → 53.17 → 59.52 → 65.08 |
| U2-Flash | ClassEval-Cangjie | direct | Agent (15 steps) | 3 | 0 | 14.29 | 78.57 ± 2.38 | 11,012,541 | 15,068,203 | 31.16 | 35.43 | 14.29 → 29.76 → 46.03 → 55.55 → 60.71 → 63.89 → 67.46 → 68.65 → 69.84 → 71.03 → 72.22 → 74.21 → 75.00 → 76.19 → 77.78 → 78.57 |
| U2-Flash | ClassEval-Cangjie | direct | blind | 3 | 0 | 14.29 | 31.74 ± 3.64 | 2,740,811 | 15,517,254 | 63.30 | 73.87 | 14.29 → 22.22 → 26.19 → 27.78 → 29.76 → 31.74 |
| U2-Flash | ClassEval-Cangjie | direct | hint | 3 | 0 | 14.29 | 67.86 ± 3.15 | 2,784,918 | 11,092,264 | 21.89 | 26.84 | 14.29 → 34.92 → 51.59 → 59.52 → 64.28 → 67.86 |
| U2-Flash | ClassEval-Cangjie | direct | rag | 3 | 0 | 14.29 | 64.29 ± 2.06 | 3,950,482 | 12,314,911 | 26.45 | 31.67 | 14.29 → 33.73 → 50.00 → 57.54 → 62.70 → 64.29 |
| U2-Flash | ClassEval-Cangjie | direct | rag2 | 3 | 0 | 14.29 | 65.08 ± 4.82 | 3,897,342 | 11,629,369 | 25.91 | 31.07 | 13.50 → 34.12 → 48.81 → 57.54 → 61.90 → 65.08 |
| U2-Flash | ClassEval-Cangjie | direct | raw | 3 | 0 | 14.29 | 67.86 ± 4.29 | 2,806,249 | 11,770,930 | 23.10 | 28.05 | 14.29 → 30.55 → 46.83 → 57.54 → 63.49 → 67.86 |
| U2-Flash | ClassEval-Cangjie | syntax | Agent (5 steps) | 3 | 0 | 23.81 | 66.27 ± 0.69 | 3,680,654 | 7,122,345 | 16.09 | 20.92 | 23.81 → 43.65 → 53.57 → 58.73 → 63.49 → 66.27 |
| U2-Flash | ClassEval-Cangjie | syntax | Agent (15 steps) | 3 | 0 | 23.81 | 74.60 ± 4.18 | 13,352,828 | 15,768,904 | 35.80 | 40.09 | 23.81 → 44.45 → 54.36 → 61.11 → 65.08 → 67.46 → 68.65 → 69.45 → 69.84 → 70.64 → 71.03 → 72.22 → 72.62 → 73.41 → 74.21 → 74.60 |
| U2-Flash | ClassEval-Cangjie | syntax | blind | 3 | 0 | 23.81 | 49.21 ± 1.82 | 3,768,391 | 11,497,979 | 32.36 | 38.86 | 23.81 → 37.70 → 42.46 → 46.03 → 47.22 → 49.21 |
| U2-Flash | ClassEval-Cangjie | syntax | hint | 3 | 0 | 23.81 | 69.45 ± 3.44 | 3,828,781 | 12,146,333 | 24.09 | 28.70 | 23.81 → 43.26 → 54.76 → 60.71 → 65.87 → 69.45 |
| U2-Flash | ClassEval-Cangjie | syntax | rag | 3 | 0 | 23.81 | 67.86 ± 4.29 | 4,804,825 | 12,090,113 | 25.41 | 30.13 | 23.81 → 43.26 → 52.38 → 60.71 → 65.87 → 67.86 |
| U2-Flash | ClassEval-Cangjie | syntax | rag2 | 3 | 0 | 23.81 | 65.88 ± 2.48 | 4,774,876 | 13,130,397 | 29.01 | 33.87 | 23.81 → 43.26 → 53.57 → 59.92 → 63.09 → 65.88 |
| U2-Flash | ClassEval-Cangjie | syntax | raw | 3 | 0 | 23.81 | 66.67 ± 2.06 | 3,883,535 | 11,749,405 | 24.44 | 29.24 | 23.81 → 41.27 → 52.38 → 59.92 → 63.89 → 66.67 |
| U2-Flash | HumanEval-Cangjie | direct | Agent (5 steps) | 3 | 0 | 46.34 | 96.95 ± 1.22 | 606,318 | 724,836 | 0.65 | 1.94 | 46.34 → 74.80 → 86.79 → 91.66 → 94.92 → 96.95 |
| U2-Flash | HumanEval-Cangjie | direct | Agent (15 steps) | 3 | 0 | 46.34 | 99.80 ± 0.35 | 893,478 | 1,306,956 | 1.07 | 2.33 | 46.34 → 70.73 → 85.37 → 92.27 → 95.73 → 96.95 → 97.56 → 98.17 → 98.98 → 99.19 → 99.19 → 99.39 → 99.39 → 99.39 → 99.59 → 99.80 |
| U2-Flash | HumanEval-Cangjie | direct | blind | 3 | 0 | 45.73 | 89.63 ± 1.22 | 506,262 | 4,529,616 | 3.25 | 4.65 | 45.93 → 68.70 → 78.25 → 84.35 → 87.60 → 89.63 |
| U2-Flash | HumanEval-Cangjie | direct | hint | 3 | 0 | 46.34 | 98.17 ± 0.61 | 627,520 | 1,388,642 | 1.06 | 2.34 | 46.34 → 75.00 → 89.02 → 93.09 → 96.95 → 98.17 |
| U2-Flash | HumanEval-Cangjie | direct | hint (compile-only) | 3 | 0 | 46.34 | 60.57 ± 0.70 | 110,908 | 220,199 | 0.28 | 2.35 | 46.34 → 58.95 → 59.76 → 60.37 → 60.57 → 60.57 |
| U2-Flash | HumanEval-Cangjie | direct | rag | 3 | 0 | 45.73 | 98.78 ± 0.61 | 948,191 | 1,690,138 | 1.34 | 2.61 | 46.14 → 78.25 → 91.46 → 95.73 → 98.37 → 98.78 |
| U2-Flash | HumanEval-Cangjie | direct | rag2 | 3 | 0 | 46.34 | 99.39 ± 0.00 | 814,606 | 1,607,108 | 1.41 | 2.68 | 46.34 → 77.85 → 91.66 → 97.36 → 98.78 → 99.39 |
| U2-Flash | HumanEval-Cangjie | direct | rag (compile-only) | 3 | 0 | 46.34 | 59.96 ± 0.35 | 160,605 | 291,015 | 0.38 | 2.47 | 46.34 → 58.54 → 59.76 → 59.96 → 59.96 → 59.96 |
| U2-Flash | HumanEval-Cangjie | direct | raw | 3 | 0 | 46.34 | 98.58 ± 0.35 | 582,354 | 1,677,436 | 1.22 | 2.49 | 46.34 → 74.19 → 86.79 → 93.09 → 97.15 → 98.58 |
| U2-Flash | HumanEval-Cangjie | direct | raw (compile-only) | 3 | 0 | 46.34 | 60.17 ± 0.35 | 113,990 | 223,698 | 0.28 | 2.37 | 46.34 → 56.91 → 59.15 → 59.76 → 59.76 → 60.17 |
| U2-Flash | HumanEval-Cangjie | syntax | Agent (5 steps) | 3 | 0 | 57.32 | 98.78 ± 1.22 | 1,159,466 | 583,455 | 0.72 | 1.75 | 57.32 → 83.13 → 93.09 → 95.93 → 97.97 → 98.78 |
| U2-Flash | HumanEval-Cangjie | syntax | Agent (15 steps) | 3 | 0 | 57.32 | 100.00 ± 0.00 | 1,220,954 | 707,177 | 0.80 | 1.82 | 57.32 → 81.91 → 91.66 → 96.75 → 98.37 → 99.39 → 99.80 → 99.80 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 |
| U2-Flash | HumanEval-Cangjie | syntax | blind | 3 | 0 | 57.32 | 97.76 ± 1.41 | 1,028,743 | 1,429,159 | 1.21 | 2.25 | 57.32 → 84.35 → 90.85 → 93.90 → 96.34 → 97.76 |
| U2-Flash | HumanEval-Cangjie | syntax | hint | 3 | 0 | 57.32 | 98.58 ± 0.93 | 1,090,578 | 771,818 | 0.81 | 1.84 | 57.32 → 85.98 → 94.10 → 97.76 → 98.58 → 98.58 |
| U2-Flash | HumanEval-Cangjie | syntax | rag | 3 | 0 | 57.32 | 99.80 ± 0.35 | 1,447,817 | 940,439 | 1.02 | 2.03 | 57.32 → 83.74 → 93.29 → 98.17 → 99.19 → 99.80 |
| U2-Flash | HumanEval-Cangjie | syntax | rag2 | 3 | 0 | 57.32 | 98.98 ± 0.70 | 1,359,672 | 866,044 | 1.09 | 2.12 | 57.32 → 85.77 → 93.90 → 97.56 → 98.58 → 98.98 |
| U2-Flash | HumanEval-Cangjie | syntax | raw | 3 | 0 | 57.32 | 99.39 ± 1.06 | 1,114,959 | 939,655 | 0.92 | 1.94 | 57.32 → 84.35 → 93.29 → 97.56 → 98.78 → 99.39 |
| U2-Flash | Original-30 | direct | Agent (5 steps) | 3 | 0 | 36.67 | 96.67 ± 0.00 | 104,592 | 144,484 | 0.68 | 1.76 | 36.67 → 80.00 → 87.78 → 92.22 → 96.67 → 96.67 |
| U2-Flash | Original-30 | direct | Agent (15 steps) | 3 | 0 | 36.67 | 100.00 ± 0.00 | 139,779 | 91,510 | 0.54 | 1.59 | 36.67 → 76.67 → 90.00 → 95.55 → 97.78 → 97.78 → 97.78 → 97.78 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 |
| U2-Flash | Original-30 | direct | blind | 3 | 0 | 36.67 | 86.67 ± 3.34 | 139,271 | 1,383,699 | 5.59 | 6.80 | 36.67 → 61.11 → 70.00 → 76.66 → 84.44 → 86.67 |
| U2-Flash | Original-30 | direct | hint | 3 | 0 | 36.67 | 98.89 ± 1.92 | 99,075 | 306,739 | 1.20 | 2.26 | 36.67 → 80.00 → 92.22 → 96.67 → 97.78 → 98.89 |
| U2-Flash | Original-30 | direct | rag | 3 | 0 | 36.67 | 100.00 ± 0.00 | 156,597 | 210,362 | 0.96 | 2.01 | 36.67 → 83.33 → 93.33 → 96.67 → 98.89 → 100.00 |
| U2-Flash | Original-30 | direct | rag2 | 3 | 0 | 36.67 | 100.00 ± 0.00 | 135,403 | 174,997 | 0.99 | 2.04 | 36.67 → 77.78 → 96.67 → 98.89 → 100.00 → 100.00 |
| U2-Flash | Original-30 | direct | raw | 3 | 0 | 36.67 | 98.89 ± 1.92 | 71,820 | 225,493 | 0.88 | 1.94 | 36.67 → 78.89 → 97.78 → 98.89 → 98.89 → 98.89 |
| U2-Flash | Original-30 | syntax | Agent (5 steps) | 3 | 0 | 80.00 | 100.00 ± 0.00 | 114,123 | 55,779 | 0.38 | 1.52 | 80.00 → 90.00 → 94.45 → 98.89 → 98.89 → 100.00 |
| U2-Flash | Original-30 | syntax | Agent (15 steps) | 3 | 0 | 80.00 | 100.00 ± 0.00 | 78,966 | 57,917 | 0.32 | 1.47 | 80.00 → 95.55 → 97.78 → 98.89 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 → 100.00 |
| U2-Flash | Original-30 | syntax | blind | 3 | 0 | 80.00 | 97.78 ± 1.92 | 92,866 | 207,840 | 0.87 | 2.04 | 80.00 → 94.44 → 95.56 → 96.67 → 97.78 → 97.78 |
| U2-Flash | Original-30 | syntax | hint | 3 | 0 | 80.00 | 98.89 ± 1.92 | 100,374 | 111,797 | 0.55 | 1.71 | 80.00 → 94.44 → 96.67 → 98.89 → 98.89 → 98.89 |
| U2-Flash | Original-30 | syntax | rag | 3 | 0 | 80.00 | 98.89 ± 1.92 | 126,638 | 112,767 | 0.59 | 1.75 | 80.00 → 92.22 → 97.78 → 98.89 → 98.89 → 98.89 |
| U2-Flash | Original-30 | syntax | rag2 | 3 | 0 | 80.00 | 98.89 ± 1.92 | 119,094 | 131,120 | 0.69 | 1.85 | 80.00 → 94.45 → 97.78 → 98.89 → 98.89 → 98.89 |
| U2-Flash | Original-30 | syntax | raw | 3 | 0 | 80.00 | 97.78 ± 1.92 | 114,611 | 123,776 | 0.62 | 1.79 | 80.00 → 93.33 → 96.67 → 96.67 → 97.78 → 97.78 |

## Table S18. Fixed-feedback generalization (family G)

Differences in percentage points; intervals are 95% task-bootstrap intervals. Family-wise and pooled Holm columns use all eligible tasks. The last three columns use the unstable-task and timeout exclusions.

| Model | Benchmark | Prompt | Contrast | Tasks | Difference [CI] | p | Family Holm | Pooled Holm (G/A/R) | Tasks after exclusion | Difference [CI] after exclusion | Family Holm after exclusion |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Doubao-Seed-2.1-lite | ClassEval-Cangjie | direct | hint vs raw | 84 | +13.49 [+7.54, +20.24] | <0.0001 | 0.0186 | 0.0346 | 83 | +13.25 [+7.23, +20.08] | 0.0186 |
| Doubao-Seed-2.1-lite | ClassEval-Cangjie | direct | rag vs raw | 84 | +10.32 [+5.16, +15.87] | 0.0008 | 0.1288 | 0.2416 | 83 | +10.04 [+4.82, +15.66] | 0.1127 |
| Doubao-Seed-2.1-lite | ClassEval-Cangjie | direct | rag vs hint | 84 | -3.17 [-9.92, +3.57] | 0.4126 | 1.0000 | 1.0000 | 83 | -3.21 [-10.04, +3.21] | 1.0000 |
| Doubao-Seed-2.1-lite | ClassEval-Cangjie | direct | raw vs blind | 84 | +28.17 [+19.84, +36.90] | <0.0001 | 0.0186 | 0.0346 | 83 | +27.71 [+19.68, +36.14] | 0.0186 |
| Doubao-Seed-2.1-lite | ClassEval-Cangjie | syntax | hint vs raw | 84 | +0.40 [-2.38, +3.57] | 1.0000 | 1.0000 | 1.0000 | 83 | +0.80 [-2.01, +4.02] | 1.0000 |
| Doubao-Seed-2.1-lite | ClassEval-Cangjie | syntax | rag vs raw | 84 | -1.98 [-5.95, +2.38] | 0.4679 | 1.0000 | 1.0000 | 83 | -1.20 [-4.82, +2.81] | 1.0000 |
| Doubao-Seed-2.1-lite | ClassEval-Cangjie | syntax | rag vs hint | 84 | -2.38 [-6.35, +1.59] | 0.3616 | 1.0000 | 1.0000 | 83 | -2.01 [-6.02, +2.01] | 1.0000 |
| Doubao-Seed-2.1-lite | ClassEval-Cangjie | syntax | raw vs blind | 84 | +19.44 [+13.10, +26.19] | <0.0001 | 0.0186 | 0.0346 | 83 | +18.88 [+12.45, +25.70] | 0.0186 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | direct | hint vs raw | 164 | +9.76 [+6.10, +13.82] | <0.0001 | 0.0186 | 0.0346 | 163 | +9.82 [+6.13, +13.91] | 0.0186 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | direct | rag vs raw | 164 | +7.72 [+4.47, +10.98] | <0.0001 | 0.0186 | 0.0346 | 163 | +7.36 [+4.29, +10.84] | 0.0186 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | direct | rag vs hint | 164 | -2.03 [-5.49, +1.02] | 0.2899 | 1.0000 | 1.0000 | 163 | -2.45 [-5.93, +0.61] | 1.0000 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | direct | raw vs blind | 164 | +33.54 [+27.44, +39.63] | <0.0001 | 0.0186 | 0.0346 | 163 | +33.95 [+28.02, +39.88] | 0.0186 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | direct | hint (compile-only) vs raw (compile-only) | 164 | +9.35 [+5.69, +13.41] | <0.0001 | 0.0186 | 0.0346 | 163 | +9.41 [+5.73, +13.70] | 0.0186 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | direct | rag (compile-only) vs raw (compile-only) | 164 | +6.30 [+2.64, +9.96] | 0.0010 | 0.1590 | 0.3000 | 163 | +6.13 [+2.45, +9.82] | 0.2385 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | syntax | hint vs raw | 164 | +0.81 [-0.20, +2.03] | 0.3082 | 1.0000 | 1.0000 | 163 | +0.82 [-0.20, +2.04] | 1.0000 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | syntax | rag vs raw | 164 | +1.83 [+0.41, +3.66] | 0.0435 | 1.0000 | 1.0000 | 163 | +1.84 [+0.41, +3.68] | 1.0000 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | syntax | rag vs hint | 164 | +1.02 [-0.20, +2.44] | 0.2832 | 1.0000 | 1.0000 | 163 | +1.02 [-0.20, +2.66] | 1.0000 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | syntax | raw vs blind | 164 | +4.07 [+1.63, +6.91] | 0.0017 | 0.2686 | 0.5065 | 163 | +4.09 [+1.64, +6.95] | 0.2385 |
| Doubao-Seed-2.1-lite | Original-30 | direct | hint vs raw | 30 | +16.67 [+5.56, +28.89] | 0.0151 | 1.0000 | 1.0000 | 30 | +16.67 [+5.56, +28.89] | 1.0000 |
| Doubao-Seed-2.1-lite | Original-30 | direct | rag vs raw | 30 | +5.56 [+1.11, +11.11] | 0.1275 | 1.0000 | 1.0000 | 30 | +5.56 [+1.11, +11.11] | 1.0000 |
| Doubao-Seed-2.1-lite | Original-30 | direct | rag vs hint | 30 | -11.11 [-24.44, -0.00] | 0.1289 | 1.0000 | 1.0000 | 30 | -11.11 [-24.44, -0.00] | 1.0000 |
| Doubao-Seed-2.1-lite | Original-30 | direct | raw vs blind | 30 | +23.33 [+11.11, +36.67] | 0.0008 | 0.1288 | 0.2416 | 30 | +23.33 [+11.11, +36.67] | 0.1280 |
| Doubao-Seed-2.1-lite | Original-30 | syntax | hint vs raw | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| Doubao-Seed-2.1-lite | Original-30 | syntax | rag vs raw | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| Doubao-Seed-2.1-lite | Original-30 | syntax | rag vs hint | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| Doubao-Seed-2.1-lite | Original-30 | syntax | raw vs blind | 30 | +2.22 [+0.00, +5.56] | 0.5048 | 1.0000 | 1.0000 | 30 | +2.22 [+0.00, +5.56] | 1.0000 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | syntax | hint vs raw | 84 | +2.38 [-0.79, +5.95] | 0.2795 | 1.0000 | 1.0000 | 83 | +2.41 [-1.20, +6.02] | 1.0000 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | syntax | rag vs raw | 84 | +0.79 [-3.17, +4.76] | 0.8504 | 1.0000 | 1.0000 | 83 | +0.80 [-3.21, +4.82] | 1.0000 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | syntax | rag vs hint | 84 | -1.59 [-5.16, +1.98] | 0.5303 | 1.0000 | 1.0000 | 83 | -1.61 [-5.22, +2.01] | 1.0000 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | syntax | raw vs blind | 84 | +19.84 [+12.30, +27.78] | <0.0001 | 0.0186 | 0.0346 | 83 | +19.68 [+12.05, +27.71] | 0.0186 |
| GLM-5.3-Flash | ClassEval-Cangjie | direct | hint vs raw | 84 | +2.78 [-1.59, +7.54] | 0.3271 | 1.0000 | 1.0000 | 82 | +2.44 [-2.03, +7.32] | 1.0000 |
| GLM-5.3-Flash | ClassEval-Cangjie | direct | rag vs raw | 84 | +1.19 [-3.97, +6.35] | 0.7676 | 1.0000 | 1.0000 | 68 | +1.96 [-2.45, +6.86] | 1.0000 |
| GLM-5.3-Flash | ClassEval-Cangjie | direct | rag vs hint | 84 | -1.59 [-6.75, +3.57] | 0.6631 | 1.0000 | 1.0000 | 68 | +1.96 [-2.45, +6.86] | 1.0000 |
| GLM-5.3-Flash | ClassEval-Cangjie | direct | raw vs blind | 84 | +42.86 [+33.73, +52.38] | <0.0001 | 0.0186 | 0.0346 | 83 | +43.37 [+34.14, +52.61] | 0.0186 |
| GLM-5.3-Flash | ClassEval-Cangjie | syntax | hint vs raw | 84 | -0.79 [-4.37, +3.17] | 0.8337 | 1.0000 | 1.0000 | 79 | -0.42 [-3.80, +2.95] | 1.0000 |
| GLM-5.3-Flash | ClassEval-Cangjie | syntax | rag vs raw | 84 | -3.97 [-8.33, +0.40] | 0.1105 | 1.0000 | 1.0000 | 76 | -0.88 [-4.39, +3.07] | 1.0000 |
| GLM-5.3-Flash | ClassEval-Cangjie | syntax | rag vs hint | 84 | -3.17 [-8.33, +1.59] | 0.2726 | 1.0000 | 1.0000 | 79 | -1.69 [-6.33, +2.53] | 1.0000 |
| GLM-5.3-Flash | ClassEval-Cangjie | syntax | raw vs blind | 84 | +19.84 [+11.90, +27.78] | <0.0001 | 0.0186 | 0.0346 | 79 | +18.99 [+10.97, +27.43] | 0.0186 |
| GLM-5.3-Flash | HumanEval-Cangjie | direct | hint vs raw | 164 | +0.41 [+0.00, +1.02] | 0.4988 | 1.0000 | 1.0000 | 162 | +0.21 [+0.00, +0.62] | 1.0000 |
| GLM-5.3-Flash | HumanEval-Cangjie | direct | rag vs raw | 164 | -0.20 [-1.02, +0.41] | 1.0000 | 1.0000 | 1.0000 | 163 | -0.20 [-1.02, +0.41] | 1.0000 |
| GLM-5.3-Flash | HumanEval-Cangjie | direct | rag vs hint | 164 | -0.61 [-1.63, +0.00] | 0.5059 | 1.0000 | 1.0000 | 162 | -0.21 [-0.62, +0.00] | 1.0000 |
| GLM-5.3-Flash | HumanEval-Cangjie | direct | raw vs blind | 164 | +8.74 [+5.28, +12.60] | <0.0001 | 0.0186 | 0.0346 | 163 | +8.79 [+5.32, +12.68] | 0.0186 |
| GLM-5.3-Flash | HumanEval-Cangjie | direct | hint (compile-only) vs raw (compile-only) | 164 | +0.00 [-1.42, +1.83] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.00 [-1.43, +1.64] | 1.0000 |
| GLM-5.3-Flash | HumanEval-Cangjie | direct | rag (compile-only) vs raw (compile-only) | 164 | -0.41 [-1.83, +1.22] | 0.8408 | 1.0000 | 1.0000 | 163 | -0.41 [-1.84, +1.23] | 1.0000 |
| GLM-5.3-Flash | HumanEval-Cangjie | syntax | hint vs raw | 164 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.00 [+0.00, +0.00] | 1.0000 |
| GLM-5.3-Flash | HumanEval-Cangjie | syntax | rag vs raw | 164 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.00 [+0.00, +0.00] | 1.0000 |
| GLM-5.3-Flash | HumanEval-Cangjie | syntax | rag vs hint | 164 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.00 [+0.00, +0.00] | 1.0000 |
| GLM-5.3-Flash | HumanEval-Cangjie | syntax | raw vs blind | 164 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.00 [+0.00, +0.00] | 1.0000 |
| GLM-5.3-Flash | Original-30 | direct | hint vs raw | 30 | -1.11 [-3.33, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | -1.11 [-3.33, +0.00] | 1.0000 |
| GLM-5.3-Flash | Original-30 | direct | rag vs raw | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| GLM-5.3-Flash | Original-30 | direct | rag vs hint | 30 | +1.11 [+0.00, +3.33] | 1.0000 | 1.0000 | 1.0000 | 30 | +1.11 [+0.00, +3.33] | 1.0000 |
| GLM-5.3-Flash | Original-30 | direct | raw vs blind | 30 | +17.78 [+7.78, +28.89] | 0.0041 | 0.6436 | 1.0000 | 30 | +17.78 [+7.78, +28.89] | 0.6436 |
| GLM-5.3-Flash | Original-30 | syntax | hint vs raw | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| GLM-5.3-Flash | Original-30 | syntax | rag vs raw | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| GLM-5.3-Flash | Original-30 | syntax | rag vs hint | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| GLM-5.3-Flash | Original-30 | syntax | raw vs blind | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| GPT-6-Luna | ClassEval-Cangjie | direct | hint vs raw | 84 | +0.00 [-2.78, +2.38] | 1.0000 | 1.0000 | 1.0000 | 83 | +0.00 [-2.41, +2.41] | 1.0000 |
| GPT-6-Luna | ClassEval-Cangjie | direct | rag vs raw | 84 | +2.38 [-1.59, +7.14] | 0.3951 | 1.0000 | 1.0000 | 83 | +2.41 [-1.61, +7.23] | 1.0000 |
| GPT-6-Luna | ClassEval-Cangjie | direct | rag vs hint | 84 | +2.38 [-1.59, +6.75] | 0.3740 | 1.0000 | 1.0000 | 83 | +2.41 [-1.61, +6.83] | 1.0000 |
| GPT-6-Luna | ClassEval-Cangjie | direct | raw vs blind | 84 | +22.22 [+14.68, +30.16] | <0.0001 | 0.0186 | 0.0346 | 83 | +22.09 [+14.46, +30.52] | 0.0186 |
| GPT-6-Luna | ClassEval-Cangjie | syntax | hint vs raw | 84 | -0.00 [-3.57, +3.17] | 1.0000 | 1.0000 | 1.0000 | 83 | -0.00 [-3.61, +3.21] | 1.0000 |
| GPT-6-Luna | ClassEval-Cangjie | syntax | rag vs raw | 84 | +0.00 [-3.17, +2.78] | 1.0000 | 1.0000 | 1.0000 | 83 | +0.00 [-3.21, +2.81] | 1.0000 |
| GPT-6-Luna | ClassEval-Cangjie | syntax | rag vs hint | 84 | -0.00 [-3.97, +3.97] | 1.0000 | 1.0000 | 1.0000 | 83 | -0.00 [-4.42, +4.02] | 1.0000 |
| GPT-6-Luna | ClassEval-Cangjie | syntax | raw vs blind | 84 | +21.43 [+13.10, +30.56] | <0.0001 | 0.0186 | 0.0346 | 83 | +21.69 [+13.25, +30.52] | 0.0186 |
| GPT-6-Luna | HumanEval-Cangjie | direct | hint vs raw | 164 | +1.42 [+0.20, +3.05] | 0.0975 | 1.0000 | 1.0000 | 163 | +1.43 [+0.20, +3.07] | 1.0000 |
| GPT-6-Luna | HumanEval-Cangjie | direct | rag vs raw | 164 | +0.41 [-1.02, +1.83] | 0.8046 | 1.0000 | 1.0000 | 163 | +0.41 [-1.02, +1.84] | 1.0000 |
| GPT-6-Luna | HumanEval-Cangjie | direct | rag vs hint | 164 | -1.02 [-2.03, +0.00] | 0.1280 | 1.0000 | 1.0000 | 163 | -1.02 [-2.04, +0.00] | 1.0000 |
| GPT-6-Luna | HumanEval-Cangjie | direct | raw vs blind | 164 | +15.65 [+10.37, +21.34] | <0.0001 | 0.0186 | 0.0346 | 163 | +15.75 [+10.22, +21.68] | 0.0186 |
| GPT-6-Luna | HumanEval-Cangjie | direct | hint (compile-only) vs raw (compile-only) | 164 | +1.22 [+0.20, +2.64] | 0.1283 | 1.0000 | 1.0000 | 163 | +1.23 [+0.20, +2.66] | 1.0000 |
| GPT-6-Luna | HumanEval-Cangjie | direct | rag (compile-only) vs raw (compile-only) | 164 | +0.20 [-1.63, +2.24] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.20 [-1.64, +2.25] | 1.0000 |
| GPT-6-Luna | HumanEval-Cangjie | syntax | hint vs raw | 164 | -1.22 [-3.25, +0.20] | 0.3691 | 1.0000 | 1.0000 | 163 | -1.23 [-3.27, +0.20] | 1.0000 |
| GPT-6-Luna | HumanEval-Cangjie | syntax | rag vs raw | 164 | +0.00 [-0.61, +0.61] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.00 [-0.61, +0.61] | 1.0000 |
| GPT-6-Luna | HumanEval-Cangjie | syntax | rag vs hint | 164 | +1.22 [+0.00, +3.05] | 0.4984 | 1.0000 | 1.0000 | 163 | +1.23 [+0.00, +3.07] | 1.0000 |
| GPT-6-Luna | HumanEval-Cangjie | syntax | raw vs blind | 164 | +3.66 [+1.42, +6.50] | 0.0085 | 1.0000 | 1.0000 | 163 | +3.68 [+1.23, +6.54] | 1.0000 |
| GPT-6-Luna | Original-30 | direct | hint vs raw | 30 | +2.22 [+0.00, +6.67] | 1.0000 | 1.0000 | 1.0000 | 30 | +2.22 [+0.00, +6.67] | 1.0000 |
| GPT-6-Luna | Original-30 | direct | rag vs raw | 30 | +2.22 [+0.00, +6.67] | 1.0000 | 1.0000 | 1.0000 | 30 | +2.22 [+0.00, +6.67] | 1.0000 |
| GPT-6-Luna | Original-30 | direct | rag vs hint | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| GPT-6-Luna | Original-30 | direct | raw vs blind | 30 | +23.33 [+10.00, +38.89] | 0.0065 | 1.0000 | 1.0000 | 30 | +23.33 [+10.00, +38.89] | 1.0000 |
| GPT-6-Luna | Original-30 | syntax | hint vs raw | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| GPT-6-Luna | Original-30 | syntax | rag vs raw | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| GPT-6-Luna | Original-30 | syntax | rag vs hint | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| GPT-6-Luna | Original-30 | syntax | raw vs blind | 30 | +3.33 [+0.00, +10.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +3.33 [+0.00, +10.00] | 1.0000 |
| Claude-Haiku-5.5 | ClassEval-Cangjie | direct | hint vs raw | 84 | +0.79 [-2.38, +3.57] | 0.7929 | 1.0000 | 1.0000 | 83 | +0.80 [-2.01, +3.61] | 1.0000 |
| Claude-Haiku-5.5 | ClassEval-Cangjie | direct | rag vs raw | 84 | +0.00 [-3.17, +2.78] | 1.0000 | 1.0000 | 1.0000 | 83 | +0.00 [-2.81, +2.81] | 1.0000 |
| Claude-Haiku-5.5 | ClassEval-Cangjie | direct | rag vs hint | 84 | -0.79 [-3.57, +1.59] | 0.7743 | 1.0000 | 1.0000 | 83 | -0.80 [-3.61, +1.61] | 1.0000 |
| Claude-Haiku-5.5 | ClassEval-Cangjie | direct | raw vs blind | 84 | +29.76 [+21.43, +38.49] | <0.0001 | 0.0186 | 0.0346 | 83 | +29.32 [+20.88, +38.15] | 0.0186 |
| Claude-Haiku-5.5 | ClassEval-Cangjie | syntax | hint vs raw | 84 | -0.40 [-2.78, +2.38] | 1.0000 | 1.0000 | 1.0000 | 83 | -0.40 [-2.81, +2.41] | 1.0000 |
| Claude-Haiku-5.5 | ClassEval-Cangjie | syntax | rag vs raw | 84 | -0.79 [-2.78, +1.19] | 0.6834 | 1.0000 | 1.0000 | 83 | -0.80 [-2.81, +1.20] | 1.0000 |
| Claude-Haiku-5.5 | ClassEval-Cangjie | syntax | rag vs hint | 84 | -0.40 [-3.17, +2.38] | 1.0000 | 1.0000 | 1.0000 | 83 | -0.40 [-3.21, +2.01] | 1.0000 |
| Claude-Haiku-5.5 | ClassEval-Cangjie | syntax | raw vs blind | 84 | +14.68 [+8.33, +21.43] | <0.0001 | 0.0186 | 0.0346 | 83 | +14.86 [+8.43, +22.09] | 0.0186 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | direct | hint vs raw | 164 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.00 [+0.00, +0.00] | 1.0000 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | direct | rag vs raw | 164 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.00 [+0.00, +0.00] | 1.0000 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | direct | rag vs hint | 164 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.00 [+0.00, +0.00] | 1.0000 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | direct | raw vs blind | 164 | +7.32 [+4.27, +10.98] | <0.0001 | 0.0186 | 0.0346 | 163 | +7.16 [+3.89, +10.84] | 0.0186 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | direct | hint (compile-only) vs raw (compile-only) | 164 | +0.41 [+0.00, +1.02] | 0.5026 | 1.0000 | 1.0000 | 163 | +0.41 [+0.00, +1.02] | 1.0000 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | direct | rag (compile-only) vs raw (compile-only) | 164 | +0.20 [-0.41, +1.02] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.20 [-0.41, +1.02] | 1.0000 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | syntax | hint vs raw | 164 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.00 [+0.00, +0.00] | 1.0000 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | syntax | rag vs raw | 164 | -0.20 [-0.61, +0.00] | 1.0000 | 1.0000 | 1.0000 | 163 | -0.20 [-0.61, +0.00] | 1.0000 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | syntax | rag vs hint | 164 | -0.20 [-0.61, +0.00] | 1.0000 | 1.0000 | 1.0000 | 163 | -0.20 [-0.61, +0.00] | 1.0000 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | syntax | raw vs blind | 164 | +0.81 [+0.00, +2.24] | 0.4953 | 1.0000 | 1.0000 | 163 | +0.82 [+0.00, +2.25] | 1.0000 |
| Claude-Haiku-5.5 | Original-30 | direct | hint vs raw | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| Claude-Haiku-5.5 | Original-30 | direct | rag vs raw | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| Claude-Haiku-5.5 | Original-30 | direct | rag vs hint | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| Claude-Haiku-5.5 | Original-30 | direct | raw vs blind | 30 | +10.00 [+2.22, +20.00] | 0.0630 | 1.0000 | 1.0000 | 30 | +10.00 [+2.22, +20.00] | 1.0000 |
| Claude-Haiku-5.5 | Original-30 | syntax | hint vs raw | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| Claude-Haiku-5.5 | Original-30 | syntax | rag vs raw | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| Claude-Haiku-5.5 | Original-30 | syntax | rag vs hint | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| Claude-Haiku-5.5 | Original-30 | syntax | raw vs blind | 30 | +2.22 [+0.00, +5.56] | 0.5043 | 1.0000 | 1.0000 | 30 | +2.22 [+0.00, +5.56] | 1.0000 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | direct | hint vs raw | 84 | +1.19 [-1.59, +3.97] | 0.5854 | 1.0000 | 1.0000 | 83 | +1.20 [-1.61, +4.02] | 1.0000 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | direct | rag vs raw | 84 | +2.78 [-0.40, +6.75] | 0.2213 | 1.0000 | 1.0000 | 83 | +2.81 [-0.40, +6.83] | 1.0000 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | direct | rag vs hint | 84 | +1.59 [-1.98, +5.56] | 0.5626 | 1.0000 | 1.0000 | 83 | +1.61 [-2.01, +5.62] | 1.0000 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | direct | raw vs blind | 84 | +20.63 [+13.49, +28.17] | <0.0001 | 0.0186 | 0.0346 | 83 | +20.88 [+13.65, +28.51] | 0.0186 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | syntax | hint vs raw | 84 | +1.59 [-1.19, +4.76] | 0.4701 | 1.0000 | 1.0000 | 83 | +1.61 [-1.20, +4.82] | 1.0000 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | syntax | rag vs raw | 84 | +0.79 [-2.38, +3.97] | 0.8092 | 1.0000 | 1.0000 | 83 | +0.80 [-2.01, +4.02] | 1.0000 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | syntax | rag vs hint | 84 | -0.79 [-3.97, +2.38] | 0.8123 | 1.0000 | 1.0000 | 83 | -0.80 [-4.02, +2.41] | 1.0000 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | syntax | raw vs blind | 84 | +21.43 [+13.89, +29.37] | <0.0001 | 0.0186 | 0.0346 | 83 | +21.69 [+14.06, +29.72] | 0.0186 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | direct | hint vs raw | 164 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.00 [+0.00, +0.00] | 1.0000 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | direct | rag vs raw | 164 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.00 [+0.00, +0.00] | 1.0000 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | direct | rag vs hint | 164 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.00 [+0.00, +0.00] | 1.0000 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | direct | raw vs blind | 164 | +0.61 [+0.00, +1.63] | 0.4998 | 1.0000 | 1.0000 | 163 | +0.61 [+0.00, +1.64] | 1.0000 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | direct | hint (compile-only) vs raw (compile-only) | 164 | +0.41 [-0.41, +1.42] | 0.7503 | 1.0000 | 1.0000 | 163 | +0.41 [-0.41, +1.64] | 1.0000 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | direct | rag (compile-only) vs raw (compile-only) | 164 | +0.61 [-0.41, +2.03] | 0.5080 | 1.0000 | 1.0000 | 163 | +0.61 [-0.41, +2.04] | 1.0000 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | syntax | hint vs raw | 164 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.00 [+0.00, +0.00] | 1.0000 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | syntax | rag vs raw | 164 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.00 [+0.00, +0.00] | 1.0000 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | syntax | rag vs hint | 164 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.00 [+0.00, +0.00] | 1.0000 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | syntax | raw vs blind | 164 | +0.41 [+0.00, +1.22] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.41 [+0.00, +1.23] | 1.0000 |
| Kimi-K3.1-Pro | Original-30 | direct | hint vs raw | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| Kimi-K3.1-Pro | Original-30 | direct | rag vs raw | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| Kimi-K3.1-Pro | Original-30 | direct | rag vs hint | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| Kimi-K3.1-Pro | Original-30 | direct | raw vs blind | 30 | +4.44 [+0.00, +11.11] | 0.5052 | 1.0000 | 1.0000 | 30 | +4.44 [+0.00, +11.11] | 1.0000 |
| Kimi-K3.1-Pro | Original-30 | syntax | hint vs raw | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| Kimi-K3.1-Pro | Original-30 | syntax | rag vs raw | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| Kimi-K3.1-Pro | Original-30 | syntax | rag vs hint | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| Kimi-K3.1-Pro | Original-30 | syntax | raw vs blind | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| MiniMax-M3.1-Flash | ClassEval-Cangjie | direct | hint vs raw | 84 | +0.00 [-2.78, +2.78] | 1.0000 | 1.0000 | 1.0000 | 83 | +0.00 [-3.21, +2.81] | 1.0000 |
| MiniMax-M3.1-Flash | ClassEval-Cangjie | direct | rag vs raw | 84 | -3.17 [-7.54, +1.19] | 0.2424 | 1.0000 | 1.0000 | 83 | -3.21 [-7.63, +1.61] | 1.0000 |
| MiniMax-M3.1-Flash | ClassEval-Cangjie | direct | rag vs hint | 84 | -3.17 [-7.14, +1.19] | 0.2077 | 1.0000 | 1.0000 | 83 | -3.21 [-7.63, +1.20] | 1.0000 |
| MiniMax-M3.1-Flash | ClassEval-Cangjie | direct | raw vs blind | 84 | +19.44 [+12.70, +26.98] | <0.0001 | 0.0186 | 0.0346 | 83 | +19.68 [+12.85, +27.31] | 0.0186 |
| MiniMax-M3.1-Flash | ClassEval-Cangjie | syntax | hint vs raw | 84 | -0.40 [-4.37, +3.17] | 1.0000 | 1.0000 | 1.0000 | 83 | -0.40 [-4.42, +3.61] | 1.0000 |
| MiniMax-M3.1-Flash | ClassEval-Cangjie | syntax | rag vs raw | 84 | +0.00 [-4.76, +4.76] | 1.0000 | 1.0000 | 1.0000 | 83 | +0.00 [-4.82, +4.82] | 1.0000 |
| MiniMax-M3.1-Flash | ClassEval-Cangjie | syntax | rag vs hint | 84 | +0.40 [-2.38, +3.57] | 1.0000 | 1.0000 | 1.0000 | 83 | +0.40 [-2.41, +3.61] | 1.0000 |
| MiniMax-M3.1-Flash | ClassEval-Cangjie | syntax | raw vs blind | 84 | +15.87 [+9.13, +23.02] | <0.0001 | 0.0186 | 0.0346 | 83 | +16.06 [+9.64, +23.29] | 0.0186 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | direct | hint vs raw | 164 | +1.22 [+0.00, +2.64] | 0.1100 | 1.0000 | 1.0000 | 163 | +1.23 [+0.00, +2.66] | 1.0000 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | direct | rag vs raw | 164 | +2.03 [+0.61, +3.66] | 0.0156 | 1.0000 | 1.0000 | 163 | +2.04 [+0.61, +3.89] | 1.0000 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | direct | rag vs hint | 164 | +0.81 [+0.00, +2.24] | 0.4945 | 1.0000 | 1.0000 | 163 | +0.82 [+0.00, +2.25] | 1.0000 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | direct | raw vs blind | 164 | +5.28 [+2.44, +8.54] | 0.0006 | 0.0972 | 0.1836 | 163 | +5.32 [+2.45, +8.59] | 0.0810 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | direct | hint (compile-only) vs raw (compile-only) | 164 | +1.63 [+0.20, +3.46] | 0.0907 | 1.0000 | 1.0000 | 163 | +1.64 [+0.20, +3.48] | 1.0000 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | direct | rag (compile-only) vs raw (compile-only) | 164 | +2.64 [+0.81, +4.47] | 0.0086 | 1.0000 | 1.0000 | 163 | +2.66 [+0.82, +4.70] | 1.0000 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | syntax | hint vs raw | 164 | +0.61 [+0.00, +1.42] | 0.2480 | 1.0000 | 1.0000 | 163 | +0.61 [+0.00, +1.43] | 1.0000 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | syntax | rag vs raw | 164 | +0.20 [+0.00, +0.61] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.20 [+0.00, +0.61] | 1.0000 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | syntax | rag vs hint | 164 | -0.41 [-1.02, +0.00] | 0.4963 | 1.0000 | 1.0000 | 163 | -0.41 [-1.02, +0.00] | 1.0000 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | syntax | raw vs blind | 164 | +3.25 [+1.02, +5.89] | 0.0159 | 1.0000 | 1.0000 | 163 | +3.27 [+1.02, +5.93] | 1.0000 |
| MiniMax-M3.1-Flash | Original-30 | direct | hint vs raw | 30 | +1.11 [+0.00, +3.33] | 1.0000 | 1.0000 | 1.0000 | 30 | +1.11 [+0.00, +3.33] | 1.0000 |
| MiniMax-M3.1-Flash | Original-30 | direct | rag vs raw | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| MiniMax-M3.1-Flash | Original-30 | direct | rag vs hint | 30 | -1.11 [-3.33, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | -1.11 [-3.33, +0.00] | 1.0000 |
| MiniMax-M3.1-Flash | Original-30 | direct | raw vs blind | 30 | +8.89 [+1.11, +18.89] | 0.1299 | 1.0000 | 1.0000 | 30 | +8.89 [+1.11, +18.89] | 1.0000 |
| MiniMax-M3.1-Flash | Original-30 | syntax | hint vs raw | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| MiniMax-M3.1-Flash | Original-30 | syntax | rag vs raw | 30 | +1.11 [+0.00, +3.33] | 1.0000 | 1.0000 | 1.0000 | 30 | +1.11 [+0.00, +3.33] | 1.0000 |
| MiniMax-M3.1-Flash | Original-30 | syntax | rag vs hint | 30 | +1.11 [+0.00, +3.33] | 1.0000 | 1.0000 | 1.0000 | 30 | +1.11 [+0.00, +3.33] | 1.0000 |
| MiniMax-M3.1-Flash | Original-30 | syntax | raw vs blind | 30 | +1.11 [+0.00, +3.33] | 1.0000 | 1.0000 | 1.0000 | 30 | +1.11 [+0.00, +3.33] | 1.0000 |
| U2-Flash | ClassEval-Cangjie | direct | hint vs raw | 84 | -0.00 [-5.95, +5.56] | 1.0000 | 1.0000 | 1.0000 | 83 | -0.00 [-6.02, +5.62] | 1.0000 |
| U2-Flash | ClassEval-Cangjie | direct | rag vs raw | 84 | -3.57 [-8.33, +0.79] | 0.1812 | 1.0000 | 1.0000 | 83 | -3.21 [-8.03, +1.20] | 1.0000 |
| U2-Flash | ClassEval-Cangjie | direct | rag vs hint | 84 | -3.57 [-8.33, +0.79] | 0.1722 | 1.0000 | 1.0000 | 83 | -3.21 [-8.03, +1.20] | 1.0000 |
| U2-Flash | ClassEval-Cangjie | direct | raw vs blind | 84 | +36.11 [+27.78, +44.84] | <0.0001 | 0.0186 | 0.0346 | 83 | +36.14 [+27.71, +44.98] | 0.0186 |
| U2-Flash | ClassEval-Cangjie | syntax | hint vs raw | 84 | +2.78 [-1.19, +7.14] | 0.2679 | 1.0000 | 1.0000 | 83 | +3.21 [-0.80, +7.63] | 1.0000 |
| U2-Flash | ClassEval-Cangjie | syntax | rag vs raw | 84 | +1.19 [-2.78, +5.16] | 0.6958 | 1.0000 | 1.0000 | 83 | +1.61 [-2.01, +5.62] | 1.0000 |
| U2-Flash | ClassEval-Cangjie | syntax | rag vs hint | 84 | -1.59 [-4.76, +1.59] | 0.4562 | 1.0000 | 1.0000 | 83 | -1.61 [-4.82, +1.20] | 1.0000 |
| U2-Flash | ClassEval-Cangjie | syntax | raw vs blind | 84 | +17.46 [+10.32, +24.60] | <0.0001 | 0.0186 | 0.0346 | 83 | +17.27 [+10.04, +24.90] | 0.0186 |
| U2-Flash | HumanEval-Cangjie | direct | hint vs raw | 164 | -0.41 [-1.83, +0.81] | 0.7618 | 1.0000 | 1.0000 | 163 | -0.41 [-1.84, +0.82] | 1.0000 |
| U2-Flash | HumanEval-Cangjie | direct | rag vs raw | 164 | +0.20 [-1.22, +1.42] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.20 [-1.23, +1.43] | 1.0000 |
| U2-Flash | HumanEval-Cangjie | direct | rag vs hint | 164 | +0.61 [-1.02, +2.24] | 0.6140 | 1.0000 | 1.0000 | 163 | +0.61 [-0.82, +2.04] | 1.0000 |
| U2-Flash | HumanEval-Cangjie | direct | raw vs blind | 164 | +8.94 [+5.89, +12.40] | <0.0001 | 0.0186 | 0.0346 | 163 | +9.00 [+5.73, +12.47] | 0.0186 |
| U2-Flash | HumanEval-Cangjie | direct | hint (compile-only) vs raw (compile-only) | 164 | +0.41 [-1.42, +2.24] | 0.8296 | 1.0000 | 1.0000 | 163 | +0.41 [-1.23, +2.25] | 1.0000 |
| U2-Flash | HumanEval-Cangjie | direct | rag (compile-only) vs raw (compile-only) | 164 | -0.20 [-1.83, +1.42] | 1.0000 | 1.0000 | 1.0000 | 163 | -0.20 [-1.84, +1.43] | 1.0000 |
| U2-Flash | HumanEval-Cangjie | syntax | hint vs raw | 164 | -0.81 [-2.03, +0.20] | 0.3231 | 1.0000 | 1.0000 | 163 | -0.82 [-2.04, +0.20] | 1.0000 |
| U2-Flash | HumanEval-Cangjie | syntax | rag vs raw | 164 | +0.41 [+0.00, +1.02] | 0.5007 | 1.0000 | 1.0000 | 163 | +0.41 [+0.00, +1.02] | 1.0000 |
| U2-Flash | HumanEval-Cangjie | syntax | rag vs hint | 164 | +1.22 [+0.20, +2.44] | 0.0654 | 1.0000 | 1.0000 | 163 | +1.23 [+0.20, +2.45] | 1.0000 |
| U2-Flash | HumanEval-Cangjie | syntax | raw vs blind | 164 | +1.63 [+0.20, +3.25] | 0.0544 | 1.0000 | 1.0000 | 163 | +1.64 [+0.41, +3.27] | 1.0000 |
| U2-Flash | Original-30 | direct | hint vs raw | 30 | +0.00 [-3.33, +3.33] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [-3.33, +3.33] | 1.0000 |
| U2-Flash | Original-30 | direct | rag vs raw | 30 | +1.11 [+0.00, +3.33] | 1.0000 | 1.0000 | 1.0000 | 30 | +1.11 [+0.00, +3.33] | 1.0000 |
| U2-Flash | Original-30 | direct | rag vs hint | 30 | +1.11 [+0.00, +3.33] | 1.0000 | 1.0000 | 1.0000 | 30 | +1.11 [+0.00, +3.33] | 1.0000 |
| U2-Flash | Original-30 | direct | raw vs blind | 30 | +12.22 [+5.56, +20.00] | 0.0079 | 1.0000 | 1.0000 | 30 | +12.22 [+5.56, +20.00] | 1.0000 |
| U2-Flash | Original-30 | syntax | hint vs raw | 30 | +1.11 [+0.00, +3.33] | 1.0000 | 1.0000 | 1.0000 | 30 | +1.11 [+0.00, +3.33] | 1.0000 |
| U2-Flash | Original-30 | syntax | rag vs raw | 30 | +1.11 [+0.00, +3.33] | 1.0000 | 1.0000 | 1.0000 | 30 | +1.11 [+0.00, +3.33] | 1.0000 |
| U2-Flash | Original-30 | syntax | rag vs hint | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| U2-Flash | Original-30 | syntax | raw vs blind | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |

## Table S19. Agent baseline (family A)

Differences in percentage points; intervals are 95% task-bootstrap intervals. Family-wise and pooled Holm columns use all eligible tasks. The last three columns use the unstable-task and timeout exclusions.

| Model | Benchmark | Prompt | Contrast | Tasks | Difference [CI] | p | Family Holm | Pooled Holm (G/A/R) | Tasks after exclusion | Difference [CI] after exclusion | Family Holm after exclusion |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Doubao-Seed-2.1-lite | ClassEval-Cangjie | direct | Agent (5 steps) vs rag | 84 | -10.32 [-15.87, -4.76] | 0.0006 | 0.0546 | 0.1836 | 83 | -9.64 [-15.26, -4.42] | 0.0990 |
| Doubao-Seed-2.1-lite | ClassEval-Cangjie | direct | Agent (15 steps) vs Agent (5 steps) | 84 | +25.79 [+17.86, +33.73] | <0.0001 | 0.0107 | 0.0346 | 83 | +25.30 [+17.27, +33.33] | 0.0107 |
| Doubao-Seed-2.1-lite | ClassEval-Cangjie | syntax | Agent (5 steps) vs rag | 84 | +2.38 [-1.98, +6.75] | 0.3881 | 1.0000 | 1.0000 | 83 | +1.61 [-2.81, +5.62] | 1.0000 |
| Doubao-Seed-2.1-lite | ClassEval-Cangjie | syntax | Agent (15 steps) vs Agent (5 steps) | 84 | +11.11 [+5.16, +17.46] | 0.0007 | 0.0623 | 0.2121 | 83 | +10.84 [+5.22, +17.27] | 0.1157 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | direct | Agent (5 steps) vs rag | 164 | -9.55 [-13.82, -5.28] | 0.0002 | 0.0196 | 0.0626 | 163 | -9.20 [-13.50, -5.11] | 0.0107 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | direct | Agent (15 steps) vs Agent (5 steps) | 164 | +15.24 [+10.77, +20.12] | <0.0001 | 0.0107 | 0.0346 | 163 | +14.72 [+10.22, +19.43] | 0.0107 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | syntax | Agent (5 steps) vs rag | 164 | -1.42 [-3.46, +0.41] | 0.2144 | 1.0000 | 1.0000 | 163 | -1.43 [-3.48, +0.41] | 1.0000 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | syntax | Agent (15 steps) vs Agent (5 steps) | 164 | +2.44 [+0.81, +4.47] | 0.0145 | 1.0000 | 1.0000 | 163 | +2.45 [+0.82, +4.50] | 1.0000 |
| Doubao-Seed-2.1-lite | Original-30 | direct | Agent (5 steps) vs rag | 30 | -5.56 [-11.11, -1.11] | 0.1300 | 1.0000 | 1.0000 | 30 | -5.56 [-11.11, -1.11] | 1.0000 |
| Doubao-Seed-2.1-lite | Original-30 | direct | Agent (15 steps) vs Agent (5 steps) | 30 | +14.44 [+4.44, +26.67] | 0.0324 | 1.0000 | 1.0000 | 30 | +14.44 [+4.44, +26.67] | 1.0000 |
| Doubao-Seed-2.1-lite | Original-30 | syntax | Agent (5 steps) vs rag | 30 | -1.11 [-3.33, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | -1.11 [-3.33, +0.00] | 1.0000 |
| Doubao-Seed-2.1-lite | Original-30 | syntax | Agent (15 steps) vs Agent (5 steps) | 30 | +2.22 [+0.00, +5.56] | 0.4991 | 1.0000 | 1.0000 | 30 | +2.22 [+0.00, +5.56] | 1.0000 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | direct | Agent (5 steps) vs rag | 84 | -7.14 [-12.70, -2.38] | 0.0091 | 0.7552 | 1.0000 | 83 | -7.23 [-12.85, -2.41] | 0.8216 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | direct | Agent (15 steps) vs Agent (5 steps) | 84 | +8.73 [+4.37, +13.89] | 0.0003 | 0.0285 | 0.0930 | 83 | +8.84 [+4.42, +14.06] | 0.0282 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | syntax | Agent (5 steps) vs rag | 84 | -7.14 [-12.30, -2.78] | 0.0052 | 0.4420 | 1.0000 | 83 | -7.23 [-12.45, -2.81] | 0.4128 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | syntax | Agent (15 steps) vs Agent (5 steps) | 84 | +7.94 [+3.57, +13.10] | 0.0021 | 0.1827 | 0.6236 | 83 | +8.03 [+3.61, +13.25] | 0.1653 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | Agent (5 steps) vs rag | 164 | -10.37 [-15.24, -5.69] | <0.0001 | 0.0107 | 0.0346 | 163 | -10.22 [-15.13, -5.52] | 0.0107 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | Agent (15 steps) vs Agent (5 steps) | 164 | +23.17 [+18.09, +28.46] | <0.0001 | 0.0107 | 0.0346 | 163 | +22.90 [+17.79, +28.22] | 0.0107 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | syntax | Agent (5 steps) vs rag | 164 | -5.28 [-9.15, -1.83] | 0.0068 | 0.5711 | 1.0000 | 163 | -5.32 [-9.20, -1.64] | 0.6551 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | syntax | Agent (15 steps) vs Agent (5 steps) | 164 | +6.50 [+3.86, +9.55] | <0.0001 | 0.0107 | 0.0346 | 163 | +6.54 [+3.89, +9.61] | 0.0107 |
| Doubao-Seed-2.0-mini | Original-30 | direct | Agent (5 steps) vs rag | 30 | -7.78 [-15.56, -0.00] | 0.0909 | 1.0000 | 1.0000 | 30 | -7.78 [-15.56, -0.00] | 1.0000 |
| Doubao-Seed-2.0-mini | Original-30 | direct | Agent (15 steps) vs Agent (5 steps) | 30 | +31.11 [+17.78, +45.56] | 0.0002 | 0.0196 | 0.0626 | 30 | +31.11 [+17.78, +45.56] | 0.0194 |
| Doubao-Seed-2.0-mini | Original-30 | syntax | Agent (5 steps) vs rag | 30 | -6.67 [-15.56, +1.11] | 0.2508 | 1.0000 | 1.0000 | 30 | -6.67 [-15.56, +1.11] | 1.0000 |
| Doubao-Seed-2.0-mini | Original-30 | syntax | Agent (15 steps) vs Agent (5 steps) | 30 | +8.89 [+0.00, +18.89] | 0.1548 | 1.0000 | 1.0000 | 30 | +8.89 [+0.00, +18.89] | 1.0000 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | direct | Agent (5 steps) vs rag | 84 | -4.76 [-8.33, -1.59] | 0.0106 | 0.8691 | 1.0000 | 83 | -4.42 [-8.03, -1.20] | 1.0000 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | direct | Agent (15 steps) vs Agent (5 steps) | 84 | +8.73 [+4.37, +13.49] | 0.0004 | 0.0376 | 0.1236 | 83 | +8.43 [+4.02, +13.25] | 0.0728 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | syntax | Agent (5 steps) vs rag | 84 | -3.17 [-7.14, +0.00] | 0.1389 | 1.0000 | 1.0000 | 83 | -3.21 [-7.23, +0.00] | 1.0000 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | syntax | Agent (15 steps) vs Agent (5 steps) | 84 | +9.92 [+5.16, +15.08] | 0.0004 | 0.0376 | 0.1236 | 83 | +9.64 [+4.82, +14.86] | 0.0372 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | Agent (5 steps) vs rag | 164 | -0.81 [-1.83, +0.00] | 0.2463 | 1.0000 | 1.0000 | 163 | -0.82 [-2.04, +0.00] | 1.0000 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | Agent (15 steps) vs Agent (5 steps) | 164 | +1.02 [+0.20, +2.24] | 0.1199 | 1.0000 | 1.0000 | 163 | +1.02 [+0.20, +2.25] | 1.0000 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | syntax | Agent (5 steps) vs rag | 164 | -0.61 [-1.83, +0.00] | 1.0000 | 1.0000 | 1.0000 | 163 | -0.61 [-1.84, +0.00] | 1.0000 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | syntax | Agent (15 steps) vs Agent (5 steps) | 164 | +0.61 [+0.00, +1.83] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.61 [+0.00, +1.84] | 1.0000 |
| DeepSeek-V4.1-Flash | Original-30 | direct | Agent (5 steps) vs rag | 30 | -1.11 [-3.33, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | -1.11 [-3.33, +0.00] | 1.0000 |
| DeepSeek-V4.1-Flash | Original-30 | direct | Agent (15 steps) vs Agent (5 steps) | 30 | +1.11 [+0.00, +3.33] | 1.0000 | 1.0000 | 1.0000 | 30 | +1.11 [+0.00, +3.33] | 1.0000 |
| DeepSeek-V4.1-Flash | Original-30 | syntax | Agent (5 steps) vs rag | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| DeepSeek-V4.1-Flash | Original-30 | syntax | Agent (15 steps) vs Agent (5 steps) | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| GLM-5.3-Flash | ClassEval-Cangjie | direct | Agent (5 steps) vs rag | 84 | -2.38 [-6.75, +1.59] | 0.3827 | 1.0000 | 1.0000 | 68 | -2.94 [-7.84, +1.47] | 1.0000 |
| GLM-5.3-Flash | ClassEval-Cangjie | direct | Agent (15 steps) vs Agent (5 steps) | 84 | +13.89 [+8.73, +19.44] | <0.0001 | 0.0107 | 0.0346 | 82 | +13.82 [+8.54, +19.51] | 0.0107 |
| GLM-5.3-Flash | ClassEval-Cangjie | syntax | Agent (5 steps) vs rag | 84 | +0.79 [-4.37, +5.95] | 0.8814 | 1.0000 | 1.0000 | 79 | -1.27 [-5.91, +2.95] | 1.0000 |
| GLM-5.3-Flash | HumanEval-Cangjie | direct | Agent (5 steps) vs rag | 164 | +0.61 [+0.00, +1.83] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.61 [+0.00, +1.84] | 1.0000 |
| GLM-5.3-Flash | HumanEval-Cangjie | direct | Agent (15 steps) vs Agent (5 steps) | 164 | +0.20 [+0.00, +0.61] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.20 [+0.00, +0.61] | 1.0000 |
| GLM-5.3-Flash | HumanEval-Cangjie | syntax | Agent (5 steps) vs rag | 164 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.00 [+0.00, +0.00] | 1.0000 |
| GLM-5.3-Flash | HumanEval-Cangjie | syntax | Agent (15 steps) vs Agent (5 steps) | 164 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.00 [+0.00, +0.00] | 1.0000 |
| GLM-5.3-Flash | Original-30 | direct | Agent (5 steps) vs rag | 30 | -4.44 [-11.11, +0.00] | 0.5072 | 1.0000 | 1.0000 | 30 | -4.44 [-11.11, +0.00] | 1.0000 |
| GLM-5.3-Flash | Original-30 | direct | Agent (15 steps) vs Agent (5 steps) | 30 | +4.44 [+0.00, +11.11] | 0.5072 | 1.0000 | 1.0000 | 30 | +4.44 [+0.00, +11.11] | 1.0000 |
| GLM-5.3-Flash | Original-30 | syntax | Agent (5 steps) vs rag | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| GLM-5.3-Flash | Original-30 | syntax | Agent (15 steps) vs Agent (5 steps) | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| GPT-6-Luna | ClassEval-Cangjie | direct | Agent (5 steps) vs rag | 84 | -0.00 [-3.97, +3.97] | 1.0000 | 1.0000 | 1.0000 | 83 | -0.00 [-4.02, +4.42] | 1.0000 |
| GPT-6-Luna | ClassEval-Cangjie | direct | Agent (15 steps) vs Agent (5 steps) | 84 | +9.52 [+4.76, +15.08] | 0.0004 | 0.0376 | 0.1236 | 83 | +9.64 [+4.82, +14.86] | 0.0194 |
| GPT-6-Luna | ClassEval-Cangjie | syntax | Agent (5 steps) vs rag | 84 | +0.79 [-2.78, +4.76] | 0.8458 | 1.0000 | 1.0000 | 83 | +0.80 [-2.81, +4.82] | 1.0000 |
| GPT-6-Luna | ClassEval-Cangjie | syntax | Agent (15 steps) vs Agent (5 steps) | 84 | +5.56 [+1.59, +10.32] | 0.0239 | 1.0000 | 1.0000 | 83 | +5.62 [+1.20, +10.44] | 1.0000 |
| GPT-6-Luna | HumanEval-Cangjie | direct | Agent (5 steps) vs rag | 164 | -1.63 [-3.46, -0.20] | 0.0924 | 1.0000 | 1.0000 | 163 | -1.64 [-3.48, -0.20] | 1.0000 |
| GPT-6-Luna | HumanEval-Cangjie | direct | Agent (15 steps) vs Agent (5 steps) | 164 | +3.25 [+0.81, +5.89] | 0.0148 | 1.0000 | 1.0000 | 163 | +3.27 [+0.82, +5.93] | 1.0000 |
| GPT-6-Luna | HumanEval-Cangjie | syntax | Agent (5 steps) vs rag | 164 | -0.41 [-1.22, +0.41] | 0.6215 | 1.0000 | 1.0000 | 163 | -0.41 [-1.23, +0.41] | 1.0000 |
| GPT-6-Luna | HumanEval-Cangjie | syntax | Agent (15 steps) vs Agent (5 steps) | 164 | +0.20 [-0.41, +1.02] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.20 [-0.41, +1.02] | 1.0000 |
| GPT-6-Luna | Original-30 | direct | Agent (5 steps) vs rag | 30 | -1.11 [-3.33, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | -1.11 [-3.33, +0.00] | 1.0000 |
| GPT-6-Luna | Original-30 | direct | Agent (15 steps) vs Agent (5 steps) | 30 | +1.11 [+0.00, +3.33] | 1.0000 | 1.0000 | 1.0000 | 30 | +1.11 [+0.00, +3.33] | 1.0000 |
| GPT-6-Luna | Original-30 | syntax | Agent (5 steps) vs rag | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| GPT-6-Luna | Original-30 | syntax | Agent (15 steps) vs Agent (5 steps) | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| Claude-Haiku-5.5 | ClassEval-Cangjie | direct | Agent (5 steps) vs rag | 84 | +1.19 [-2.78, +5.56] | 0.7274 | 1.0000 | 1.0000 | 83 | +1.20 [-2.41, +5.62] | 1.0000 |
| Claude-Haiku-5.5 | ClassEval-Cangjie | direct | Agent (15 steps) vs Agent (5 steps) | 84 | +1.98 [-1.98, +5.95] | 0.4503 | 1.0000 | 1.0000 | 83 | +1.61 [-2.01, +5.22] | 1.0000 |
| Claude-Haiku-5.5 | ClassEval-Cangjie | syntax | Agent (5 steps) vs rag | 84 | -0.79 [-2.78, +1.19] | 0.6855 | 1.0000 | 1.0000 | 83 | -0.80 [-2.81, +1.20] | 1.0000 |
| Claude-Haiku-5.5 | ClassEval-Cangjie | syntax | Agent (15 steps) vs Agent (5 steps) | 84 | +3.17 [+0.79, +5.95] | 0.0320 | 1.0000 | 1.0000 | 83 | +3.21 [+0.80, +6.02] | 1.0000 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | direct | Agent (5 steps) vs rag | 164 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.00 [+0.00, +0.00] | 1.0000 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | direct | Agent (15 steps) vs Agent (5 steps) | 164 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.00 [+0.00, +0.00] | 1.0000 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | syntax | Agent (5 steps) vs rag | 164 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.00 [+0.00, +0.00] | 1.0000 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | syntax | Agent (15 steps) vs Agent (5 steps) | 164 | +0.20 [+0.00, +0.61] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.20 [+0.00, +0.61] | 1.0000 |
| Claude-Haiku-5.5 | Original-30 | direct | Agent (5 steps) vs rag | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| Claude-Haiku-5.5 | Original-30 | direct | Agent (15 steps) vs Agent (5 steps) | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| Claude-Haiku-5.5 | Original-30 | syntax | Agent (5 steps) vs rag | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| Claude-Haiku-5.5 | Original-30 | syntax | Agent (15 steps) vs Agent (5 steps) | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | direct | Agent (5 steps) vs rag | 84 | -4.37 [-8.73, -0.40] | 0.0550 | 1.0000 | 1.0000 | 83 | -4.42 [-8.84, -0.40] | 1.0000 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | direct | Agent (15 steps) vs Agent (5 steps) | 84 | +17.06 [+9.92, +24.60] | <0.0001 | 0.0107 | 0.0346 | 83 | +17.27 [+10.04, +24.90] | 0.0107 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | syntax | Agent (5 steps) vs rag | 84 | +0.00 [-4.37, +3.97] | 1.0000 | 1.0000 | 1.0000 | 83 | +0.00 [-4.42, +4.02] | 1.0000 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | syntax | Agent (15 steps) vs Agent (5 steps) | 84 | +11.11 [+5.95, +17.06] | <0.0001 | 0.0107 | 0.0346 | 83 | +11.24 [+6.02, +17.27] | 0.0107 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | direct | Agent (5 steps) vs rag | 164 | -0.20 [-0.61, +0.00] | 1.0000 | 1.0000 | 1.0000 | 163 | -0.20 [-0.61, +0.00] | 1.0000 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | direct | Agent (15 steps) vs Agent (5 steps) | 164 | +0.20 [+0.00, +0.61] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.20 [+0.00, +0.61] | 1.0000 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | syntax | Agent (5 steps) vs rag | 164 | -0.20 [-0.61, +0.00] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.00 [+0.00, +0.00] | 1.0000 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | syntax | Agent (15 steps) vs Agent (5 steps) | 164 | +0.20 [+0.00, +0.61] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.00 [+0.00, +0.00] | 1.0000 |
| Kimi-K3.1-Pro | Original-30 | direct | Agent (5 steps) vs rag | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| Kimi-K3.1-Pro | Original-30 | direct | Agent (15 steps) vs Agent (5 steps) | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| Kimi-K3.1-Pro | Original-30 | syntax | Agent (5 steps) vs rag | 30 | -1.11 [-3.33, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | -1.11 [-3.33, +0.00] | 1.0000 |
| Kimi-K3.1-Pro | Original-30 | syntax | Agent (15 steps) vs Agent (5 steps) | 30 | +1.11 [+0.00, +3.33] | 1.0000 | 1.0000 | 1.0000 | 30 | +1.11 [+0.00, +3.33] | 1.0000 |
| MiniMax-M3.1-Flash | ClassEval-Cangjie | direct | Agent (5 steps) vs rag | 84 | -7.14 [-12.70, -2.38] | 0.0112 | 0.9071 | 1.0000 | 83 | -7.23 [-12.85, -2.41] | 1.0000 |
| MiniMax-M3.1-Flash | ClassEval-Cangjie | direct | Agent (15 steps) vs Agent (5 steps) | 84 | +8.73 [+4.37, +13.89] | 0.0002 | 0.0196 | 0.0626 | 83 | +8.84 [+4.42, +14.06] | 0.0194 |
| MiniMax-M3.1-Flash | ClassEval-Cangjie | syntax | Agent (5 steps) vs rag | 84 | -4.37 [-8.73, -0.40] | 0.0580 | 1.0000 | 1.0000 | 83 | -4.42 [-8.84, -0.40] | 1.0000 |
| MiniMax-M3.1-Flash | ClassEval-Cangjie | syntax | Agent (15 steps) vs Agent (5 steps) | 84 | +4.37 [+1.19, +7.94] | 0.0164 | 1.0000 | 1.0000 | 83 | +4.42 [+1.20, +8.03] | 1.0000 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | direct | Agent (5 steps) vs rag | 164 | -3.05 [-5.28, -1.02] | 0.0031 | 0.2666 | 0.9175 | 163 | -3.07 [-5.52, -1.23] | 0.4250 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | direct | Agent (15 steps) vs Agent (5 steps) | 164 | +2.24 [+0.61, +4.27] | 0.0161 | 1.0000 | 1.0000 | 163 | +2.25 [+0.61, +4.29] | 1.0000 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | syntax | Agent (5 steps) vs rag | 164 | -0.61 [-1.63, +0.00] | 0.5034 | 1.0000 | 1.0000 | 163 | -0.61 [-1.64, +0.00] | 1.0000 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | syntax | Agent (15 steps) vs Agent (5 steps) | 164 | +0.81 [+0.00, +2.24] | 0.5034 | 1.0000 | 1.0000 | 163 | +0.82 [+0.00, +2.25] | 1.0000 |
| MiniMax-M3.1-Flash | Original-30 | direct | Agent (5 steps) vs rag | 30 | -7.78 [-16.67, -1.11] | 0.1299 | 1.0000 | 1.0000 | 30 | -7.78 [-16.67, -1.11] | 1.0000 |
| MiniMax-M3.1-Flash | Original-30 | direct | Agent (15 steps) vs Agent (5 steps) | 30 | +6.67 [+1.11, +14.44] | 0.1299 | 1.0000 | 1.0000 | 30 | +6.67 [+1.11, +14.44] | 1.0000 |
| MiniMax-M3.1-Flash | Original-30 | syntax | Agent (5 steps) vs rag | 30 | -1.11 [-3.33, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | -1.11 [-3.33, +0.00] | 1.0000 |
| MiniMax-M3.1-Flash | Original-30 | syntax | Agent (15 steps) vs Agent (5 steps) | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| U2-Flash | ClassEval-Cangjie | direct | Agent (5 steps) vs rag | 84 | +0.79 [-3.17, +4.76] | 0.8451 | 1.0000 | 1.0000 | 83 | +0.00 [-3.61, +4.02] | 1.0000 |
| U2-Flash | ClassEval-Cangjie | direct | Agent (15 steps) vs Agent (5 steps) | 84 | +13.49 [+8.73, +18.65] | <0.0001 | 0.0107 | 0.0346 | 83 | +13.25 [+8.43, +18.47] | 0.0107 |
| U2-Flash | ClassEval-Cangjie | syntax | Agent (5 steps) vs rag | 84 | -1.59 [-5.95, +2.78] | 0.6132 | 1.0000 | 1.0000 | 83 | -2.01 [-6.43, +2.41] | 1.0000 |
| U2-Flash | ClassEval-Cangjie | syntax | Agent (15 steps) vs Agent (5 steps) | 84 | +8.33 [+3.97, +13.10] | 0.0006 | 0.0546 | 0.1836 | 83 | +8.84 [+4.42, +13.65] | 0.0460 |
| U2-Flash | HumanEval-Cangjie | direct | Agent (5 steps) vs rag | 164 | -1.83 [-3.46, -0.41] | 0.0330 | 1.0000 | 1.0000 | 163 | -1.84 [-3.48, -0.41] | 1.0000 |
| U2-Flash | HumanEval-Cangjie | direct | Agent (15 steps) vs Agent (5 steps) | 164 | +2.85 [+1.42, +4.67] | 0.0011 | 0.0968 | 0.3289 | 163 | +2.86 [+1.23, +4.70] | 0.1496 |
| U2-Flash | HumanEval-Cangjie | syntax | Agent (5 steps) vs rag | 164 | -1.02 [-2.03, +0.00] | 0.1200 | 1.0000 | 1.0000 | 163 | -1.02 [-2.04, +0.00] | 1.0000 |
| U2-Flash | HumanEval-Cangjie | syntax | Agent (15 steps) vs Agent (5 steps) | 164 | +1.22 [+0.41, +2.24] | 0.0308 | 1.0000 | 1.0000 | 163 | +1.23 [+0.41, +2.25] | 1.0000 |
| U2-Flash | Original-30 | direct | Agent (5 steps) vs rag | 30 | -3.33 [-10.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | -3.33 [-10.00, +0.00] | 1.0000 |
| U2-Flash | Original-30 | direct | Agent (15 steps) vs Agent (5 steps) | 30 | +3.33 [+0.00, +10.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +3.33 [+0.00, +10.00] | 1.0000 |
| U2-Flash | Original-30 | syntax | Agent (5 steps) vs rag | 30 | +1.11 [+0.00, +3.33] | 1.0000 | 1.0000 | 1.0000 | 30 | +1.11 [+0.00, +3.33] | 1.0000 |
| U2-Flash | Original-30 | syntax | Agent (15 steps) vs Agent (5 steps) | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |

## Table S20. Revised retrieval (family R)

Differences in percentage points; intervals are 95% task-bootstrap intervals. Family-wise and pooled Holm columns use all eligible tasks. The last three columns use the unstable-task and timeout exclusions.

| Model | Benchmark | Prompt | Contrast | Tasks | Difference [CI] | p | Family Holm | Pooled Holm (G/A/R) | Tasks after exclusion | Difference [CI] after exclusion | Family Holm after exclusion |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Doubao-Seed-2.1-lite | ClassEval-Cangjie | direct | rag2 vs rag | 84 | +0.79 [-3.17, +5.16] | 0.8560 | 1.0000 | 1.0000 | 83 | +0.80 [-3.21, +5.22] | 1.0000 |
| Doubao-Seed-2.1-lite | ClassEval-Cangjie | syntax | rag2 vs rag | 84 | +1.59 [-2.78, +6.35] | 0.6291 | 1.0000 | 1.0000 | 83 | +0.80 [-3.61, +5.22] | 1.0000 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | direct | rag2 vs rag | 164 | -0.41 [-3.66, +2.85] | 0.9066 | 1.0000 | 1.0000 | 163 | -0.00 [-3.27, +3.27] | 1.0000 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | syntax | rag2 vs rag | 164 | -0.61 [-2.24, +1.22] | 0.6784 | 1.0000 | 1.0000 | 163 | -0.61 [-2.25, +1.23] | 1.0000 |
| Doubao-Seed-2.1-lite | Original-30 | direct | rag2 vs rag | 30 | +3.33 [-2.22, +8.89] | 0.4524 | 1.0000 | 1.0000 | 30 | +3.33 [-2.22, +8.89] | 1.0000 |
| Doubao-Seed-2.1-lite | Original-30 | syntax | rag2 vs rag | 30 | +1.11 [+0.00, +3.33] | 1.0000 | 1.0000 | 1.0000 | 30 | +1.11 [+0.00, +3.33] | 1.0000 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | direct | rag2 vs rag | 84 | -1.59 [-7.54, +4.37] | 0.6947 | 1.0000 | 1.0000 | 83 | -1.61 [-7.63, +4.42] | 1.0000 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | syntax | rag2 vs rag | 84 | -2.78 [-6.35, +0.79] | 0.2055 | 1.0000 | 1.0000 | 83 | -2.81 [-6.83, +0.80] | 1.0000 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | rag2 vs rag | 164 | -1.02 [-5.69, +3.66] | 0.7375 | 1.0000 | 1.0000 | 163 | -0.82 [-5.52, +3.89] | 1.0000 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | syntax | rag2 vs rag | 164 | +0.61 [-2.44, +3.66] | 0.7971 | 1.0000 | 1.0000 | 163 | +0.61 [-2.45, +3.68] | 1.0000 |
| Doubao-Seed-2.0-mini | Original-30 | direct | rag2 vs rag | 30 | +11.11 [+2.22, +21.11] | 0.0668 | 1.0000 | 1.0000 | 30 | +11.11 [+2.22, +21.11] | 1.0000 |
| Doubao-Seed-2.0-mini | Original-30 | syntax | rag2 vs rag | 30 | -4.44 [-14.44, +3.33] | 0.5180 | 1.0000 | 1.0000 | 30 | -4.44 [-14.44, +3.33] | 1.0000 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | direct | rag2 vs rag | 84 | -1.19 [-3.97, +1.98] | 0.6161 | 1.0000 | 1.0000 | 83 | -0.80 [-3.61, +2.01] | 1.0000 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | syntax | rag2 vs rag | 84 | +0.40 [-1.98, +2.78] | 1.0000 | 1.0000 | 1.0000 | 83 | +0.80 [-1.61, +3.21] | 1.0000 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | rag2 vs rag | 164 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.00 [+0.00, +0.00] | 1.0000 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | syntax | rag2 vs rag | 164 | -0.41 [-1.22, +0.00] | 1.0000 | 1.0000 | 1.0000 | 163 | -0.41 [-1.23, +0.00] | 1.0000 |
| DeepSeek-V4.1-Flash | Original-30 | direct | rag2 vs rag | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| DeepSeek-V4.1-Flash | Original-30 | syntax | rag2 vs rag | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| GLM-5.3-Flash | ClassEval-Cangjie | direct | rag2 vs rag | 84 | +0.79 [-3.57, +5.56] | 0.8738 | 1.0000 | 1.0000 | 68 | -0.49 [-3.92, +2.94] | 1.0000 |
| GLM-5.3-Flash | HumanEval-Cangjie | direct | rag2 vs rag | 164 | +0.41 [-0.41, +1.63] | 0.7520 | 1.0000 | 1.0000 | 163 | +0.41 [-0.41, +1.43] | 1.0000 |
| GLM-5.3-Flash | HumanEval-Cangjie | syntax | rag2 vs rag | 164 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.00 [+0.00, +0.00] | 1.0000 |
| GLM-5.3-Flash | Original-30 | direct | rag2 vs rag | 30 | -3.33 [-8.89, +0.00] | 0.5072 | 1.0000 | 1.0000 | 30 | -3.33 [-8.89, +0.00] | 1.0000 |
| GLM-5.3-Flash | Original-30 | syntax | rag2 vs rag | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| GPT-6-Luna | ClassEval-Cangjie | direct | rag2 vs rag | 84 | -2.78 [-5.95, -0.00] | 0.1285 | 1.0000 | 1.0000 | 83 | -2.81 [-6.02, +0.00] | 1.0000 |
| GPT-6-Luna | ClassEval-Cangjie | syntax | rag2 vs rag | 84 | +0.40 [-2.38, +3.17] | 1.0000 | 1.0000 | 1.0000 | 83 | +0.40 [-2.41, +3.61] | 1.0000 |
| GPT-6-Luna | HumanEval-Cangjie | direct | rag2 vs rag | 164 | -0.20 [-1.42, +1.02] | 1.0000 | 1.0000 | 1.0000 | 163 | -0.20 [-1.43, +1.02] | 1.0000 |
| GPT-6-Luna | HumanEval-Cangjie | syntax | rag2 vs rag | 164 | -0.81 [-2.03, +0.00] | 0.2456 | 1.0000 | 1.0000 | 163 | -0.82 [-1.84, +0.00] | 1.0000 |
| GPT-6-Luna | Original-30 | direct | rag2 vs rag | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| GPT-6-Luna | Original-30 | syntax | rag2 vs rag | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| Claude-Haiku-5.5 | ClassEval-Cangjie | direct | rag2 vs rag | 84 | +1.19 [-1.98, +4.76] | 0.6821 | 1.0000 | 1.0000 | 83 | +0.80 [-2.41, +4.42] | 1.0000 |
| Claude-Haiku-5.5 | ClassEval-Cangjie | syntax | rag2 vs rag | 84 | -0.40 [-2.38, +1.19] | 1.0000 | 1.0000 | 1.0000 | 83 | -0.40 [-2.01, +1.20] | 1.0000 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | direct | rag2 vs rag | 164 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.00 [+0.00, +0.00] | 1.0000 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | syntax | rag2 vs rag | 164 | +0.20 [+0.00, +0.61] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.20 [+0.00, +0.61] | 1.0000 |
| Claude-Haiku-5.5 | Original-30 | direct | rag2 vs rag | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| Claude-Haiku-5.5 | Original-30 | syntax | rag2 vs rag | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | direct | rag2 vs rag | 84 | -2.38 [-6.35, +1.59] | 0.3632 | 1.0000 | 1.0000 | 83 | -2.41 [-6.83, +1.61] | 1.0000 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | syntax | rag2 vs rag | 84 | -1.59 [-3.97, +0.79] | 0.3466 | 1.0000 | 1.0000 | 83 | -1.61 [-4.42, +0.80] | 1.0000 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | direct | rag2 vs rag | 164 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.00 [+0.00, +0.00] | 1.0000 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | syntax | rag2 vs rag | 164 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.00 [+0.00, +0.00] | 1.0000 |
| Kimi-K3.1-Pro | Original-30 | direct | rag2 vs rag | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| Kimi-K3.1-Pro | Original-30 | syntax | rag2 vs rag | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| MiniMax-M3.1-Flash | ClassEval-Cangjie | direct | rag2 vs rag | 84 | +3.17 [-0.79, +7.14] | 0.1875 | 1.0000 | 1.0000 | 83 | +3.21 [-0.80, +7.23] | 1.0000 |
| MiniMax-M3.1-Flash | ClassEval-Cangjie | syntax | rag2 vs rag | 84 | +0.40 [-3.17, +3.17] | 1.0000 | 1.0000 | 1.0000 | 83 | +0.40 [-3.21, +3.61] | 1.0000 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | direct | rag2 vs rag | 164 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.00 [+0.00, +0.00] | 1.0000 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | syntax | rag2 vs rag | 164 | +0.20 [+0.00, +0.61] | 1.0000 | 1.0000 | 1.0000 | 163 | +0.20 [+0.00, +0.61] | 1.0000 |
| MiniMax-M3.1-Flash | Original-30 | direct | rag2 vs rag | 30 | -0.00 [-3.33, +3.33] | 1.0000 | 1.0000 | 1.0000 | 30 | -0.00 [-3.33, +3.33] | 1.0000 |
| MiniMax-M3.1-Flash | Original-30 | syntax | rag2 vs rag | 30 | -1.11 [-3.33, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | -1.11 [-3.33, +0.00] | 1.0000 |
| U2-Flash | ClassEval-Cangjie | direct | rag2 vs rag | 84 | +0.79 [-2.78, +3.97] | 0.8251 | 1.0000 | 1.0000 | 83 | +0.80 [-2.81, +4.02] | 1.0000 |
| U2-Flash | ClassEval-Cangjie | syntax | rag2 vs rag | 84 | -1.98 [-5.95, +2.38] | 0.4661 | 1.0000 | 1.0000 | 83 | -2.01 [-6.02, +2.01] | 1.0000 |
| U2-Flash | HumanEval-Cangjie | direct | rag2 vs rag | 164 | +0.61 [-0.41, +1.83] | 0.5337 | 1.0000 | 1.0000 | 163 | +0.61 [-0.41, +1.84] | 1.0000 |
| U2-Flash | HumanEval-Cangjie | syntax | rag2 vs rag | 164 | -0.81 [-1.83, +0.20] | 0.2201 | 1.0000 | 1.0000 | 163 | -0.82 [-1.84, +0.00] | 1.0000 |
| U2-Flash | Original-30 | direct | rag2 vs rag | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |
| U2-Flash | Original-30 | syntax | rag2 vs rag | 30 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | 1.0000 | 30 | +0.00 [+0.00, +0.00] | 1.0000 |

## Table S21. Initial syntax reference by rule-hint interaction

Positive contrasts mean a larger hint gain with the task-only prompt. The reported family I includes 21 tests, including models outside the initial written plan. The six tests using earlier results in part or in full form the separate exploratory family. Restricting Holm adjustment to the 12 originally planned contrasts gives adjusted p values of 0.0055 on ClassEval and 0.0012 on HumanEval for Doubao-Seed-2.1-lite. Both remain significant.

| Family | Model | Benchmark | Tasks | Hint increment (direct) | Hint increment (syntax) | Interaction [CI] | p | Holm |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| I | Doubao-Seed-2.1-lite | ClassEval-Cangjie | 84 | +13.49 | +0.40 | +13.10 [+6.75, +19.84] | 0.0005 | 0.0100 |
| I | Doubao-Seed-2.1-lite | HumanEval-Cangjie | 164 | +9.76 | +0.81 | +8.94 [+5.28, +13.01] | <0.0001 | 0.0021 |
| I | Doubao-Seed-2.1-lite | Original-30 | 30 | +16.67 | +0.00 | +16.67 [+5.56, +28.89] | 0.0151 | 0.2869 |
| I-explore | Doubao-Seed-2.0-mini | ClassEval-Cangjie | 84 | +1.98 | +1.19 | +0.79 [-3.17, +4.37] | 0.8384 | 1.0000 |
| I-explore | Doubao-Seed-2.0-mini | HumanEval-Cangjie | 164 | +15.85 | +1.22 | +14.63 [+9.96, +19.31] | <0.0001 | 0.0006 |
| I-explore | Doubao-Seed-2.0-mini | Original-30 | 30 | +16.67 | +7.78 | +8.89 [-3.33, +21.11] | 0.2191 | 1.0000 |
| I-explore | DeepSeek-V4.1-Flash | ClassEval-Cangjie | 84 | +1.19 | +2.38 | -1.19 [-5.56, +3.17] | 0.7393 | 1.0000 |
| I-explore | DeepSeek-V4.1-Flash | HumanEval-Cangjie | 164 | +0.00 | +0.00 | +0.00 [-0.61, +0.61] | 1.0000 | 1.0000 |
| I-explore | DeepSeek-V4.1-Flash | Original-30 | 30 | +1.11 | +0.00 | +1.11 [+0.00, +3.33] | 1.0000 | 1.0000 |
| I | GLM-5.3-Flash | ClassEval-Cangjie | 84 | +2.78 | -0.79 | +3.57 [-2.38, +10.32] | 0.3245 | 1.0000 |
| I | GLM-5.3-Flash | HumanEval-Cangjie | 164 | +0.41 | +0.00 | +0.41 [+0.00, +1.02] | 0.4988 | 1.0000 |
| I | GLM-5.3-Flash | Original-30 | 30 | -1.11 | +0.00 | -1.11 [-3.33, +0.00] | 1.0000 | 1.0000 |
| I | GPT-6-Luna | ClassEval-Cangjie | 84 | +0.00 | -0.00 | +0.00 [-2.78, +2.78] | 1.0000 | 1.0000 |
| I | GPT-6-Luna | HumanEval-Cangjie | 164 | +1.42 | -1.22 | +2.64 [+0.61, +5.28] | 0.0394 | 0.7091 |
| I | GPT-6-Luna | Original-30 | 30 | +2.22 | +0.00 | +2.22 [+0.00, +6.67] | 1.0000 | 1.0000 |
| I | Claude-Haiku-5.5 | ClassEval-Cangjie | 84 | +0.79 | -0.40 | +1.19 [-3.97, +5.95] | 0.7646 | 1.0000 |
| I | Claude-Haiku-5.5 | HumanEval-Cangjie | 164 | +0.00 | +0.00 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 |
| I | Claude-Haiku-5.5 | Original-30 | 30 | +0.00 | +0.00 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 |
| I | Kimi-K3.1-Pro | ClassEval-Cangjie | 84 | +1.19 | +1.59 | -0.40 [-3.17, +2.38] | 1.0000 | 1.0000 |
| I | Kimi-K3.1-Pro | HumanEval-Cangjie | 164 | +0.00 | +0.00 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 |
| I | Kimi-K3.1-Pro | Original-30 | 30 | +0.00 | +0.00 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 |
| I | MiniMax-M3.1-Flash | ClassEval-Cangjie | 84 | +0.00 | -0.40 | +0.40 [-3.97, +5.16] | 1.0000 | 1.0000 |
| I | MiniMax-M3.1-Flash | HumanEval-Cangjie | 164 | +1.22 | +0.61 | +0.61 [-0.81, +2.03] | 0.5891 | 1.0000 |
| I | MiniMax-M3.1-Flash | Original-30 | 30 | +1.11 | +0.00 | +1.11 [+0.00, +3.33] | 1.0000 | 1.0000 |
| I | U2-Flash | ClassEval-Cangjie | 84 | +0.00 | +2.78 | -2.78 [-9.52, +3.97] | 0.4975 | 1.0000 |
| I | U2-Flash | HumanEval-Cangjie | 164 | -0.41 | -0.81 | +0.41 [-1.02, +2.03] | 0.7939 | 1.0000 |
| I | U2-Flash | Original-30 | 30 | +0.00 | +1.11 | -1.11 [-5.56, +2.22] | 1.0000 | 1.0000 |

## Table S22. Recorded agent behavior

A task-run is one task in one repetition. A step is a recorded post-initial-generation model action. The first table uses Section 6 of [`posthoc_checks.md`](data/posthoc_checks.md) and pools task-runs that entered repair after failing at round 0 (`rounds_used ≥ 1`) across 54 configurations per agent arm, with three repetitions per configuration. It includes the GLM fifteen-step configuration retained for descriptive reporting (Table S26).

| Benchmark | Five-step searches per task-run | Five-step any search (%) | Five-step mean steps | Fifteen-step searches per task-run | Fifteen-step any search (%) | Fifteen-step mean steps |
| --- | --- | --- | --- | --- | --- | --- |
| All benchmarks | 0.60 | 31.0 | 3.16 | 1.38 | 35.5 | 6.42 |
| HumanEval-Cangjie | 0.45 | 25.2 | 2.57 | 0.72 | 26.7 | 4.18 |
| ClassEval-Cangjie | 0.75 | 37.1 | 3.76 | 2.02 | 44.5 | 8.66 |
| Original-30 | 0.43 | 22.2 | 2.50 | 0.81 | 24.7 | 4.15 |

The pooled denominators are 6,830 task-runs for the five-step arm and 6,797 for the fifteen-step arm. Giving each of the 54 configurations equal weight yields 0.58 searches per task-run and a 30.0% rate of any search for the five-step arm, and 1.22 searches and 34.1% for the fifteen-step arm. Rates of any search range from 0% to 83.3% across configurations in both arms.

The per-configuration table below uses all task-runs, including those that passed at round 0. Table S17 gives the corresponding pass rates and costs.

| Model | Benchmark | Prompt | Arm | Task-runs | Searches per task-run | Task-runs with any search (%) | Invalid actions | Mean recorded steps |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Doubao-Seed-2.1-lite | ClassEval-Cangjie | direct | Agent (5 steps) | 252 | 0.992 | 62.7 | 1 | 4.25 |
| Doubao-Seed-2.1-lite | ClassEval-Cangjie | direct | Agent (15 steps) | 252 | 2.611 | 69.8 | 1 | 9.84 |
| Doubao-Seed-2.1-lite | ClassEval-Cangjie | syntax | Agent (5 steps) | 252 | 0.603 | 36.9 | 2 | 3.23 |
| Doubao-Seed-2.1-lite | ClassEval-Cangjie | syntax | Agent (15 steps) | 252 | 1.353 | 44.0 | 1 | 7.41 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | direct | Agent (5 steps) | 492 | 0.711 | 36.2 | 2 | 2.34 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | direct | Agent (15 steps) | 492 | 1.449 | 37.0 | 4 | 3.78 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | syntax | Agent (5 steps) | 492 | 0.126 | 7.7 | 4 | 0.54 |
| Doubao-Seed-2.1-lite | HumanEval-Cangjie | syntax | Agent (15 steps) | 492 | 0.181 | 8.3 | 7 | 0.75 |
| Doubao-Seed-2.1-lite | Original-30 | direct | Agent (5 steps) | 90 | 0.744 | 37.8 | 1 | 2.59 |
| Doubao-Seed-2.1-lite | Original-30 | direct | Agent (15 steps) | 90 | 1.544 | 42.2 | 1 | 4.60 |
| Doubao-Seed-2.1-lite | Original-30 | syntax | Agent (5 steps) | 90 | 0.200 | 11.1 | 0 | 0.57 |
| Doubao-Seed-2.1-lite | Original-30 | syntax | Agent (15 steps) | 90 | 0.267 | 11.1 | 0 | 0.91 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | direct | Agent (5 steps) | 252 | 0.032 | 3.2 | 0 | 4.71 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | direct | Agent (15 steps) | 252 | 0.056 | 5.2 | 0 | 13.32 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | syntax | Agent (5 steps) | 252 | 0.119 | 8.3 | 0 | 4.16 |
| Doubao-Seed-2.0-mini | ClassEval-Cangjie | syntax | Agent (15 steps) | 252 | 0.067 | 5.2 | 1 | 10.98 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | Agent (5 steps) | 492 | 0.030 | 2.8 | 4 | 3.85 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | direct | Agent (15 steps) | 492 | 0.053 | 4.7 | 9 | 8.86 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | syntax | Agent (5 steps) | 492 | 0.024 | 2.2 | 2 | 1.66 |
| Doubao-Seed-2.0-mini | HumanEval-Cangjie | syntax | Agent (15 steps) | 492 | 0.020 | 1.4 | 8 | 2.91 |
| Doubao-Seed-2.0-mini | Original-30 | direct | Agent (5 steps) | 90 | 0.056 | 5.6 | 0 | 4.29 |
| Doubao-Seed-2.0-mini | Original-30 | direct | Agent (15 steps) | 90 | 0.100 | 8.9 | 0 | 9.73 |
| Doubao-Seed-2.0-mini | Original-30 | syntax | Agent (5 steps) | 90 | 0.022 | 2.2 | 0 | 1.63 |
| Doubao-Seed-2.0-mini | Original-30 | syntax | Agent (15 steps) | 90 | 0.022 | 2.2 | 1 | 2.97 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | direct | Agent (5 steps) | 252 | 0.762 | 44.0 | 3 | 2.57 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | direct | Agent (15 steps) | 252 | 1.726 | 51.6 | 19 | 5.37 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | syntax | Agent (5 steps) | 252 | 0.536 | 28.6 | 2 | 2.31 |
| DeepSeek-V4.1-Flash | ClassEval-Cangjie | syntax | Agent (15 steps) | 252 | 1.278 | 32.1 | 16 | 5.21 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | Agent (5 steps) | 492 | 0.193 | 13.2 | 0 | 0.48 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | direct | Agent (15 steps) | 492 | 0.213 | 12.4 | 0 | 0.52 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | syntax | Agent (5 steps) | 492 | 0.053 | 5.1 | 0 | 0.18 |
| DeepSeek-V4.1-Flash | HumanEval-Cangjie | syntax | Agent (15 steps) | 492 | 0.079 | 6.1 | 0 | 0.23 |
| DeepSeek-V4.1-Flash | Original-30 | direct | Agent (5 steps) | 90 | 0.233 | 14.4 | 0 | 0.74 |
| DeepSeek-V4.1-Flash | Original-30 | direct | Agent (15 steps) | 90 | 0.278 | 17.8 | 0 | 0.79 |
| DeepSeek-V4.1-Flash | Original-30 | syntax | Agent (5 steps) | 90 | 0.000 | 0.0 | 0 | 0.10 |
| DeepSeek-V4.1-Flash | Original-30 | syntax | Agent (15 steps) | 90 | 0.044 | 2.2 | 0 | 0.14 |
| GLM-5.3-Flash | ClassEval-Cangjie | direct | Agent (5 steps) | 252 | 0.639 | 29.4 | 50 | 2.64 |
| GLM-5.3-Flash | ClassEval-Cangjie | direct | Agent (15 steps) | 252 | 1.444 | 34.1 | 205 | 5.12 |
| GLM-5.3-Flash | ClassEval-Cangjie | syntax | Agent (5 steps) | 252 | 0.349 | 14.3 | 59 | 2.04 |
| GLM-5.3-Flash | ClassEval-Cangjie | syntax | Agent (15 steps) | 252 | 0.687 | 21.0 | 179 | 3.79 |
| GLM-5.3-Flash | HumanEval-Cangjie | direct | Agent (5 steps) | 492 | 0.104 | 6.5 | 3 | 0.57 |
| GLM-5.3-Flash | HumanEval-Cangjie | direct | Agent (15 steps) | 492 | 0.136 | 7.9 | 2 | 0.59 |
| GLM-5.3-Flash | HumanEval-Cangjie | syntax | Agent (5 steps) | 492 | 0.010 | 1.0 | 2 | 0.10 |
| GLM-5.3-Flash | HumanEval-Cangjie | syntax | Agent (15 steps) | 492 | 0.030 | 1.8 | 0 | 0.12 |
| GLM-5.3-Flash | Original-30 | direct | Agent (5 steps) | 90 | 0.167 | 8.9 | 2 | 1.14 |
| GLM-5.3-Flash | Original-30 | direct | Agent (15 steps) | 90 | 0.167 | 10.0 | 6 | 1.23 |
| GLM-5.3-Flash | Original-30 | syntax | Agent (5 steps) | 90 | 0.000 | 0.0 | 0 | 0.13 |
| GLM-5.3-Flash | Original-30 | syntax | Agent (15 steps) | 90 | 0.000 | 0.0 | 0 | 0.13 |
| GPT-6-Luna | ClassEval-Cangjie | direct | Agent (5 steps) | 252 | 0.262 | 14.7 | 0 | 2.67 |
| GPT-6-Luna | ClassEval-Cangjie | direct | Agent (15 steps) | 252 | 0.460 | 17.1 | 0 | 5.84 |
| GPT-6-Luna | ClassEval-Cangjie | syntax | Agent (5 steps) | 252 | 0.198 | 9.1 | 0 | 2.67 |
| GPT-6-Luna | ClassEval-Cangjie | syntax | Agent (15 steps) | 252 | 0.361 | 11.9 | 0 | 6.16 |
| GPT-6-Luna | HumanEval-Cangjie | direct | Agent (5 steps) | 492 | 0.185 | 9.3 | 0 | 0.80 |
| GPT-6-Luna | HumanEval-Cangjie | direct | Agent (15 steps) | 492 | 0.388 | 11.2 | 0 | 1.23 |
| GPT-6-Luna | HumanEval-Cangjie | syntax | Agent (5 steps) | 492 | 0.049 | 2.4 | 0 | 0.24 |
| GPT-6-Luna | HumanEval-Cangjie | syntax | Agent (15 steps) | 492 | 0.063 | 2.8 | 0 | 0.37 |
| GPT-6-Luna | Original-30 | direct | Agent (5 steps) | 90 | 0.244 | 11.1 | 0 | 0.81 |
| GPT-6-Luna | Original-30 | direct | Agent (15 steps) | 90 | 0.467 | 12.2 | 0 | 1.04 |
| GPT-6-Luna | Original-30 | syntax | Agent (5 steps) | 90 | 0.000 | 0.0 | 0 | 0.07 |
| GPT-6-Luna | Original-30 | syntax | Agent (15 steps) | 90 | 0.000 | 0.0 | 0 | 0.07 |
| Claude-Haiku-5.5 | ClassEval-Cangjie | direct | Agent (5 steps) | 252 | 0.230 | 21.4 | 12 | 2.55 |
| Claude-Haiku-5.5 | ClassEval-Cangjie | direct | Agent (15 steps) | 252 | 1.071 | 39.7 | 142 | 5.85 |
| Claude-Haiku-5.5 | ClassEval-Cangjie | syntax | Agent (5 steps) | 252 | 0.468 | 33.3 | 14 | 2.28 |
| Claude-Haiku-5.5 | ClassEval-Cangjie | syntax | Agent (15 steps) | 252 | 1.552 | 39.7 | 152 | 5.65 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | direct | Agent (5 steps) | 492 | 0.022 | 2.2 | 0 | 0.34 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | direct | Agent (15 steps) | 492 | 0.008 | 0.8 | 0 | 0.31 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | syntax | Agent (5 steps) | 492 | 0.016 | 1.4 | 0 | 0.10 |
| Claude-Haiku-5.5 | HumanEval-Cangjie | syntax | Agent (15 steps) | 492 | 0.016 | 1.6 | 0 | 0.10 |
| Claude-Haiku-5.5 | Original-30 | direct | Agent (5 steps) | 90 | 0.011 | 1.1 | 0 | 0.37 |
| Claude-Haiku-5.5 | Original-30 | direct | Agent (15 steps) | 90 | 0.000 | 0.0 | 0 | 0.36 |
| Claude-Haiku-5.5 | Original-30 | syntax | Agent (5 steps) | 90 | 0.000 | 0.0 | 0 | 0.10 |
| Claude-Haiku-5.5 | Original-30 | syntax | Agent (15 steps) | 90 | 0.000 | 0.0 | 0 | 0.10 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | direct | Agent (5 steps) | 252 | 0.639 | 29.0 | 0 | 2.15 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | direct | Agent (15 steps) | 252 | 1.063 | 29.4 | 0 | 3.77 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | syntax | Agent (5 steps) | 252 | 0.425 | 18.7 | 0 | 1.91 |
| Kimi-K3.1-Pro | ClassEval-Cangjie | syntax | Agent (15 steps) | 252 | 0.778 | 20.6 | 1 | 3.23 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | direct | Agent (5 steps) | 492 | 0.234 | 11.2 | 0 | 0.49 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | direct | Agent (15 steps) | 492 | 0.260 | 11.8 | 0 | 0.52 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | syntax | Agent (5 steps) | 492 | 0.055 | 3.7 | 0 | 0.14 |
| Kimi-K3.1-Pro | HumanEval-Cangjie | syntax | Agent (15 steps) | 492 | 0.026 | 2.2 | 0 | 0.11 |
| Kimi-K3.1-Pro | Original-30 | direct | Agent (5 steps) | 90 | 0.256 | 13.3 | 0 | 0.67 |
| Kimi-K3.1-Pro | Original-30 | direct | Agent (15 steps) | 90 | 0.211 | 10.0 | 0 | 0.58 |
| Kimi-K3.1-Pro | Original-30 | syntax | Agent (5 steps) | 90 | 0.044 | 1.1 | 0 | 0.08 |
| Kimi-K3.1-Pro | Original-30 | syntax | Agent (15 steps) | 90 | 0.044 | 2.2 | 0 | 0.11 |
| MiniMax-M3.1-Flash | ClassEval-Cangjie | direct | Agent (5 steps) | 252 | 1.762 | 57.9 | 1 | 3.00 |
| MiniMax-M3.1-Flash | ClassEval-Cangjie | direct | Agent (15 steps) | 252 | 5.698 | 57.5 | 1 | 7.63 |
| MiniMax-M3.1-Flash | ClassEval-Cangjie | syntax | Agent (5 steps) | 252 | 1.357 | 48.0 | 0 | 2.51 |
| MiniMax-M3.1-Flash | ClassEval-Cangjie | syntax | Agent (15 steps) | 252 | 4.873 | 48.8 | 1 | 6.49 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | direct | Agent (5 steps) | 492 | 0.356 | 14.2 | 0 | 0.74 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | direct | Agent (15 steps) | 492 | 0.671 | 15.0 | 0 | 1.11 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | syntax | Agent (5 steps) | 492 | 0.136 | 7.5 | 0 | 0.33 |
| MiniMax-M3.1-Flash | HumanEval-Cangjie | syntax | Agent (15 steps) | 492 | 0.220 | 7.9 | 0 | 0.42 |
| MiniMax-M3.1-Flash | Original-30 | direct | Agent (5 steps) | 90 | 0.511 | 17.8 | 0 | 1.04 |
| MiniMax-M3.1-Flash | Original-30 | direct | Agent (15 steps) | 90 | 1.322 | 18.9 | 0 | 1.94 |
| MiniMax-M3.1-Flash | Original-30 | syntax | Agent (5 steps) | 90 | 0.144 | 6.7 | 0 | 0.37 |
| MiniMax-M3.1-Flash | Original-30 | syntax | Agent (15 steps) | 90 | 0.511 | 8.9 | 0 | 0.78 |
| U2-Flash | ClassEval-Cangjie | direct | Agent (5 steps) | 252 | 0.433 | 27.8 | 81 | 2.96 |
| U2-Flash | ClassEval-Cangjie | direct | Agent (15 steps) | 252 | 1.183 | 42.5 | 132 | 5.77 |
| U2-Flash | ClassEval-Cangjie | syntax | Agent (5 steps) | 252 | 0.361 | 18.7 | 84 | 2.57 |
| U2-Flash | ClassEval-Cangjie | syntax | Agent (15 steps) | 252 | 0.972 | 31.3 | 166 | 5.42 |
| U2-Flash | HumanEval-Cangjie | direct | Agent (5 steps) | 492 | 0.161 | 11.2 | 74 | 1.05 |
| U2-Flash | HumanEval-Cangjie | direct | Agent (15 steps) | 492 | 0.207 | 12.0 | 90 | 1.22 |
| U2-Flash | HumanEval-Cangjie | syntax | Agent (5 steps) | 492 | 0.079 | 6.3 | 76 | 0.73 |
| U2-Flash | HumanEval-Cangjie | syntax | Agent (15 steps) | 492 | 0.120 | 7.5 | 73 | 0.75 |
| U2-Flash | Original-30 | direct | Agent (5 steps) | 90 | 0.122 | 7.8 | 11 | 1.07 |
| U2-Flash | Original-30 | direct | Agent (15 steps) | 90 | 0.222 | 12.2 | 6 | 1.10 |
| U2-Flash | Original-30 | syntax | Agent (5 steps) | 90 | 0.056 | 4.4 | 7 | 0.38 |
| U2-Flash | Original-30 | syntax | Agent (15 steps) | 90 | 0.011 | 1.1 | 4 | 0.28 |

## Table S23. Initial compiler-error classifier audit

One author manually categorized the 60 diagnostics with the classifier labels and answer key withheld. Exact agreement with the classifier was 44/60 (Cohen's κ = 0.644). Prevalence-weighted agreement was 92.2%. An AI tool entered the author's labels and calculated agreement. The original field names are retained in the machine-readable report.

| Class | Sampling frame | Classifier labels | Blind ratings | Precision vs blind ratings | Sample recall vs blind ratings |
| --- | --- | --- | --- | --- | --- |
| Foreign syntax | 297 | 15 | 23 | 1.0 | 0.652 |
| API or undeclared identifier | 215 | 15 | 16 | 0.867 | 0.812 |
| Type or mutability | 77 | 15 | 20 | 1.0 | 0.75 |
| Duplicate main | 0 | 0 | 0 | — | — |
| Other compile error | 20 | 15 | 1 | 0.067 | 1.0 |

## Table S24. Offline retrieval and blinded relevance check

The primary relevance scores on the error-stratified query set come from DeepSeek-V4-Pro. One author manually scored 30 query–passage pairs without seeing the LLM scores. An AI tool entered the author's ratings and calculated agreement. Leniency in relevance judgments may affect the absolute scores and relative rankings. The sensitivity column uses a post hoc interpretation of the rubric.

| Query stratum | Queries | Retriever | hit@3 | any@3 | nDCG@3 |
| --- | --- | --- | --- | --- | --- |
| All queries | 150 | BM25 | 46.7 | 78.7 | 46.9 |
| All queries | 150 | Rewrite + BM25 | 40.0 | 72.0 | 47.1 |
| All queries | 150 | Dense | 28.0 | 76.0 | 46.8 |
| All queries | 150 | Hybrid | 38.0 | 84.7 | 54.0 |
| All queries | 150 | Hybrid + reranker | 35.3 | 82.7 | 46.7 |
| All queries | 150 | Rewrite + hybrid + reranker | 52.7 | 88.7 | 64.0 |
| Foreign syntax | 30 | BM25 | 66.7 | 86.7 | 51.7 |
| Foreign syntax | 30 | Rewrite + BM25 | 36.7 | 56.7 | 26.0 |
| Foreign syntax | 30 | Dense | 26.7 | 53.3 | 23.6 |
| Foreign syntax | 30 | Hybrid | 50.0 | 73.3 | 40.9 |
| Foreign syntax | 30 | Hybrid + reranker | 50.0 | 76.7 | 41.3 |
| Foreign syntax | 30 | Rewrite + hybrid + reranker | 70.0 | 80.0 | 63.5 |
| API or undeclared identifier | 30 | BM25 | 46.7 | 80.0 | 47.8 |
| API or undeclared identifier | 30 | Rewrite + BM25 | 56.7 | 86.7 | 62.1 |
| API or undeclared identifier | 30 | Dense | 53.3 | 96.7 | 59.6 |
| API or undeclared identifier | 30 | Hybrid | 50.0 | 86.7 | 62.0 |
| API or undeclared identifier | 30 | Hybrid + reranker | 46.7 | 86.7 | 54.8 |
| API or undeclared identifier | 30 | Rewrite + hybrid + reranker | 56.7 | 90.0 | 67.1 |
| Type or mutability | 30 | BM25 | 30.0 | 56.7 | 28.9 |
| Type or mutability | 30 | Rewrite + BM25 | 30.0 | 70.0 | 34.3 |
| Type or mutability | 30 | Dense | 26.7 | 60.0 | 39.9 |
| Type or mutability | 30 | Hybrid | 40.0 | 80.0 | 40.1 |
| Type or mutability | 30 | Hybrid + reranker | 26.7 | 66.7 | 26.7 |
| Type or mutability | 30 | Rewrite + hybrid + reranker | 46.7 | 96.7 | 56.5 |
| Other compile error | 30 | BM25 | 53.3 | 73.3 | 40.8 |
| Other compile error | 30 | Rewrite + BM25 | 36.7 | 53.3 | 39.4 |
| Other compile error | 30 | Dense | 30.0 | 70.0 | 37.7 |
| Other compile error | 30 | Hybrid | 50.0 | 83.3 | 52.8 |
| Other compile error | 30 | Hybrid + reranker | 50.0 | 83.3 | 47.8 |
| Other compile error | 30 | Rewrite + hybrid + reranker | 46.7 | 80.0 | 53.5 |
| Runtime exception | 30 | BM25 | 36.7 | 96.7 | 65.1 |
| Runtime exception | 30 | Rewrite + BM25 | 40.0 | 93.3 | 73.5 |
| Runtime exception | 30 | Dense | 3.3 | 100.0 | 73.0 |
| Runtime exception | 30 | Hybrid | 0.0 | 100.0 | 74.2 |
| Runtime exception | 30 | Hybrid + reranker | 3.3 | 100.0 | 62.7 |
| Runtime exception | 30 | Rewrite + hybrid + reranker | 43.3 | 96.7 | 79.3 |

| Agreement metric | Original blinded ratings | Post hoc scoring sensitivity |
| --- | --- | --- |
| Rated pairs | 30 | 30 |
| Exact agreement, count | 20 | 23 |
| Cohen κ | 0.5 | 0.65 |
| Quadratic-weighted κ | 0.667 | 0.722 |
| Spearman ρ | 0.764 | 0.791 |

Sensitivity scoring changes items 13, 20, and 29 from 0 to 1. The machine-readable source retains the original column names.

## Table S25. Robustness checks

### Original sensitivity analysis: unstable judgments and API timeouts

For each paired test, remove the designated unstable tasks (HumanEval 20 and ClassEval 58) when present and tasks timed out in either arm. Holm adjustment is rerun for the whole family. The combined exclusion does not address changes in service routing. Only changes in significance status or direction are shown below.

| Phase | Tests | Significant, all tasks | Significant, exclusions | Maximum absolute change (points) |
| --- | --- | --- | --- | --- |
| Initial controlled study | 33 | 9 | 9 | 0.75 |
| Original-30 initial study | 17 | 2 | 2 | 1.11 |
| Expanded evaluation | 346 | 40 | 40 | 3.55 |

| Family | Model | Benchmark | Prompt | Contrast | All tasks Δ | All tasks Holm | Tasks after exclusion | Filtered Δ | Filtered Holm |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| G | GLM-5.3-Flash | ClassEval-Cangjie | direct | rag vs hint | -1.59 | 1.0000 | 68 | +1.96 | 1.0000 |
| A | DeepSeek-V4.1-Flash | ClassEval-Cangjie | direct | Agent (15 steps) vs Agent (5 steps) | +8.73 | 0.0376 | 83 | +8.43 | 0.0728 |
| A | GLM-5.3-Flash | ClassEval-Cangjie | syntax | Agent (5 steps) vs rag | +0.79 | 1.0000 | 79 | -1.27 | 1.0000 |
| A | U2-Flash | ClassEval-Cangjie | syntax | Agent (15 steps) vs Agent (5 steps) | +8.33 | 0.0546 | 83 | +8.84 | 0.0460 |
| R | GLM-5.3-Flash | ClassEval-Cangjie | direct | rag2 vs rag | +0.79 | 1.0000 | 68 | -0.49 | 1.0000 |

### Post hoc checks on the expanded evaluation

Source: `results/stats/robustness_checks.md` in the v1.4 replication package. The [original report](data/robustness_checks.md), first archived in v1.2, is included unchanged in this supplement. The post hoc defect-exclusion checks remove HumanEval task 20 and ClassEval tasks 48, 53, and 58. They apply no additional exclusion for timeouts. ClassEval task 35 was not designated for exclusion.

| Analysis | Sign-flip permutations | Significant G | Significant A | Significant R | Total | Largest absolute change from the primary effect estimates (percentage points) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Primary, all tasks (reference) | 10,000 | 24 | 16 | 0 | 40 | — |
| Post hoc, all tasks | 100,000 | 25 | 18 | 0 | 43 | 0.00 |
| Post hoc, task exclusions above | 10,000 | 24 | 16 | 0 | 40 | 1.27 |
| Post hoc, task exclusions above | 100,000 | 24 | 17 | 0 | 41 | 1.27 |

The full-task 100,000-permutation check retains all 40 primary significant contrasts. The three additional contrasts have Holm-adjusted p values of 0.0437–0.0470. With task exclusions at 10,000 permutations, one ClassEval `syntax` comparison of the 15-call and 5-call agents entered the significant set (U2-Flash) and another left it (DeepSeek-V4.1-Flash). At 100,000 permutations with the same exclusions, all 40 primary significant contrasts and the U2-Flash contrast were significant. No significance decision changed in the full-task interaction checks (families I and I-explore). These checks leave the primary counts unchanged.

## Table S26. Run deviations in the expanded evaluation

The initial study and the initial Original-30 evaluation ran on local Windows machines. New runs in the expanded evaluation used Linux cloud hosts, with the Kimi exception listed below.

The GLM closeout protocol specified one resumption pass for task-runs that ended with API errors. Unresolved timeouts counted as failures and remained in the pass-rate denominator. This table summarizes the experiment deviation log (Sections 1–3 and 5–6) and the authors' reconciliation of the final timeout records. Table S25 covers exclusions for unstable judgments and timeouts. The impact of service routing changes was not estimated in that analysis.

Early expanded-evaluation runs recorded only the requested model identifier; the identifier returned by the service was not logged. From the pre-submission revision experiments onward, every repair call records the returned identifier. Section S27 and `data/revision_stats.md` report those identifiers. Because the early runs cannot be relabelled retrospectively, their results continue to describe the tested service configurations.

| Configuration | Recorded deviation | Analysis treatment |
| --- | --- | --- |
| Kimi ClassEval, `direct` | The three `blind` and three `agent` repetitions ran on Windows. The other arms ran on Linux. Task 48 could not pass on Windows because the test setup failed to compile even with the reference solution. | The OS difference affects `raw` vs `blind` (G), `agent` vs `rag` (A), and `agent15` vs `agent` (A) by about 0.4 percentage points. All three significance decisions are unchanged. This was the only model with mixed operating systems among new runs in a cell. |
| GLM ClassEval, `direct` + `rag` | This configuration accounted for 21 of the 51 GLM ClassEval timeout task-runs. | Two contrasts involving this configuration changed sign in the task-exclusion analysis and remained non-significant (Table S25). |
| GLM ClassEval, `syntax` + `agent15` | The final data contain 13 timeout task-runs. Six were confirmed to have had no resumption, three timed out after being rerun for connection errors, and the remaining four have undocumented resumption status. | All 13 count as failures. This arm is descriptive only because its three repetitions started from a different initial generation than the five-call arm. |
| GLM ClassEval, `syntax` + `rag` | Four timeout task-runs were counted without resumption (rep. 2, tasks 31, 43, and 51, and rep. 3, task 35). Two runs from an interim merge were superseded when the authors restored the repetitions that shared initial code with the comparison arms. | The four timeouts count as failures. Runs were selected for paired analysis by initial-code provenance. The total experimental cost includes the two superseded runs (Table S15). |
| GLM ClassEval, `syntax` + `rag2` | The cell was dropped during closeout to limit the loss to one planned contrast in family R. The decision preceded analysis of the affected GLM results. An accidental start produced incomplete files. | The cell is missing from the analysis and the incomplete files were excluded. |
| Kimi and GLM | Some early runs shifted from the Volcano Ark Coding Plan to the Agent Plan while keeping the requested model identifiers and experimental settings fixed. | The reported results describe the tested service configurations. Returned identifiers were not logged in the early expanded evaluation; recording began with the pre-submission revision experiments (Section S27). |
| Returned model identifiers, revision experiments | From the pre-submission revision experiments onward, every repair call records the identifier returned by the service. Some requests returned unversioned aliases or variant spellings of the requested model. | An identifier is treated as consistent when it is the requested name or the plan's unversioned alias; other identifiers are reported per configuration in Section S27. The Kimi Linux rerun was retained as a sensitivity analysis because its returned identifiers were not all `kimi-k3-1-pro-261024`. |
| MiniMax | Selected requests switched from the AMR relay to MiniMax's direct service after gateway timeouts. Direct requests used the Token Plan or pay-as-you-go billing. | Some configurations include requests from both routes. |
| U2-Flash | Runs switched from the original Unisound MaaS plan to its upgraded plan. Unisound indicated that both plans used the same model and price. | Results from both plans are reported under U2-Flash. |

**GLM ClassEval `syntax` + `agent15` final timeout task IDs**

| Repetition | Confirmed no resumption | Rerun after a connection error and then timed out | Resumption status undocumented |
| --- | --- | --- | --- |
| 1 | 0, 16, 31, 66 | 65 | — |
| 2 | — | — | 1, 31, 39, 74 |
| 3 | 31, 89 | 1, 81 | — |

## Table S27. Pre-submission revision experiments: family B, service channels, and Kimi

The 33 pre-submission revision runs in Table S15 ($229.11) test the 15-call budget and service-channel questions. The complete report is `data/revision_stats.md` (JSON: `data/revision_stats.json`), reproduced unchanged from the authors' final statistics snapshot.

Family B contains 12 prespecified comparisons on ClassEval-Cangjie with the `direct` prompt for Doubao-Seed-2.1-lite, DeepSeek-V4.1-Flash, and GPT-6-Luna, each at the 5-call and 15-call budgets. The GPT-6-Luna B1–B4 comparisons use all five arms from MyUSAPI under the routing amendment. The sensitivity analysis substitutes AMR raw, rag, and agent15 while retaining raw15 and rag15 from MyUSAPI. Costs per solved task are reported by route, without a cross-route comparison. The combined Holm correction across family B and families G/A/R leaves 33 significant G/A/R contrasts.

The Kimi-K3.1-Pro ClassEval `direct` Linux rerun did not satisfy the prespecified returned-identifier check, so the main analysis retains the Windows runs and the Linux rerun is reported as a sensitivity analysis (Section 8 of the report). Returned identifiers for every revision group are listed in Section 7 of the report, including the unversioned aliases and variant spellings treated as consistent with the requested model.

## Table S28. Original-30 held-out test

The held-out test asks whether repair that passes the visible tests also passes a separate held-out suite. The complete report is `data/heldout_stats.md` (JSON: `data/heldout_stats.json`), reproduced unchanged from the authors' final statistics snapshot.

Across 12,090 problem-runs, the held-out failure rate among repair-passing runs was 6.77% (223/3,296), compared with 2.36% (183/7,759) among runs that passed at round 0; the difference was +4.41 percentage points (95% CI −1.37 to +11.61). After excluding problems 1014, 1022, and 1027, the difference was +1.55 percentage points (95% CI −2.36 to +5.73). The prespecified conclusion is that no evidence of repair overfitting to the feedback tests was detected.

## Table S29. Post hoc analyses

The complete report is `data/posthoc_checks.md` (JSON: `data/posthoc_checks.json`), reproduced unchanged from the Zenodo v1.4 replication package. It covers the ceiling check for the hint-versus-raw interaction, split-half validation of retriever selection, the provenance of the hint rules, and pooled Holm correction including the interaction families. The rule-source summary uses existing results and retains their original adjustments. The report also explains why batch elapsed times cannot be used to estimate API call latency. Section 6 provides the descriptive agent search summary reproduced in the first table of S22. The exploratory checks leave the primary decisions unchanged.
