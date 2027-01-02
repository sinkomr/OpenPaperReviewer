# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: XRD, transport resistivity, weak-antilocalization magnetotransport, VSM, broadband FMR linewidth, spin-pumping voltage (ISHE), EDS. Ad hoc items written for XRD, magnetotransport, FMR damping and ISHE.

| Item | Question | Source | Applies at |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | p.13 |
| P-2 | Is the supplementary material supplied? | C-AVAILABILITY | S1-S6 |
| P-3 | Does each headline quantity carry an explained uncertainty? | C-UNCERTAINTY | Table 1 |
| P-4 | Are uncertainties carried into derived values? | C-UNCERTAINTY | Table 1 |
| P-5 | Are instruments and rf drive calibrated or stated? | C-UNCERTAINTY | p.6 |
| P-6 | Is there a control where the effect should be absent (A0, B0)? | C-CONTROLS | p.6, S4 |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS | p.9-12 |
| P-8 | Are processing steps and fit ranges described and raw data shown? | C-PROCESSING | Fig. 2, 3 |
| P-9 | Is evidence proportionate to tier-3 claims, with independent lines? | C-EVIDENCE | θ_SH |
| P-10 | Do conclusions match results; are values within established limits? | C-EVIDENCE | p.11-12 |
| P-11 | Same values everywhere and recomputable? | C-CONSISTENCY | throughout |
| P-12 | Do figures show what the text says? | C-CONSISTENCY | Fig. 1, 3 |
| P-13 | Number of independent samples stated? | C-STATISTICS | throughout |
| P-14 | Is scatter consistent with quoted uncertainties? | C-STATISTICS | Fig. 1c, 3b |
| P-15 | XRD: do the reflections of one family give one lattice constant? (benchmark: Bragg's law; Gautam et al., C-008) | ad hoc | Fig. 1b |
| P-16 | WAL: is the HLN fit shown with α and l_φ, and is surface origin separated from bulk? (C-008) | ad hoc | Fig. 2 |
| P-17 | FMR: is Δα attributed to spin pumping separated from interface damping by intermixing? (Tserkovnyak et al., C-006) | ad hoc | Fig. 3b |
| P-18 | ISHE: is the symmetric voltage separated from rectification and NiFe self-induced signals, with controls? (C-013, C-014, C-015) | ad hoc | Fig. 3c,d |
| P-19 | ISHE: are resistances, h_rf, g↑↓, j_s and λ_sd given so θ_SH can be recomputed? (Mosendz et al., C-015) | ad hoc | Eq. 5,6 |

No core card was dropped. The analysis-choice and blinding items of C-CONTROLS and C-STATISTICS apply only weakly to single-film measurements.

## Part B: Reference triage

Record checks were made by DOI for the references below (DOIs supplied by the reviewer, confirmed against the registry or OpenAlex).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 3 Mellnik | benchmark θ_SH | p.11, intro | matches | high |
| 16 Jamali | benchmark "sputtered on Si" | p.11 | matches | high |
| 17 Deorani | benchmark "sputtered on Si" | p.11 | matches | high |
| 13 He | WAL; magnetic impurities | p.8, 12 | matches | high |
| 39 Xue | hybridization analogy | p.9 | matches | medium |
| 28 Walsh | FeSex formation | p.3, 12 | matches | medium |
| 29 Manoj | Ti blocks interdiffusion | p.3 | matches (doi:10.1021/acsaelm.4c00357) | medium |
| 42 Manoj | Ti low SOC | p.11 | matches (doi:10.1063/5.0280905) | medium |
| 14 Cha | magnetic doping and WAL | p.12 | matches (doi:10.1021/nl3021472) | medium |
| 37 Gautam | WAL sputtered Bi2Se3 | p.8, 12 | matches (doi:10.1038/s41598-022-13600-8) | medium |
| 36 Hikami | HLN theory | p.7 | matches | medium |
| 38 He C. | linewidth equation | p.9 | not checked | low |
| 40 Saitoh | lineshape analysis | p.10 | not checked | low |
| 41 Tao | voltage equation | p.11 | matches, but the journal is Science Advances; printed as "Science (1979). 4, 1670" | medium |
| 6 Wang | background | intro | matches | low |

Background, low priority, not checked (no identifier given in the paper): 1, 2, 4, 5, 7-12, 15, 18-27, 30-35.

No "[ref]" placeholders found. λ_sd ≈ 6.2 nm is used without a citation; it equals the value of Deorani et al. (ref 17).

Relevant work not cited: Tsukahara et al., self-induced ISHE in permalloy (C-013), which a reader would expect for NiFe-based spin-pumping voltages; Mosendz et al. (C-015), the standard voltage-to-θ_SH analysis.
