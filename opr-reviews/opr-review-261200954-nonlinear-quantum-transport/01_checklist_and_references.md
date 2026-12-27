# Phase 1: Checklist and reference triage

Run in a single agent (no sub-agent tool was available in this session); Part A and Part B were both written by the main agent.

## Part A: Checklist

### Cards selected

Core cards (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards selected (paths relative to `references/checklists/`):

- `physics/condensed-matter/transport.md` (T-TRANSPORT): Hall, magnetoresistance, carrier density and mobility, contacts.
- `physics/condensed-matter/quantum-oscillations.md` (T-QUANTUM-OSCILLATIONS): SdH oscillations, quantum lifetime, Dingle ratio.
- `physics/condensed-matter/quantum-transport.md` (T-QUANTUM-TRANSPORT): quantized Hall plateaus and the claimed ν = 8/3 state.
- `physics/condensed-matter/field-effect-devices.md` (T-FIELD-EFFECT-DEVICES): top-gated density tuning, gate leakage.
- `physics/methods/low-noise-electronics.md` (T-LOW-NOISE-ELECTRONICS): lock-in detection at the second harmonic, phase.
- `physics/methods/model-fitting.md` (T-MODEL-FITTING): scaling fits, Dingle fit, model "fitting" in Fig. 4.
- `physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): orientation comparison rests on one device per orientation.
- `physics/methods/sample-environment.md` (T-SAMPLE-ENVIRONMENT): field-parity claims depend on accurate ±B.
- `physics/methods/cryogenics-thermometry.md` (T-CRYOGENICS-THERMOMETRY): temperature-dependence analysis 1.7–15 K.

Folders read and not used: none further. Considered and not selected: CL-TOPOLOGICAL-SEMIMETALS (the nonlinear signal is not attributed to band topology), T-THERMAL-TRANSPORT (thermoelectric effects are estimated, not measured), T-SCANNING-PROBE (AFM used only for morphology, no claim rests on it), quantum-information/semiconductor spin qubits (no qubit is measured).

Technique with no card: second-harmonic (nonlinear, nonreciprocal) transport and its scaling analysis. Ad hoc items P-53 to P-55 cover it.

### Items

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAIL-1 | All figures |
| P-2 | Is analysis and simulation code available, or described well enough to rewrite? | C-AVAIL-2 | Fig. 3 scaling, Fig. 4 simulation |
| P-3 | Does each reported quantity carry an uncertainty? | C-UNC-1 | p, µ, τq, α, d, slopes, ratio, phase |
| P-4 | Are uncertainties propagated into derived quantities? | C-UNC-2 | Dingle ratio, d, a(B) |
| P-5 | Is calibration of instruments (current, gain) described? | C-UNC-3 | Absolute V2ω, R2ω |
| P-6 | Is there a comparison in which the effect should be absent, shown absent? | C-CTRL-1 | B = 0 transverse; ungated or other reference device |
| P-7 | Were steps taken against expectation shaping data (blinding, fixed analysis)? | C-CTRL-2 | Choice of fields, "selected low-field intervals" |
| P-8 | Is every ordinary alternative tested by measurement? | C-CTRL-3 | Origin of 2ω signal; skew scattering; spin texture |
| P-9 | For tier-3 claims, is the evidence strong enough to exclude ordinary explanations? | C-EVID-1 | ν = 8/3 claim |
| P-10 | Does more than one independent measurement support each headline claim? | C-EVID-2 | Headlines |
| P-11 | Does each conclusion correspond to a specific result, stated no more strongly? | C-EVID-3 | Abstract and Sec. IV |
| P-12 | Does any value lie beyond established limits? | C-EVID-4 | Mobility, FQH at 1.7 K |
| P-13 | Is each processing step described (background, symmetrization, digitization)? | C-PROC-1 | Dingle fit; even/odd; Fig. 2 digitization |
| P-14 | Is unprocessed data shown alongside processed? | C-PROC-2 | Fig. 1, S8 |
| P-15 | Do features survive changes in processing? | C-PROC-3 | Phase shift; ν = 8/3 feature |
| P-16 | Same quantity, same value everywhere? | C-CONS-1 | µ, τ, notation of α's |
| P-17 | Can derived numbers be recomputed? | C-CONS-2 | τt, Dingle, kF, d, P, ratios |
| P-18 | Does each figure show what the text says? | C-CONS-3 | Fig. 1–4, S6, S7 |
| P-19 | Do separate measurements show different data? | C-CONS-4 | S6 vs Fig. 1; S10 vs S11 |
| P-20 | Is the number of independent samples stated? | C-STAT-1 | Devices per orientation |
| P-21 | Are effect sizes given with uncertainties? | C-STAT-2 | Slopes, ratio |
| P-22 | Are analysis choices (which data shown, which fields) disclosed? | C-STAT-3 | Six fields at peaks/valleys; phase intervals |
| P-23 | Is the scatter consistent with the measurement? | C-STAT-4 | Fig. 3, S10 |
| P-24 | Which contacts carried current and sensed voltage, and are contacts ohmic under conditions used? | T-TRANSPORT-1 | S6, S7 |
| P-25 | How was resistance converted to resistivity and fields (geometric factors)? | T-TRANSPORT-2 | L = 200 µm, W = 35 µm |
| P-26 | How was the Hall signal separated from offsets (±B, ±I)? | T-TRANSPORT-3 | Rxy, Ryxx |
| P-27 | Which model converts Hall data to p and µ; single-carrier assumption tested? | T-TRANSPORT-4 | S2.B |
| P-28 | Does the result not depend on which contact pairs are used; uniform current? | T-TRANSPORT-5 | S6 |
| P-29 | Excitation level and frequency stated; result independent of them? | T-TRANSPORT-6 | Fig. 1(e,f), S9 |
| P-30 | Oscillations against 1/B, with background and field window stated? | T-QUANTUM-OSCILLATIONS-1 | S3, Dingle |
| P-31 | Density from frequency: degeneracy assumed, agrees with Hall? | T-QUANTUM-OSCILLATIONS-4 | S2.B |
| P-32 | Effective mass from temperature dependence, or assumed? | T-QUANTUM-OSCILLATIONS-5 | m* = 0.065 m0 |
| P-33 | Quantum lifetime from field dependence of amplitude shown, kept apart from transport lifetime? | T-QUANTUM-OSCILLATIONS-6 | τq = 0.53 ps |
| P-34 | For a claimed quantized Hall state: ρxx vanishing, Rxy plateau, temperature? | T-QUANTUM-TRANSPORT-2 | ν = 8/3 claim; Rxy plateaus |
| P-35 | Gate leakage small compared with channel current? | T-FIELD-EFFECT-DEVICES-4 | Keithley leakage measurement |
| P-36 | Density from capacitance vs Hall: do they agree? | T-FIELD-EFFECT-DEVICES-5 | p(Vg) |
| P-37 | How are source, sample and lock-ins grounded (single-ended vs differential)? | T-LOW-NOISE-ELECTRONICS-1 | Drive configuration |
| P-38 | Is the signal with sample response removed shown (pickup background)? | T-LOW-NOISE-ELECTRONICS-2 | 2ω background |
| P-39 | Which lock-in output is plotted, how was the reference phase set? | T-LOW-NOISE-ELECTRONICS-5 | S4.B, Fig. S8 |
| P-40 | Time constant, filter, sweep rate stated? | T-LOW-NOISE-ELECTRONICS-6 | All field sweeps |
| P-41 | Harmonic not produced by heating, source distortion or overload? | T-LOW-NOISE-ELECTRONICS-7 | 2ω signal origin |
| P-42 | Gain chain calibrated; rms vs amplitude stated? | T-LOW-NOISE-ELECTRONICS-8 | R2ω magnitudes |
| P-43 | Is the model functional form stated and justified, parameters matched to data? | T-MODEL-FITTING-1 | Eq. (2) scaling; Eq. (3) model |
| P-44 | Are residuals shown? | T-MODEL-FITTING-4 | Fig. 3(e,f), S4 fit |
| P-45 | Which parameters were fixed, and how do results change? | T-MODEL-FITTING-6 | b, c; λ, α's, m* |
| P-46 | How were fitted uncertainties obtained? | T-MODEL-FITTING-7 | a(B), α |
| P-47 | How many devices made, measured, showing the effect; typical or best? | T-REPRODUCIBILITY-1 | [100] vs [110] |
| P-48 | Are replicates from independent preparations? | T-REPRODUCIBILITY-2 | Devices |
| P-49 | Is variation between devices related to measured properties? | T-REPRODUCIBILITY-3 | λ as device-specific "directional bias" |
| P-50 | How was the field at the sample determined; remanent field? | T-SAMPLE-ENVIRONMENT-1 | Parity decomposition |
| P-51 | Sweep direction and rate stated; both directions shown? | T-SAMPLE-ENVIRONMENT-3 | Field sweeps |
| P-52 | Is the sample at the thermometer's temperature during measurements? | T-CRYOGENICS-THERMOMETRY-2 | Temperature series |
| P-53 | Was gate-capacitive modulation of the carrier density by the drive and Hall potentials, which yields V ∝ I² in the quantum Hall regime of gated 2D systems, estimated or tested? Benchmark: Iwakiri et al. [46] (C-001). | ad hoc | Origin of 2ω signal, parity, phase |
| P-54 | Is a scaling law of second-order response vs σ applied only where σ is tuned through the scattering time (e.g. phonons, B = 0), with all coefficients including the intercept fitted and reported? Benchmarks: Du et al. [62] (C-002); Kang et al. [34] (C-008). | ad hoc | Fig. 3, D-claims |
| P-55 | Is the sign change of the 2ω response under current reversal at fixed probes shown, separately from probe reversal? Benchmark: Kang et al. [34] (C-008). | ad hoc | S3.A |

Card items dropped as not applicable: T-TRANSPORT none dropped; T-QUANTUM-OSCILLATIONS 2, 3, 7, 8 (one frequency, no angle study, no Berry phase, no pulsed field); T-QUANTUM-TRANSPORT 1, 3, 4, 5, 6, 7 (no point contacts, interference, WAL fits, nonlocal, dots or noise); T-FIELD-EFFECT-DEVICES 1, 2, 3, 6, 7, 8 (no transistor figures of merit, no electrolyte gating); T-LOW-NOISE-ELECTRONICS 3, 4; T-MODEL-FITTING 2, 3, 5, 8; T-REPRODUCIBILITY 4–7; T-SAMPLE-ENVIRONMENT 2, 4, 5; T-CRYOGENICS-THERMOMETRY 1, 3, 4, 5, 6, 7 (PPMS at ≥ 1.7 K; claims do not hinge on absolute calibration).

## Part B: Reference triage

Record checks were run with `scripts/verify_citations.py` on 22 references for which an identifier was found (DOIs found by Crossref bibliographic search where the paper gives none). All 22 matched (first author, year; titles agree where the paper gives one). No correction, expression of concern or retraction was reported on any of them.

| Ref | Short citation | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|---|
| [46] | Iwakiri et al., PRR 5, L032046 (2023) | Closest prior work: V ∝ I² in the quantum Hall regime of a gated 2DEG; source of an alternative mechanism | Sec. I | matches (doi:10.1103/PhysRevResearch.5.L032046) | none | high |
| [62] | Du et al., Nat. Commun. 10, 3047 (2019) | Theoretical basis of scaling law Eq. (2) | Sec. III.A | matches (doi:10.1038/s41467-019-10941-3) | none | high |
| [63] | He et al., Nat. Commun. 12, 698 (2021) | One of several supports for Eq. (2) | Sec. III.A | matches | none | medium |
| [64] | Huang et al., PRB 111, 155127 (2025) | One of several supports for Eq. (2) (T-odd scaling) | Sec. III.A | matches | none | medium |
| [54] | Das Sarma & Hwang, PRB 88, 035439 (2013) | Theoretical basis for α ≈ 1.5 ⇒ remote impurities | Sec. II.B, III.B | matches (title not given in paper) | none | high |
| [55] | Su et al., PRMaterials 1, 044601 (2017) | One of several supports (remote scattering in Ge/SiGe) | Sec. II.B | matches | none | medium |
| [56] | Stehouwer et al., APL 123, 092101 (2023) | One of several supports | Sec. II.B | matches | none | low |
| [57] | Myronov et al., Mater. Today 90, 314 (2025) | One of several supports | Sec. II.B | matches | none | low |
| [44] | Nakazawa et al., arXiv:2601.13510 | Theoretical basis: nonlinear SdH depends on spin texture | Sec. I | matches | none | high |
| [58] | Huang et al., PRL 123, 206602 (2019) | Sole support for statement on SOI/LL mixing and FQH gaps "in Ge/SiGe 2DHG" | Sec. II.B | matches (title not given in paper) | none | high |
| [65] | Miserev & Sushkov, PRB 95, 085431 (2017) | Theoretical basis for electrostatic λ term (S8) | Sec. III.B; SM ref. [12] | matches | none | high |
| [18] | Abadillo-Uriel et al., PRL 131, 097002 (2023) | Theoretical basis for strain-gradient λ term (S8) | Sec. III.B; SM ref. [11] | matches | none | medium |
| [34] | Kang et al., Nat. Mater. 18, 324 (2019) | Background; used here as benchmark for scaling practice | Sec. I | matches | none | medium |
| [33] | Ma et al., Nature 565, 337 (2019) | Background (nonlinear Hall) | Sec. I | matches | none | low |
| [47] | Kalappattil et al., PRL 136, 096603 (2026) | Prior nonlinear quantum oscillations (novelty context) | Sec. I | matches | none | low |
| [43] | Kar et al., PRX 14, 011022 (2024) | Background | Sec. I | matches | none | low |
| [53] | Yan et al., Nat. Commun. 14, 1758 (2023) | Normalized Hall plateaus | Sec. II.B | matches | none | low |
| [2], [61] | Du et al. 2021; Atencia et al. 2026 | Background | Sec. I, III.A | matches | none | low |
| SM [1] | Leturcq et al., arXiv:cond-mat/0107457 | Source of a number: ΔT ≈ 0.1–1 mK | S4.C | matches | none | high |
| SM [2], [3] | Possanzini et al., PRL 90, 176601 (2003); Liu et al., PRB 101, 075304 (2020) | Source of numbers: Sxx, Sxy | S4.C | matches | none | medium |

Background, low priority, record not checked (no identifier in the paper and no lookup attempted): [1], [3]–[17], [19]–[32], [35]–[42], [45], [48]–[51], [59], [60]; SM [4]–[18] other than those above. None of the references whose record was checked failed to match.

### Incomplete or placeholder citations

- Ref. [52]: "See Supplemental Material at [URL will be inserted by publisher]" — a placeholder; the material itself is appended to the PDF.
- m* = 0.065 m0 (S2.D) and the RSOI coefficients in Table I are given without a source.

### Relevant work not cited

None named beyond what is cited. The most relevant prior work for an alternative explanation, Iwakiri et al. [46], is cited, but only for the sensitivity of nonlinear signals to field and contact configuration (Sec. I); its proposed mechanism is not discussed (see P-53).
