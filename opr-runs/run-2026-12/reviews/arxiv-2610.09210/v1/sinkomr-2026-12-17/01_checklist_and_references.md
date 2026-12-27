# Phase 1: Checklist and reference triage

## Part A: Checklist

Mode: standard review, no user concerns, so no items are tagged `user`.

### Core cards (all apply; two items dropped)

Dropped: C-CONTROLS item 2 (randomization, blinding, pre-fixed analysis), because there is no allocation of subjects or samples in a single-crystal spectroscopy study; the related question of analysis choices is kept as P-21. Every other item of every core card is kept; C-PROCESSING applies because the figures show fitted, subtracted and normalized data.

| Item | Question (shortened) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where, in what form? | C-AVAILABILITY 1 | Data statement p. 6; Ref. 54; S-sections |
| P-2 | Is the analysis code available or the analysis described precisely enough to repeat it? | C-AVAILABILITY 2 | LSWT fit (S10), DHO fit (S9), La M4 subtraction (S4) |
| P-3 | Does each headline quantity carry an uncertainty, and is its origin stated? | C-UNCERTAINTY 1 | J1, J2, J3, Jz (Eq. S12); XAS shifts; fitted energies (Fig. 4) |
| P-4 | Are uncertainties propagated, including model assumptions? | C-UNCERTAINTY 2 | Jz from three models (S20-S24); twin weights; fixed S = 1; constrained J3 |
| P-5 | Is the calibration of each instrument described (energy scale, resolution, angles, polarization)? | C-UNCERTAINTY 3 | Fig. 2 energy shifts; resolution 24.5 meV; zero-energy alignment; geometry |
| P-6 | Is there a comparison in which the effect should be absent, and is it shown absent? | C-CONTROLS 1 | Magnetic assignment; polarization dependence; La4Ni3O10 comparison |
| P-7 | For each headline interpretation, is every ordinary alternative tested by measurement and not only argued against? | C-CONTROLS 3 | Magnon vs phonon/other; energy shift vs offset; Jz vs model; Jz vs hybridization |
| P-8 | Is each processing step between raw data and plot described (subtraction, normalization, fitting)? | C-PROCESSING 1 | Fig. 2, 3, 4; S4 (La M4); S9 (fits); S10 (LSWT fit) |
| P-9 | Is unprocessed data shown or available next to the processed version for the headline results? | C-PROCESSING 2 | Figs. S8-S17 (raw spectra shown); Fig. 2 (raw XAS) |
| P-10 | Do the features survive reasonable changes of the processing choices? | C-PROCESSING 3 | One-vs-two DHO choice; fit range; Gaussian width 30 meV; twin weights |
| P-11 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | H6 (architecture as control knob) |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Jz (LSWT, dimer models, stripe model; all from the same dataset) |
| P-13 | Does each conclusion in the abstract and conclusions correspond to a result in the body, at the same strength? | C-EVIDENCE 3 | Abstract 3, 5, 6; Conclusions |
| P-14 | Does any value lie beyond a limit set by theory or other measurements, and is that discussed? | C-EVIDENCE 4 | Jz about equal to J1; J3 about 0.62 J1; Jz vs bilayer La3Ni2O7 (50-70 meV) |
| P-15 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | 0.2 vs 0.3 eV shift; delta = 0.31 vs diffraction; J values main vs S; 30 meV vs 24.5 meV |
| P-16 | Can derived numbers be recomputed from the inputs? | C-CONSISTENCY 2 | J3 constraint; Eq. S10-S11; "slightly larger" Jz > J1 |
| P-17 | Does each figure show what the text says, with labelled axes and units? | C-CONSISTENCY 3 | Fig. 3c,f (no ticks); Fig. 4 (different colour scales); Fig. 2 |
| P-18 | Where figures are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 4(a-d) vs S8-S11 (same data, retained/removed elastic); S2 TEY vs TFY; Fig. 2a vs S2 |
| P-19 | For each result, number of independent samples stated, and what counts as one? | C-STATISTICS 1 | One crystal, one spot? repeated? |
| P-20 | Are conclusions based on effect sizes with uncertainties rather than thresholds? | C-STATISTICS 2 | Jz vs J1 comparison; La vs Pr comparison; dd enhancement |
| P-21 | Are analysis choices that affect the result disclosed (which spectra shown, branch assignments, model selection)? | C-STATISTICS 3 | Choice of which cuts and models; two-branch assignment; best Jz among three values |
| P-22 | Is the scatter consistent with the measurement (not too small or too large)? | C-STATISTICS 4 | Fitted energies vs spectra (S14-S17); smooth theory curves vs data |

