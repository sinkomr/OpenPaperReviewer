# Phase 1: Checklist and reference triage

Run in a single agent (no sub-agent tool was available in this session).

## Part A: Checklist

Cards selected (paths relative to `references/checklists/`):

- Core: `core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`
- `physics/condensed-matter/phase-transitions.md` (CL-PHASE-TRANSITIONS): quantum critical point, scaling collapse, critical exponents
- `physics/condensed-matter/superconductivity.md` (CL-SUPERCONDUCTIVITY): zero resistance, Tc definitions, critical fields and currents
- `physics/condensed-matter/exotic-ground-states.md` (CL-EXOTIC-GROUND-STATES): "density-wave-like" state
- `physics/condensed-matter/transport.md` (T-TRANSPORT): sheet resistance, Hall, V-I and dV/dI
- `physics/condensed-matter/van-der-waals-materials.md` (T-VAN-DER-WAALS): twisted graphene trilayer, twist angle
- `physics/condensed-matter/field-effect-devices.md` (T-FIELD-EFFECT-DEVICES): dual-gate density and displacement-field tuning
- `physics/condensed-matter/quantum-transport.md` (T-QUANTUM-TRANSPORT): weak-localization argument, Coulomb-blockade channel
- `physics/methods/cryogenics-thermometry.md` (T-CRYOGENICS-THERMOMETRY): 60 mK data, low-T saturation, electron temperature
- `physics/methods/model-fitting.md` (T-MODEL-FITTING): FTS collapse, two-channel conductance model
- `physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): one main device, second device in SM

Techniques without a card: finite-temperature scaling of an SIT specifically (covered in part by CL-PHASE-TRANSITIONS 5-6); BKT V-I analysis (covered in part by CL-SUPERCONDUCTIVITY 4). Ad hoc items for these are P-36 and P-37.

No user concerns (standard review).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data available, and where? | C-AVAILABILITY 1 | Data statement p. 9 |
| P-2 | Is the analysis (FTS, model fit) described well enough to repeat? | C-AVAILABILITY 2 | Fig. 2c, Fig. 4c |
| P-3 | Does each quantity have the same value everywhere (Rc, T*, Tc, saturation value, "universal")? | C-CONSISTENCY 1 | Abstract, pp. 3-9 |
| P-4 | Can derived numbers be recomputed (Rc/RQ, 6.8 kΩ vs RQ)? | C-CONSISTENCY 2 | p. 5, p. 6 |
| P-5 | Do figures show what the text says, with correct axes and units? | C-CONSISTENCY 3 | Figs. 1-4 |
| P-6 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 3c-e, 4b |
| P-7 | Is there a control comparison where the claimed effect should be absent? | C-CONTROLS 1 | Bosonic vs fermionic SIT |
| P-8 | Protection against expectation (analysis choices fixed in advance)? | C-CONTROLS 2 | FTS window |
| P-9 | Is each ordinary alternative tested by measurement, not only argued? | C-CONTROLS 3 | lnT, ZBA, Hall, high-bias convergence |
| P-10 | Is evidence for tier-3 claims strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Bosonic insulator, pairing at 6 K |
| P-11 | More than one independent kind of measurement per headline? | C-EVIDENCE 2 | All headlines (transport only) |
| P-12 | Conclusions no stronger than results? | C-EVIDENCE 3 | Abstract, Conclusions |
| P-13 | Any values beyond established limits? | C-EVIDENCE 4 | B∥ critical field vs Pauli limit |
| P-14 | Every processing step described? | C-PROCESSING 1 | Normalization by Rc, Tc criterion |
| P-15 | Unprocessed data shown for headline results? | C-PROCESSING 2 | Fig. 2 |
| P-16 | Do features survive reasonable processing changes (window, Bc)? | C-PROCESSING 3 | Fig. 2c |
| P-17 | Number of independent samples stated? | C-STATISTICS 1 | One device + SM |
| P-18 | Effect sizes with uncertainties? | C-STATISTICS 2 | zνB, Rc, T* |
| P-19 | Analysis choices (data shown, T window) disclosed? | C-STATISTICS 3 | FTS 0.3-1.1 K |
| P-20 | Scatter consistent with measurement? | C-STATISTICS 4 | Fig. 1d T* error bars |
| P-21 | Each quantity carries an uncertainty? | C-UNCERTAINTY 1 | zνB, Bc, Rc, T* |
| P-22 | Uncertainty carried into derived quantities? | C-UNCERTAINTY 2 | Rc/RQ, geometric factor |
| P-23 | Calibration described (thermometry, geometry, gate capacitance)? | C-UNCERTAINTY 3 | Methods |
| P-24 | Is the order parameter named and a measurement shown that couples to it? | CL-PHASE-TRANSITIONS 1 | Pairing amplitude vs phase |
| P-25 | Sharp transition or crossover? | CL-PHASE-TRANSITIONS 2 | T* |
| P-26 | Scaling: fitted range, how critical point fixed, sensitivity of exponents? | CL-PHASE-TRANSITIONS 5 | Fig. 2c |
| P-27 | Quantum criticality followed to low T over a wide range; disorder alternatives (e.g. Griffiths) considered? | CL-PHASE-TRANSITIONS 6 | Fig. 2 |
| P-28 | Transition width intrinsic or inhomogeneity? | CL-PHASE-TRANSITIONS 7 | Fig. 1b, puddle model |
| P-29 | Zero resistance within stated resolution, residual value? | CL-SUPERCONDUCTIVITY 1 | Fig. 1a, 2a |
| P-30 | Definition of Tc and agreement between criteria? | CL-SUPERCONDUCTIVITY 4 | Tc 20% vs TBKT |
| P-31 | Critical field and current criteria stated? | CL-SUPERCONDUCTIVITY 5 | Ic, Bc, B∥ 4.6 T |
| P-32 | For a claimed density wave, is a static long-range modulation shown? | CL-EXOTIC-GROUND-STATES 7 | ν = 2.5 peak |
| P-33 | Terminal configuration and ohmic contacts stated? | T-TRANSPORT 1 | Methods |
| P-34 | Geometry factor for sheet resistance stated? | T-TRANSPORT 2 | Rc/RQ, 6.8 kΩ vs RQ |
| P-35 | Hall signal separated from offsets (field-antisymmetrization), raw transverse signal shown? | T-TRANSPORT 3 | Fig. 2b inset |
| P-36 | Excitation level, heating and frequency independence shown, including dc-bias heating? | T-TRANSPORT 6 | Fig. 3, Fig. 4b |
| P-37 | Twist angle determined in the finished device and its homogeneity across contacts shown? | T-VAN-DER-WAALS 2-3 | θ = 1.30°, 1.26° |
| P-38 | Device images and clean-region evidence? | T-VAN-DER-WAALS 4 | "clean" claim |
| P-39 | Carrier density from gate capacitance or Hall, and do they agree? | T-FIELD-EFFECT-DEVICES 5 | ν axis |
| P-40 | Weak-localization argument: regime and alternatives (interaction corrections) allowed for? | T-QUANTUM-TRANSPORT 4 | p. 5 lnT argument |
| P-41 | Coulomb-blockade conditions shown where a Coulomb-blockade channel is invoked? | T-QUANTUM-TRANSPORT 6 | Model, p. 8 |
| P-42 | Thermometer and calibration covering 60 mK? | T-CRYOGENICS-THERMOMETRY 1 | Methods |
| P-43 | Electron temperature measured, not assumed? | T-CRYOGENICS-THERMOMETRY 3 | Low-T saturation, Fig. 2a |
| P-44 | RF filtering and thermalization of lines? | T-CRYOGENICS-THERMOMETRY 5 | Low-T saturation |
| P-45 | Model form and number of free parameters justified? | T-MODEL-FITTING 1 | Two-channel model |
| P-46 | Parameter correlations, residuals, goodness of fit? | T-MODEL-FITTING 2, 4 | FTS and model |
| P-47 | Fixed parameters and how fitted uncertainties were obtained? | T-MODEL-FITTING 6-7 | zνB, Bc |
| P-48 | How many devices were made and measured, and is the shown device typical? | T-REPRODUCIBILITY-ACROSS-SAMPLES 1 | One main device |
| P-49 | Are replicates independently prepared devices? | T-REPRODUCIBILITY-ACROSS-SAMPLES 2 | θ = 1.26° device |
| P-50 | Comparison with SITs reported elsewhere made against their spread? | T-REPRODUCIBILITY-ACROSS-SAMPLES 6 | Rc, zνB vs literature |
| P-51 | Ad hoc: is the SIT collapse tested with both the crossing-point drift (Bc(T)) and the derivative method, and is the "quantum Griffiths" alternative (T-dependent crossing, diverging zν) examined over the lowest temperatures available? | ad hoc; benchmark ref [64] of the paper (C-007) | Fig. 2b-c |
| P-52 | Ad hoc: for BKT, is the V ~ I³ criterion supported by the full α(T) evolution and is Tc(R) consistent with a Halperin-Nelson fit? | ad hoc; benchmark ref [53] of the paper (C-009; unverified judgement) | Fig. 1e |

Dropped card items: CL-SUPERCONDUCTIVITY 2, 3, 6 (shielding, heat capacity, impurity phases: not feasible or relevant for a single-sheet gated moiré device; absence is not held against the paper); CL-PHASE-TRANSITIONS 3, 4 (bulk thermodynamics, first-order evidence: not applicable to a 2D gated device); CL-EXOTIC-GROUND-STATES 1-6, 8 (magnetic, spin-liquid, ferroic, nematic claims not made); T-TRANSPORT 4-5 (no carrier density or mobility from Hall is claimed; current-direction homogeneity folded into P-37); T-VAN-DER-WAALS 1, 5-8 (layer number not in doubt; no spectroscopy; processing and dielectric environment not leaned on); T-FIELD-EFFECT-DEVICES 1-4, 6-8 (no FET figures of merit, solid gates); T-QUANTUM-TRANSPORT 1-3, 5, 7 (no plateaus, interference, nonlocal or shot-noise claims); T-CRYOGENICS-THERMOMETRY 2, 4, 6, 7 (folded into P-42 to P-44); T-MODEL-FITTING 3, 5, 8; T-REPRODUCIBILITY-ACROSS-SAMPLES 3-5, 7.

## Part B: Reference triage

Record check: all reference-list entries with a findable identifier (69 entries) were checked with `scripts/verify_citations.py` (Crossref and arXiv). All 69 "match" (first author, year, title). Ref [23] was looked up separately in Crossref (doi:10.1126/science.adv8376, Science 391, 79-83) and matches. Refs [47] (Supplemental Material placeholder) and [70] (textbook) were not checked. Notices: Crossref lists a correction on [7] (doi:10.1038/s41563-020-00917-w) and a correction entry on [50]; neither reference supports a claim the review relies on.

| Ref | Short citation | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|---|
| [34] | Fisher, Weichman, Grinstein, Fisher, PRB 40, 546 (1989) | Theoretical basis: bosonic SIT, RQ critical resistance | pp. 2, 3, 5 | matches | none | high |
| [62] | Fisher, PRL 65, 923 (1990) | Theoretical basis: field-tuned dirty-boson SIT, Rc ~ RQ, scaling | pp. 5 | matches | none | high |
| [68] | Steiner, Breznay, Kapitulnik, PRB 77, 212501 (2008) | Main support for zνB and "quantum percolation" link to Bose insulator | pp. 5, 6 | matches | none | high |
| [69] | Lee, Wang, Kivelson, PRL 70, 4130 (1993) | Source of quantum-percolation exponent (sole theory support for zν ≈ 2.3 interpretation) | p. 6 | matches | none | high |
| [67] | Efetov, Tschersich, PRB 67, 174205 (2003) | Basis of lnT and ZBA interpretation, Coulomb-blockade channel | pp. 5, 6, 8 | matches | none | high |
| [66] | Lee, Ramakrishnan, RMP 57, 287 (1985) | Basis of the argument that WL is suppressed by field | p. 5 | matches | none | high |
| [64] | Mahapatra et al., arXiv:2507.10687 (2025) | Comparison: prior SIT in twisted trilayer graphene | p. 5 | matches | none | high (closest prior work on the same system) |
| [71] | Feigel'man, Larkin, Skvortsov, PRB 61, 12361 (2000) | Basis of model: Andreev dissipation, E_C* | p. 8 | matches | none | medium |
| [72] | Feigel'man, Larkin, Chem. Phys. 235, 107 (1998) | Basis of model: proximity-coupled array | p. 8 | matches | none | medium |
| [40] | Sacépé, Feigel'man, Klapwijk, Nat. Phys. 16, 734 (2020) | Background on bosonic vs fermionic SIT; non-universal Rc | pp. 2, 5 | matches | none | medium |
| [36] | Kim, Lee, PRB 54, 13152 (1996) | Comparison: granular In/InOx SIT, soft gap | pp. 3, 7 | matches | none | medium |
| [52], [53] | Kosterlitz-Thouless (1973); Hebard-Fiory (1983) | Basis of BKT criterion | p. 3 | matches | none | medium |
| [30] | Arora et al., Nature 583, 379 (2020) | Attribution of resistance peak to symmetry breaking | p. 4 | matches | none | medium |
| [54], [55] | Isobe-Yuan-Fu PRX 2018; Jiang et al. Nature 2019 | Support for density-wave interpretation | p. 4 | matches | none | medium |
| [63] | Cao et al., Science 372, 264 (2021) | Comparison: prior SIT in moiré graphene | p. 5 | matches | none | medium |
| [65] | Palstra et al., PRL 61, 1662 (1988) | Contrast: thermally activated behaviour | p. 5 | matches | none | low |
| [17] | Cao et al., Nature 595, 526 (2021) | Background (Pauli-limit violation in moiré graphene) | p. 2 | matches | none | low |

Background, low priority (record matches unless named): [1]-[6], [7] (correction notice on record), [8]-[16], [18]-[29], [31]-[33], [35], [37]-[39], [41]-[46], [48]-[51] ([50] has a correction entry), [56]-[61], [70] (not checked: textbook, no identifier).

### Incomplete or placeholder citations

- [47] is a placeholder: "See Supplemental Material at [URL will be inserted by publisher]". The Supplemental Material is cited for eight separate notes and was not supplied.
- "U/t ~1" (p. 2) has no citation.

### Relevant uncited work

- B. L. Altshuler, A. G. Aronov, P. A. Lee, "Interaction effects in disordered Fermi systems in two dimensions", PRL 44, 1288 (1980) (C-008): the electron-electron-interaction correction gives a lnT resistance that, unlike weak localization, is not removed by a magnetic field. A reader would expect it to be addressed where the paper rules out WL as the origin of the lnT insulating behaviour (p. 5).
