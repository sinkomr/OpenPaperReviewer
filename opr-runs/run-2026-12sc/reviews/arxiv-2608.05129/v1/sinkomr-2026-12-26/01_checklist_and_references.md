# 01 Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: millimetre-wave VNA transmission through a waveguide gap; DRIE and thin-film metallization with SEM cross-sections; HFSS simulation of cavity filters. Ad hoc items were written for all three.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, code and simulation models available? | C-AVAILABILITY | whole paper |
| P-2 | Do measured and derived values carry uncertainties and a described calibration? | C-UNCERTAINTY | §3, Fig. 5, Fig. 6 |
| P-3 | Is there a control or comparison that isolates each effect? | C-CONTROLS | Fig. 5, Fig. 7 |
| P-4 | Are processing steps (VNA normalization) described? | C-PROCESSING | Fig. 5 |
| P-5 | Do conclusions match results and is the evidence in proportion? | C-EVIDENCE | abstract, §3, §4 |
| P-6 | Is the paper consistent with itself, and can numbers be recomputed? | C-CONSISTENCY | dimensions, skin depths, film thickness |
| P-7 | How many devices, sections and repeat mounts stand behind each result? | C-STATISTICS | Fig. 5, 6, 7 |
| P-8 | Is the gap/flange measurement compared with a plain and a choke flange, with reflection (S11), gap zeroing, tilt and lateral offset? Benchmark: Rahiminejad et al., doi:10.1088/0960-1317/24/8/084004 (abstract) | ad hoc | §3 |
| P-9 | Are filter results given as loaded Q, loss Q and efficiency against the 50% single-ended limit? Benchmark: Koc et al., arXiv:2511.02756 | ad hoc | Fig. 3, 4 |
| P-10 | Is conformal sidewall metal shown along the depth, and is loss measured? Benchmark: Koc et al., arXiv:2511.02756 | ad hoc | §4, Fig. 6, 7 |
| P-11 | Are the conductor, roughness and convergence settings of the field simulation given? (unverified judgement, no benchmark opened) | ad hoc | Fig. 3, 4 |

No core card was dropped. No user concerns (standard review).

## Part B: Reference triage

Record checks were run with `verify_citations.py` on DOIs or arXiv identifiers found by bibliographic search: 20 of 20 matched, with no notice reported. Refs. [14], [17], [20] (books) were not checked.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [4] DESHIMA 2.0 | prior planar spectrometers | §1 | matches | none | high |
| [6] SPT-SLIM | prior planar spectrometers | §1 | matches | none | high |
| [8] WSpec | prior vacuum waveguide | §1 | matches | none | medium |
| [9] Nie et al. | basis of fabrication | §1, §4 | matches | none | high |
| [10] Koc et al. | prior vacuum waveguide (NIST) | §1 | matches | none | high |
| [11] Delabrouille (journal) | Fig. 1 sensitivity | Fig. 1 | matches | none | medium |
| [12] Delabrouille (arXiv) | Fig. 1 adapted | Fig. 1 | matches | none | high |
| [13] Rahiminejad et al. | basis of flange design | §2.1 | matches | none | high |
| [15] Dibert et al. | basis of KID design | §2.3 | matches | none | medium |
| [16] Jung-Kubiak et al. | smoothing procedure | §4.2 | matches | none | high |

Background, low priority: [1]–[3], [5], [7], [18], [19], [21]–[23] match; [14], [17], [20] not checked.

**Citation problems.** [11] and [12] are two versions of one work (journal article and arXiv preprint), listed as two. Eravant Proxi-Flange has no reference (vendor product). No placeholders.

**Uncited work.** None required beyond what is listed.
