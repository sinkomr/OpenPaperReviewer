# Phase 1: Checklist and reference triage

## Part A: Checklist

**Cards selected.** All seven core cards (availability, uncertainty, controls, processing, evidence, consistency, statistics), whose paths are `references/checklists/core/availability.md`, `uncertainty.md`, `controls.md`, `processing.md`, `evidence.md`, `consistency.md` and `statistics.md`. No technique or claim cards are installed in this configuration (ablation): no technique cards installed (ablation). Techniques used in the paper that therefore have no card: single-crystal magnetometry and calorimetry; magnetotransport (resistivity, MR, Hall with multiband analysis, weak antilocalization fits); angular magnetoresistance with harmonic fits; infrared reflectivity with Kramers-Kronig and Drude-Lorentz analysis; DFT band structure with GGA, MBJ-GGA and GGA+U.

**User concerns.** None (standard review).

Items dropped as plainly not applicable: C-CONTROLS 2 (randomization and blinding of allocation or analysis, a design question for experiments on subjects; the measurements here are on one physical sample with a deterministic protocol). All other core items are kept.

| Item | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | whole paper; calculations |
| P-2 | Is the analysis detailed enough to repeat or is code available (fits, KK, DFT inputs)? | C-AVAILABILITY 2 | Hall fits, AMR fits, Drude-Lorentz, DFT |
| P-3 | Does each reported quantity carry an uncertainty and a stated way of obtaining it? | C-UNCERTAINTY 1 | T_N, mu_eff, theta, carrier densities, mobilities, omega_p, gamma, L_phi, C2/C4 |
| P-4 | Are uncertainties carried into derived quantities (sigma_dc, carrier density, E_F)? | C-UNCERTAINTY 2 | Eq. (3), Eq. (4), Fig. 5 |
| P-5 | Is the calibration of instruments described? | C-UNCERTAINTY 3 | magnetometer, thermometry, reflectivity reference |
| P-6 | Is there a control comparison where the effect should be absent? | C-CONTROLS 1 | transport and optics (nonmagnetic analogue), composition |
| P-7 | Is each ordinary alternative to each headline interpretation tested by a measurement? | C-CONTROLS 3 | 4 T scale, Hall nonlinearity, chiral anomaly, absence of Dirac behaviour |
| P-8 | Is every processing step between raw data and result described (symmetrization, KK extrapolations, fit ranges)? | C-PROCESSING 1 | MR, Hall, KK, AMR fits |
| P-9 | Is unprocessed data shown or available for the key results? | C-PROCESSING 2 | MR, Hall, AMR, reflectivity |
| P-10 | Do the features survive reasonable changes of processing choices? | C-PROCESSING 3 | HLN field range, KK extrapolation, harmonic order |
| P-11 | For each tier-3 claim is the evidence stronger than for routine claims? | C-EVIDENCE 1 | (no tier-3 claim registered; applies to the Fermi-surface hypothesis F-03 by analogy) |
| P-12 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | multiband transport, 4 T field scale, band anisotropy |
| P-13 | Does each conclusion in abstract and final section match a specific result, stated no more strongly? | C-EVIDENCE 3 | abstract, Sec. V |
| P-14 | Does any value lie beyond established limits? | C-EVIDENCE 4 | carrier densities, mobilities, plasma frequencies, moments |
| P-15 | Does each quantity and the experimental geometry have the same value throughout abstract, text, captions, SI? | C-CONSISTENCY 1 | AMR geometry, sign-change statement, free-ion moment |
| P-16 | Can derived numbers be recomputed from the inputs? | C-CONSISTENCY 2 | mu_eff, Eq. (3), Hall densities, fit parameters |
| P-17 | Do figures show what the text says, with labelled axes and units? | C-CONSISTENCY 3 | Fig. 1-5, S3, S4 |
| P-18 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | polar plots, Fig. S4/S5, Hall panels |
| P-19 | Is the number of independent samples stated, with the unit of replication? | C-STATISTICS 1 | one crystal implied for everything |
| P-20 | Are conclusions based on effect sizes with uncertainties, not thresholds? | C-STATISTICS 2 | fit parameters, MR amplitudes |
| P-21 | Are analysis choices (which fits, which fields, which data shown) disclosed? | C-STATISTICS 3 | HLN range, number of bands, AMR fields, shown temperatures |
| P-22 | Does the scatter match the measurement (smooth data, fit quality)? | C-STATISTICS 4 | Fig. S2, S3, S4 fits |
| P-23 | Ad hoc (optics): are Drude-Lorentz parameters tabulated with uncertainties and the KK extrapolations stated? Benchmark: the TaAs optical study reports fitted Omega_p and 1/tau versus T [C-002], and Tanner's KK work states that extrapolation outside the measured range is part of the method [C-007]. | ad hoc | Fig. 4, 5; D-01, D-08 |
| P-24 | Ad hoc (optics): before using the absence of linear sigma_1 as evidence against nodes, is the chemical potential placed relative to the nodes (Pauli blocking at 2 mu)? Benchmark: the GdPtBi optical study explicitly requires 2 mu below the measured window for linear sigma_1 [C-001]. | ad hoc | D-05, D-06 |
| P-25 | Ad hoc (DFT): are lattice parameter (against experiment), treatment of f electrons, and functional dependence of band order reported? Benchmark: Feng et al. compare LDA and MBJLDA for 24 half-Heuslers [C-006]. | ad hoc | E-01 to E-08 |
| P-26 | Ad hoc (Hall): is a multiband fit checked against sigma_xx(0) and the MR, with an anomalous Hall term considered and parameter uncertainties given? Benchmark: unverified judgement (no source opened). | ad hoc | B-08, B-09, B-10 |
| P-27 | Ad hoc (AMR): are geometry, angle origin, harmonic order, fit residuals and phases reported? Benchmark: unverified judgement (no source opened). | ad hoc | C-01 to C-08 |

