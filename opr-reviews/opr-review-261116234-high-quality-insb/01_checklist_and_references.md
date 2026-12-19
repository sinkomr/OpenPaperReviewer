# Phase 1: Checklist and reference triage

Run without sub-agents (no sub-agent tool in this session); cards were selected and read in the main context.

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and method cards whose `applies_when` matches:

- T-ELECTRON-MICROSCOPY `physics/condensed-matter/electron-microscopy.md` (structure, defects, interfaces, morphology from TEM/STEM/SEM).
- T-ANALYTICAL-EM `physics/condensed-matter/analytical-electron-microscopy.md` (EDS maps, line scans, As ~4%).
- T-THIN-FILM-GROWTH `physics/condensed-matter/thin-film-growth.md` (MBE growth of heterostructures; interface quality).
- T-TRANSPORT `physics/condensed-matter/transport.md` (two-terminal conductance, contact resistance, mobility).
- T-FIELD-EFFECT-DEVICES `physics/condensed-matter/field-effect-devices.md` (field-effect mobility extraction, back gate).
- T-QUANTUM-TRANSPORT `physics/condensed-matter/quantum-transport.md` (conductance plateaus, quantum dots).
- T-MODEL-FITTING `physics/methods/model-fitting.md` (mobility fit of G(VBG)).
- T-REPRODUCIBILITY-ACROSS-SAMPLES `physics/methods/reproducibility-across-samples.md` (one device / one sample per result; "representative" wire).

