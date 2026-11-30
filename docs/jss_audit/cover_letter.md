Dear Editor,

We are submitting “How Much Compiler Feedback Is Enough? A Controlled Study of Syntax References, Error Feedback, and Retrieval for Cangjie, a Low-Resource Programming Language” for consideration as a research article in the Journal of Systems and Software.

When generated code fails, a repair system must decide what to tell the model and how many more attempts to allow. We studied these decisions in Cangjie by evaluating nine language models on 278 function- and class-level tasks. The study design paired repair policies using the same saved initial program for each task. We compared feedback strategies at common call ceilings and accounted for token use and list-price cost separately.

Raw compiler and test diagnostics improved cumulative pass rates over simple failure notices in 20 of 43 comparisons after Holm correction. Across all 15 ClassEval contrasts, the mean gain was 23.3 percentage points. In the primary analysis at a five-call ceiling, no comparison significantly favored the search-or-submit agent over fixed retrieval, and two significantly favored fixed retrieval. At fifteen calls, none of the six primary comparisons on ClassEval detected an advantage for the agent over fixed diagnostics or fixed retrieval. Both GPT-6-Luna agent contrasts significantly favored the agent when we substituted its AMR runs for three arms while keeping the fifteen-call fixed-feedback runs on MyUSAPI. We report this sensitivity alongside the primary results.

The study addresses a practical choice in building repair tools: whether to spend the next call on another code revision or let the model search for documentation. A post hoc replay shows that policies can compare differently at a common token or dollar budget than at a common call ceiling. We report the replay separately as an exploratory analysis and document the service-route and operating-system differences that affect how the results should be interpreted.

In Elsevier’s single-column layout, the manuscript runs to 42 pages, including declarations and references, and the Conclusion ends on page 38. We report the five- and fifteen-call comparisons alongside the sensitivity and cost analyses so that readers can see which findings hold across analyses and where the choice of budget measure affects the comparison. Additional tables are provided in the Supplementary Material.

The version-specific DOI for the replication package is https://doi.org/10.5281/zenodo.24668255. The package includes source code, task-level run records, analysis scripts, held-out tests, and the execution audit. The reported statistical analyses can be reproduced offline from the archived records without new model API calls.

This manuscript is original and has not been published previously, including as a preprint. It is not under consideration elsewhere. All authors have read and approved the manuscript and agree to its submission to the Journal of Systems and Software. The authors declare no conflicts of interest.

Thank you for considering our manuscript.

Sincerely,
Junjie Chen
Corresponding author, on behalf of all authors
Nanjing University of Science and Technology
junjie_chen@njust.edu.cn
