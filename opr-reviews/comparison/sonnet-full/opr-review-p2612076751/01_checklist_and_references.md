# Phase 1: Checklist and reference triage

Concerns restated at intake: none (standard review). No sub-agent was available in this tool, so Part A was done in the main agent.

## Part A: Checklist

### Cards selected

Core cards, all used (paths relative to `references/checklists/`): core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md.

Technique and claim cards selected, with paths:

- physics/condensed-matter/transport.md (T-TRANSPORT): resistivity, Hall, MR, AMR.
- physics/condensed-matter/optical-spectroscopy.md (T-OPTICAL-SPECTROSCOPY): reflectivity, Kramers-Kronig, optical conductivity, Drude.
- physics/condensed-matter/magnetometry.md (T-MAGNETOMETRY): chi(T), M(B), Curie-Weiss.
- physics/condensed-matter/specific-heat.md (T-SPECIFIC-HEAT): C(T), Schottky hump, TN anomaly.
- physics/condensed-matter/crystal-growth.md (T-CRYSTAL-GROWTH): Bi-flux crystals, phase purity.
- physics/condensed-matter/topological-semimetals.md (CL-TOPOLOGICAL-SEMIMETALS): negative LMR, Hall nonlinearity, Dirac/Weyl comparison.
- physics/methods/first-principles-evidence.md (T-FIRST-PRINCIPLES-EVIDENCE): DFT used to support interpretation.
- physics/methods/model-fitting.md (T-MODEL-FITTING): multiband Hall fits, Drude-Lorentz fit, AMR harmonic fit.
- physics/condensed-matter/quantum-transport.md (T-QUANTUM-TRANSPORT): item 4 only, HLN fit.
- physics/methods/reproducibility-across-samples.md (T-REPRODUCIBILITY-ACROSS-SAMPLES): one or few crystals.
- physics/methods/sample-environment.md (T-SAMPLE-ENVIRONMENT): field, sweep history.
- physics/condensed-matter/phase-transitions.md (CL-PHASE-TRANSITIONS): items 1 and 3, the TN claim.

Techniques with no card: angular magnetoresistance (harmonic decomposition in a rotator); the multiband Hall method is covered by T-TRANSPORT item 4 and T-MODEL-FITTING. Three ad hoc items are written for angular magnetoresistance (P-66 to P-68).

Items dropped as plainly not applicable: T-OPTICAL-SPECTROSCOPY items 1, 2, 5, 7 (absorption and Tauc gaps, ellipsometry, THz); T-MAGNETOMETRY items 1 to 4 and 6 (moment extraction detail, holder background, contamination, detection limit, demagnetization; the moments are large and none is a claim); T-SPECIFIC-HEAT items 3 to 6 (relaxation coupling, sharp transitions, ac and DSC methods); T-CRYSTAL-GROWTH item 2 (solid-state reaction completeness); CL-TOPOLOGICAL-SEMIMETALS items 2, 4, 6 (no ARPES, no quantum oscillations, no second-harmonic Hall); T-QUANTUM-TRANSPORT items 1-3, 5-7; T-REPRODUCIBILITY items 3-7 (kept as one combined item); T-SAMPLE-ENVIRONMENT items 4, 5; CL-PHASE-TRANSITIONS items 2 and 4-7.

### Checklist items

