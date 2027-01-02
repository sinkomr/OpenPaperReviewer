# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: quantum-jump correlation spectroscopy, ac-Stark frequency control, qubit-mediated TLS pump–probe with Purcell analysis, dispersive readout, thin-film and junction fabrication. Ad hoc items are written for the second and third.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are data and code available, or the analysis described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do reported quantities carry uncertainties, propagated through fits and fixed parameters? | C-UNCERTAINTY | Fig. 4c, g, T_TLS |
| P-3 | Is there a control in which the long-delay return signal should be absent (no pump, off resonance)? | C-CONTROLS | Figs. 3, 4 |
| P-4 | Are ordinary alternatives tested: DUST, drive-induced repopulation, background drift, linear modes? | C-CONTROLS | Figs. 2–4 |
| P-5 | Are processing steps stated (background subtraction, fitting)? | C-PROCESSING | Fig. 4b |
| P-6 | Are raw data shown for the headline numbers? | C-PROCESSING | lifetimes above 1 s |
| P-7 | Is the evidence in proportion to the claim? | C-EVIDENCE | title, abstract |
| P-8 | Do conclusions match results in scope and strength? | C-EVIDENCE | pp. 4–5 |
| P-9 | Are values the same everywhere (devices, T2, frequencies)? | C-CONSISTENCY | text, Table I, figures |
| P-10 | Do derived numbers recompute? | C-CONSISTENCY | pp. 2, 4, 10, 13 |
| P-11 | Is the number of objects and the choice of which to report stated? | C-STATISTICS | Fig. 4c |
| P-12 | Is the Stark-shift relation correct and calibrated at the working points? (benchmark: Carroll et al. [37], C-004) | ad hoc | Supp. II |
| P-13 | Is the Stark calibration stable enough for 0.1 MHz detuning resolution? (unverified judgement) | ad hoc | Figs. 4a–b |
| P-14 | Is the Purcell lineshape used with a justified linewidth, and g checked independently? (benchmark: Bienfait et al. [35], C-005) | ad hoc | Eq. (1), Fig. 4 |
| P-15 | Is extrapolation from junction-TLS lifetimes applied within its conditions? (benchmark: Shalibo et al. [45], C-001) | ad hoc | p. 5 |

No core card was dropped.

## Part B: Reference triage

The record lookup was run on all 47 entries (all have an identifier): 46 match; [37] differs only in year (cited 2022, arXiv record 2021). [4] carries a correction notice (doi:10.1038/s41534-019-0178-3); it is background only and no claim leans on it. [32] and [40] are the same work listed twice.

| Ref. | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [45] Shalibo | source of the number and law used to extrapolate to seconds | p. 5 | matches | high |
| [25] Spiecker | prior long-lived TLSs; Szilard pumping | pp. 1, 3 | matches | high (prior lifetimes) |
| [26] Gosling | basis of the correlation spectroscopy | pp. 1–3 | matches | medium |
| [35] Bienfait | theoretical basis of Eq. (1) | pp. 2, 4 | matches | medium |
| [43] Phillips, [44] Anderson | standard tunneling model, Λ² phonon rate | p. 4 | matches | medium |
| [37] Carroll | T1 fluctuations; brought in as Stark-formula benchmark | p. 2 | year differs | medium |
| [20] Chen, [29] Odeh, [27] Zhuang, [28] Chang | earlier long TLS lifetimes | p. 1 | match | medium |
| [46] Guimarães | concurrent related results | p. 5 | matches | medium |
| [42] Spiecker | Solomon equations | p. 3 | matches | low |

All other references are background, low priority: [1]–[19], [21]–[24], [30]–[34], [36], [38]–[41], [47].

Incomplete citations: [45] is printed without its article number (Phys. Rev. Lett. 105, 177001). No placeholder citations found.

Uncited relevant work: none that a claim depends on.
