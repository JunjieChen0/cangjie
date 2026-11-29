# Supporting Information: file index

The original aggregate results are based on snapshot `fdec94d`. Table S25 also draws on `robustness_checks.md`, carried forward unchanged in v1.4. The report pairs for S27–S29 (`revision_stats`, `heldout_stats`, and `posthoc_checks`) and the revised `token_cost_stats` pair for S15 are reproduced byte-for-byte from the Zenodo v1.4 replication package. The full replication package is identified by the [Zenodo v1.4 DOI](https://doi.org/10.5281/zenodo.24640761). This supplement contains the tables and their analysis outputs; the full run records and experiment deviation log are part of the separate replication package.

| Tables | Source (data/) | Contents |
|---|---|---|
| S1–S4 | `stage3_stats.json` | Initial controlled comparisons and sensitivity |
| S5–S8 | `original30_stats.json` | Initial Original-30 comparisons and sensitivity |
| S9–S10 | `rounds10_stats.json` | Ten-round comparison |
| S11–S14 | `residual_failures.json`, `hard_problem_coding.csv` | Failure typing, English evidence, truncation |
| S15 | `token_cost_stats.json` (revised), `token_cost_stats.md` | Model rates and token accounting, including the 33 pre-submission revision runs |
| S16 | Rule table and released rule base | Frozen hint rules |
| S17–S21 | `review_stats.json` | Expanded configuration outcomes, G/A/R contrasts, and interactions |
| S22 | `posthoc_checks.md` (Section 6), `posthoc_checks.json` (`agent_search`), `review_stats.json` (`agent_behavior`) | Pooled search behavior among task-runs that entered repair, and per-configuration behavior across all task-runs |
| S23 | `classifier_check_agreement.json` | Blinded classifier-label audit |
| S24 | `report.json`, `manual_check_agreement.json` | Offline retrieval and blinded relevance audit |
| S25 | `sensitivity_report.json`, `robustness_checks.md` | Original task-exclusion analysis and previously archived post hoc checks |
| S26 | Experiment deviation log and author reconciliation | Execution environment, GLM closeout, initial-code split, and service routing; distinguishes early unrecorded returned labels from recording that began with the revision experiments |
| S27 | `revision_stats.md`, `revision_stats.json` | Family B (15-call budget), service channels, returned identifiers, and the Kimi Linux rerun |
| S28 | `heldout_stats.md`, `heldout_stats.json` | Original-30 held-out test |
| S29 | `posthoc_checks.md`, `posthoc_checks.json` | Ceiling check, rag2 split-half check, hint provenance, pooled Holm correction, latency reporting limits, and pooled agent search behavior (also reported in S22) |

The first table in S22 draws on Section 6 of `data/posthoc_checks.md` (JSON: `agent_search`) and includes only task-runs that entered repair (`rounds_used ≥ 1`). The per-configuration table includes all task-runs. Fields `r5_mean` and `r5_sd` in the expanded data refer to the end of each policy's budget (including the fifteen-step variant). API timeout task-runs count as failures. The unmatched GLM fifteen-step configuration is reported descriptively. The `human` fields in the two audit JSON files contain the ratings assigned manually by an author under blinded conditions.

Sections S27–S29 are short English guides to the attached reports; the reports themselves are in Chinese and are reproduced unchanged. In the revised token report, formal experiments comprise 1,325 runs and $1,955.85, of which 33 runs and $229.11 are pre-submission revision experiments; all recorded experiments, including pilot runs and early exploration, total 1,532 runs and $1,992.61.
