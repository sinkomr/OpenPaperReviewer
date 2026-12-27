# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: precision resistance bridges on a QH array; longitudinal-resistance characterisation; a probabilistic fault criterion. Ad hoc items were written for all three.

| Id | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data or a repository available? | C-AVAILABILITY | whole paper |
| P-2 | Is the Φ calculation reproducible from what is given? | C-AVAILABILITY | Sec. III, SM |
| P-3 | Do headline quantities carry uncertainties, with a budget? | C-UNCERTAINTY | Fig. 4 |
| P-4 | Are calibrations of standards and bridges described? | C-UNCERTAINTY | Sec. II |
| P-5 | Is there a case where the criterion should fail, and does it? | C-CONTROLS | Sec. IV B |
| P-6 | Are alternatives to "healthy array" tested? | C-CONTROLS | Sec. IV B |
| P-7 | Are data-processing steps and exclusions stated? | C-PROCESSING | Figs. 4, 3-SM |
| P-8 | Is evidence proportional to a 5σ claim? | C-EVIDENCE | headline |
| P-9 | Do conclusions match results? | C-EVIDENCE | abstract, Sec. V |
| P-10 | Do text, figures and SM agree? | C-CONSISTENCY | all |
| P-11 | Can quoted numbers be recomputed? | C-CONSISTENCY | Secs. III–IV |
| P-12 | Are sample size and unit of replication stated? | C-STATISTICS | Fig. 4 |
| P-13 | Does scatter fit the quoted uncertainties? | C-STATISTICS | Fig. 4(c,d) |
| P-14 | Is ρxx at the measurement current shown to be low enough for the target accuracy? Benchmark: CCEM graphene companion guide (2026). | ad hoc | SM Sec. 7 |
| P-15 | Is the s-parameter (sign and size of Hall deviation per ρxx) considered? Benchmark: same guide. | ad hoc | Sec. III |
| P-16 | Is array accuracy verified by an independent comparison? Benchmark: He et al., Nat. Commun. 13, 6933 (2022). | ad hoc | Sec. IV B |
| P-17 | Are assumed bridge noise floors at high resistance supported by achieved uncertainties? Benchmark: Jarrett et al., arXiv:2304.11243. | ad hoc | Fig. 2 |
| P-18 | Is the probabilistic statement conditioned correctly (prior, likelihood, posterior)? Benchmark: none; probability theory, unverified judgement. | ad hoc | Sec. III |

No core card was dropped. Randomisation and blinding (C-CONTROLS 2) are not applicable.

## Part B: Reference triage

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 7 (CCEM guide) | basis of measurement protocol and doping | pp. 2, 3, 5 | matches (doi:10.1088/1681-7575/ae6c09; corporate author listed first, so the script reports a first-author mismatch) | none seen | high |
| 27, 28, 29 | source of the 1 Ω breakdown scale | p. 8 | match | none seen | high |
| 2 | realisation of R_H; also 1 Ω scale | pp. 2, 8 | matches | none seen | medium |
| 25, 26 | DSB noise floor | p. 7 | 25 matches (doi:10.1088/1681-7575/ac9681); 26 not checked | none seen | high (25), low (26) |
| 31 | maximum-entropy choice of Laplace | p. 9 | matches | none seen | medium |
| 32 | 300-element benchmark | p. 13 | matches | none seen | medium |
| 17, 16 | NbTiN interconnects | pp. 5, 6 | 17 matches; 16 not checked | none seen | medium |
| 14, 15 | star-mesh design | pp. 3, 15 | not checked | none seen | low |

Other references ([1], [3]–[6], [8]–[13], [18]–[24], [33]) are background or method, low priority. Records looked up for 6, 22 and 33 match, except that the script reports a first-author mismatch for 33 (collaboration name), which is not an error in the paper. The rest were not checked.

Placeholder citations: [30] "See Supplemental Material at [URL]".

Relevant work not cited: W. Poirier et al., RK/100 and RK/200 quantum Hall array resistance standards (arXiv:cond-mat/0203231), which validates arrays and infers constituent longitudinal resistance from external circuit analysis; a reader would expect it beside a claim of self-diagnosis from outside the array. Reference [32] (He et al.) is cited, but not for its direct two-subarray comparison, which addresses the same problem.