Considered and not selected: T-CRYOGENICS-THERMOMETRY (no claim rests on a temperature value), T-COMPOSITION-ANALYSIS (composition is from EDS only, covered by T-ANALYTICAL-EM), T-CRYSTAL-GROWTH (bulk), quantum-information/majorana-modes (no Majorana claim is made). Technique used with no card: self-catalyzed vapour-liquid-solid nanowire growth (the thin-film card covers only part of it); ad hoc items AH-1 to AH-3 below.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | all |
| P-2 | Is the analysis (fits, EDS quantification, g-factor) described well enough to repeat? | C-AVAILABILITY 2 | Fig. 3g/j, Fig. 5 |
| P-3 | Does each reported quantity carry an uncertainty? | C-UNCERTAINTY 1 | lengths, diameters, μ, C, g, As % |
| P-4 | Are uncertainties carried into derived quantities (C into μ; Rs, Rfilter, contact resistance into plateau values)? | C-UNCERTAINTY 2 | D-01, D-05, D-07 |
| P-5 | Is calibration described (BEP gauge, substrate temperature, EDS standards)? | C-UNCERTAINTY 3 | Methods |
| P-6 | Is there a control comparison where the effect should be absent? | C-CONTROLS 1 | flux series; catalyst conversion |
| P-7 | Were steps taken against expectation bias (choice of representative wire/device)? | C-CONTROLS 2 | Figs. 3-5 |
| P-8 | Is each ordinary alternative tested by a measurement? | C-CONTROLS 3 | B-04, C-01, D-06 |
| P-9 | Is each step from raw data to figure described? | C-PROCESSING 1 | Fig. 5 (Rfilter, contact R), Fig. 3 FFT |
| P-10 | Are unprocessed data shown for headline results? | C-PROCESSING 2 | Fig. 5f (after 1 kΩ subtraction) |
| P-11 | Do features survive reasonable processing changes (contact resistance value, fit range)? | C-PROCESSING 3 | D-01, D-05 |
| P-12 | Is evidence in proportion to the claim (tier-3 interface claim)? | C-EVIDENCE 1 | C-02, C-04 |
| P-13 | Does more than one independent method support each headline claim? | C-EVIDENCE 2 | C-01, D-06 |
| P-14 | Do abstract and conclusions match the results in scope? | C-EVIDENCE 3 | B-03, E-07..E-09, C-04 |
| P-15 | Does any value lie beyond established limits/best values, and is it discussed? | C-EVIDENCE 4 | μ, g |
| P-16 | Does each quantity have one value throughout? | C-CONSISTENCY 1 | V/III 1.5 vs 1.58; C 2.44 vs 2.4 |
| P-17 | Can derived numbers be recomputed from given values? | C-CONSISTENCY 2 | BEP ratios, growth rates, C |
| P-18 | Do figures show what the text says, with labels and scales? | C-CONSISTENCY 3 | Figs. 2-5 |
| P-19 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Fig. 4b-i, Fig. 2 |
| P-20 | Is the number of independent samples/devices stated? | C-STATISTICS 1 | all |
| P-21 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | flux effect on diameter |
| P-22 | Are choices of representative data disclosed? | C-STATISTICS 3 | "representative" wire, device |
| P-23 | Is scatter consistent with the measurement? | C-STATISTICS 4 | Fig. 5b fit, Fig. 2 spread |
| P-24 | Is TEM specimen preparation described and its artefacts excluded? | T-ELECTRON-MICROSCOPY 1 | Figs. 3, 4 |
| P-25 | Is electron dose reported, and beam damage excluded? | T-ELECTRON-MICROSCOPY 2 | Figs. 3, 4 |
| P-26 | Are imaging conditions given and contrast interpretation (atom types, columns) justified? | T-ELECTRON-MICROSCOPY 3 | Fig. 4 "In and Sb atoms" |
| P-27 | Are FFT/diffraction patterns' area and zone axis stated? | T-ELECTRON-MICROSCOPY 4 | Figs. 3c, 4e |
| P-28 | How much of the sample was examined for defect-free/uniformity claims? | T-ELECTRON-MICROSCOPY 5 | C-01, C-05 |
| P-29 | SEM conditions given for morphology claims? | T-ELECTRON-MICROSCOPY 6 | Fig. 2 |
| P-30 | Is EDS geometry/thickness accounted for? | T-ANALYTICAL-EM 1 | Fig. 3g/j |
| P-31 | Are peak assignments checked for overlaps (In L / Sb L lines are close)? | T-ANALYTICAL-EM 2 | Fig. 3f-j |
| P-32 | Is quantification method, uncertainty and detection limit given? | T-ANALYTICAL-EM 3 | As ~4%, "predominantly In", "near zero" Ga/As |
| P-33 | Is the signal shown to come from the analysed feature (not grid, surface, oxide)? | T-ANALYTICAL-EM 4 | Ga/As in InSb, O shell |
| P-34 | Is the interaction volume compared with the feature size (interface width)? | T-ANALYTICAL-EM 5 | Fig. 3j |
| P-35 | Were maps denoised/processed? | T-ANALYTICAL-EM 6 | Fig. 3f,i |
| P-36 | Is dose on the analysed area reported for EDS? | T-ANALYTICAL-EM 8 | Fig. 3 |
| P-37 | Are growth conditions given to repeat the growth (temperature measurement, fluxes, cooldown)? | T-THIN-FILM-GROWTH 1 | Methods |
| P-38 | How were growth rates/thicknesses (here lengths) calibrated and measured? | T-THIN-FILM-GROWTH 2 | Fig. 2 |
| P-39 | Is composition measured on the grown material rather than assumed from fluxes? | T-THIN-FILM-GROWTH 4 | As, Ga in InSb |
| P-40 | Is the strain state at the heterointerface measured? | T-THIN-FILM-GROWTH 5 | C-02 |
| P-41 | Is interface chemical width measured? | T-THIN-FILM-GROWTH 6 | C-03, C-04 |
| P-42 | Is the signal shown to come from the InSb and not the stem/substrate? | T-THIN-FILM-GROWTH 7 | Fig. 3 EDS, devices |
| P-43 | Terminal configuration and ohmic contacts shown? | T-TRANSPORT 1 | Fig. 5 |
| P-44 | Geometry entering the conversion (L, diameter) measured? | T-TRANSPORT 2 | D-01 |
| P-45 | Excitation level/heating effect checked? | T-TRANSPORT 6 | 10 mV bias at <50 mK |
| P-46 | Mobility extraction model, gate range of fit and capacitance stated? | T-FIELD-EFFECT-DEVICES 1 | D-01, D-02 |
| P-47 | Contact resistance separated and its gate dependence checked? | T-FIELD-EFFECT-DEVICES 2 | D-01 |
| P-48 | Forward and backward sweeps and hysteresis shown? | T-FIELD-EFFECT-DEVICES 3 | D-01 |
| P-49 | Gate leakage shown small? | T-FIELD-EFFECT-DEVICES 4 | D-01 |
| P-50 | Carrier density source stated? | T-FIELD-EFFECT-DEVICES 5 | D-01 |
| P-51 | Mobility compared on equal terms with other devices? | T-FIELD-EFFECT-DEVICES 8 | D-03 |
| P-52 | Series resistance subtracted for plateaus determined independently, and valid across range? | T-QUANTUM-TRANSPORT 1 | D-05, D-06 |
| P-53 | Coulomb-blockade conditions and stability diagrams shown for QDs? | T-QUANTUM-TRANSPORT 6 | D-08 (S5 missing) |
| P-54 | Fit model stated and number of free parameters matched to data? | T-MODEL-FITTING 1 | D-01 |
| P-55 | Parameter correlations (μ, Rs, Vth) reported? | T-MODEL-FITTING 2 | D-01 |
| P-56 | Residuals and goodness of fit shown? | T-MODEL-FITTING 4 | Fig. 5b |
| P-57 | Fixed parameters (C, Rfilter) and their effect on result shown? | T-MODEL-FITTING 6 | D-01 |
| P-58 | Uncertainties of fitted parameters obtained how? | T-MODEL-FITTING 7 | D-01 |
| P-59 | How many samples/devices made and measured; best vs typical? | T-REPRODUCIBILITY 1 | all |
| P-60 | Replicates from independent growth runs/devices? | T-REPRODUCIBILITY 2 | Fig. 2, devices |
| P-61 | Variation between samples related to measured properties? | T-REPRODUCIBILITY 3 | Fig. 2 yield |
| P-62 | Preparation details enough for another lab? | T-REPRODUCIBILITY 4 | Methods |
| P-63 | Ageing/oxidation history stated (oxide shell)? | T-REPRODUCIBILITY 5 | D-04 |
| P-64 | Comparison with other labs' values accounts for spread and conditions? | T-REPRODUCIBILITY 6 | D-03, D-07 |
| AH-1 | Is coherence of the 14.6%-mismatched axial interface assessed against the critical-diameter expectation for free-standing nanowires (Fourier-filtered HRTEM or strain mapping)? | ad hoc; benchmark Glas 2006 [C-017] | C-02 |
| AH-2 | Are nanowire length and diameter versus growth time measured over many wires and more than two time points before a linear dependence is claimed? | ad hoc; benchmark Dubrovskii and Leshchenko 2022 [C-008] | B-03 |
| AH-3 | Is the g-factor from QPC plateaus obtained with an energy calibration (lever arm) from bias spectroscopy? | ad hoc; benchmark Kammhuber et al. 2016 [C-002] | D-07 |

