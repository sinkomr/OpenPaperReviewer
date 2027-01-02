# Checklist and reference triage

## Part A: Checklist

Techniques that matter: low-temperature Hall transport with gating, Shubnikov–de Haas (SdH) analysis, nanowire Aharonov–Bohm-type (AB) magnetotransport. Ad hoc items written for all three. No core card dropped.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Data for the main results available? | C-AVAILABILITY 1 | whole |
| P-2 | Analysis described enough to repeat? | C-AVAILABILITY 2 | Figs. 2d, 3d |
| P-3 | Uncertainties stated? | C-UNCERTAINTY 1 | Table I, Figs. 2, 5 |
| P-4 | Uncertainties propagated (n*, A_eff)? | C-UNCERTAINTY 2 | pp. 2, 5 |
| P-5 | Calibration and geometry described? | C-UNCERTAINTY 3 | methods |
| P-6 | Control where the effect should be absent (baked nanowire)? | C-CONTROLS 1 | Sec. IV |
| P-7 | Protection against expectation? | C-CONTROLS 2 | whole |
| P-8 | Alternatives to headline interpretations tested? | C-CONTROLS 3 | Secs. III, IV |
| P-9 | Evidence in proportion for tier-3 claims? | C-EVIDENCE 1 | no tier-3 claim |
| P-10 | Independent lines of evidence? | C-EVIDENCE 2 | headline claims |
| P-11 | Conclusions no stronger than results? | C-EVIDENCE 3 | abstract, Sec. V |
| P-12 | Values beyond established limits? | C-EVIDENCE 4 | values |
| P-13 | Every processing step described? | C-PROCESSING 1 | Figs. 2d, 3d |
| P-14 | Raw data shown for headline results? | C-PROCESSING 2 | Fig. S8 |
| P-15 | Features robust to processing choices? | C-PROCESSING 3 | Figs. 2d, 3d |
| P-16 | Same samples and values everywhere? | C-CONSISTENCY 1 | whole |
| P-17 | Derived numbers recomputable? | C-CONSISTENCY 2 | pp. 2, 4, 5 |
| P-18 | Figures show what the text says? | C-CONSISTENCY 3 | Figs. 2, 3 |
| P-19 | Separate measurements, separate data? | C-CONSISTENCY 4 | Figs. 2, 4, S5 |
| P-20 | Number of independent devices stated? | C-STATISTICS 1 | Table I, Fig. 5 |
| P-21 | Effect sizes with uncertainties? | C-STATISTICS 2 | factors of 2–3 |
| P-22 | Choice of shown devices disclosed? | C-STATISTICS 3 | "representative", "exemplary" |
| P-23 | Scatter consistent with the measurement? | C-STATISTICS 4 | Fig. 5, devices 1–4 |
| P-24 | Is the Hall density interpreted with multi-channel conduction and the gate capacitance in mind? (benchmark: Kim et al., Nat. Phys. 8, 459, C-005) | ad hoc | Sec. III |
| P-25 | Is the SdH period consistent with an independently computed carrier density, with a stated degeneracy? (benchmark: Analytis et al., PRB 81, 205407, C-001) | ad hoc | Fig. 2d |
| P-26 | Are AB-like oscillations tied to the Dirac sub-bands by gate-dependent phase alternation? (benchmark: Cho et al., Nat. Commun. 6, 7634, C-006) | ad hoc | Sec. IV |
| P-27 | Is the AB area compared with an independently measured cross-section? (benchmark: Cho et al., C-006) | ad hoc | Sec. IV |

## Part B: Reference triage

Record checks by DOI lookup (verify_citations.py). No correction or retraction was reported for any record looked up.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [15] Analytis 2010 PRB | comparison for bulk n, mu; ARPES background | pp. 2, 4 | matches | high |
| [29] Hong 2012 Nat. Commun. | oxide capping; prior SBS density | p. 1 | matches | high |
| [30] Kim 2012 Nat. Phys. | method for target n*; F4TCNQ | pp. 2, 3 | matches | high |
| [32] Cho 2015 Nat. Commun. | F4TCNQ; AB oscillations | pp. 3, 5 | matches | high |
| [35] Salehi 2015 APL Mater. | PMMA protects Bi2Se3 | p. 2 | matches | medium |
| [37] Kim 2013 Nat. Commun. | density at conduction-band edge | p. 3 | matches | high |
| [39] Qu, JLTP 170, 397 | SdH rarely seen in Hall bars | p. 5 | not checked (no identifier; not located) | medium |
| [42] Münning 2021 Nat. Commun. | nanowire sub-bands | p. 5 | matches | medium |
| [43] Kim 2020 ACS Nano | AB oscillations in SBS ribbons | p. 5 | matches | medium |
| [17] Analytis 2010 Nat. Phys. | Sb lowers carrier density | p. 1 | matches | medium |

Background, low priority: [10], [14], [18], [19], [33], [36], [44] match ([33] is listed with year 2021, which matches the DOI record). The other background references carry no identifier in the paper and were not checked.

- Incomplete or placeholder citations: none.
- Uncited relevant work: none named.
