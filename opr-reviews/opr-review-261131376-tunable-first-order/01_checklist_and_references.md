# Phase 1: Checklist and reference triage

Run note: the whole method was run in one agent (no sub-agent tool was available in this session); Part A was written by the main agent.

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards (paths relative to `references/checklists/`):

- `physics/condensed-matter/phase-transitions.md` (CL-PHASE-TRANSITIONS): the paper states the order of transitions (first-order) from hysteresis and negative compressibility.
- `physics/methods/sample-environment.md` (T-SAMPLE-ENVIRONMENT): the central transport claim rests on hysteresis between field-sweep directions.
- `physics/condensed-matter/transport.md` (T-TRANSPORT): Rxx, Rxy and Gxx maps on a Hall bar.
- `physics/condensed-matter/quantum-transport.md` (T-QUANTUM-TRANSPORT): quantum Hall regime transport.
- `physics/condensed-matter/van-der-waals-materials.md` (T-VAN-DER-WAALS): exfoliated, hBN-encapsulated pentalayer graphene; stacking order; hBN alignment.
- `physics/condensed-matter/field-effect-devices.md` (T-FIELD-EFFECT-DEVICES): dual- and single-gated devices; n and D from gate capacitances.
- `physics/methods/model-fitting.md` (T-MODEL-FITTING): TB/Hartree parameters and mean-field parameters chosen for agreement with data.
- `physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): two compressibility devices, one transport device.

Techniques used in the paper with no card: scanning single-electron-transistor (SET) local compressibility measurement and reconstruction of a Landau-level spectrum from it. Ad hoc items P-29 to P-32 cover them.

Cards considered and not selected: `cryogenics-thermometry.md` (no temperature dependence is reported or claimed; the missing temperature dependence of hysteresis is covered by P-14); `low-noise-electronics.md` (lock-in use is standard and no claim rests on a signal near the noise floor); `first-principles-evidence.md` (the band calculations are tight-binding, not first-principles; covered by T-MODEL-FITTING); `magnetometry.md` and `magnetic-imaging.md` (no magnetization is measured; "magnetic hysteresis" here is hysteresis in field of a transport quantity).

Card items dropped as not applicable: C-CONTROLS 2 (blinding; not customary for this kind of measurement, kept out); CL-PHASE-TRANSITIONS 5 and 6 (no exponents, no quantum-critical claim); T-QUANTUM-TRANSPORT 1, 3-7 (no conductance quantization, interference, WL, nonlocal, Coulomb blockade or noise claims); T-VAN-DER-WAALS 3, 5, 6 (no twist angle, strain/doping separation or contact claims); T-FIELD-EFFECT-DEVICES 1, 2, 4 partly, 6-8 (no mobility, threshold or electrolyte gating); T-SAMPLE-ENVIRONMENT 4, 5 (no strain cell; no atmosphere claim); T-MODEL-FITTING 3, 7, 8 (no least-squares fits reported); T-REPRODUCIBILITY-ACROSS-SAMPLES 6, 7 (no interlaboratory comparison).

### Items

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | Data availability ("upon reasonable request") |
| P-2 | Is the analysis (Hartree code, mean-field code, reconstruction) available or described well enough to repeat? | C-AVAILABILITY 2 | Methods |
| P-3 | Do quantities (parameters, D values, field ranges) agree across text, figures and Methods? | C-CONSISTENCY 1 | Methods TB parameters vs [19]; D values in Fig. 3 vs Fig. S3 |
| P-4 | Can the derived numbers (νLL, kT, mean-field formula) be recomputed? | C-CONSISTENCY 2 | Methods |
| P-5 | Do figures show what the text says (peaks reproduced, lower boundary of hysteresis shifts, sign changes)? | C-CONSISTENCY 3 | Fig. 1c, 3b, 3e |
| P-6 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Fig. 1b vs S1a (stated same), Fig. 2a vs S2c |
| P-7 | Is there a comparison where hysteresis should be absent (e.g., away from crossings, higher T, other D), shown to be absent? | C-CONTROLS 1 | Fig. 3b,e |
| P-8 | Are ordinary alternatives to intrinsic first-order hysteresis (sweep-rate, magnet lag, heating, charging) tested by measurement? | C-CONTROLS 3 | Fig. 3a |
| P-9 | Does more than one independent kind of measurement support each headline claim, on the same sample and conditions? | C-EVIDENCE 2 | compressibility (D1) vs transport (D3) |
| P-10 | Are abstract and conclusion statements no stronger than the results ("confirming", "establishes", "as expected")? | C-EVIDENCE 3 | abstract, Discussion |
| P-11 | Is each processing step described (shift before integration, zeroing of negative regions, ΔRxy definition)? | C-PROCESSING 1 | Methods, Fig. 1f, 3b |
| P-12 | Are unprocessed data shown alongside processed (raw Rxy for the maps; raw dµ/dn for Fig. 1f)? | C-PROCESSING 2 | Fig. 3a, 1d |
| P-13 | Do conclusions survive reasonable changes in processing or model parameters? | C-PROCESSING 3 | Fig. 1f, 2b |
| P-14 | Number of devices, sweeps and cooldowns stated; what counts as a replicate? | C-STATISTICS 1 | whole paper |
| P-15 | Are effect sizes (ΔRxy magnitudes, negative dµ/dn magnitudes) given with uncertainties? | C-STATISTICS 2 | Fig. 2, 3 |
| P-16 | Are choices of representative traces, D values and field windows disclosed? | C-STATISTICS 3 | Fig. 3a, 3e ("representative") |
| P-17 | Do reported quantities carry uncertainties? | C-UNCERTAINTY 1-2 | TB, mean-field parameters, valley splittings |
| P-18 | Are capacitances (Cb, Ct) and SET calibration described? | C-UNCERTAINTY 3 | Methods |
| P-19 | What evidence fixes the order of the transition, and is the hysteresis shown to belong to the sample, not the measurement? | CL-PHASE-TRANSITIONS 4 | Fig. 2, 3 |
| P-20 | Is the order parameter (subband/valley occupation) named and coupled to by a measurement? | CL-PHASE-TRANSITIONS 1 | Fig. 2d,e; Fig. 3 |
| P-21 | Sharp transition vs crossover; inhomogeneous broadening? | CL-PHASE-TRANSITIONS 2, 7 | Fig. 2a,f |
| P-22 | How was the field at the sample known, and was magnet remanence or lag characterized? | T-SAMPLE-ENVIRONMENT 1 | Fig. 3 |
| P-23 | Are sweep direction, range, rate and history stated, and is rate-dependence of the hysteresis shown? | T-SAMPLE-ENVIRONMENT 2-3 | Fig. 3 |
| P-24 | Contacts, Hall-bar geometry, Rxy offset/misalignment treatment, excitation dependence? | T-TRANSPORT 1, 3, 5, 6 | Methods, Fig. 3 |
| P-25 | Are Rxy plateaus and Rxx minima shown together in the QH regime where states are identified? | T-QUANTUM-TRANSPORT 2 | Fig. 3a, S3 |
| P-26 | Layer number and stacking order of each device determined and shown? | T-VAN-DER-WAALS 1-2 | Methods |
| P-27 | Dielectric environment and processing history stated; hBN alignment determined in D2? | T-VAN-DER-WAALS 4, 7, 8 | Methods, Fig. S2 |
| P-28 | Are n and D obtained from calibrated capacitances, and is gate hysteresis checked? | T-FIELD-EFFECT-DEVICES 3, 5 | Methods |
| P-29 | Is the mean-field/Hartree model form justified, are free/fixed parameters and their correlations stated, and is the model compared with alternatives? | T-MODEL-FITTING 1, 2, 4, 5, 6 | Fig. 1c, 2b, Methods |
| P-30 | How many devices show the effect; are compressibility and transport from devices with comparable properties; is the result typical? | T-REPRODUCIBILITY 1-3 | D1, D2, D3 |
| P-31 | Ad hoc (SET compressibility): is negative dµ/dn distinguished from artefacts of the SET–sample capacitive coupling and tip-induced doping, e.g. by checking that features follow filling factor and are independent of tip voltage/height? Benchmark: Zondiner et al., Nature 582, 203 (2020) [C-006]; unverified judgement where the benchmark text does not state it. | ad hoc | Fig. 2a, Methods |
| P-32 | Ad hoc (SET compressibility): is the identification of phase transitions from negative compressibility supported by a model whose parameters are physically reasonable and compared across positions/devices? Benchmark: Pierce et al., Nature Physics 21, 1237 (2025) [C-004]. | ad hoc | Fig. 2b-g |
| P-33 | Ad hoc (LL reconstruction): is the energy axis of a spectrum reconstructed by integrating dµ/dn validated against an independent dc µ measurement, with the effect of modifications quantified? Benchmark: Zondiner et al. [C-006] (µ obtained by integration of dµ/dn). | ad hoc | Fig. 1f, Methods |
| P-34 | Ad hoc (hysteresis in QH ferromagnets): is the hysteresis shown to vanish above an interaction-set temperature, as in the GaAs benchmark? Benchmark: Piazza et al., Nature 402, 638 (1999) [C-001]. | ad hoc | Fig. 3 |

## Part B: Reference triage

The paper's 28 references were checked with `scripts/verify_citations.py` (DOIs resolved by Crossref search where the paper gave none; arXiv identifiers for [16], [17]). All 28 records match. One record carries a notice: [10] (Zhou et al., Nature 598, 429 (2021)) has a correction (doi:10.1038/s41586-021-04181-z); it is background only.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [2] Piazza et al., Nature 402, 638 (1999) | comparison/benchmark; example of single-band hysteresis; "echoing" the strongest feature | pp. 1, 4 | matches | none found | high (framing claim F-01 and interpretation D-06 lean on it; it is the standard benchmark for first-order QH-ferromagnet hysteresis) |
| [25] Pierce et al., Nature Physics 21, 1237 (2025) | comparison; basis of interpreting negative-compressibility staircase as subband phase transitions; spatial contrast | pp. 4 | matches | none found | high (main outside support for C-03, C-10 and analogy for C-04) |
| [20] Stepanov et al., PRL 117, 076807 (2016) | basis of method for finite-D LL diagram; prior LL-crossing features | pp. 1, 3, 4, 5, 8 | matches | none found | high (basis of the finite-D LL diagram behind headline E-03) |
| [21] Datta et al., Nat. Commun. 8, 14518 (2017) | prior LL-crossing features in trilayer; attributed to QHF | pp. 1, 3, 4 | matches | none found | high (bears on novelty claim F-02) |
| [14] Chen et al., Nat. Commun. 14, 7925 (2023) | example of hysteresis in graphene multilayers from a single band | p. 1 | matches | none found | medium (bears on novelty claim F-02) |
| [26] Zondiner et al., Nature 582, 203 (2020) | basis of the mean-field model | p. 4 | matches | none found | medium (justifies a method choice) |
| [19] Koshino & McCann, PRB 83, 165443 (2011) | LL crossings in multilayers; source of TB parameters | pp. 1, 7 | matches | none found | medium (source of numbers for the model) |
| [27] Pierce et al., Nat. Phys. 17, 1210 (2021); [28] Park et al., Nature 592, 43 (2021) | basis of the mean-field model | p. 4 | matches | none found | low (one of several supports for the model) |
| [18], [23], [24] | band-structure and Hartree background | pp. 1, 2 | matches | none found | low |
| [22] Shi et al., PRL 120, 096802 (2018) | prior LL-crossing features in tetralayer | pp. 1, 3, 4 | matches | none found | low |

Background, low priority, records match: [1], [3]-[13], [15]-[17]. [10] carries a correction notice (background only, no claim leans on it).

### Incomplete or placeholder citations

None. Every bracketed citation has an entry. [24] is printed as "Physical Review B 79 (2009), 10.1103/physrevb.79.125443" without a page number (cosmetic).

### Relevant work not cited

None identified beyond the paper's own list. (The prior observations bearing on the novelty statement, [2], [14] and [21], are already cited by the paper; how the paper characterizes them is assessed under F-01 and F-02.)
