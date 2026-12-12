# Phase 1: Checklist and reference triage

Run note: this agent had no tool for spawning sub-agents, so Part A was done in the main context rather than by a card-selector sub-agent.

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:
- `references/checklists/physics/condensed-matter/transport.md` (T-TRANSPORT): resistivity, Hall, MR.
- `references/checklists/physics/condensed-matter/quantum-transport.md` (T-QUANTUM-TRANSPORT): weak antilocalization fits.
- `references/checklists/physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): PLD films, strain, property attributed to film vs substrate.
- `references/checklists/physics/condensed-matter/xrd.md` (T-XRD): θ-2θ, rocking curves, RSM.
- `references/checklists/physics/condensed-matter/photoelectron-spectroscopy.md` (T-PHOTOELECTRON-SPECTROSCOPY): Ta 4f oxidation states.
- `references/checklists/physics/condensed-matter/scanning-probe-microscopy.md` (T-SCANNING-PROBE): AFM roughness and step heights.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): HLN, three-carrier, Fermi-liquid and XPS fits.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): headline values from single films.

Techniques without a card: X-ray reflectivity (covered by thin-film item on thickness calibration); FESEM morphology (minor, no claim rests on it); the Rashba-parameter extraction from lso (covered by one ad hoc item below).

Items dropped as not applicable: T-QUANTUM-TRANSPORT 1-3, 5-7 (no plateaus, interference oscillations, nonlocal signals, dots or noise); T-THIN-FILM-GROWTH 3 (no RHEED shown) and 8 (not ALD); T-XRD 3, 5, 6, 7 (no intensity-based, size, refinement or phase-fraction claims); T-PHOTOELECTRON-SPECTROSCOPY 8 (no UPS); T-SCANNING-PROBE 1, 3-8 (no lateral sizes, MFM, KPFM, PFM or C-AFM); T-MODEL-FITTING 8 (widths not near resolution); T-REPRODUCIBILITY-ACROSS-SAMPLES 7 (no round robin); C-CONTROLS 2 (blinding is not standard for this kind of measurement; kept out).

### Items

| Item | Question (short) | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | Data statement p. 10 |
| P-2 | Is the analysis described well enough to redo? | C-AVAILABILITY 2 | HLN fits, αR, three-carrier fits |
| P-3 | Same quantity, same value everywhere? | C-CONSISTENCY 1 | ρ0/A/B text vs Table S1; thickness end points; "four" vs "five" orders |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | αR from lso; n from Hall slope; RRR |
| P-5 | Does each figure show what the text says? | C-CONSISTENCY 3 | Fig. 5(d) ranking; Fig. 6(d) n2DEG; Fig. 3(a) upturn |
| P-6 | Separate measurements show different data? | C-CONSISTENCY 4 | Fig. 3(a) and 3(b) optimal-condition curves |
| P-7 | Is there a control where the effect should be absent? | C-CONTROLS 1 | bare-substrate or insulating-substrate control for transport |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | WAL vs classical MR; Rashba vs EY; 2DEG vs substrate conduction |
| P-9 | Is tier-3 evidence strong enough? | C-EVIDENCE 1 | αR, "exceptionally strong SOC" |
| P-10 | Independent lines of evidence? | C-EVIDENCE 2 | 2DEG existence, Rashba |
| P-11 | Conclusions matched to results? | C-EVIDENCE 3 | abstract and conclusions |
| P-12 | Values beyond established limits? | C-EVIDENCE 4 | α ≈ 10⁶; RRR 3897; ρ(2 K) ~10⁻⁸ Ω cm |
| P-13 | Every processing step described? | C-PROCESSING 1 | symmetrization, Δσ conversion, fits |
| P-14 | Unprocessed data shown? | C-PROCESSING 2 | Rxx(B), Rxy(B) shown; Δσ derived |
| P-15 | Robustness to processing choices? | C-PROCESSING 3 | fixed parameters in Hall fit; HLN field range |
| P-16 | Number of samples stated? | C-STATISTICS 1 | one film per condition |
| P-17 | Effect sizes with uncertainties? | C-STATISTICS 2 | all fitted values |
| P-18 | Analysis choices disclosed? | C-STATISTICS 3 | which thickness shown, which lso used |
| P-19 | Scatter consistent with measurement? | C-STATISTICS 4 | n2DEG(T), BSO(T) |
| P-20 | Uncertainty stated? | C-UNCERTAINTY 1 | throughout |
| P-21 | Uncertainty carried through? | C-UNCERTAINTY 2 | αR from lso and m |
| P-22 | Calibration described? | C-UNCERTAINTY 3 | XRD angle, XPS energy scale |
| P-23 | Contacts and terminal configuration | T-TRANSPORT 1 | wire-bonded Al on film surface |
| P-24 | Geometry and thickness of conducting layer | T-TRANSPORT 2 | ρ computed with film thickness |
| P-25 | Hall offsets | T-TRANSPORT 3 | antisymmetrization p. 8 |
| P-26 | Hall model and its assumptions | T-TRANSPORT 4 | single-band and three-carrier fits |
| P-27 | Current homogeneity | T-TRANSPORT 5 | high-mobility MR |
| P-28 | Excitation, heating | T-TRANSPORT 6 | not stated |
| P-29 | WAL fit regime, free parameters, prefactor | T-QUANTUM-TRANSPORT 4 | Eq. 2, Fig. 5 |
| P-30 | Growth conditions complete | T-THIN-FILM-GROWTH 1 | Sec. II |
| P-31 | Thickness calibration | T-THIN-FILM-GROWTH 2 | XRR |
| P-32 | Film composition measured | T-THIN-FILM-GROWTH 4 | XPS only |
| P-33 | Strain state measured | T-THIN-FILM-GROWTH 5 | RSM, c vs thickness |
| P-34 | Interface abruptness, interdiffusion | T-THIN-FILM-GROWTH 6 | interfacial 2DEG claim |
| P-35 | Substrate contributions excluded | T-THIN-FILM-GROWTH 7 | all transport claims |
| P-36 | Phase identification | T-XRD 1 | Fig. 1(a), S3 |
| P-37 | Detection limit for absent phases | T-XRD 2 | "without secondary impurity phases" |
| P-38 | Angular calibration for lattice parameters | T-XRD 4 | c = 4.02-4.04 Å |
| P-39 | Oriented film evidence beyond θ-2θ | T-XRD 8 | φ-scan, RSM |
| P-40 | XPS charging | T-PHOTOELECTRON-SPECTROSCOPY 1 | conductive film, C 1s reference |
| P-41 | XPS energy referencing | T-PHOTOELECTRON-SPECTROSCOPY 2 | C 1s 284.8 eV |
| P-42 | XPS peak fitting constrained and shown | T-PHOTOELECTRON-SPECTROSCOPY 3 | Fig. 2 |
| P-43 | Chemical-state assignment basis | T-PHOTOELECTRON-SPECTROSCOPY 4 | Ta4+/Ta5+ |
| P-44 | Quantification | T-PHOTOELECTRON-SPECTROSCOPY 5 | Ta4+ % |
| P-45 | Surface sensitivity vs bulk claim | T-PHOTOELECTRON-SPECTROSCOPY 6 | Ta4+ as bulk valence |
| P-46 | Sample history, air exposure | T-PHOTOELECTRON-SPECTROSCOPY 7 | ex situ XPS |
| P-47 | AFM step heights | T-SCANNING-PROBE 2 | Fig. S2 terrace height |
| P-48 | Model form and number of components justified | T-MODEL-FITTING 1 | three-carrier, HLN+DB² |
| P-49 | Parameter correlations | T-MODEL-FITTING 2 | α, Bφ, BSO, D |
| P-50 | Weighting / error model | T-MODEL-FITTING 3 | all fits |
| P-51 | Residuals shown | T-MODEL-FITTING 4 | Figs. 5(a), 6(a), S7, S8 |
| P-52 | Model comparison | T-MODEL-FITTING 5 | three-carrier vs two-carrier; WAL vs classical |
| P-53 | Fixed parameters and their effect | T-MODEL-FITTING 6 | nSTA, µSTA, µSTO fixed |
| P-54 | How fitted uncertainties obtained | T-MODEL-FITTING 7 | none given |
| P-55 | Best vs typical sample, yield | T-REPRODUCIBILITY-ACROSS-SAMPLES 1 | 1200% MR, 3000 cm²/Vs |
| P-56 | Independent preparations | T-REPRODUCIBILITY-ACROSS-SAMPLES 2 | one film per condition |
| P-57 | Variation related to measured properties | T-REPRODUCIBILITY-ACROSS-SAMPLES 3 | thickness dependence |
| P-58 | Preparation details | T-REPRODUCIBILITY-ACROSS-SAMPLES 4 | Sec. II |
| P-59 | Ageing and sample history | T-REPRODUCIBILITY-ACROSS-SAMPLES 5 | not stated |
| P-60 | Comparison with other laboratories | T-REPRODUCIBILITY-ACROSS-SAMPLES 6 | αR, RRR, µ comparisons |
| P-61 | Is the spin-relaxation mechanism (D'yakonov-Perel, indicating Rashba, vs Elliott-Yafet) tested, e.g. by τso against momentum scattering time? Benchmark: Caviglia et al., PRL 104, 126803 (2010) [C-003]; Okuma et al., PRM 8, 015001 (2024) [C-005] | ad hoc | αR claim, p. 8 |

## Part B: Reference triage

Record checks: `scripts/verify_citations.py` run on the 45 references that carry a DOI or for which a DOI was found by Crossref bibliographic query (refs 29, 30, 31, 45, 58 had no DOI printed). All 45 records match. Notices found: [31] has an erratum (Corrigendum, Nature 2006, doi:10.1038/nature04773); [61] has a correction (doi:10.1063/5.0329983). Neither notice was read; [61] is background for the multi-carrier model form, and [31] is used only for a mobility comparison.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [28] = [37] Zhang et al., Small Science 2 (2021) | Source of the STA/STO 2DEG and ohmic-junction picture, RRR and ρ benchmarks, three-carrier Hall model | pp. 2, 5, 8, 9, 10 | matches; listed twice as [28] and [37] | none | high |
| [30] Okuma et al., Appl. Phys. Express 17, 093001 (2024) | Prior STA Rashba measurement; critical thickness; rocking-curve benchmark; cited for SrNbO3 αR | pp. 2, 3, 8; Fig. 5(d) | matches | none | high |
| [29] Zhang et al., PRB 108, 235114 (2023) | STA/KTO 2DEG; cited for high-resistivity oxygen-rich STA, carrier density, mobility | pp. 4, 8, 10 | matches | none | high |
| [43] Zhang et al., PRB 104, L161404 (2021) | Benchmark for large MR in STA and SrNbO3 | p. 7 | matches | none | medium |
| [59] Okuma et al., PRM 8, 015001 (2024) | SrNbO3 αR ≈ 1.0×10⁻¹² comparison; DP mechanism benchmark | p. 8 | matches | none | high (comparison for headline) |
| [56] Caviglia et al., PRL 104, 126803 (2010) | LAO/STO Rashba benchmark (BSO, Bφ ranges); Fig. 5(d) LAO/STO point | pp. 8, 9 | matches | none | high (benchmark for headline ranking) |
| [31] Ohtomo and Hwang, Nature 427, 423 (2004) | LAO/STO comparison for mobility "order of magnitude higher" | pp. 2, 10 | matches | erratum (2006) | high (main outside comparison for a headline mobility statement) |
| [45] Hikami, Larkin, Nagaoka, PTP 63, 707 (1980) | Theoretical basis of WAL fit | p. 7 | matches | none | medium (standard theory; used for its prefactor meaning) |
| [55], [57] Hurand 2015; Lin 2019 | LAO/STO and oxide BSO/Bφ ranges | p. 8 | matches | none | medium |
| [46]-[54] | Fig. 5(d) αR comparison points | Fig. 5(d) | matches (where DOI given; [50] not checked, no DOI) | none | medium |
| [58] Lee and Ramakrishnan, RMP 57, 287 (1985) | Dephasing exponent interpretation | p. 8 | matches | none | medium |
| [60], [61] | Multi-carrier Hall model form | p. 9 | [60] not checked (no DOI); [61] matches | [61] correction | medium |
| [62]-[64] | µSTO and nSTO values for oxygen-deficient STO | pp. 9-10 | [63] matches; [62], [64] not checked (no DOI printed) | none | medium |
| [41], [42], [38]-[40] | Fermi-liquid analysis | p. 6 | matches where checked | none | low |
| [65] Fujioka 2019 | Mobility comparison | p. 10 | matches | none | low |

Background, low priority (records match or not checked because no identifier): [1]-[27], [32]-[36], [39], [40], [44]. Not checked (no identifier printed): [1], [2], [4], [5], [6], [8], [9], [18], [21], [27], [33], [34], [39], [40], [44], [50], [60], [62], [64]. None of the checked background records showed a mismatch or notice except as listed above.

### Incomplete or placeholder citations

- [28] and [37] are the same paper listed twice.
- [30] (an SrTaO3 paper) is cited together with [59] for "αR = 1.0 × 10−12 eV·m reported for epitaxial films of the isostructural oxide SrNbO3" (p. 8).
- The Fig. 5(d) caption cites [30, 32, 46-54] but the figure does not show an SrTaO3 point from [30].
- No placeholder citations.

### Relevant work not cited

- G. Herranz et al., "High mobility in LaAlO3/SrTiO3 heterostructures: origin, dimensionality, and perspectives", PRL 98, 216803 (2007), doi:10.1103/PhysRevLett.98.216803 [C-004]: shows that growth of oxides on STO at low oxygen pressure creates three-dimensional high-mobility conduction through oxygen vacancies in the STO substrate, with low-temperature sheet resistance ~10⁻² Ω and Hall mobility ~10⁴ cm²/Vs. A reader would expect it because the paper's transport claims depend on separating film, interface and reduced-substrate conduction.
