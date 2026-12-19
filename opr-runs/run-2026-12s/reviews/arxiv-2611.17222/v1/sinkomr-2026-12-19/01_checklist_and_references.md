# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (1) time-resolved polarization rotation (balanced-detection Faraday/Kerr-type polarimetry) of 800 nm probe pulses in a driven crystal, with helicity half-difference and probe-angle averaging; (2) magneto-optic detection of a transient stray field with a diamagnetic GaP crystal; (3) finite-element (Maxwell) calibration of that detector for an assumed source; (4) generation and characterization of a circularly polarized mid-infrared pump. Ad hoc items below were written for techniques (2) and (3), which carry the headline null result, and for (1), which carries the comparison with earlier work. The generation of the pump (4) is covered by the controls and processing items.

Core cards (all seven in `references/checklists/INDEX.md` apply; none dropped):

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind Figs. 3-5 available, and where? | C-AVAILABILITY 1 | Data Availability, p. 13 |
| P-2 | Is the analysis described well enough to repeat, in particular the finite-element calibration and the helicity and probe-angle averaging? | C-AVAILABILITY 2 | S3, S5, S8 |
| P-3 | Does each headline quantity (3 urad, 0.3 T, 4 microT, 1 microT / 10 nrad, "< 1 mT") have an uncertainty and a stated way of obtaining it? | C-UNCERTAINTY 1 | p. 5-9 |
| P-4 | Are the uncertainties of the detector calibration, of the geometry (gap, thickness, profile, depth) and of the simulation carried into the bound on M? | C-UNCERTAINTY 2 | p. 8-9, S8 |
| P-5 | Is the calibration of each instrument described: Verdet constants of SiC and GaP, the GaP sensitivity, the pump circularity? | C-UNCERTAINTY 3 | S2, S4, S7 |
| P-6 | Is there a control in which the effect should be absent and is it shown (linear pump, bare GaP, positive control with a known field in the real stack)? | C-CONTROLS 1 | S6.2, S7 |
| P-7 | Were measurement order, helicity interleaving or analysis choices fixed beforehand (randomization, blinding)? | C-CONTROLS 2 | S3, S5 |
| P-8 | Is every ordinary alternative to the interpretations tested by a measurement: chi(3) four-wave mixing, residual linear polarization, a magnetization too small or too short-lived or too localized to be seen? | C-CONTROLS 3 | p. 2, 5, 7-9 |
| P-9 | Is every step from the raw balanced-detector signal to Figs. 3b, 4b and 5c described? | C-PROCESSING 1 | S3, S5 |
| P-10 | Are the unprocessed traces for the headline null result shown or available? | C-PROCESSING 2 | Fig. 4b, S5.1 |
| P-11 | Does the bound survive reasonable changes in the processing and modelling choices? | C-PROCESSING 3 | S8 |
| P-12 | Is the evidence for each tier-3 or tier-2 headline claim in proportion to it, notably the title's generalization to "insulators"? | C-EVIDENCE 1 | p. 1, 9 |
| P-13 | Does more than one independent line of evidence support each headline claim? | C-EVIDENCE 2 | p. 1-9 |
| P-14 | Does each conclusion in the abstract and the last section correspond to a result in the body, stated no more strongly? | C-EVIDENCE 3 | p. 1, 9 |
| P-15 | Does any quoted value lie beyond an established limit, notably the 0.3 T equivalent field and the theoretical magnetization expected? | C-EVIDENCE 4 | p. 5-9 |
| P-16 | Are the same samples, fluences, fields and numbers given everywhere (abstract "5 MV/cm" against 10 and 40 mJ/cm2; ~60 um GaP against the 50 um wedge; Fig. 3b against S5.1 and S9.1)? | C-CONSISTENCY 1 | whole paper |
| P-17 | Can derived numbers be recomputed: 0.3 T, 4 microT, 10 nrad per microT, the shot-noise limit, the stray field for an assumed M? | C-CONSISTENCY 2 | p. 5-9, S3, S7, S8 |
| P-18 | Do the figures show what the text says (log scales, axes, calibration conversions, the plotted "expected signal")? | C-CONSISTENCY 3 | Figs. 3-5, S8, S9 |
| P-19 | Where panels are presented as separate measurements, do they show different data (Fig. 3b against S5.1c)? | C-CONSISTENCY 4 | Fig. 3b, S5.1 |
| P-20 | Is the number of independent samples, stacks and positions stated? | C-STATISTICS 1 | S6 |
| P-21 | Is the bound expressed with a stated confidence level, not only as a band? | C-STATISTICS 2 | p. 7-9 |
| P-22 | Are the analysis choices disclosed (which traces, how many scans, selection of the stack with 35 um)? | C-STATISTICS 3 | S3.2, S6.2 |
| P-23 | Does the scatter of the points fit the stated noise (Figs. 3b, 4b, S9.1)? | C-STATISTICS 4 | Figs. 3b, 4b, S9.1 |

Ad hoc items (benchmarks are sources the review opens in Phase 4; each goes through Phase 7):

