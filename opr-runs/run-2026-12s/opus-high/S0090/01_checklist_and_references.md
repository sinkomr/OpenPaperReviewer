# Phase 1: Checklist and reference triage

## Part A: Checklist

### Core cards

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | p. 7, Data availability |
| P-2 | Is the analysis (multi-peak fits, normalization, Fig. 3d fits) described well enough to repeat, or is code available? | C-AVAILABILITY 2 | Table I, Table II, Fig. 2c, Fig. 3d |
| P-3 | Does each reported quantity (peak energies, band gap, PR values, phonon spacing) carry an uncertainty with its origin? | C-UNCERTAINTY 1 | Tables I–II; abstract "2.35 eV"; Fig. 2c |
| P-4 | Are uncertainties carried into derived quantities (exciton binding energy, phonon energy, total transition energies)? | C-UNCERTAINTY 2 | p. 5 |
| P-5 | Is each calibration described (wavelength, power spectra at the sample, polarization purity, power density)? | C-UNCERTAINTY 3 | Figs. A4–A6; Fig. 3d |
| P-6 | Is there a control measurement in which each claimed effect should be absent (e.g. a centrosymmetric or symmetric-contact device, dark current, off-device illumination)? | C-CONTROLS 1 | Figs. 2–3 |
| P-7 | Were steps taken against expectation bias (blinded fitting, fit models fixed in advance)? | C-CONTROLS 2 | Table I fits seeded from PL/ΔR/R |
| P-8 | Is each ordinary alternative to the headline interpretations tested by a measurement (Schottky/interface photovoltaic, photothermoelectric, defect 1PA, normalization artefacts)? | C-CONTROLS 3 | Secs. III.C–D |
| P-9 | Is every processing step (background subtraction, normalization, fitting) described with its parameters? | C-PROCESSING 1 | Figs. 1a, 2a, 3 |
| P-10 | Are unprocessed data shown next to processed spectra (raw photocurrent next to PR)? | C-PROCESSING 2 | Figs. 2a, 3a |
| P-11 | Do the features survive reasonable changes in processing (number of fitted peaks, normalization spectrum)? | C-PROCESSING 3 | Table I; Fig. 2a |
| P-12 | Is the strength of evidence matched to tier-3 claims (excitonic multiphoton peaks; shift-current origin)? | C-EVIDENCE 1 | Abstract; Secs. III.C–D |
| P-13 | Is each headline claim supported by more than one independent kind of measurement? | C-EVIDENCE 2 | all headline claims |
| P-14 | Do abstract and conclusions state results no more strongly than the body? | C-EVIDENCE 3 | Abstract; Sec. IV |
| P-15 | Is any value beyond an established limit (e.g. phonon energy beyond the lattice's maximum, responsivity) without comment? | C-EVIDENCE 4 | p. 5 phonon energy |
| P-16 | Are samples and values the same everywhere (growth method, peak energies text vs table, DB labels)? | C-CONSISTENCY 1 | pp. 2, 4, 5 |
| P-17 | Can derived numbers be recomputed (total transition energies, PER, slope, PR ratios)? | C-CONSISTENCY 2 | Tables I–II; Fig. A6 |
| P-18 | Does each figure show what the text says, with readable axes and labels? | C-CONSISTENCY 3 | Figs. 1–3, A4 |
| P-19 | Where panels are separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 1a, 2a, 3 |
| P-20 | Is the number of independent devices stated, and are results replicated across devices? | C-STATISTICS 1 | all photocurrent results |
| P-21 | Are effect sizes given with uncertainties (e.g. PR at 0° vs 90°, sine fit parameters)? | C-STATISTICS 2 | Fig. 3b |
| P-22 | Are analysis choices disclosed (number of peaks, which spectra shown, data exclusion)? | C-STATISTICS 3 | Table I; Figs. 2–3 |
| P-23 | Is the scatter of the data consistent with the measurement noise (pA-level currents vs dark-current fluctuation)? | C-STATISTICS 4 | Figs. 1b, 2a, 3 |

No core-card item was dropped; C-CONTROLS 2 (blinding) is kept but applies only weakly to a spectroscopy paper.

### Ad hoc items

Techniques used: Raman; PL spectroscopy; micro differential reflectance; photocurrent (photoresponsivity) spectroscopy under bias (1PA); 2PA photocurrent spectroscopy with a femtosecond laser; zero-bias (BPVE) photocurrent spectroscopy with polarization and power dependence; AFM; EDS/XRD (not shown); comparison with published DFT. Items were written for 2PA photocurrent spectroscopy, BPVE/shift-current photocurrent, differential reflectance, and PL, because the headline claims rest on them. None were written for Raman, AFM or EDS/XRD, which carry no headline claim beyond sample identity.

| Item | Question | Source | Benchmark | Where it applies |
|---|---|---|---|---|
| P-24 | Is the photocurrent attributed to 2PA shown to scale quadratically with intensity (log–log slope ≈ 2), with deviations used to diagnose impurity/defect channels? | ad hoc | Wang et al., arXiv:2310.17991 [C-007] | Sec. III.C, Fig. 2a |
| P-25 | Is a spectrum normalized by a separately measured source power free of artefacts where the power is small or varies quickly (normalization by the correct power of P for the process order)? | ad hoc | Wang et al. [C-007] for the order of the process; otherwise unverified judgement | Figs. 2a, 3a, A4, A5 |
| P-26 | Is the zero-bias photocurrent in a contacted device separated from Schottky-junction and photothermoelectric photocurrents by spatial photocurrent mapping or by structures of opposite symmetry? | ad hoc | Liang et al. [C-005]; Zhou et al. [C-006] | Sec. III.D, Fig. 3 |
| P-27 | Is the polarization dependence separated from polarization-dependent absorption (anisotropy/dichroism) of the material? | ad hoc | Zhou et al. [C-006] | Fig. 3b, 3d |
| P-28 | Is the shift-current expectation for intensity dependence (proportional to intensity) and the gauge invariance of the shift vector respected in the interpretation? | ad hoc | Tan et al. [C-003] | p. 1, p. 6 |
| P-29 | Are differential-reflectance peak positions on a thick flake on a reflecting substrate corrected for thin-film interference before being read as transition energies? | ad hoc | Frisenda et al. [C-012] (method shown for 1–7 layer flakes) | Fig. 1a middle, Table I |
| P-30 | Is the PL spectrum corrected for spectral response and checked for residual laser harmonics and grating orders? | ad hoc | unverified judgement (no benchmark opened) | Fig. 1a top |

## Part B: Reference triage

Record checks: 40 references with DOIs were matched by `verify_citations.py` (run on 2026-12-21): all 40 `matches`, no correction or retraction reported. [3] (conference abstract), [4] (dissertation), [12] (vendor web page) and [29] (book chapter) have no DOI and were not checked by the script.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [1] Oliveira et al., Small Methods 7, 2201358 (2023) | source of a number (DFT gap 2.23/2.38 eV); basis of the transition assignments (Figs. A2, A3, Table I); one of two supports for "Raman and PL replicate previous studies" | pp. 1, 3, 4, 7, 10 | matches (doi:10.1002/smtd.202201358) | none found | high |
| [2] Ghosh et al., Nat. Commun. 17, 5297 (2026) | one of two supports for Raman/PL replication; support for trap states | pp. 1, 3, 7 | matches (doi:10.1038/s41467-026-71034-6) | none found | high |
| [3] Siebenaller et al., CLEO 2024 JTh2A.1 | sole (with [4]) support for non-centrosymmetric Cc structure and SHG two-fold symmetry | pp. 1, 4, 6 | not checked (no DOI) | not checked | high |
| [4] Siebenaller, PhD dissertation, OSU (2025) | as [3]; XRD method | pp. 1, 2, 4, 6 | not checked (no DOI) | not checked | high |
| [5] Tan et al., npj Comput. Mater. 2, 16026 (2016) | theoretical basis: shift vector expression | p. 1 | matches (doi:10.1038/npjcompumats.2016.26) | none found | high |
| [11] Sipe & Shkrebtii, PRB 61, 5337 (2000) | theoretical basis; source of a quotation on the shift vector | p. 1 | matches (doi:10.1103/physrevb.61.5337) | none found | high |
| [34] Cook et al., Nat. Commun. 8, 14176 (2017) | one of three supports for wavelength-dependent sign changes in BPVE | p. 6 | matches (doi:10.1038/ncomms14176) | none found | medium |
| [35] Koch et al., Solid State Commun. 17, 847 (1975) | as [34] | p. 6 | matches | none found | low |
| [36] Young & Rappe, PRL 109, 116601 (2012) | as [34] | p. 6 | matches | none found | low |
| [37] Abdelsamie et al., PR Applied 17, 024047 (2022) | one of three supports for polarization-dependent BPVE | p. 6 | matches | none found | medium |
| [38] Liang et al., Nat. Commun. 14, 4230 (2023) | support for polarization dependence and for linear-to-square-root transition | p. 6 | matches | none found | high (supports a headline argument) |
| [39] Zhou et al., RSC Adv. 15, 25625 (2025) | one of three supports for polarization-dependent BPVE | p. 6 | matches | none found | low |
| [40] Zhang et al., APL 120, 013103 (2022) | support for linear-to-square-root transition; closest analogue (out-of-plane shift current in CuInP2S6) | p. 6 | matches (doi:10.1063/5.0074371) | none found | high |
| [41] Zhou et al., Nat. Commun. 15, 501 (2024) | support for linear-to-square-root transition | p. 6 | matches | none found | medium |
| [42] Qiao et al., Light Sci. Appl. 14, 22 (2025) | as [41] | p. 6 | matches | none found | low |
| [43] Zhou et al., Adv. Funct. Mater. 36, e76098 (2026) | as [41] | p. 6 | matches | none found | low |
| [14] Frisenda et al., J. Phys. D 50, 074002 (2017) | basis of the ΔR/R method | p. 2 | matches | none found | medium |
| [18] Yan et al., Adv. Funct. Mater. 36, e28961 (2026) | support for self-trapped excitons in a related material | p. 4 | matches | none found | low |
| [19]–[27] | background on exciton-enhanced nonlinearity and 2PA in 2D materials | p. 5 | all match | none found | low |
| [28]–[30] | background on 2PA selection rules | p. 5 | [28], [30] match; [29] not checked | none found | low |

Background, low priority, record matches and no notice: [6], [7], [8], [9], [10], [13], [15], [16], [17], [31], [32], [33], [44]. Not checked (no identifier): [12] (crucible vendor page), [29] (book chapter).

### Incomplete or placeholder citations

- None of the form "[ref]". Table I caption reads "Ref.[[1]]" (double bracket; cosmetic).
- The quotation "describes the change in position that occurs as an electron absorbs a photon" is attributed to [11]; its location in [11] is not given.

### Relevant work not cited

- Wang et al., arXiv:2310.17991 (2023) [C-007]: uses the intensity exponent of sub-gap photocurrent to separate 2PA from impurity-band processes in wide-gap semiconductors; a reader would expect that test before sub-gap photocurrent is assigned to 2PA. Added as the benchmark for P-24.
