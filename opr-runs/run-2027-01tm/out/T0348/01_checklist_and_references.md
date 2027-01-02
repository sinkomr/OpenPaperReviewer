# Phase 1: Checklist and reference triage

## A. Checklist

Ad hoc items were written for Raman, Hall transport and magnetometry (the techniques behind the headline and main quantitative claims).

| Id | Question | Source | Applies |
|---|---|---|---|
| P-1 | Data and analysis detail available? | C-AVAILABILITY | whole paper |
| P-2 | Same samples and values everywhere? | C-CONSISTENCY | Figs. 5-6, Table 1, text |
| P-3 | Quoted numbers recomputable from the figures? | C-CONSISTENCY | Hall, Curie-Weiss |
| P-4 | Figures labelled and matching the text? | C-CONSISTENCY | Figs. 8, 11 |
| P-5 | Controls: field independence of paramagnetic chi; non-magnetic or reference spectra | C-CONTROLS | Figs. 4, 11 |
| P-6 | Ordinary alternatives tested by measurement? | C-CONTROLS | defects, Raman, Tc |
| P-7 | Conclusions no stronger than results? | C-EVIDENCE | abstract, conclusion |
| P-8 | Values beyond established limits or best reports? | C-EVIDENCE | record Tc, mu_eff, permalloy |
| P-9 | Processing described (symmetrization, normalization, fit ranges)? | C-PROCESSING | Hall, M(H), fits |
| P-10 | Number of samples per result stated? | C-STATISTICS | all |
| P-11 | Uncertainties stated and carried through? | C-UNCERTAINTY | Tc, n, C, Hc |
| P-12 | Calibration: remanent field of the magnet, mass, geometry | C-UNCERTAINTY | 5 mT data, Hc |
| P-13 | Raman: laser power low enough or power series, to exclude Te/oxide formation? | ad hoc: Manjón et al., J. Mater. Chem. C 9, 6277 (2021) [C-004] | Figs. 2, 4 |
| P-14 | Hall: ordinary and anomalous terms separated before extracting carrier density? | ad hoc: Nagaosa et al., Rev. Mod. Phys. 82, 1539 (2010) [C-011] | p. 5 |
| P-15 | Curie-Weiss: fit window in the paramagnetic regime, chi0, moment against spin-only value? | ad hoc: Mugiraneza and Hallas tutorial [C-012] | Fig. 11 |
| P-16 | Magnetometry: composition measured on the crystals used for magnetic claims? | ad hoc: Liu et al., Phys. Rev. X 11, 021033 (2021) [C-001] | all |

Dropped: protection against expectation (C-CONTROLS 2) and the image-duplication item (C-CONSISTENCY 4, no images of that kind; Fig. 2 and Fig. 4a curve 1 are visibly the same spectrum replotted).

## B. Reference triage

Record check by verify_citations.py.

| Ref | Role | Record | Priority |
|---|---|---|---|
| [12] Liu, PRX 11, 021033 | defect origin of FM; saturation moment | matches | high |
| [14] Wimmer, Adv. Mater. 33, 2102935 | 50 K film record; moment | matches | high |
| [6]/[10] Yan, PRB 100, 104409 | AFM in Sb end member; n-p crossover | matches | medium |
| [18] Sahoo, Mater. Today Phys. 38, 101265 | 58 K | matches | medium |
| [15] Ge, arXiv:2101.07892 | FM confirmation | matches (reference gives no checkable year) | low |
| [23] Maksimov, JETP Lett. 118, 357 | MnSb2Te4 Raman | not checked | medium |
| [22] Abdullayev, JETP Lett. 115, 749 | mode theory | not checked | medium |
| [19] Amiraslanov, PRB 106, 184108 | DFPT method | matches | low |

Background, low priority: [1]-[5], [9], [11], [13], [17], [21] (records match where looked up); [7], [8], [16], [20] not checked (no verified identifier); [24] duplicates [12].

Incomplete or placeholder citations: [24] repeats [12]; [10] repeats [6]. The text attributes the DFPT method to [19], which reports on MnBi2Te4·n(Bi2Te3) (arXiv:2207.09825).

Relevant work not cited: Li et al., "Spin glass state in layered compound MnSb2Te4", arXiv:2104.00898 (reports ZFC/FC splitting at 10 mT and antisite disorder in MnSb2Te4) [C-006]; Manjón et al. on tellurium bands in telluride Raman spectra [C-004].
