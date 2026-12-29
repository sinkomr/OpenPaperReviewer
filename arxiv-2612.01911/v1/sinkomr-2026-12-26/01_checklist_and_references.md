# 01 Checklist and reference triage

## Part A: Checklist

Techniques: PXRD (variable T, Le Bail), DSC, Raman (variable T, linewidths). Ad hoc items are written for all three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are raw data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Do quantities carry uncertainties with a stated origin? | C-UNCERTAINTY | Table 1, Figs. 7–9 |
| P-3 | Are instruments calibrated and calibration described? | C-UNCERTAINTY | DSC, PXRD, Raman |
| P-4 | Are samples, compositions and values the same everywhere? | C-CONSISTENCY | all |
| P-5 | Can derived numbers be recomputed from the inputs? | C-CONSISTENCY | Table 1, Fig. 9, ΔSc |
| P-6 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2, 5, 8, 9 |
| P-7 | Are separate panels separate data? | C-CONSISTENCY | Figs. 3, 6 |
| P-8 | Are alternative explanations tested? | C-CONTROLS | phase behaviour, linewidths |
| P-9 | Are processing steps (baseline, fitting) described and robust? | C-PROCESSING | DSC, Raman fits, Le Bail |
| P-10 | Is evidence proportional to each claim, with independent lines? | C-EVIDENCE | headline claims |
| P-11 | Are sample numbers and replication stated? | C-STATISTICS | DSC (3 traces), others |
| P-12 | Is phase purity of each mixed composition shown (no split or extra reflections)? | ad hoc; benchmark: basic powder-diffraction practice, unverified judgement | Fig. 2, Table 1 |
| P-13 | Are ΔH and ΔS from the same integration limits, with ΔS ≈ ΔH/T? | ad hoc; benchmark: thermodynamic identity, checked arithmetically | Fig. 9 |
| P-14 | Is a LAM assignment consistent with its chain-length dependence? | ad hoc; benchmark: Soutzidou et al. 1999 (C-004) and elastic-rod estimate | Figs. 5, 7, 8 |
| P-15 | Are linewidths corrected for instrument resolution and inhomogeneous broadening before reading them as lifetimes? | ad hoc; unverified judgement | Fig. 8 |

The core card's pre-registration and blinding items (C-CONTROLS 2) were dropped: not applicable to this materials study.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| 10 | basis of ΔSc estimate; prior DDA phase sequence | Secs. 2.2, 2.4 | matches | medium |
| 26 | sole support for Cu-bromide mixing numbers; comparison for monotonic trend | Intro, Concl. | matches | high |
| 45 | basis of LAM assignment | Intro, Sec. 2.3 | matches | high |
| 64 | benchmark ΔH for (OA)2CuCl4 | Sec. 2.4 | matches | medium |
| 28 | mixed-spacer tuning | Intro | matches | low |
| 31 | DDA ΔH; assignments | Intro, Sec. 2.3 | matches | medium |
| 23 | hysteresis/packing interpretation | Sec. 2.4 | matches | low |

The other 66 numbered references with a DOI were checked with `verify_citations.py` (73 records looked up, 73 match; reference 1 is a URL only, not checked). One carries a notice: reference 59 (Kind et al. 1979) has a correction, doi:10.1063/1.440763; it is background only. All are background, low priority.

- Incomplete or placeholder citations: none seen. Reference 38 carries stray web-address text after its DOI.
- Uncited relevant work: none named.
