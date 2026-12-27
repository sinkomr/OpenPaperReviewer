# Phase 1: Checklist and reference triage

Techniques: EBL with proximity correction (items written), SEM/TEM/AFM metrology (items written), RIE (no items), magneto-transport of perforated films (items written), THz-TDS thin-film analysis (items written). Ellipsometry: no items.

## A. Checklist

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind main results available? | C-AVAILABILITY | Data statement |
| P-2 | Is analysis described well enough to repeat? | C-AVAILABILITY | THz, image analysis |
| P-3 | Are uncertainties stated and carried through? | C-UNCERTAINTY | Figs. 2, 5, 7; dimensions |
| P-4 | Is instrument calibration described? | C-UNCERTAINTY | SEM, ellipsometry, field |
| P-5 | Is there a comparison where the effect should be absent? | C-CONTROLS | adhesion, transport, field, THz |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Figs. 6, 7 |
| P-7 | Is each processing step described? | C-PROCESSING | thresholding, fits, THz |
| P-8 | Do features survive processing choices? | C-PROCESSING | ROC, hole size |
| P-9 | Is evidence proportionate, with independent lines? | C-EVIDENCE | headline claims |
| P-10 | Do conclusions match results? | C-EVIDENCE | abstract, conclusions |
| P-11 | Same samples and values everywhere? | C-CONSISTENCY | chips, thickness, hole size |
| P-12 | Do derived numbers recompute? | C-CONSISTENCY | H0, ratios, ρs |
| P-13 | Do figures show what text says? | C-CONSISTENCY | cross-references |
| P-14 | Are separate measurements separate data? | C-CONSISTENCY | Figs. 1, 3 |
| P-15 | Number of devices and unit of replication? | C-STATISTICS | all |
| P-16 | Are selection rules disclosed? | C-STATISTICS | representative images, devices |
| P-17 | Is scatter in keeping with the measurement? | C-STATISTICS | Fig. 7(b,d), Fig. 6(b) |
| P-18 | Matching: are critical-current maxima and R minima located at integer matching fields? Benchmark: NbN antidot matching [C-004, C-001] | ad hoc | Fig. 6 |
| P-19 | Matching near TC: is pinning separated from Little-Parks-type TC oscillation? Benchmark [C-004] | ad hoc | Fig. 6(a) |
| P-20 | PEC: are corrected and uncorrected patterns compared under the same conditions with a stated metric? Benchmark [C-007] | ad hoc | Fig. 2 |
| P-21 | THz thin-film inversion: are formula assumptions (single pass, substrate, normal-state conductance) stated? Benchmark [C-010, C-011] | ad hoc | Fig. 7 |
| P-22 | Metrology: are dimensions from charging or tip-convolved images treated as such? unverified judgement | ad hoc | Figs. 3(d), 4 |

No core card dropped.

## B. Reference triage

Record checks by identifier lookup (Crossref, arXiv). No correction or retraction notice was reported for any record checked.

| Ref | Role | Cited at | Record | Priority |
|---|---|---|---|---|
| [7] | film growth method | p2 | matches | medium |
| [10] | vortex-pinning landscapes (one of two) | p1, Eq. (1) cell area | not checked | medium |
| [11] | NbN matching effect (one of two) | p1 | matches | high |
| [24] | salty developer, sub-10 nm; developer recipe | p2, p3 | matches | high |
| [28] | salty developer method | p3 | matches | medium |
| [29] | shape PEC basis | p3 | matches | medium |
| [30] | over-dose/under-size basis | p3 | matches | medium |
| [31] | substrate-dependent HSQ adhesion | p5 | matches | medium |
| [32] | Si interlayer promotes adhesion | p5 | matches | high |
| [33] | gap-frequency maximum; thin-film formula | p9 | matches | high |
| [34] | thin-film THz formula | p9 | matches | high |
| [13] | nanomesh example | p1 | matches | low |
| [8] | nanobridge widths | p1 | matches | low |

Other references, background, low priority: [1]–[6], [9], [12], [14]–[23], [25]–[27]. Records that matched by lookup: 4, 5, 6, 9, 12, 14, 19, 20, 22, 25. The rest were not checked (lookup rate-limited or no identifier obtained). None failed to match.

Incomplete or placeholder citations: none found.

Relevant work not cited: Kumar et al., "Origin of Matching Effect in Anti-dot Array of Superconducting NbN Thin Films", arXiv:1410.6255 [C-004]; a reader would expect it because it addresses whether matching oscillations in NbN hole arrays come from pinning or Little-Parks interference, the point Fig. 6 is interpreted on.
