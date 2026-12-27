# Phase 1: Checklist and reference triage

Phase 1 was run in the main agent; no sub-agent tool was available in this session (see 07_verification.md).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards:
- `references/checklists/physics/condensed-matter/phase-transitions.md` (CL-PHASE-TRANSITIONS): the paper assigns transformation onsets and ranges.
- `references/checklists/physics/condensed-matter/electron-microscopy.md` (T-ELECTRON-MICROSCOPY): in situ TEM/FFT and SAED phase claims.
- `references/checklists/physics/condensed-matter/analytical-electron-microscopy.md` (T-ANALYTICAL-EM): EDS Cu:S ratio.
- `references/checklists/physics/condensed-matter/xrd.md` (T-XRD): in situ and ex situ XRD phase identification, lattice parameters.
- `references/checklists/physics/condensed-matter/vibrational-spectroscopy.md` (T-VIBRATIONAL-SPECTROSCOPY): Raman dimer modes.
- `references/checklists/physics/condensed-matter/optical-spectroscopy.md` (T-OPTICAL-SPECTROSCOPY): UV–Vis–NIR carrier claims.
- `references/checklists/physics/condensed-matter/nanocrystal-synthesis.md` (T-NANOCRYSTAL-SYNTHESIS): colloidal samples, size, composition.
- `references/checklists/physics/methods/image-analysis.md` (T-IMAGE-ANALYSIS): automated FFT spot tracking.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): one crystal / one batch per sample.
- `references/checklists/physics/methods/sample-environment.md` (T-SAMPLE-ENVIRONMENT): vacuum vs N2 vs air heating; sweep rate.

Techniques with no card: in situ MEMS heating in the TEM (temperature calibration of the chip) is not covered by a dedicated card; items P-27 to P-28 are written ad hoc. Composition-analysis card (T-COMPOSITION-ANALYSIS) was not selected because its techniques (ICP, EPMA, RBS…) are not used; EDS is covered by T-ANALYTICAL-EM.

Items dropped as plainly not applicable: CL-PHASE-TRANSITIONS 3 (bulk thermodynamic signature — not a claim of an ordered phase), 5 and 6 (critical exponents, quantum criticality); T-ELECTRON-MICROSCOPY 3 (atomic-column contrast) and 6 (SEM); T-ANALYTICAL-EM 6 and 7 (maps, EELS fine structure); T-XRD 5, 6, 7 (size broadening, refinement, phase fractions — none reported); T-VIBRATIONAL-SPECTROSCOPY 5, 7, 8; T-OPTICAL-SPECTROSCOPY 2–7; T-NANOCRYSTAL-SYNTHESIS 1; T-IMAGE-ANALYSIS 4, 8 (no scanned images, no ML); T-REPRODUCIBILITY 6, 7; T-SAMPLE-ENVIRONMENT 1, 2, 4.

### Checklist

| # | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the onset temperatures, lattice parameters and spectra available? | C-AVAILABILITY 1 | All figures |
| P-2 | Is the FFT tracking code available, or described well enough to rewrite? | C-AVAILABILITY 2 | SI p. 21 |
| P-3 | Does each onset temperature, lattice parameter and expansion coefficient carry an uncertainty, and how was it obtained? | C-UNCERTAINTY 1 | Figs. 2, 3, S4; pp. 4–6, 12 |
| P-4 | Are calibration uncertainties (TEM magnification, MEMS temperature, XRD angle) carried into derived values? | C-UNCERTAINTY 2 | p. 6 "within the calibration uncertainty of the TEM" |
| P-5 | Is the calibration of TEM pixel size, MEMS chip temperature and XRD heater temperature described? | C-UNCERTAINTY 3 | Methods pp. 14–15 |
| P-6 | Is there a comparison in which the claimed effect (size dependence; post-transformation chalcogen loss) should be absent, and is it absent? | C-CONTROLS 1 | Size effect; expansion |
| P-7 | Were onset choices made by a fixed rule applied identically to all samples? | C-CONTROLS 2 / C-STATISTICS 3 | Fig. S4, onset definition p. 5 |
| P-8 | For each headline interpretation (size vs thickness/defects; chalcogen loss vs thermal expansion/strain relaxation/beam damage; vapour pressure vs synthesis differences), is every ordinary alternative tested by a measurement? | C-CONTROLS 3 | Discussion pp. 10–13 |
| P-9 | Is every step from raw images/spectra to quoted values described (FFT thresholds, region size, spectral normalisation)? | C-PROCESSING 1 | SI p. 21; Fig. 5 |
| P-10 | Are unprocessed data (raw FFTs, raw spectra) shown for the headline results? | C-PROCESSING 2 | Figs. S1–S3 |
| P-11 | Do the onset values survive reasonable changes to the onset criterion? | C-PROCESSING 3 | Fig. S4 |
| P-12 | Do conclusions match specific body results, no more strongly stated? | C-EVIDENCE 3 | Abstract, Conclusions |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | TEM, XRD, Raman, UV–Vis |
| P-14 | Do values agree wherever they appear (onsets, cubic cell, step sizes, temperatures)? | C-CONSISTENCY 1 | Throughout |
| P-15 | Can derived numbers (ratios, mismatches, volumes, expansion rates, EDS ratios) be recomputed? | C-CONSISTENCY 2 | Table S1, Fig. S6, pp. 5, 12 |
| P-16 | Does each figure show what the text says? | C-CONSISTENCY 3 | Figs. 2–5, S4–S6 |
| P-17 | Is the number of independent samples (crystals, batches, aliquots) stated for each result? | C-STATISTICS 1 | TEM single crystals; one batch per sample |
| P-18 | Are size and anion effects reported as effect sizes with uncertainties? | C-STATISTICS 2 | 40 °C differences |
| P-19 | Does the paper show a measurement that couples to the changed symmetry (stacking) at the transition? | CL-PHASE-TRANSITIONS 1 | Extinction of N=1,4,7; XRD (111) |
| P-20 | Is the breadth of the transformation intrinsic or a spread across crystals? | CL-PHASE-TRANSITIONS 7 | p. 12 "varies from crystal to crystal" |
| P-21 | Is coexistence/hysteresis used to fix the character of the transformation, and are heating-rate effects considered? | CL-PHASE-TRANSITIONS 4 / T-SAMPLE-ENVIRONMENT 3 | TEM 0.5 °C s⁻¹ vs XRD 20 °C steps with holds |
| P-22 | Are electron dose and dose rate reported, and is it shown that the beam did not change the structure or composition? | T-ELECTRON-MICROSCOPY 2 / T-ANALYTICAL-EM 8 | In situ TEM, EDS |
| P-23 | For SAED/FFT phase assignments, are the area and orientation stated, and are weak/forbidden reflections interpreted with care? | T-ELECTRON-MICROSCOPY 4 | Figs. 1, 2, 6 |
| P-24 | How many crystals were examined in situ, and how were they chosen? | T-ELECTRON-MICROSCOPY 5 / T-IMAGE-ANALYSIS 7 | Figs. 2, S3 |
| P-25 | Is the EDS quantification method, region, thickness and spurious signal (holder, SiN, ligands) stated, with uncertainty? | T-ANALYTICAL-EM 1, 3, 4 | Fig. S6 |
| P-26 | How was the pixel size calibrated, and is the FFT sampling fine enough for the 1–3% shifts claimed? | T-IMAGE-ANALYSIS 3 | Fig. 2 step-like traces |
| P-27 | How was the MEMS chip temperature calibrated, and how does its accuracy compare with the inter-sample differences? | ad hoc (benchmark: unverified judgement) | In situ TEM onsets |
| P-28 | Is beam-induced heating considered in the in situ TEM temperatures? | ad hoc (benchmark: unverified judgement) | In situ TEM |
| P-29 | Is every XRD peak assigned and are reference entries identified? | T-XRD 1 | Fig. 3, S5 |
| P-30 | Where peak positions carry conclusions (expansion, cubic cell), is the angle scale calibrated and specimen displacement on the heater accounted for? | T-XRD 4 | Fig. 3; p. 12 1.3% shift |
| P-31 | For strongly textured flat-lying sheets, do intensity-based onsets depend on texture? | T-XRD 3, 8 | Fig. S4b,c (006) |
| P-32 | Are Raman laser power, spot and acquisition given, and is laser-induced change excluded? | T-VIBRATIONAL-SPECTROSCOPY 1 | Fig. 4 |
| P-33 | Is the Raman axis calibrated and the 476→471 cm⁻¹ shift above the resolution? | T-VIBRATIONAL-SPECTROSCOPY 2 | p. 8 |
| P-34 | Are Raman bands assigned against references, and impurity/oxidation bands considered? | T-VIBRATIONAL-SPECTROSCOPY 4, 6 | Fig. 4, air heating |
| P-35 | Is the absorbance measurement and normalisation stated, so that intensity changes can be read? | T-OPTICAL-SPECTROSCOPY 1 | Fig. 5 |
| P-36 | Is carrier-density inference from LSPR tied to a stated model? | T-OPTICAL-SPECTROSCOPY 8 | p. 9 |
| P-37 | Are size and thickness distributions given from counted particles? | T-NANOCRYSTAL-SYNTHESIS 2 | Fig. 1; "~50 nm", "1–4 µm" |
| P-38 | Is composition measured directly ("stoichiometric")? | T-NANOCRYSTAL-SYNTHESIS 3 | Abstract; Fig. S6 |
| P-39 | Is the ligand shell characterised, and are residual organics considered in heating? | T-NANOCRYSTAL-SYNTHESIS 4 | EDS C, N; reducing-agent argument |
| P-40 | Are reagents and quantities complete, and batch-to-batch variation reported? | T-NANOCRYSTAL-SYNTHESIS 5 / T-REPRODUCIBILITY 2, 4 | Methods "(amount)" |
| P-41 | Is the FFT background subtraction/thresholding shown not to create or move spots? | T-IMAGE-ANALYSIS 1, 5, 6 | SI p. 21 |
| P-42 | Does the paper relate sample differences (size, thickness, synthesis) to measured properties? | T-REPRODUCIBILITY 3 | Size and anion comparisons |
| P-43 | Is sample history (storage, air exposure, time) stated, and does the measurement itself change the sample? | T-REPRODUCIBILITY 5 | Ex situ series |
| P-44 | Are effects of the atmosphere (vacuum, N2, air) separated from the claimed effect? | T-SAMPLE-ENVIRONMENT 5 | In situ vs ex situ |