Core cards.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described precisely enough to be repeated (fits, KK, DFT)? | C-AVAILABILITY 2 | Secs. II, III |
| P-3 | Does each reported quantity carry an uncertainty and a stated way of obtaining it? | C-UNCERTAINTY 1 | all fitted values |
| P-4 | Are uncertainties carried into derived quantities (n, mu, sigma_dc, wp)? | C-UNCERTAINTY 2 | Secs. III.B, III.D |
| P-5 | Is the calibration of each instrument described (thermometry, field, reflectance reference)? | C-UNCERTAINTY 3 | Sec. II.A |
| P-6 | Is there a comparison in which the claimed effect should be absent (a non-magnetic analogue, a paramagnetic-state control)? | C-CONTROLS 1 | Secs. III.B, III.C |
| P-7 | Were steps taken against expectation shaping the data (ordering, blinding, fixed analysis)? | C-CONTROLS 2 | fits and sign changes |
| P-8 | Is each ordinary alternative to each headline interpretation tested by a measurement? | C-CONTROLS 3 | Secs. III.B, III.C, V |
| P-9 | Is every processing step described (symmetrization, KK, Drude-Lorentz, harmonic fits)? | C-PROCESSING 1 | Secs. II.A, III |
| P-10 | Are unprocessed data shown or available for headline results? | C-PROCESSING 2 | Figs. 2, 3, S4 |
| P-11 | Do the features survive reasonable changes of processing choices (number of harmonics, KK extrapolation, Drude components)? | C-PROCESSING 3 | Secs. III.C, III.D |
| P-12 | Is the evidence proportioned to each tier-3 or exceptional claim? | C-EVIDENCE 1 | no tier-3 claim; applied to FS reconstruction |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | headline claims 2, 5, 7 |
| P-14 | Does each conclusion correspond to a result stated no more strongly than that result? | C-EVIDENCE 3 | Abstract, Sec. V |
| P-15 | Does any value lie beyond established limits (free-ion moment, Dulong-Petit)? | C-EVIDENCE 4 | Sec. III.A |
| P-16 | Does each quantity have the same value and units everywhere (geometry, plane labels, free-ion moment)? | C-CONSISTENCY 1 | whole paper and SM |
| P-17 | Can the quoted numbers be recomputed from the values given? | C-CONSISTENCY 2 | Secs. III.A, III.B, III.D |
| P-18 | Does each figure show what the text says it shows? | C-CONSISTENCY 3 | Figs. 2, 3, S4 |
| P-19 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Fig. 3 vs Fig. S4; Fig. 5 |
| P-20 | Is the number of independent samples stated for each result? | C-STATISTICS 1 | all |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | AMR amplitudes, fit parameters |
| P-22 | Are analysis choices (which fields, which fits, which data shown) disclosed? | C-STATISTICS 3 | Secs. III.B, III.C |
| P-23 | Is the scatter in keeping with the measurement and the error bars? | C-STATISTICS 4 | Figs. S3(f), 5 |

