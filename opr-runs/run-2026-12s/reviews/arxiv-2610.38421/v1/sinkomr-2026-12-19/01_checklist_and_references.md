# Phase 1: Checklist and reference triage

Standard review, no user concerns. Citation ids (C-0nn) refer to `citations.json`; all were opened in this run unless marked unverified.

## Part A: Checklist

Techniques the paper uses that matter for its headline: (1) scanning Josephson tunneling microscopy (SJTM) in the dynamical-Coulomb-blockade (DCB) regime with a Pb-coated tip; (2) inference of the pairing symmetry from the spatial pattern of the Josephson signal, using point-group symmetry and a classification of irreducible pairing states; (3) a Wannier/tight-binding model calculation of Ic(r). Ad hoc items were written for all three. The paper also uses MBE growth, constant-current STM topography, STS and QPI; no ad hoc items were written for these (they are routine and not the headline).

### Core-card items

| Item | Question | Source | Applies in the paper |
|---|---|---|---|
| P-1 | Are the data behind the main results available and is it said where? | C-AVAILABILITY 1 | Data statement, p. 16 |
| P-2 | Is the analysis code available, or the analysis described well enough to repeat? | C-AVAILABILITY 2 | FFT, background subtraction, model (pp. 18-21, 24, 42) |
| P-3 | Does each reported quantity carry an uncertainty, and how was it obtained? | C-UNCERTAINTY 1 | gJ values, Tc, gaps, x, xi |
| P-4 | Are uncertainties carried through to derived quantities (including model assumptions)? | C-UNCERTAINTY 2 | Model Ic(r) maps, Tc, x |
| P-5 | Is the calibration of each instrument described (temperature, bias/energy scale, lock-in, tip gap)? | C-UNCERTAINTY 3 | Methods p. 17; tip gap p. 22 |
| P-6 | Is there a comparison in which the effect should be absent, and is it absent there? | C-CONTROLS 1 | Fig. 5 (Pb/Si(111), bulk Fe(Te,Se)); Fig. S17 |
| P-7 | Were steps taken to stop expectations shaping the data (selection of maps and tips, fixed analysis)? | C-CONTROLS 2 | Selection of the shown maps and line cuts |
| P-8 | For each headline interpretation, is every ordinary alternative tested by a measurement, not only argued? | C-CONTROLS 3 | Pp. 3-8, S4, S6, S7, S17 |
| P-9 | Is each step from raw data to plotted/quoted result described (background subtraction, FFT, normalisation)? | C-PROCESSING 1 | S11, S18; Figs. 2D, 3D |
| P-10 | Is unprocessed data shown next to the processed version for headline results? | C-PROCESSING 2 | Fig. 2B, S18A show raw spectra; maps not |
| P-11 | Do the headline features survive reasonable changes in processing parameters? | C-PROCESSING 3 | g0 choice (S18), pixel size |
| P-12 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | H3-H5, H8 |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Josephson maps + STS gap + model |
| P-14 | Does each conclusion in the abstract and final section correspond to a result in the body, stated no more strongly? | C-EVIDENCE 3 | Title, abstract, p. 2, p. 10 |
| P-15 | Does any value lie beyond limits set by established theory or far beyond others' values? | C-EVIDENCE 4 | Modulation depth (≈ 100 %), gJ magnitudes |
| P-16 | Are the same samples and values stated identically everywhere? | C-CONSISTENCY 1 | Temperatures, setpoints, sample list |
| P-17 | Can quoted numbers be recomputed from the values given? | C-CONSISTENCY 2 | Lattice constants, 0.14 nm, 0.19 nm, pixel pitch |
| P-18 | Does each figure show what the text says, with usable axes and scales? | C-CONSISTENCY 3 | Figs. 1-5, S1-S18 |
| P-19 | Do separate measurements show different data? | C-CONSISTENCY 4 | Figs. 1G / S4B / 3B / S6B / S7B |
| P-20 | Is the number of independent samples stated, and what counts as one? | C-STATISTICS 1 | Films, tips, areas |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Zero-line depth, FFT peak heights |
| P-22 | Are choices that affect the result (which data to show) disclosed or fixed in advance? | C-STATISTICS 3 | Representative maps |
| P-23 | Is the scatter what the stated measurement should give? | C-STATISTICS 4 | Fig. 2D maxima, S8E, S11F |

