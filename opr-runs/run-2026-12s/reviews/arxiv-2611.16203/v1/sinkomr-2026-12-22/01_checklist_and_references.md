# Phase 1: Checklist and reference triage

## Part A: Checklist
Core cards used (all seven apply). Dropped: C-CONTROLS item 2 (blinding/randomization) is not applicable to this growth study except as device selection, which is covered by P-9.
Ad hoc items were written for: TEM defect counting, back-gated FET mobility extraction, magnetoconductance oscillation analysis, EDS composition analysis. SEM/MBE growth: no ad hoc items.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available or described enough to repeat? | C-AVAILABILITY 1-2 | whole paper |
| P-2 | Do headline quantities carry uncertainties, propagated? | C-UNCERTAINTY 1-2 | x, defect density, mu, area |
| P-3 | Are calibrations (EDS, field, filter resistance) described? | C-UNCERTAINTY 3 | methods |
| P-4 | Is there a control where the effect should be absent (GaAs core)? | C-CONTROLS 1 | comparisons with GaAs/InAs |
| P-5 | Are ordinary alternatives tested? | C-CONTROLS 3 | C-05, C-09, D-03 |
| P-6 | Is each processing step stated and the result robust to it? | C-PROCESSING 1,3 | Fig. 5, S11 |
| P-7 | Is raw data shown for headline results? | C-PROCESSING 2 | Fig. 5, S10 |
| P-8 | Are there independent lines of evidence, and conclusions matched to results? | C-EVIDENCE 2-3 | abstract, conclusion |
| P-9 | Number of independent units and how devices/wires were chosen? | C-STATISTICS 1,3 | Fig. 4, S5-S6 |
| P-10 | Do same samples and values agree everywhere, and do recomputations work? | C-CONSISTENCY 1-3 | geometry, lattice constants, FFT peaks |
| P-11 | Are separate panels separate data? | C-CONSISTENCY 4 | TEM, traces |
| P-12 | Are defect densities counted on many wires with per-wire spread and a stated imaging geometry? | ad hoc (TEM); benchmark: Poisson counting (logic), unverified judgement | S5, S6 |
| P-13 | Is the gate capacitance model specified (leads, dielectric, quantum correction) and compatible with accepted estimates? | ad hoc (FET); Wunnicke 2006, arXiv:cond-mat/0607379; Gul et al. 2015, arXiv:1411.7285 | Table S1 |
| P-14 | Are flux-periodic oscillations separated from universal conductance fluctuations (field-angle dependence, gate averaging)? | ad hoc (magnetotransport); Haas et al. 2016, doi:10.1038/srep24573 | Fig. 5, S10, S11 |
| P-15 | Is the composition shown by EDS data with quantification (all three elements)? | ad hoc (EDS); unverified judgement | p.8, Fig. 3 |

## Part B: Reference triage
Record checks were made through Crossref/arXiv/OpenAlex for the items below; the script run is logged in Phase 7.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 21 Gul, Master's thesis 2012 | sole support: GaAs/InAs hard to pinch off; mobility below 500 | p.3, p.12 | not checked (no identifier) | none found | high |
| 25 Gul et al. 2015 | basis of 20% capacitance reduction | p.12 | matches (doi:10.1088/0957-4484/26/21/215202) | none found | high |
| 16 Gul et al. 2014 | band bending / surface accumulation | p.3, p.14 | matches (doi:10.1103/PhysRevB.89.045417) | none found | high |
| 24 Li et al. 2017 | incomplete shell morphology; prior GaAsSb/InAs | p.7 | matches (doi:10.1016/j.jallcom.2017.06.346) | none found | medium |
| 23 Li et al. 2017 | core quality | p.6 | matches (doi:10.1021/acs.nanolett.6b03326) | none found | medium |
| 18 Zellekens et al. 2025 | background; GaAs/InAs gating (read as arXiv:2402.13880) | p.3 | not checked for the published record | none found | medium |
| 11 Rieger et al. 2012 | background: GaAs/InAs growth and relaxation | p.3 | matches (doi:10.1021/nl302502b) | none found | medium |
| 13 Haas et al. 2016 | background: AB in GaAs/InAs | p.3 | matches (doi:10.1038/srep24573) | none found | medium |

Other references (1-10, 12, 14, 15, 17, 19, 20, 22, 26): background, low priority; records not checked except where Phase 7 lists them.

Incomplete or placeholder citations: none. Ref. 15 is an arXiv preprint. The statement on h/2e supercurrent oscillations (p.3, "have also been observed") carries citations only for the following sentence (16-18).

Relevant work not cited: Blomers et al., Nanotechnology 24, 035203 (2013), doi:10.1088/0957-4484/24/3/035203, on GaAs/InAs shell conduction and band alignment; a reader would expect it next to the pinch-off statement. Wunnicke 2006 (arXiv:cond-mat/0607379) for back-gate capacitance.