Technique and claim cards.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-24 | Are the contact layout, terminal configuration and ohmic behaviour stated? | T-TRANSPORT 1 | Sec. II.A |
| P-25 | How was resistance converted to resistivity (dimensions, formula)? | T-TRANSPORT 2 | Sec. II.A |
| P-26 | How was the Hall signal separated from offsets and is the raw signal shown? | T-TRANSPORT 3 | Sec. III.B |
| P-27 | Which model converts Hall data into n and mu, and are rho_xx and rho_xy used together with parameter uncertainties? | T-TRANSPORT 4 | Sec. III.B, SM S3 |
| P-28 | Is uniform current flow shown, especially for LMR at high mobility (jetting)? | T-TRANSPORT 5 | Fig. 2(c) |
| P-29 | Are excitation level, frequency and heating stated and tested? | T-TRANSPORT 6 | Sec. II.A |
| P-30 | How was the reflectance put on an absolute scale and what about sample size and diffraction at long wavelengths? | T-OPTICAL-SPECTROSCOPY 3 | Sec. II.A |
| P-31 | Are KK extrapolations stated and is the sensitivity of the claimed features to them shown? | T-OPTICAL-SPECTROSCOPY 4 | Sec. II.A, Fig. 4 |
| P-32 | Is polarization and anisotropy handled (cubic sample, microscope optics)? | T-OPTICAL-SPECTROSCOPY 6 | Sec. II.A |
| P-33 | For carrier density, scattering rate and spectral weight from sigma1: model, fit range, alternatives, cut-off dependence? | T-OPTICAL-SPECTROSCOPY 8 | Sec. III.D |
| P-34 | How was moment normalized to molar susceptibility and with what uncertainty? | T-MAGNETOMETRY 5 | Sec. III.A |
| P-35 | For Curie-Weiss quantities: definition, range, terms, field and protocol? | T-MAGNETOMETRY 7 | Sec. III.A |
| P-36 | Are sample mass and addenda given for the heat capacity? | T-SPECIFIC-HEAT 1, 2 | Sec. III.A |
| P-37 | How were the lattice and Schottky parts determined and subtracted? | T-SPECIFIC-HEAT 7 | Fig. 1(d) |
| P-38 | Is the anomaly size and entropy balance checked against the expected value? | T-SPECIFIC-HEAT 8 | Fig. 1(d) |
| P-39 | Is the growth route reported in full (starting purity, profile, separation from flux)? | T-CRYSTAL-GROWTH 1 | Sec. II.A |
| P-40 | Were competing phases and flux residues (Bi) checked for? | T-CRYSTAL-GROWTH 3, 4 | Sec. II.A |
| P-41 | Was composition measured on the crystals, by a method with suitable accuracy? | T-CRYSTAL-GROWTH 5; T-COMPOSITION-ANALYSIS 1 | Sec. II.A, Fig. S1(c) |
| P-42 | Is homogeneity within a crystal and among crystals shown? | T-CRYSTAL-GROWTH 6 | Sec. II.A |
| P-43 | Is the measured specimen a single grain (orientation-dependent claims)? | T-CRYSTAL-GROWTH 7 | Sec. III.C |
| P-44 | Is it stated which crystal each data set came from and that characterization was on the same specimen? | T-CRYSTAL-GROWTH 8 | all |
| P-45 | Does the paper show where nodes lie relative to the Fermi level and what protects them (for the Dirac/Weyl comparison)? | CL-TOPOLOGICAL-SEMIMETALS 1 | Secs. III.D, IV |
| P-46 | Are current jetting and other origins of negative LMR excluded, with the angular and field dependences expected for a chiral anomaly? | CL-TOPOLOGICAL-SEMIMETALS 3 | Sec. III.B |
| P-47 | How is an anomalous Hall term separated from the ordinary Hall signal? | CL-TOPOLOGICAL-SEMIMETALS 5 | Sec. III.B, Fig. 2(d) |
| P-48 | Is the MR weighed against ordinary multiband and compensation explanations? | CL-TOPOLOGICAL-SEMIMETALS 7 | Sec. III.B |
| P-49 | Is the functional named and justified for the quantity that carries the claim? | T-FIRST-PRINCIPLES-EVIDENCE 1 | Sec. II.B, IV |
| P-50 | Convergence, pseudopotentials and library versions? | T-FIRST-PRINCIPLES-EVIDENCE 2 | Sec. II.B |
| P-51 | Does the structural model correspond to the sample (relaxed vs measured lattice parameter, AFM order)? | T-FIRST-PRINCIPLES-EVIDENCE 3 | Sec. IV |
| P-52 | How is the 4f correlation treated, how was U chosen, and does the conclusion hold over a range? | T-FIRST-PRINCIPLES-EVIDENCE 4 | Sec. II.B, IV |
| P-53 | Is SOC included and were magnetic configurations compared, not assumed? | T-FIRST-PRINCIPLES-EVIDENCE 5 | Sec. IV |
| P-54 | Are calculated gaps compared with measurements while allowing for the functional's gap error? | T-FIRST-PRINCIPLES-EVIDENCE 6 | Sec. IV, Fig. S6 |
| P-55 | Does the calculation test the interpretation (field-dependent Fermi surface, transport) or only illustrate it? | T-FIRST-PRINCIPLES-EVIDENCE 7 | Sec. IV |
| P-56 | Is the model (number of bands, oscillators) justified and matched to what the data resolve? | T-MODEL-FITTING 1 | SM S3, Fig. 4(b), Eq. 2 |
| P-57 | Are correlations between fitted parameters reported? | T-MODEL-FITTING 2 | SM S3 |
| P-58 | Are weights and error model stated and matched to the noise? | T-MODEL-FITTING 3 | SM S2, S3, S4 |
| P-59 | Are residuals shown across the full range and goodness judged by more than one number? | T-MODEL-FITTING 4 | Figs. S3, S4(a), 4(b) |
| P-60 | Which criterion prefers three bands over two, or an added harmonic or component? | T-MODEL-FITTING 5 | SM S3, Sec. III.C |
| P-61 | Which parameters were fixed or bounded and what happens when they change? | T-MODEL-FITTING 6 | SM S2, S3 |
| P-62 | Is the HLN formula's regime (dimensionality, field range) shown to apply and is the prefactor interpretable? | T-QUANTUM-TRANSPORT 4 | SM S2 |
| P-63 | How many samples were made and measured, and are they independent preparations? | T-REPRODUCIBILITY 1, 2 | all |
| P-64 | Are field history, sweep direction and rate and the field calibration stated? | T-SAMPLE-ENVIRONMENT 1-3 | Figs. 2, 3 |
| P-65 | Is the TN claim tied to an order parameter measurement and a bulk thermodynamic signature of consistent size? | CL-PHASE-TRANSITIONS 1, 3 | Sec. III.A |

Ad hoc items for angular magnetoresistance. These have no benchmark source I could open; they are marked as unverified judgement.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-66 | Are the phases phi2 and phi4 fixed by crystal symmetry or left free, and if free, is a "sign change" of C2 or C4 distinguishable from a phase shift of pi? | ad hoc (unverified judgement) | Eq. 2, Fig. S4(c,d) |
| P-67 | Are higher harmonics (C6, C8) tested when the fit leaves systematic residuals, and does C4 depend on that choice? | ad hoc (unverified judgement) | Fig. S4(a) |
| P-68 | Is the crystal alignment error stated and is the same crossover seen on a second rotation plane or second crystal? | ad hoc (unverified judgement) | Figs. 3, S4, S5 |

