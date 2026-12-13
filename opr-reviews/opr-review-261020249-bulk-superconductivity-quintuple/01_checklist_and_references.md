# Phase 1: Checklist and reference triage

Run in the main agent (no sub-agent tool was available in this session).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards whose applies_when line matches:

- `physics/condensed-matter/superconductivity.md` (CL-SUPERCONDUCTIVITY): the paper claims a new superconductor from resistance, shielding, Cp, critical fields and currents.
- `physics/condensed-matter/specific-heat.md` (T-SPECIFIC-HEAT): relaxation calorimetry, bulk-nature claim, electronic coefficient.
- `physics/condensed-matter/magnetometry.md` (T-MAGNETOMETRY): SQUID shielding fraction, M(H) loops.
- `physics/condensed-matter/transport.md` (T-TRANSPORT): four-probe resistivity.
- `physics/condensed-matter/crystal-growth.md` (T-CRYSTAL-GROWTH): HPHT bulk synthesis, phase purity, oxygen content.
- `physics/condensed-matter/xrd.md` (T-XRD): SCXRD and Rietveld phase identification.
- `physics/condensed-matter/electron-microscopy.md` (T-ELECTRON-MICROSCOPY): HAADF/iDPC-STEM structure claims.
- `physics/condensed-matter/composition-analysis.md` (T-COMPOSITION-ANALYSIS): TGA oxygen content, EDS.
- `physics/condensed-matter/phase-transitions.md` (CL-PHASE-TRANSITIONS): the 94 K "first-order density-wave-like" transition.
- `physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): claims rest on a few crystals (S1–S5).
- `physics/methods/model-fitting.md` (T-MODEL-FITTING): GL, Bean, phonon and α-model fits.

Techniques with no card: cantilever torque magnetometry (used as supporting evidence; questions about it are covered by magnetometry and superconductivity items, so no ad hoc items were written); HPHT synthesis itself (covered by crystal-growth; the high-pressure card concerns measurements under pressure and was not selected).

No user concerns (standard review).

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | All figures |
| P-2 | Is the analysis (fits, background subtraction) described well enough to repeat? | C-AVAILABILITY 2 | Figs. 2d,g, 3b, 4b,c |
| P-3 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | Tc, fractions, Fig. 3d caption vs text |
| P-4 | Can derived numbers be recomputed from stated inputs? | C-CONSISTENCY 2 | Ni valence, 2Δ/kTc, Jc, γ0/γn |
| P-5 | Does each figure show what the text says? | C-CONSISTENCY 3 | Figs. 2–4 |
| P-6 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 2c/f, 3c/d |
| P-7 | Is there a control in which the effect should be absent? | C-CONTROLS 1 | as-grown S1, 330 °C S4, over-reduced background for magnetization |
| P-8 | Is each ordinary alternative tested by a measurement? | C-CONTROLS 3 | which phase superconducts; magnetic background |
| P-9 | Is the evidence proportionate to the claim (first bulk nickelate SC)? | C-EVIDENCE 1 | E-01, E-02 |
| P-10 | Does more than one independent method support each headline claim? | C-EVIDENCE 2 | resistance, magnetization, Cp |
| P-11 | Are abstract and conclusion statements no stronger than the results? | C-EVIDENCE 3 | "bulk", "platform", "first" |
| P-12 | Does any value lie beyond an established limit without comment? | C-EVIDENCE 4 | Hc2 vs Pauli limit; 2Δ/kTc |
| P-13 | Is each processing step described? | C-PROCESSING 1 | phonon subtraction, M⊥ = τ/μ0H, iDPC filter |
| P-14 | Are unprocessed data shown for headline results? | C-PROCESSING 2 | Fig. 4a/b raw Cp |
| P-15 | Do features survive reasonable changes to processing? | C-PROCESSING 3 | γn fit window, fraction |
| P-16 | Is the number of independent samples stated for each result? | C-STATISTICS 1 | S1–S5, single pellet |
| P-17 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | fractions, Hc2 |
| P-18 | Are selection of shown samples and exclusions disclosed? | C-STATISTICS 3 | selected microcrystals |
| P-19 | Is the scatter what the measurement should give? | C-STATISTICS 4 | all data panels |
| P-20 | Does each reported quantity carry an uncertainty? | C-UNCERTAINTY 1 | Tc, Hc2, Hc1, Jc, O content, fractions |
| P-21 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | fraction from γn; Jc |
| P-22 | Is calibration described? | C-UNCERTAINTY 3 | torque in a.u.; TGA balance |
| P-23 | Zero resistance within a stated resolution, residual value given? | CL-SUPERCONDUCTIVITY 1 | Fig. 2e, 2c, 2f |
| P-24 | Shielding fraction with stated volume, demagnetizing correction, FC data? | CL-SUPERCONDUCTIVITY 2 | Fig. 3a |
| P-25 | Thermodynamic signature consistent with claimed volume fraction? | CL-SUPERCONDUCTIVITY 3 | Fig. 4 |
| P-26 | Tc criterion stated and probes agree? | CL-SUPERCONDUCTIVITY 4 | Figs. 2–4 |
| P-27 | Field response in every probe; critical-field criterion stated? | CL-SUPERCONDUCTIVITY 5 | Figs. 2c,f; 4a |
| P-28 | Is it shown that the claimed phase, not an impurity, superconducts? | CL-SUPERCONDUCTIVITY 6 | Fig. 1g, TGA |
| P-29 | Sample mass and sample share of Cp signal? | T-SPECIFIC-HEAT 1 | 13 mg pellet |
| P-30 | Addenda measured and subtracted? | T-SPECIFIC-HEAT 2 | Methods |
| P-31 | Thermal contact quality reported? | T-SPECIFIC-HEAT 3 | Methods |
| P-32 | How was the lattice background determined, over what range, and how sensitive are the electronic terms? | T-SPECIFIC-HEAT 7 | Fig. 4b |
| P-33 | Size of anomaly vs expected, entropy balance? | T-SPECIFIC-HEAT 8 | Fig. 4c |
| P-34 | Sample dimensions, orientation, mounting given? | T-MAGNETOMETRY 1 | Fig. 3a,b |
| P-35 | Holder and background contributions removed? | T-MAGNETOMETRY 2 | Fig. 3a positive background |
| P-36 | Magnetic contamination excluded? | T-MAGNETOMETRY 3 | Ni from reduction |
| P-37 | Normalization to volume (density, mass) stated? | T-MAGNETOMETRY 5 | 4πχ |
| P-38 | Demagnetizing correction applied where absolute χ matters? | T-MAGNETOMETRY 6 | 26% |
| P-39 | Terminal configuration and ohmic contacts? | T-TRANSPORT 1 | Methods |
| P-40 | Geometry and conversion to resistivity? | T-TRANSPORT 2 | Fig. 2 |
| P-41 | Excitation level and heating? | T-TRANSPORT 6 | Methods |
| P-42 | Growth route and conditions reported? | T-CRYSTAL-GROWTH 1 | Methods |
| P-43 | Measured vs nominal composition, including oxygen? | T-CRYSTAL-GROWTH 5 | TGA, EDS |
| P-44 | Homogeneity within a crystal and across the batch? | T-CRYSTAL-GROWTH 6 | oxygen inhomogeneity |
| P-45 | Which sample each measurement was made on? | T-CRYSTAL-GROWTH 8 | S1–S5, pellet, seven crystals |
| P-46 | Every peak assigned, reference pattern accounted for? | T-XRD 1 | Fig. 1f,g |
| P-47 | Detection limit for undetected phases? | T-XRD 2 | Fig. 1f |
| P-48 | Fit quality and plausibility of refined model shown? | T-XRD 6 | Fig. 1f,g; ED Tables |
| P-49 | Phase fractions with accuracy? | T-XRD 7 | Fig. 1g |
| P-50 | STEM specimen preparation and absence of preparation artefacts? | T-ELECTRON-MICROSCOPY 1 | FIB lamellae of reduced crystals |
| P-51 | Electron dose and beam-induced change? | T-ELECTRON-MICROSCOPY 2 | iDPC of reduced phase |
| P-52 | Imaging conditions and contrast interpretation (oxygen columns)? | T-ELECTRON-MICROSCOPY 3 | Fig. 1c,e |
| P-53 | How much of the sample was examined? | T-ELECTRON-MICROSCOPY 5 | Fig. 1b–e |
| P-54 | Composition measured on the samples whose properties are reported? | T-COMPOSITION-ANALYSIS 1 | TGA on powder vs crystals |
| P-55 | Oxygen measured by a suitable method? | T-COMPOSITION-ANALYSIS 5 | TGA |
| P-56 | Sampled volume and phase specificity? | T-COMPOSITION-ANALYSIS 6 | bulk TGA on mixture |
| P-57 | Order parameter or symmetry of the 94 K transition measured? | CL-PHASE-TRANSITIONS 1 | Fig. 2b |
| P-58 | Evidence fixing the order of the transition? | CL-PHASE-TRANSITIONS 4 | Fig. 2b hysteresis |
| P-59 | Transition width intrinsic or from inhomogeneity? | CL-PHASE-TRANSITIONS 7 | SC transition widths |
| P-60 | Yield: how many samples made, measured, showing the effect; best vs typical? | T-REPRODUCIBILITY 1 | Fig. 2 |
| P-61 | Independent preparations vs pieces of one? | T-REPRODUCIBILITY 2 | reduction batches |
| P-62 | Spread between samples related to measured properties? | T-REPRODUCIBILITY 3 | S3 vs S5 resistivity |
| P-63 | Ageing and handling (air exposure after reduction)? | T-REPRODUCIBILITY 5 | reduced crystals opened in air |
| P-64 | Model form and number of parameters justified? | T-MODEL-FITTING 1 | GL, phonon, α-model |
| P-65 | Correlations between fitted parameters? | T-MODEL-FITTING 2 | γn–β; α–fraction |
| P-66 | Residuals shown? | T-MODEL-FITTING 4 | Figs. 2d,g, 4b,c |
| P-67 | Fixed parameters and their effect? | T-MODEL-FITTING 6 | γ0 fixed by low-T value |
| P-68 | How were fitted uncertainties obtained? | T-MODEL-FITTING 7 | ±0.9, ±0.003 |

Dropped as not applicable: C-CONTROLS 2 (blinding; not customary in this field, noted only); T-SPECIFIC-HEAT 4, 5, 6 (no first-order transition analysed by Cp, no ac calorimetry, no DSC); T-MAGNETOMETRY 4, 7 (signal is large; no Curie–Weiss analysis); T-TRANSPORT 3, 4, 5 (no Hall data, no longitudinal MR claims); T-CRYSTAL-GROWTH 2, 3, 4, 7 (precursor phases are reported; no flux; single-grain anisotropy not claimed beyond H∥c); T-XRD 3, 4, 5, 8; T-ELECTRON-MICROSCOPY 4, 6; T-COMPOSITION-ANALYSIS 2, 3, 4, 7; CL-PHASE-TRANSITIONS 2, 3, 5, 6; T-REPRODUCIBILITY 4, 6, 7; T-MODEL-FITTING 3, 5, 8; C-STATISTICS beyond the items listed.

## Part B: Reference triage

Record checks were made with `scripts/verify_citations.py` on 39 references with DOIs found via Crossref (ref. 40 is a PhD thesis without identifier, not checked). Result: 38 match, 1 mismatch.

| Ref | Short citation | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|---|
| [9] | Pan et al., Nat. Mater. 21, 160 (2022), Nd6Ni5O12 films | comparison/benchmark (n = 5 SC in films, d8.8) | p. 3, 7 | matches | none found | high |
| [24] | Zhang et al., Nat. Phys. 13, 864 | theoretical basis for "n = 5 ... doping regime favorable" | p. 3, 8 | mismatch: year cited 2016, record 2017; first-author initial cited Y., record J. (Junjie) | none found | high |
| [26] | LaBollita & Botana, PRB 105, 085118 (2022) | theoretical basis (n = 5 vs infinite layer) | p. 3, 7 | matches | none found | medium |
| [27], [28], [29], [30] | Jung 2022; LaBollita 2021; Carrasco-Alvarez 2024; Pan Science 2026 | theory/films, one of several supports | p. 3, 7 | match | none found | low/medium |
| [8] | Chow et al., Nature 642, 58 (2025), "Bulk superconductivity ... SmNiO2" | one of several supports for prior nickelate SC; bears on "restricted to thin films" | p. 2 | matches | none found | high (bears on the novelty headline) |
| [17] | Li Q. et al., Commun. Mater. 1, 16 (2020) | source of a number (50.2 GPa), prior bulk failure | p. 2, 5 | matches | none found | medium |
| [18] | Wang B.-X. et al., PRMaterials 4, 084409 (2020) | one of several supports | p. 2 | matches | none found | low |
| [22] | Hu et al., Nat. Commun. 15, 5104 (2024) | basis for microcrack/disorder argument | p. 2–3 | matches | none found | low |
| [23] | Lacorre, JSSC 97, 495 (1992) | cited for prediction of cuprate-like SC | p. 3 | matches | none found | medium |
| [25] | Ferenc Segedin et al., Nat. Commun. 14, 1468 (2023) | sole support for "fluorite spacer ... against microcrack formation" | p. 3 | matches | correction (doi:10.1038/s41467-024-49984-6) | medium |
| [33], [34] | Zhao Sci. Bull. 2025; Wang Nat. Commun. 2026 | comparison for density-wave anomaly | p. 4–5 | match | none found | low |
| [36] | Liu et al., Nat. Mater. 24, 1221 (2025) | comparison/benchmark for Jc | p. 6 | matches | correction (doi:10.1038/s41563-025-02394-5) | medium |
| [37], [38] | Padamsee 1973; Johnston 2013 | basis of α-model method | p. 7, 18 | match | none found | medium |
| [39] | Tallon et al., PRB 83, 092502 (2011) | basis of entropy-balance method | p. 7, 18 | matches | none found | low |
| [40] | L. Li, PhD thesis, Princeton (2008) | basis of torque method | p. 16 | not checked (no identifier) | — | low |

Background, low priority, record matches unless noted: [1]–[7], [10]–[16] ([15] Ko et al. Nature 638, 935 carries a correction, doi:10.1038/s41586-026-10335-8; it is background here), [19]–[21], [31], [32], [35].

### Incomplete or placeholder citations

None found. Ref. [24] has the wrong year (2016; published 2017).

### Relevant work not cited

- arXiv:2609.19686 (17 Sep 2026), "Superconductivity at the metal-insulator phase boundary in a bulk nickelate at ambient pressure": reports ambient-pressure superconducting signatures, with low volume fraction, in bulk (La,Pr)4Ni3O8 and (La,Y)4Ni3O8 single crystals, posted about four weeks before this preprint. A reader would expect it to be discussed next to the "first realization" and "restricted to thin films" statements. Opened in this run (C-009).
- Later work: arXiv:2611.12788 (9 Nov 2026) reproduces the La6Ni5O16 HPHT synthesis and reports bulk SC in La5Ni4O10; it cannot be expected in this paper but is used by the review as later context and as a standard-practice example for magnetic background subtraction (C-010).