Dropped as not applicable: T-THIN-FILM-GROWTH 3 (no RHEED used), 8 (no ALD); T-TRANSPORT 3, 4 (no Hall data), 5 (no four-terminal/MR geometry); T-FIELD-EFFECT-DEVICES 6, 7 (no electrolyte gating); T-QUANTUM-TRANSPORT 2, 3, 4, 5, 7 (no quantum Hall, interference, WL/WAL, nonlocal or noise data); T-ANALYTICAL-EM 7 (no EELS fine structure); T-MODEL-FITTING 3, 5, 8 (no weighting/model-comparison/instrument-response issue arises); T-REPRODUCIBILITY 7 (no round robin).

## Part B: Reference triage

Records of all 36 references were checked with `scripts/verify_citations.py` after DOIs were found by Crossref bibliographic search: 35 match. Ref. [28] was reported as a first-author mismatch; the record's author is "S. Noor Mohammad", cited as "Mohammad, S. N.", so this is a name-order artefact and the record matches. Ref. [10] (Op het Veld et al., Commun. Phys. 2020) carries a correction notice (doi:10.1038/s42005-021-00578-4); it is background only.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [36] Gül et al., Nanotechnology 26, 215202 (2015) | basis of method (mobility fit, FEM capacitance); comparison | p. 15 | matches | none | high |
| [31] So et al., Nanotechnology 28, 135704 (2017) | prior foreign-catalyst-free MBE InSb (novelty framing) | pp. 5 | matches | none | high |
| [30] Arif et al., Nanomaterials 10, 494 (2020) | prior self-catalyzed InSb; defects/window claim | p. 5 | matches | none | medium |
| [32] Anandan et al., J. Cryst. Growth 522, 30 (2019) | prior self-catalyzed InSb | p. 5 | matches | none | medium |
| [33] Dukhan et al., J. Phys.: Conf. Ser. 2086, 012005 (2021) | sole support for Ga droplets trapping adatoms | p. 10 | matches | none | medium |
| [34] Dubrovskii et al., Tech. Phys. Lett. 50, 106 (2024) | theoretical basis, flux effect | p. 11 | matches | none | medium |
| [35] Dubrovskii and Leshchenko, Nanomaterials 12, 1698 (2022) | theoretical basis, VS radial deposition | p. 12 | matches | none | medium |
| [25] Bar-Sadan et al., Nano Lett. 12, 2352 (2012) | one of several supports: catalyst impurities | p. 4 | matches | none | medium |
| [26] Breuer et al., Nano Lett. 11, 1276 (2011) | one of several supports: catalyst impurities | p. 4 | matches | none | medium |
| [27] Zhang et al., Nano Lett. 13, 3897 (2013) | one of several supports: self-catalyzed advantages | p. 4 | matches | none | low |
| [28] Mohammad, J. Appl. Phys. 110, 084310 (2011) | one of several supports: self-catalyzed advantages | p. 4 | matches (name order) | none | low |
| [16] Mandl et al., Nanotechnology 22, 145603 (2011) | background: direct (Au-free self-seeded) InSb growth | p. 4 | matches | none | medium (prior Au-free InSb on several substrates) |