## Part B: Reference triage

Record checks: all 61 references with a DOI were looked up with `scripts/verify_citations.py` (Crossref) from a list I built (DOIs found by Crossref bibliographic search, not given in the paper). Result: 61 matches on first author, year and, where the reference text gave one, title. The script reported no correction or retraction on any. Crossref searches did return erratum records for [48] (Phys. Rev. Lett. 123, 079901, 2019) and [59] (Phys. Rev. B 94, 039901, 2016); I did not open them (background references only). [11], [35] (supplement placeholder, "URL will be inserted by publisher") and [55] (textbook) were not checked for lack of an identifier.

Many references here are 2025 and 2026 items ([27], [30], [31], [34]); the record checks found them. [31] and [30] also appear on arXiv under 2026 dates; they were not read.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [46] Hutt et al., GdPtBi optical conductivity | comparison and benchmark (linear sigma1, plasma frequency, phonons) | Sec. III.D, IV, Abstract | matches | none found | high |
| [16] Al-Sawai et al. | theoretical basis (trivial order in LuPtSb, lattice-parameter dependence) | Intro, Sec. IV | matches | none found | high |
| [56] Liu et al., Na3Bi film | source of n(T) proportional to T^3 | Sec. III.D | matches | none found | high |
| [57]-[59] Ashby, Tabert (two) | theoretical basis of W_D proportional to T^2 | Sec. III.D | matches | [59] erratum record exists | high (as a group, abstract level) |
| [51] Chorsi et al. | support for W_D proportional to T^2 (Cd3As2) | Sec. III.D | matches | none found | high |
| [52] Xu et al., TaAs | support for W_D proportional to T^2 (TaAs) | Sec. III.D | matches | none found | high |
| [53], [54] Joshi, Mansur | comparison: "comparable optical responses" | Sec. III.D | matches | none found | medium |
| [60] Rodionov and Syzranov | one of several supports for renormalized Drude weight | Sec. III.D | matches | none found | medium |
| [43], [44] Dhital, Malick | support for Fermi-surface modification in the AFM state under field | Sec. III.B | matches | none found | medium |
| [36] Tanner | basis of the Kramers-Kronig method | Sec. II.A | matches | none found | medium |
| [45], [47] Popovic, Hermet | support for the phonon assignment (with [46]) | Sec. III.D | matches | none found | low |
| [62] Feng et al. | functional dependence of HH band order | Sec. IV | matches | none found | low |
| [6], [29] Pavlosiuk, Dan | basis of HLN usage and of Schottky comparison | Sec. III.A, SM S2 | matches | none found | low |
| [37] Kuzmenko (RefFIT) | tool for the Drude-Lorentz fits | Sec. II.A | matches | none found | low |

Background (low priority, record matches, no notices found): [1]-[5], [7]-[10], [12]-[15], [17]-[28], [30]-[34], [38]-[42], [48]-[50], [58], [61], [63], [64]. [48] carries an erratum record (not opened). [11] and [55] not checked (no identifier).

### Incomplete or placeholder citations

- [35] is a placeholder ("URL will be inserted by publisher") for the Supplemental Material; the supplement was appended to the PDF, so it was available.
- Ref. [55] gives "Vol. 70 (2001)" for M. Fox, Optical Properties of Solids; a series volume number of the Oxford Master Series is not a journal volume (cosmetic; not checked further).
- Text sentence in Sec. III.B: "for temperatures ranging from 450 K" is evidently 4-50 K (SM S3 says 4-50 K).
- [27] is a Phys. Rev. B 113 (2026) article; the record check found it.

### Relevant work not cited

- G. Eguchi and S. Paschen, Phys. Rev. B 99, 165128 (2019) (arXiv:1609.04134), a scheme for magnetotransport analysis with two carrier types that uses rho_xx and rho_xy together; a reader would expect it where multiband parameters are extracted from the Hall conductivity alone. Cited in the T-TRANSPORT card. Opened in this run (C-014).
- N. P. Ong and S. Liang, Nat. Rev. Phys. 3, 394 (2021) (arXiv:2010.08564), analysis of current-jetting artifacts in longitudinal magnetoresistance of semimetals, relevant to the LMR in Fig. 2(c). Opened in this run (C-015).
