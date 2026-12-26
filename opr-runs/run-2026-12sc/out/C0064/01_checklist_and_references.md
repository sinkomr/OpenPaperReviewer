# Checklist and reference triage

## Part A: Checklist

Techniques: resonator loss spectroscopy; surface processing; transmon T1/T2 statistics; qubit noise spectroscopy; randomized benchmarking. Ad hoc items are written for noise spectroscopy, coherence statistics, loss scaling and benchmarking. All core cards apply.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available in a checkable form? | C-AVAILABILITY | p. 6 |
| P-2 | Do headline quantities carry uncertainties with stated origin, carried into derived values? | C-UNCERTAINTY | Table 1, Fig. 4 |
| P-3 | Is there a baseline or control in which each claimed improvement is absent? | C-CONTROLS | loss, noise, gates |
| P-4 | Is each processing step (fits, jump removal, trace rejection) described and robust to its parameters? | C-PROCESSING | Figs. 2–4 |
| P-5 | Is the evidence proportionate to tier-3 claims, with more than one line of support? | C-EVIDENCE | gate record |
| P-6 | Do values agree between abstract, text, figures, tables and supplement, and can they be recomputed? | C-CONSISTENCY | whole paper |
| P-7 | Are sample sizes, exclusions and selection of best values disclosed? | C-STATISTICS | Fig. 2, Table 1, Fig. 4 |
| P-8 | Is the RB fit function given, the asymptote reported and physically reasonable, and the decay sampled far enough to fix it? | ad hoc; Magesan et al., arXiv:1109.6887 | Fig. 4a |
| P-9 | With leakage, is the RB decay model adequate (leakage/seepage measured, asymptote consistent)? | ad hoc; Wood and Gambetta, arXiv:1704.03081 | Fig. 4b,c |
| P-10 | Are gate errors compared with coherence measured in the same run? | ad hoc; Rower et al., arXiv:2406.08295 | Fig. 4 |
| P-11 | Is a noise-reduction claim made against a measured earlier baseline on the same quantity? | ad hoc; Bland et al., arXiv:2503.14798 | abstract, p. 3 |
| P-12 | Is a model prediction independent of the quantity it is compared with? | ad hoc; unverified judgement | Fig. 3e |

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [14] Bland et al. | baseline for Q, loss tangent, T2; same group's design | pp. 1–3, 11 | matches (arXiv:2503.14798) | none seen | high |
| [35] Rower et al. | benchmark for "lowest reported" | p. 4 | matches | none seen | high |
| [34] Li et al. | benchmark for "4.8 times lower" | p. 4 | matches | none seen | high |
| [19] Lozano et al. | basis of hydrogen removal | pp. 2, 15, 18 | matches | none seen | medium |
| [23] Yan et al. | spin-locking method | pp. 3, 31 | matches | none seen | medium |
| [22] Bylander et al. | CPMG method | pp. 3, 31 | matches | none seen | medium |
| [26] Ristè et al. | parity switching | pp. 3, 33 | matches | none seen | medium |
| [18] Crowley et al. | loss model | pp. 2, 14 | matches | none seen | medium |

Background, low priority: [16], [17], [29], [36], [37], [46], [51] (records match); the other references were not checked (no identifier looked up).

**Incomplete citations.** [6] has no authors; [34] as printed has no title; [40] is "manuscript in preparation" and supports two statements (encapsulation, junction materials); [29] and [38] are the same article listed twice.

**Relevant work not cited.** None that a finding depends on.