Core-card items dropped: none.

### Ad hoc items

| Item | Question | Technique | Benchmark source |
|---|---|---|---|
| P-24 | Is the Josephson signal compared at (or normalised to) a fixed normal-state conductance or resistance, so that position-dependent junction conductance does not enter gJ? | SJTM | C-008 (superfluid density taken as ∝ (Ic·RN)²); C-011 (Ic ∝ GN, P(E) independent of GN) |
| P-25 | Is the regime identified and is gJ ∝ Ic² justified for this junction and environment (tunnel regime, P(E) description, temperature relative to EJ)? | SJTM | C-011, C-008 |
| P-26 | Is the tip characterised (gap, s-wave character) and is the pattern reproduced with more than one tip? | SJTM | C-001 (the s-wave tip assumption of the theory); C-013 (Nb tip gap ≈ 0.9 meV in a related SJTM study) |
| P-27 | Do positive and negative control samples, measured with the same type of tip, give the expected patterns, at comparable size and statistics? | SJTM | C-001 (Bi2Sr2CaCu2O8+x prediction); C-008 (bulk Fe(Te,Se)) |
| P-28 | Is the observable phase-sensitive, and what extra assumptions turn |Ic|² maps into a statement about the sign of the order parameter? | Phase-sensitive inference | C-001 ("Current JSTM technology can only measure |Ic(r)|"); C-002 (phase sensitivity in DCB regime needs a second channel) |
| P-29 | Is the classification of competing pairing states done for the symmetry that the film actually has (substrate present), and are triplet and other irreducible representations handled? | Symmetry analysis | C-005 (M-point classification, free-standing FeSe plane); C-009 (the same group's report of broken glide-mirror symmetry) |
| P-30 | Is conflicting experimental literature on the same material discussed? | Interpretation | C-003 (plain s-wave); C-012 (d-wave) |
| P-31 | Are the model inputs (tight-binding parameters, orbital radius or Zeff, tip height, gaps) from verifiable sources, and is the sensitivity of the pattern to them shown? | Model | C-007 (rescaled tight-binding model); C-001 |
| P-32 | Does the model comparison discriminate between competing states (a quantitative measure), or reproduce a pattern fixed by symmetry alone? | Model | C-001 (results "independent of ... the details of the sample's Wannier function") |

## Part B: Reference triage

Record check: the first run of the method's record lookup (`verify_citations.py`) covered the 32 references for which an arXiv identifier could be found by title search in this run (the paper itself prints no identifiers): 17 returned "matches"; 15 returned "mismatch" for the year only (the preprint year differs from the journal year printed in the paper: refs 12, 19, 20, 25, 28, 31, 32, 35, 38, 39, 41, 51, 53, 54, 55), which is not a substantive mismatch. No notices were found on those records. The other references were not checked (no identifier; an arXiv title search returned a different work for refs 5, 8, 9, 23, 36, 58, and no match for 1-4, 6, 7, 11, 13, 21, 22, 24, 26, 29, 30, 33, 34, 40, 42, 46, 50, 56, 59, 61).

### References with a role beyond background

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 44 Choubey & Hirschfeld 2024 | Theoretical basis of Eq. 1, symmetry argument, and of the Bi2Sr2CaCu2O8+x prediction | pp. 8-9, 17, 20, 23 | matches (arXiv:2406.09878) | none found | high |
| 48 Eugenio & Vafek 2018 | Basis of the irreducible-representation classification | pp. 8, 17, 19-20 | matches | none found | high |
| 51 Zhang et al. 2016 | Support for "no mixing of the two Fermi pockets", small interband SOC | p. 8, 19 | matches in all but year (preprint 2015) | none found | high |
| 18 Agterberg et al. 2017 | Nodeless d-wave resilient when SOC < gap | p. 8 | matches | none found | high |
| 37 Cho et al. 2019 | gJ, Im ∝ Ic²; bulk Fe(Te,Se) comparison; "inhomogeneous superfluid" | pp. 3-4, 10, 22-23 | matches | none found | high |
| 32 Karan et al. 2022 | Interference survives in DCB regime; rudimentary phase sensitivity | p. 2 | matches in all but year | none found | high |
| 55 Huang et al. 2016 | Source of the five-orbital tight-binding model | p. 20 | matches in all but year | none found | high |
| 14 Fan et al. 2015 | Counter-evidence (plain s-wave) in the same material; cited only as part of (10-19) | p. 2 | matches | none found | high |
| 39 Wei et al. 2025 (CPL) | Coherence length 1.7 nm; same group's earlier intra-unit-cell modulation work | pp. 4, 6, 8 | matches in all but year | none found | high |
| 56 Clementi & Raimondi 1963 | Source of Zeff = 3.7 | p. 20 | matches (Crossref lookup of doi:10.1063/1.1733573 in Phase 3: record only; source not opened) | none found | high (a number the model uses); unverified |
| 34 Li et al. 2015 | Source of Te content x ≈ 0.3 from layer thickness | p. 3 | matches (Crossref lookup of doi:10.1103/PhysRevB.91.220503 in Phase 3: record only; source not opened) | none found | medium; unverified |
| 31 Jäck et al. 2016 | Ic in the DCB regime; Ic ∝ GN | pp. 2-3, 21 | matches in all but year | none found | medium |
| 10 Ge et al. 2019 | d-wave evidence cited in (10-19) | p. 2 | matches | none found | medium |
| 26 Naaman et al. 2001 | Fluctuation-dominated Josephson tunneling in STM; hallmarks Im, gJ | pp. 2-3 | not checked | not checked | medium |
| 60, 59, 61 Kouznetsov 1997; Sun 1994; Mößle & Kleiner 1999 | Small finite c-axis Josephson current between cuprates and Pb | p. 23 | 60 matches; 59, 61 not checked | none found | medium |
| 28 Hamidian 2016; 38 Liu 2021; 27 Randeria 2016; 40 Deng 2024 | Earlier SJTM studies, "same pairing symmetry of tip and sample" | pp. 3, 7 | 27 matches; 28 and 38 match in all but year; 40 not checked | none found | medium (38 was opened) |
| 41, 42, 43 Ng & Nagaosa; Ota et al. | Theory of multichannel Josephson interference | p. 8 | 41, 43 match; 42 not checked | none found | low |
| 45, 46 Maier et al.; Wang et al. | d-wave proposed for KxFe2-ySe2 | p. 8 | 45 matches; 46 not checked | none found | low |
| 2-4 Tsuei & Kirtley; Wollman; Tsuei | Phase-sensitive cuprate experiments | p. 2, 21 | not checked | not checked | low |
| 47, 49, 50 Cvetkovic & Vafek; Nakayama; Khodas & Chubukov | Symmetry classification and nodal topology | pp. 8-9, 19 | 47, 49 match; 50 not checked | none found | low |
| 52, 53, 54, 57, 58 | Support for the Te/Se ratio caveat, Wannier-based gap sign structure, QPI as phase-sensitive | pp. 17, 22 | 52, 53, 54, 57 match in all but year; 58 not checked | none found | low |

### Background, low priority

1-9, 11-13, 15-17, 19-25, 29, 30, 33 (supplement pointer), 35, 36, 40. Records that did not match: none (15 year-only differences listed above). Not checked: 1-7, 9, 11, 13, 21-24, 29, 30, 36 (arXiv search returned a different work), 40.

### Incomplete or placeholder citations

None found. "(33) See Supplementary Materials" is a pointer to the supplement, which is bound into the PDF. The main-text citations run to (51) and the supplement adds (52-61); every number cited has an entry.

### Relevant work not cited

- H. Kimura, R. P. Barber Jr., S. Ono, Y. Ando, R. C. Dynes, "Scanning Josephson tunneling microscopy of single-crystal Bi2Sr2CaCu2O8+δ with a conventional superconducting tip", Phys. Rev. Lett. 101, 037002 (2008). A reader would expect it because it is an earlier SJTM study of Bi2Sr2CaCu2O8+x with a conventional (s-wave) tip, the configuration of the paper's cuprate control and of the "d-wave sample, s-wave tip" Discussion on pp. 7-8. It appears as ref. 24 of C-013 (opened) and as ref. [14] of C-001 (opened). The paper's own record of it: not cited. The record of Kimura et al. itself was taken from those two reference lists and is not otherwise verified.
