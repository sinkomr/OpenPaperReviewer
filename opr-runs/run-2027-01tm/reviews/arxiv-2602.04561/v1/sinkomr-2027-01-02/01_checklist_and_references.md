# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: trion PL as a compressibility sensor; RMCD magnetometry; dual-gate control of n and D; Středa analysis of field-dependent PL features; exact diagonalization (ED). Ad hoc items are written for the PL/Středa sensing, RMCD and ED. All core cards apply.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, code and supplementary material available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities (n_moiré, Tc, slopes) carry uncertainties, and is the n, D calibration described? | C-UNCERTAINTY | pp. 7, 10–12 |
| P-3 | Is there a control in which the claimed signature should be absent (compressible filling)? | C-CONTROLS | Fig. 2(d), Fig. 4(a) |
| P-4 | Are alternatives (compressible ferromagnet, CDW, disorder) tested by measurement? | C-CONTROLS | pp. 8–13 |
| P-5 | Are processing steps (ΔRMCD, integration, position extraction) described? | C-PROCESSING | Figs. 1–4 |
| P-6 | Is the evidence for tier-3 claims strong enough, with independent lines? | C-EVIDENCE | abstract, conclusion |
| P-7 | Are samples, values and marker positions consistent between sections and figures? | C-CONSISTENCY | Figs. 1–4 |
| P-8 | Do the figures show what the text says? | C-CONSISTENCY | Figs. 1, 3, 4 |
| P-9 | How many devices, spots and repeats support each result? | C-STATISTICS | p. 10 |
| P-10 | Is the incompressible feature at ν = −1/3 visible in PL (intensity drop and energy shift) at zero field? | ad hoc; benchmark: Cai et al., Nature 622, 63 (2023), doi:10.1038/s41586-023-06289-w | Fig. 1(c),(d) |
| P-11 | Is the feature's position tracked against B, with fitted slope, uncertainty and comparison with C = 1/3? | ad hoc; same benchmark | Fig. 4(a) |
| P-12 | Do hysteresis and remanence locate ferromagnetism at ν = −1/3 as distinct from neighbouring fillings? | ad hoc; benchmark: Cai et al. (same) | Fig. 2 |
| P-13 | Does the ED cluster accommodate CDW momenta, and is CDW order tested with a suitable diagnostic? | ad hoc; benchmark: Reddy et al., Phys. Rev. B 108, 085117 (2023), doi:10.1103/PhysRevB.108.085117 | Fig. 4(b)–(d) |
| P-14 | Is the effect of band mixing on the ν = −1/3 state tested? | ad hoc; benchmark: He, Simon, Parameswaran, arXiv:2505.06354 | pp. 12–13 |

## Part B: Reference triage

Record check by `verify_citations.py` on DOIs or arXiv ids (the paper prints few identifiers; DOIs were supplied by the reviewer and matched on first author, year and title).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [19] Cai 2023 | prior FQAH and ferromagnetism; comparison | pp. 3, 4, 7–11 | matches | none | high |
| [20] Park 2023 | prior FQAH; Tc comparison | pp. 3, 4, 8, 10, 11 | matches | none | medium |
| [21] Xu 2023 | prior FQAH; Tc comparison | pp. 3, 4, 8, 10, 11 | matches | none | medium |
| [25] An 2025 | earlier reports lacking −1/3 signal | p. 7 | matches (doi:10.1038/s41467-025-59691-5) | none | medium |
| [31] Xu 2025 | resistance anomalies near −1/3 | p. 4 | matches | none | medium |
| [32] Park 2025 | resistance anomalies near −1/3 | p. 4 | matches | none | medium |
| [33] He 2025 | band mixing, CDW competition, particle-hole asymmetry | pp. 4, 10, 13 | matches | none | high |
| [34] Reddy 2023 | CDW competition; spectral flow | pp. 4, 13 | matches | none | high |
| [41] Anderson 2023 | trion sensing; comparison | pp. 7, 9, 10 | matches | none | medium |
| [42] Wang 2024 | spectral flow, particle-hole asymmetry | pp. 10, 13 | matches | none | medium |
| [49] Wen & Niu 1990 | torus degeneracy | p. 13 | matches | none | low |
| [50] Liu 2025 | homogeneity of FCI ground state | p. 13 | matches | none | high |
| [28], [30] | FQAH in rhombohedral graphene | p. 3 | matches | none | low |

Background, low priority: [1]–[18], [22]–[24], [26], [27], [29], [35]–[40], [43]–[48]. Records checked for [1]–[7], [9], [12]–[14], [22]: all match; [7] carries an erratum (doi:10.1038/nature10186), and no claim depends on it. The others were not checked.

Incomplete citations: none found. [30] has no volume or page; [33] prints "MoTe" for "MoTe2" in the title.

Relevant uncited work: none named.
