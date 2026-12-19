# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: Raman spectroscopy and mapping; AFM thickness; graphene dual-gate Dirac-point capacitance measurement; I–V leakage and breakdown (with a Poole–Frenkel plot); a series-capacitor "dead-layer" fit (Eq. 3) and a flexoelectric dead-layer fit (Eq. 4); a benchmark against literature dielectrics and the authors' own hBN devices. Ad hoc items were written for the capacitance extraction, the dead-layer analysis, the leakage/breakdown measurement, the hBN comparison and Raman. No user concerns were given (standard review).

Core-card items dropped as not applicable: C-CONTROLS item 2 (randomization and blinding; not meaningful for device measurements of a material property).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind Figs. 2–4 available, with a stated location? | C-AVAILABILITY 1 | Whole paper |
| P-2 | Is the analysis (fit to Eqs. 3 and 4, E_LC and E_BD extraction) described well enough to repeat? | C-AVAILABILITY 2 | Figs. 2d, 3c–d, 4 |
| P-3 | Does each headline quantity (ε_eff, ε_bulk, E_LC, E_BD, k, l) carry an uncertainty with a stated origin? | C-UNCERTAINTY 1 | Figs. 2d, 3c, 4; text pp. 4–6 |
| P-4 | Are uncertainties (AFM thickness, SiO2 thickness and ε, Dirac-point position) carried into ε_eff, ε_bulk and ε×E_LC? | C-UNCERTAINTY 2 | Eq. 1; Figs. 3c, 4b |
| P-5 | Is the calibration of AFM height, SMUs and gate sources described? | C-UNCERTAINTY 3 | Methods p. 8 |
| P-6 | Is there a control in which the claimed effect should be absent (for example the hBN reference devices, a device with no dead layer)? | C-CONTROLS 1 | Fig. 4b |
| P-7 | For each interpretation (dead layer, defect-mediated breakdown) is every ordinary alternative tested by a measurement? | C-CONTROLS 3 | Figs. 2d, 3 |
| P-8 | Is each processing step between raw data and plotted values described (Dirac-point extraction, thresholding E_LC/E_BD, fits)? | C-PROCESSING 1 | Figs. 2–4 |
| P-9 | Are the raw data (I–V curves, Dirac maps for each device) shown or available? | C-PROCESSING 2 | Figs. 2–3 |
| P-10 | Do ε_bulk and the trend survive reasonable changes to the fit range and weighting? | C-PROCESSING 3 | Fig. 3c |
| P-11 | Is the evidence for the exceptional-sounding claims (ε_bulk in agreement with theory; advantage over hBN) stronger than routine? (No tier-3 claim; applied to tier-2 headline claims.) | C-EVIDENCE 1 | Abstract |
| P-12 | Does more than one independent measurement support each headline claim (for example ε from capacitance and from another method)? | C-EVIDENCE 2 | ε values |
| P-13 | Does each concluding statement match a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract; Conclusion |
| P-14 | Is any value beyond an established limit or unusually good without comment? | C-EVIDENCE 4 | Figs. 3c, 4 |
| P-15 | Are the same samples and values given consistently (18 devices; 11–83 nm; ε range 6–11 against 5.9–10.6; which devices appear in which figure)? | C-CONSISTENCY 1 | Whole paper |
| P-16 | Can derived numbers be recomputed (ε_bulk from Fig. 3c; capacitances in Fig. 3d; ε×E_LC; 2–3× ratio)? | C-CONSISTENCY 2 | Figs. 3–4 |
| P-17 | Do figures show what the text says (axes, units, scale; text values against plots)? | C-CONSISTENCY 3 | Figs. 1–4 |
| P-18 | Do separate panels show separate data (Figs. 3c and 3d are both from the same points; 4a and 4b)? | C-CONSISTENCY 4 | Figs. 3c/3d, 4a/4b |
| P-19 | Is the number of independent samples per result stated, and what counts as one? | C-STATISTICS 1 | All |
| P-20 | Are conclusions based on effect sizes with intervals and not only on visual trends? | C-STATISTICS 2 | Fig. 2d, 3c |
| P-21 | Are exclusions and selection disclosed (which devices have ε; whether any devices failed)? | C-STATISTICS 3 | 18 devices |
| P-22 | Is scatter consistent with the quoted error bars? | C-STATISTICS 4 | Fig. 3c (two 83 nm devices differ by 1.2 in ε; quoted bars ~0.1) |
| P-23 | ad hoc. Does the Dirac-slope capacitance extraction state how the Dirac point is located and the uncertainty of the slope, SiO2 thickness and AFM thickness? Benchmark: the same method as applied in Söll et al. (arXiv:2307.13431, Eq. 1 and Supplementary Fig. 7, with ε ≈ 9 ± 0.4) [opened]. | ad hoc | Eq. 1; Fig. 3 |
| P-24 | ad hoc. Does the dead-layer analysis distinguish an intrinsic interface layer from extrinsic thickness-independent series capacitance (transfer residue, vdW or air gaps)? Benchmark: Majdoub, Maranganti, Sharma, Phys. Rev. B 79, 115412 [opened]; Stengel and Spaldin, Nature 443, 679 [not opened, unverified judgement]. | ad hoc | Eqs. 2–4; Fig. 3 |
| P-25 | ad hoc. Is the extrapolation to t → ∞ (ε_bulk) given a fit uncertainty, and is it checked against the thickness range measured (≤ 83 nm)? Benchmark: JCGM 100:2008 (GUM) [not opened, unverified judgement]. | ad hoc | Fig. 3c |
| P-26 | ad hoc. Are E_LC and E_BD defined by stated current thresholds, sweep rates and compliance, with the device area and temperature stated, so that they can be compared with literature values? Benchmark: Wang et al., Nat. Commun. 16, 8078 (2025), which defines E_LC and E_BD and reports thickness-dependent hBN values [opened]. | ad hoc | Fig. 2c–d; Fig. 4 |
| P-27 | ad hoc. Is the hBN comparison like-for-like (same temperature, geometry, definition of E_LC, measured and not assumed ε, thickness-matched E_BD)? Benchmark: Wang et al. 2025 [opened]. | ad hoc | Fig. 4 |
| P-28 | ad hoc. Are the Raman peaks used above the noise, assigned as in the reference assignment, and measured on flakes that are the same as the device flakes? Benchmark: Söll et al., Fig. 1e caption (127.3, 188.5, 329.0, 427.1 cm-1) [opened]. | ad hoc | Fig. 1d–f |

