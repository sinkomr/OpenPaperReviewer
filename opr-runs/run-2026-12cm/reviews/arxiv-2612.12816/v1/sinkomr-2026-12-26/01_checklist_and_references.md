# Checklist and reference triage

## Part A: Checklist

Techniques: synthesis, XRD, SEM/TEM/EDX, XPS, FTIR, Raman, UV–Vis/Tauc, CW open-aperture Z-scan and optical limiting, DFT. Ad hoc items were written for CW Z-scan, XRD, and DFT.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, code and supplementary material available? | C-AVAILABILITY | Tauc plots, data statement |
| P-2 | Do measured and derived quantities carry meaningful uncertainties and calibration? | C-UNCERTAINTY | Tables 1, 2 |
| P-3 | Are the necessary controls and nulls run? | C-CONTROLS | Z-scan |
| P-4 | Are processing and fitting steps stated, and do the fits reproduce the data? | C-PROCESSING | Fig. 13, Table 2 |
| P-5 | Is each claim's evidence in proportion to it? | C-EVIDENCE | all |
| P-6 | Do text, tables, figures and equations agree? | C-CONSISTENCY | all |
| P-7 | Are replicates and sample sizes reported? | C-STATISTICS | all |
| P-8 | Does the fitted open-aperture model follow from the stated beam and absorber (Gaussian radial average, effective length, validity of any linearization)? Benchmark: the open-aperture formulae in He et al. [C-001] | ad hoc | Eq. (11) |
| P-9 | For CW excitation of a dispersion, are thermal lensing and thermally induced contributions separated from electronic nonlinear absorption? Benchmark: thermo-optical contribution to βth discussed by Palpant et al. [C-002] | ad hoc | Sec. 3.6 |
| P-10 | Are phase identification and lattice changes supported by every reflection, including unexplained ones? (unverified judgement) | ad hoc | XRD |
| P-11 | Does the DFT setup state Nd 4f, spin and U treatment, and is it consistent across panels? Benchmark: Wu et al. GGA+U study of Nd:ZnO [C-004] | ad hoc | Sec. 2.8, Fig. 14 |

No core card was dropped.

## Part B: Reference triage

Record check by `verify_citations.py` on all references with a DOI (73 of 87 matched in the batch run; refs 13 and 77, lost to page breaks in parsing, matched in a second run; the Grimme record, ref 45 in the paper, matched). Refs 41, 47, 48, 49, 50, 71, 72, 73, 74, 82, 87 have no identifier and are "not checked". No notices were reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 40 | support for ESA mechanism, earlier SnO2–rGO Z-scan | Sec. 2.6, 3.6.3 | matches | high |
| 47, 48 | sole support for graphitic-carbon assignment of 44.5° peak | Sec. 3.1 | not checked | high |
| 66 | Raman defect modes; Nd:ZnO electronic structure | Sec. 3.4 | matches | medium |
| 87 | source near the DFT gap of ZnO–rGO | Sec. 3.6.3 | not checked | medium |
| 15 | ESA-mediated RSA in rare-earth-doped ZnO | Intro | matches | medium |
| 77 | mechanism of optimal response | Sec. 3.6.2 | matches | medium |
| 84 | SA from ground-state bleaching | Sec. 3.6.2 | matches | medium |
| 6 | TPA in ZnO | Intro | matches | medium |
| 16 | "intrinsic NLO responses are typically weak" | Intro | matches | low |
| 41 | cited for VASP (title is Perdew–Zunger self-interaction correction) | Sec. 2.8 | not checked | low |

All other references are background or method citations, low priority; records with a DOI match.

Incomplete citations: refs 47, 48, 49, 50, 71, 72, 73, 74, 87 lack a DOI; no placeholders in the text.

Uncited work a reader would expect: none is asserted. The optical-limiting section names "benchmark optical limiters" without citing any.