## Part B: Reference triage

Record check: every reference was looked up through Crossref (`scripts/verify_citations.py` on the full list of 62 references that have a DOI, plus a retry for three that were rate limited): all matched on first author, year and title. [35] is a placeholder and [55] has no DOI. Reference [45] is printed with a missing accent ("Popovi") in the PDF text; the record exists. Notices: the script reports corrections and retractions on any matched record, and reported none. Only the references listed below were opened for content (Phase 4).

### Priority references

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [46] Hutt et al., PRL 121, 176601 (2018) | comparison and benchmark: the GdPtBi linear sigma_1 and plasma-frequency trend | Sec. III.D (4 places), Sec. IV | matches (doi:10.1103/physrevlett.121.176601) | high |
| [52] Xu et al., PRB 93, 121110(R) (2016) | one of two experimental precedents for T^2 Drude weight | Sec. III.D | matches (doi:10.1103/PhysRevB.93.121110) | high |
| [51] Chorsi et al., Adv. Opt. Mater. 8, 1901192 (2020) | the other precedent for T^2 Drude weight | Sec. III.D | matches (doi:10.1002/adom.201901192) | high |
| [56] Liu et al., PRB 96, 235412 (2017) | source of n(T) proportional to T^3 | Sec. III.D | matches | high |
| [60] Rodionov and Syzranov, PRB 91, 195107 (2015) | support for Drude-weight renormalization caveat | Sec. III.D | matches | medium |
| [16] Al-Sawai et al., PRB 82, 125208 (2010) | basis for Sb versus Bi trend and for 'trivial like LuPtSb' | Sec. I, Sec. IV | matches (doi:10.1103/physrevb.82.125208) | high (but paywalled) |
| [62] Feng et al., PRB 82, 235121 (2010) | functional dependence of band order in half-Heuslers | Sec. IV | matches | medium |
| [36] Tanner, PRB 91, 035123 (2015) | basis of the Kramers-Kronig method | Sec. II.A | matches | medium |
| [53] Joshi et al., Heliyon 5, e01155 (2019); [54] Mansur et al., RSC Adv. 15, 38562 (2025) | support for 'comparable optical responses have been predicted' for other half-Heuslers | Sec. III.D | match | medium (not reachable) |
| [43] Dhital et al., PRB 107, 224414 (2023); [44] Malick et al., PRB 110, 165149 (2024) | sole support for 'Fermi-surface modification in AFM state under field' in other materials | Sec. III.B | match | medium (not read, see below) |
| [25] Zhang et al., PRB 102, 094424 (2020); [33] Ueda et al., PRB 111, 035140 (2025); [64] Suzuki et al., Nat. Phys. 12, 1119 (2016) | precedent for field-induced electronic-structure change in AFM half-Heuslers | Sec. V | match | medium (not read) |
| [6] Pavlosiuk et al., Sci. Rep. 6, 18797 (2016); [29] Dan et al., Adv. Funct. Mater. 34, 2402415 (2024) | precedent for HLN fits and for Schottky anomaly and sigma_dc behaviour in HoPdBi | Sec. III.A, III.D, SI S2 | match | medium (not read) |

### Background references (low priority)

[1]-[5], [7]-[15], [17]-[24], [26]-[28], [30]-[32], [34], [37]-[42], [45], [47]-[50], [55], [57]-[59], [61], [63]: record matches for all that carry a DOI (see above); no notices found. [11] (Aliev et al.) matched to a record in Z. Phys. B while the paper prints "Phys. B: Condens. Matter"; the paper's journal abbreviation looks off but the work exists. [17], [19], [30] (multiband transport precedent) and [3], [19], [20], [22]-[24] (anomalous Hall effect in the family, cited in the Introduction) were not read.

### Incomplete or placeholder citations in the text

- [35] "Supplemental Material at [URL will be inserted by publisher]": placeholder; the supplementary content was bound into the PDF and was read.
- [55] M. Fox, Optical Properties of Solids, Vol. 70 (2001): no publisher or edition; a textbook reference used for Eq. (3).
- Sec. S2 of the SI states HLN "has been discussed for other rare-earth-containing HH alloys [6, 29]" using reference numbers from the main list.
- The SI contents list names "Sec. S6 Fermi surfaces", but Sec. S6 contains only GGA band plots (no Fermi surface).

### Relevant uncited work

No specific uncited source can be named with confidence from the work done in this review. The paper cites the GdPtBi optical study [46] and the half-Heusler MBJ study [62]; the opened source [62] lists LuPtSb as band-inverted, which bears on the paper's statement about LuPtSb (E-02) and is noted there.