## Part B: Reference triage

Record check was done with `verify_citations.py` on the 14 references with an identifier I could recover (doi or arXiv). Result: 13 match; 1 flagged mismatch (see below). Titles are "not found in the reference text" for all, because the paper gives no titles; first author and year agree. No notices on any of the records checked, except as stated.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [15] Söll et al., ACS Nano 2024, 18, 10397 | Source of the 5.3 eV gap; Raman mode assignment; the "previous work" that established LaOBr as a dielectric; method precedent | Abstract; p. 2; p. 3; Conclusion | Matches the arXiv record 2307.13431 (title "A high-κ wide-gap layered dielectric for two-dimensional van der Waals heterostructures"); the script flags a year mismatch only because the arXiv record is 2023 and the paper cites the 2024 ACS Nano version. The ACS Nano record itself was not reached. | none found | high |
| [22] Osanloo et al., Nat. Commun. 2021, 12, 5051 | Source of the DFT ε = 12.5 that ε_bulk is compared with | Abstract; p. 2 | matches (doi:10.1038/s41467-021-25310-2) | none found | high |
| [28] Majdoub et al., PRB 2009, 79, 115412 | Basis of Eq. (4) and of the dead-layer analysis | pp. 5–6 | matches | none found | high |
| [30] Stengel and Spaldin, Nature 2006, 443, 679 | Theoretical basis of the dead layer | p. 5 | matches | none found | medium (paywalled; not opened) |
| [31] Huang et al., Nature 2022, 605, 262 | Source of the linear t/ε_eff form (Eq. 3) | p. 5 | matches | none found | medium (paywalled; not opened) |
| [32] McPherson et al., IEDM 2002 | Source of oxide E_BD–ε data and of the "inverse correlation between bandgap and polarizability" | p. 6; Fig. 4a | matches (record has no year) | none found | medium (not opened) |
| [33] Wang et al., Nat. Commun. 2025, 16, 8078 | Source of hBN E_BD data in Fig. 4a | p. 6; Fig. 4a | matches | none found | high |
| [10]–[13] hBN ε = 2–4 | Source of the hBN comparison range | p. 2 | [10] matches (an author correction exists, doi:10.1038/s41699-020-00163-3, not about this value); [11], [12], [13] match | [10]: author correction 2020 | medium ([10] opened; [11]–[13] not) |
| [25] Lombardo et al., J. Appl. Phys. 2005; [26] Sheng et al., APL 2025; [27] Tung et al., APL 2003 | Support for defect-mediated (percolation) breakdown volume scaling | p. 4 | [26], [27] match; [25] record not found in Phase 1; Phase 7 found it by a Crossref bibliographic search (doi:10.1063/1.2147714, J. Appl. Phys. 98, 121301, 2005) | none found | medium (not opened) |
| [14] Li et al., Adv. Mater. 2026 | LaOBr as high-κ dielectric ("recent publication") | Conclusion | matches (doi:10.1002/adma.202519042) | none found | low |
| [6] Yuan et al., Nat. Mater. 2026 | Thickness dependence of leakage mechanisms | p. 2 | found (doi:10.1038/s41563-026-02650-2) | none found | low |
| [24] Sajan et al., Adv. Mater. 2026, e74730 | Moiré from symmetry-mismatched interfaces | p. 2 | not found by a title search in Phase 1 (rate-limited); Phase 7 found it by a Crossref bibliographic search (doi:10.1002/adma.74730, article number e74730, 2026) | not checked | low |
| Background: [1]–[5], [7]–[9], [16]–[21], [23], [29] | Background | Introduction; Methods | [5] and [8] are the same entry (duplicate); others not individually checked beyond what is listed | none found | low |

Incomplete or placeholder citations: none in the text. [5] and [8] are duplicate entries. No author or DOI in [15] beyond "Söll, A. et al.".

Relevant work not cited, where a specific source can be named: Söll et al. [15] (cited) reports a measured ε⊥ ≃ 9 ± 0.4 on two flakes of 46 and 56 nm and an MIM breakdown field of ≈ 8 MV/cm (0.8 V/nm). The present paper cites [15] only for the gap and the Raman assignment and does not compare these earlier measured values with its own; a reader would expect that comparison, because it is a direct experimental cross-check of the ε_eff(t) curve. (Source opened: arXiv:2307.13431.)