| Item | Question | Technique | Benchmark |
|---|---|---|---|
| P-24 | Has the GaP detector, as used for the null result, been shown to respond to a transient field of the size and geometry of the expected signal (a positive control in the same stack, or a published demonstration at the same field level)? | GaP magneto-optic detection | De Vecchi et al., Nat. Photonics 19, 601 (2025) (arXiv:2408.05153) |
| P-25 | Is the pump-to-detector isolation (leakage of the pump through the sample) demonstrated, with the control data shown? | GaP magneto-optic detection | De Vecchi et al. (as P-24) |
| P-26 | Is the detector-to-source distance and the detector thickness at the position of the measurement documented, and is the signal's dependence on them shown? | finite-element calibration | De Vecchi et al. (as P-24) |
| P-27 | Does the simulated magnetization amplitude to be bounded correspond to the amplitude expected from theory for this mode (stated in the same units), so that the bound can test the theory? | finite-element calibration; comparison with theory | Juraschek and Spaldin, Phys. Rev. Mater. 3, 064405 (2019) (arXiv:1812.05379) |
| P-28 | Is the magnitude of the non-magnetic (chi(3)) polarization rotation in the same material estimated, so that the in-sample rotation can be attributed? | polarization rotation | Sellati, Fiore and Benfatto (arXiv:2605.27127) |

Items judged against the paper by Phase 3 and 5; a paper that does not address an item has not thereby failed.

## Part B: Reference triage

Record checks were made with `verify_citations.py` (Crossref and arXiv records, first author, year and title) on 20 references with identifiers; those without an identifier in the list were looked up by their bibliographic text in Crossref. All records exist as cited. No correction or retraction notice was reported for any of them.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 4 Basini et al., Nature 628, 534 (2024) | The earlier SrTiO3 experiment whose reading ("as done in Ref. 4") the paper tests; source of the "four orders of magnitude" statement | p. 2, 5, 6 | matches | none | high |
| 11 Juraschek and Spaldin, Phys. Rev. Mater. 3, 064405 (2019) | Source of the key number "~10^-4 microB" and the theoretical expectation that the bound is said to validate | p. 2, 9 | matches | none | high |
| 16 Sellati, Fiore, Benfatto, arXiv:2605.27127 | Theoretical basis of the chi(3) "light-induced Faraday effect" alternative, with 14, 15, 17 | p. 2, S1 | matches | none | high |
| 14 Merlin, PNAS Nexus 4, pgaf002 (2025) | Theoretical basis: effective (non-Maxwellian) fields, with 15 | p. 2, S1 | matches | none | high |
| 19 De Vecchi et al., Nat. Photonics 19, 601 (2025) (also S Ref. 6) | Basis of the GaP stray-field method; demonstration of 1 ps resolution | p. 3, 7, S7 | matches | none | high |
| 15 Merlin, Phys. Rev. B 110, 094312 (2024) | Theoretical basis with 14 | p. 2, S1 | matches (title not in reference text) | none | medium |
| 18 Fava et al., Nature 632, 75 (2024) | Earlier use of stray-field detection with a Faraday sensor | p. 3, 7 | matches | none | medium |
| 5 Biggs et al., Sci. Adv. 12, eaec8970 (2026) | Cited for residual linearly polarized pump components and as a "similar study" | p. 2, 6 | matches | none | medium |
| 21 Cheng, Son, Sheldon, Nat. Photonics 14, 365 (2020) | Cited for treating a driven state as an externally applied field | p. 6 | matches | none | medium |
| 20 Tong et al., Physica B 537, 194 (2018) | Cited for agreement of the measured reflectivity with the literature | p. 4 | matches | none | medium |
| 1, 2, 3, 6, 7, 8, 9, 10, 12, 13, 17 | Background (earlier experiments, theory, textbook Boyd) | p. 2-3 | matches for 1, 2, 3, 6, 7, 8, 9, 10, 12, 13; Boyd (17) is a book without identifier, not checked | none | low |
| S1-S3 (= 16, 14, 15), S6 (= 19), S8 (= 18) | Supplementary reference list duplicates main-text references | S1, S7 | as above | none | as above |
| S4, S5, S7 Goa et al. 2003; Koblischka and Wijngaarden 1995; Riordan and Zhang 2000 | Background on magneto-optical imaging and detection | S7 | not checked (no identifier) | not checked | low |

Reading list for Phase 4 (high priority, and the main outside support for the headline claims): Refs 4, 11, 16, 14, 19.

Incomplete or placeholder citations in the text: "Eq. XX" in S9 (p. 32) refers to no numbered equation. In S7 (p. 28), "GaP detectors prepared as detailed in Supplementary Section S2" points to a section about SiC. The main text cites "Refs. 2,5,21" for treating phonons as an applied field, and Ref. 19 as the published version of the same work as S-Ref. 6. Ref. 19 in the main list has no volume or pages ("1-6 (2025) doi:..."), while S-Ref. 6 gives 19, 601-606.

Relevant work not cited that a reader would expect: none that I can name with a specific source and reason, beyond the point (P-24) that the positive control for the detector sensitivity at the microtesla level is not reported anywhere.
