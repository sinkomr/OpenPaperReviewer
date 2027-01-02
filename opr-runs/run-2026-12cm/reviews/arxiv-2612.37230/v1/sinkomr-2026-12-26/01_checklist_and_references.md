# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: unpolarized SANS (items written), polarized SANS (items written), mean-field, spin-wave and lattice-relaxation modelling (items written), XMCD sum rules (one item).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | back matter |
| P-2 | Do reported quantities carry uncertainties, carried through? | C-UNCERTAINTY | Figs. 2, 3; p. 3 |
| P-3 | Is calibration (Q scale, polarization efficiency) described? | C-UNCERTAINTY | Experimental section |
| P-4 | Is each headline interpretation tested against ordinary alternatives by a measurement? | C-CONTROLS | Results |
| P-5 | Are processing steps (integration, background, polarization correction) described? | C-PROCESSING | Experimental section |
| P-6 | Does more than one independent measurement support each headline claim? | C-EVIDENCE | all |
| P-7 | Are conclusions stated no more strongly than results? | C-EVIDENCE | abstract, Sec. III |
| P-8 | Are values consistent across text, figures and supplement, and do they recompute? | C-CONSISTENCY | all |
| P-9 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1-4 |
| P-10 | Is the number of crystals and repeat scans stated; is history controlled? | C-STATISTICS | Experimental section |
| P-11 | Are single-domain and multi-domain single-Q states excluded before a state is called multi-Q (harmonics, field or strain training, domain population)? Benchmark: Takagi et al. 2022 [C-001], which uses a Q1+Q2 reflection for this test. | ad hoc (SANS) | Sec. II B, E |
| P-12 | Is a null harmonic given as an upper limit and compared with the expected harmonic intensity of the excluded state? Benchmark: Khanh et al. 2020 [C-002]. | ad hoc (SANS) | p. 4 |
| P-13 | Does the polarization analysis resolve which component lies on which wavevector, and check leakage between SF and NSF? Unverified judgement for the leakage part; Takagi et al. [C-001] for component analysis. | ad hoc (PolSANS) | Sec. II C |
| P-14 | Are model parameters fixed independently of the data the model is said to describe? (unverified judgement) | ad hoc (theory) | Sec. II D |
| P-15 | Are sum-rule results compared with the free-ion value and their systematics stated? (unverified judgement) | ad hoc (XMCD) | Supp. Note 1 |

No core card was dropped.

## Part B: Reference triage

The paper gives no DOIs or arXiv ids; records were checked by title against OpenAlex or by opening the work. Details in citations.json.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [10] GdRu2Si2 SkL | source of the harmonic benchmark | p. 4 | matches | none seen | high |
| [30] Hayami-Motome | same | p. 4 | matches | none seen | medium |
| [13] Moya et al. | phase diagram (sole source), THE, prior SANS | throughout | matches | none seen | high |
| [24] Vibhakar et al. | zero-field structures; comparison for PolSANS | p. 2, 5 | matches | none seen | high |
| [16] Takagi et al. | EuAl4 SkL, polarized SANS precedent | p. 3, 4 | matches | none seen | high |
| [25] Littlehales et al. | neighbouring composition | p. 3 | matches | none seen | medium |
| [27] Neubauer et al. | THE versus SkL peak | p. 3 | matches | none seen | medium |
| [34] Utesov-Budylev | theoretical basis of mean field | p. 5, 13 | matches (arXiv:2507.08407) | none seen | medium |
| [47] Zhang et al. | EuGa4 Hall anomaly | p. 7 | matches | none seen | medium |

Background, low priority, record not checked: [1]-[9], [11], [12], [14], [15], [17]-[23], [26], [28], [29], [31]-[33], [35]-[46], [48]-[59].

- Incomplete or placeholder citations: none found. Refs. [53]-[59] appear only in the supplement and are listed.
- Uncited relevant work: none named.