Background, low priority, records checked: [1]-[9], [11]-[15], [17]-[24], [29]; all match. [10] matches and carries a correction notice (background only).

### Incomplete or placeholder citations

- The Sb-surfactant statement (p. 5, "Sb acts as a surfactant; under ultra-high vacuum conditions, Sb strongly suppresses axial growth") has no citation.
- The abstract's statement that MBE InSb studies are limited "due to an extremely narrow parameter window for the growth and reproducibility" has no citation in the abstract or introduction.
- Supplementary items S1-S6 are cited but absent (see 00_extraction.md §6).

### Relevant work not cited

- Fan et al., Nanoscale 7, 14822 (2015) [C-004]: quantum dots in Au-seeded gas-source MBE InSb nanowires, g-factors 18-48. A reader would expect it for the claim that MBE InSb studies are limited, and for comparison of g ≈ 25 and of QD results in MBE InSb.
- Gül et al., Nano Lett. 17, 2690 (2017) [C-018]: hard induced superconducting gap in MOVPE-grown InSb wires with superconductor deposited ex situ after surface cleaning. Relevant to the claim that MOCVD wires have unavoidable interface disorder. (Gazibegovic et al., Nature 548, 434 (2017) [C-003] was first listed here and removed because it was retracted in 2022.)
- Kammhuber et al., Nano Lett. 16, 3482 (2016) [C-002]: conductance quantization at zero field in InSb nanowires; g-factors from bias spectroscopy; benchmark for the quasi-ballistic and g-factor claims.
- Badawy et al., Nano Lett. 19, 3575 (2019) [C-005]: stemless InSb nanowires with average mobility 4.4×10⁴ cm²/Vs and the observation that stem material is incorporated into InSb segments. Relevant to the mobility comparison and the As/Ga incorporation.
- Glas, Phys. Rev. B 74, 121302 (2006) [C-017]: critical dimensions for coherent axial heterointerfaces in nanowires; relevant to the dislocation-free interface claim.