## Part B: Reference triage

All 23 references with an identifier found via Crossref were run through `scripts/verify_citations.py`; all 23 match and none carries a notice. References not run (no DOI found or not looked up) are marked not checked.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 4 Lesyuk 2018 Nanoscale | Basis of method (NPL/NS synthesis); one of several supports for LSPR redshift interpretation | pp. 3, 9, 12, 14 | matches (doi:10.1039/c8nr06738d) | none | medium |
| 5 Parekh 2026 Small | Basis of method (CuSe NS synthesis) | pp. 3, 12, 14 | matches (doi:10.1002/smll.202512836) | none | medium |
| 14 Berry 1954 Am. Mineral. | Source of a number (klockmannite cell, Se–Se distance) | pp. 3, 10 | not checked (no DOI found) | — | low |
| 15 Ohmasa 1977 Mineral. J. | Source of a number (covellite cell, S–S distance) | pp. 3, 10 | matches (doi:10.2465/minerj.8.311) | none | low |
| 16 Kaur 2007 THEOCHEM | Source of a number (S–S 266, Se–Se 172 kJ/mol) used for the onset argument | p. 12 | matches (doi:10.1016/j.theochem.2007.01.038) | none | medium |
| 26 Parekh 2026 Nano Lett. | Sole support for hyperbolic dispersion confirmed experimentally (motivation) | p. 2 | matches (doi:10.1021/acs.nanolett.6c02585) | none | low |
| 30 Hu 2024 Chem. Mater. | One of two supports for "margin consistent with size dependence" | p. 12 | matches (doi:10.1021/acs.chemmater.4c00817) | none | medium |
| 31 Rivest 2011 JPCL | One of two supports for "margin consistent with size dependence" | p. 12 | matches (doi:10.1021/jz2010144) | none | medium |
| 36 McDowell 2015 Nano Lett. | Support for orientation relationship and for transient states | pp. 3, 10 | matches (doi:10.1021/nl504436m) | none | medium |
| 41 Will 2002 Eur. J. Mineral. | Source of a number (digenite cell) and of composition–cell relation | pp. 5, 6, 13 | matches (doi:10.1127/0935-1221/2002/0014-0591) | none | medium |
| 42 Chakrabarti 1981 | Source of a number (berzelianite), composition–cell relation for Cu2-xSe | pp. 5, 7, 13 | matches (doi:10.1007/bf02868284) | none | medium |
| 43 Ishii 1993 JSSC | Source of mode assignments (S–S 476, Se–Se 267 cm⁻¹) | pp. 8, 10 | matches (doi:10.1006/jssc.1993.1242) | none | high |
| 45 Sarapajevaite 2022 JTAC | Main outside support: bulk covellite decomposes ~300 °C; irreversibility in bulk; compositional mechanism | pp. 8, 10, 12 | matches (doi:10.1007/s10973-022-11313-8) | none | high |
| 47 Conejeros 2014 Inorg. Chem. | Theoretical basis: dimers, two-thirds of S in dimers, charge | pp. 10 | matches (doi:10.1021/ic502436a) | none | medium |
| 48 Milman 2002 Acta B | Theoretical basis for klockmannite structure | p. 10 | matches | none | low |
| 49 Xie 2015 Chem. Mater. | Support for compositional transformation and solution pathway | pp. 10, 11 | matches | none | low |
| 50 Kirkland 1993; 51 Tan 2021 | Basis of the extinction argument (forbidden 1/3{422} in ABC stacking) | p. 10 | matches (both) | none | medium |
| 55 CRC Handbook | Source of a number (boiling points) | p. 12 | not checked (no identifier) | — | low |
| 56 Selivanov 2007 Inorg. Mater. | Source of a number (normal thermal expansion 3.4 × 10⁻⁵ K⁻¹ comparison) and benchmark for "ten times faster" | p. 12 | matches (doi:10.1134/s0020168507060027) | none | high |
| 57 Dennyson Savariraj 2017 JPCC | Support for attributing expansion to chalcogen loss | p. 13 | matches | none | medium |

Background, low priority (records checked where a DOI was found; all that were checked match, none carries a notice): 1, 2, 3, 6, 7, 8, 9, 10, 11, 12, 13, 17, 18, 19, 20, 21, 22, 23, 24, 25, 27, 28, 29, 32, 33, 34, 35, 37, 38, 39, 40, 44, 46, 52, 53, 54. Of these, 2, 8, 13 and 39 were run and match; the rest are not checked.

### Incomplete or placeholder citations

- Methods p. 14: "further copper and sulfur precursors (amount)" — placeholder, not a citation but an incomplete method statement.
- "Figure S7" cited on p. 12 and SI p. 21 has no corresponding figure.
- Ref 26 cites a Nano Letters article as "[Online early access]" with DOI; record matches.

### Relevant uncited work

None named with enough confidence to put through verification. (A reader might expect literature on electron-beam-induced sulfur loss in copper sulfides in the TEM; no specific source was opened in this run, so none is listed.)