### Ad hoc items

Techniques the paper uses: polarization-dependent XAS (TEY/TFY) at Ni L and O K; Ni L3 and O K RIXS (incident-energy maps, dd and charge-transfer excitations); momentum-resolved low-energy RIXS with spectral fitting (elastic + MIR + DHO); La M4 background subtraction for XAS; linear spin-wave theory for an incommensurate SDW with twin averaging; entangled-dimer and stripe-dimer spin-wave calculations. I wrote items for XAS, magnon RIXS and its fitting, and spin-wave modelling. I wrote none for the O K and dd RIXS analysis beyond P-24 (the interpretive claims there are routine and rest on cited work) and none for the La M4 subtraction (P-15 and P-8 cover it, and the paper states its limitation).

| Item | Question | Source | Applies to | Benchmark |
|---|---|---|---|---|
| P-23 | For a sigma/pi XAS energy shift of a few 0.1 eV, is it shown that the monochromator energy scale is the same for both polarization settings (for example by a reference edge or a second absorption edge measured with both polarizations), so the shift is not an offset between settings? | ad hoc (XAS) | Fig. 2, S2, Figs. 3a,b,d,e | No outside source found that states a procedure; marked **unverified judgement** (the paper's Ni L2 spectra give a partial internal check). |
| P-24 | For TFY XAS of a concentrated compound at grazing incidence, is saturation or self-absorption excluded or corrected, and is the line shape compared in a second detection channel (TEY, IPFY)? | ad hoc (XAS) | Fig. 2, S2 | C-011 Achkar et al. (self-absorption in FY spectra; see Phase 4 list) |
| P-25 | Is the low-energy RIXS feature identified as magnetic by evidence beyond lineshape (polarization analysis, temperature dependence across the ordering temperature, or comparison with an independent probe) and is a phonon contribution in the 40-90 meV window excluded? | ad hoc (RIXS) | p. 4, S5, S6, Fig. 4 | C-008 Ament et al., Rev. Mod. Phys. 83, 705 (2011) |
| P-26 | When damped-oscillator fits are used for energies near the resolution, is the definition of the reported energy (undamped or peak position) stated, with uncertainty and the fit model's sensitivity (one or two modes, background shape)? | ad hoc (RIXS fitting) | S9, Figs. 4, S8-S17 | C-010 Lamsal and Montfrooij, Phys. Rev. B 93, 214513 (2016) |
| P-27 | For a modulated (incommensurate) magnetic state, is a spin-wave model used within its range of validity, with the classical ground state stated and the sensitivity of the fitted exchange parameters (correlations, local minima, assumed domain populations) reported? | ad hoc (spin-wave) | S10, Eq. S12, Figs. S18-S20 | C-009 Toth and Lake, J. Phys.: Condens. Matter 27, 166002 (2015) |
| P-28 | When exchange parameters are compared between compounds, are they from the same model and the same kind of data? | ad hoc (spin-wave) | p. 6, S19-S24, Refs. 31, 34, 35 | None needed: this is a matter of logic. |
| P-29 | Is the twin-domain population in the illuminated volume measured, or varied in the fit and shown not to matter? | ad hoc (spin-wave) | Eq. S8; Ref. 43 | None needed: this is a matter of logic (Ref. 43 read in Phase 4). |

(Each ad hoc item names its benchmark; C-008 to C-011 are identified in the Phase 6 sources table and were opened in this run, see Phase 4 notes.)

## Part B: Reference triage

Record checks were made with `scripts/verify_citations.py` on the 55 references that have a DOI or arXiv identifier (DOIs were found through a Crossref bibliographic search on the printed reference, wrong first hits were replaced after the script flagged them; the arXiv records of Refs. 26, 31, 34, 35, 39, 43, 47-49 were looked up by identifier). The two references without an identifier are footnote 38 (supplement URL missing) and Ref. 54 (placeholder). Result: every record matches the reference text on first author and year, except Ref. 7 (Crossref gives 2025, the online year, against 2026 in the paper). Notices: only Ref. 5 carries one (an Author Correction, 2024-12-03, which adds an omitted funding sentence to the Acknowledgements; it changes nothing the paper relies on). Checked also: Refs. 31, 34, 35, 12 and 43 were opened in full in Phase 4.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 31 He et al., arXiv:2609.04532 | Comparison/benchmark (La4Ni3O10 Jz, stripe-dimer model, La XAS/RIXS spectra reproduced in Fig. 2a, S4, S5); basis of the twin averaging and the L-periodicity argument | pp. 2, 3, 4, 5, 6; SM refs [4] | matches | none | high |
| 34 Chen et al., arXiv:2604.01902 | Comparison (La4Ni3O10 SJz about 22 meV) | pp. 3, 4, 5, 6 | matches | none | high |
| 35 Chan et al., arXiv:2604.04643 | Comparison (La4Ni3O10 SJ_perp about 20 meV) | pp. 3, 4, 5, 6 | matches | none | high |
| 12 Samarakoon et al., PRX 13, 041018 | Basis of the model: SDW wave vector, node on the inner layer, 26 K Pr-Ni coupling; constraint delta = 0.31 | pp. 2, 3, 4, S1, S2, S17-18 | matches (arXiv:2208.08424 is the preprint) | none | high |
| 43 Jiang et al., arXiv:2602.02127 | Basis for the twin-domain averaging (only citation for it) | p. 5 | matches | none | medium (read, see Phase 4) |
| 11 Zhang et al., Nat. Commun. 11, 6003 | Model basis (intertwined DW, node) for La4Ni3O10 | pp. 3, 4 | matches | none | medium |
| 28 Lin et al., PRL 126, 087001 | Support for the apical-oxygen argument for Jz (R4Ni3O8) | p. 5 | matches (arXiv:2008.08209) | none | medium (read) |
| 47 Chen L. et al., arXiv:2605.03448 | Comparison (bilayer 50-70 meV) | p. 6 | matches (v1 title) | none | medium (read) |
| 5 Chen et al., Nat. Commun. 15, 9597 | Comparison (bilayer), polarimetric assignment | pp. 1, 3, 4, 5, 6 | matches | Author Correction (funding sentence added) | medium |
| 46 Xie et al., Sci. Bull. 69, 3221 | Comparison (bilayer INS) | p. 6 | matches | none | medium |
| 13 LaBollita et al., PRB 109, 195151; 14 Guan et al., PRL 136, 216501 | Theory basis of molecular orbitals and layer differentiation (3dz2-r2 bonding/nonbonding/antibonding) | pp. 1, 3 | match | none | medium |
| 21 Zhang et al., Phys. Rev. Mater. 4, 083402 | Basis of sample growth and structure | p. 2, S2 | matches | none | medium |
| 42 Dahlbom et al., JOSS 10, 8138 | Basis of the LSWT/dimer calculations | p. 5 | matches | none | medium |
| 44 Ganesh et al., PRB 84, 214412; 45 Lohofer et al., PRB 92, 245137; 16, 17 (SM) | Justify the "intermediate coupling regime" statement and the entangled-dimer approach | p. 5, S20 | match | none | medium |
| 36 Norman et al.; 29 Shen et al.; 30 Zhang et al.; 55-57 | Interpretation of XAS/RIXS features (La M4 overlap, fluorescence, charge-transfer, phonons, La CT) | pp. 1, 3, S5, S7 | match | none | low to medium |
| Background | 1-4, 6-10, 15-20, 22-27, 32, 33, 37, 39-41, 48-53 | pp. 1-2, 5-6 | all match | none | low |

Records that do not match or are not found: none for the paper's own reference list. (Ref. 7 is recorded by Crossref with year 2025, the online date, against 2026 in the paper: a print-versus-online year difference only. Ref. 54 is a placeholder with no identifier; see below.) Refs. 26, 31, 34, 35, 39, 43, 47-49 are arXiv preprints whose records exist; preprint versions may differ from later published versions.

Incomplete or placeholder citations in the text:
- Ref. 54, the Zenodo data repository, reads "placeholder: repository DOI and URL to be inserted before publication" (p. 9), while the Data availability section (p. 6) says the data "are openly available from the Zenodo database".
- Footnote 38 reads "See Supplemental Material at for details", with the URL missing (p. 7); the supplement is appended to the PDF.
- The ESRF raw-data DOI (10.15151/ESRF-ES-2227853331) is under a three-year embargo and was not tested.

Relevant work the paper does not cite: none that I can name and verify as specifically expected. (The paper's own companion, Ref. 31, is cited.)
