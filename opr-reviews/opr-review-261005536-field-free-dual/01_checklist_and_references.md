# Phase 1: Checklist and reference triage

Run in a single agent (no sub-agent tool was available in this session).

## Part A: Checklist

### Cards selected

- Core (all): `references/checklists/core/availability.md` (C-AVAILABILITY), `core/consistency.md` (C-CONSISTENCY), `core/controls.md` (C-CONTROLS), `core/evidence.md` (C-EVIDENCE), `core/processing.md` (C-PROCESSING), `core/statistics.md` (C-STATISTICS), `core/uncertainty.md` (C-UNCERTAINTY).
- `references/checklists/physics/condensed-matter/transport.md` (T-TRANSPORT): the paper's evidence is current-voltage characteristics.
- `references/checklists/physics/methods/cryogenics-thermometry.md` (T-CRYOGENICS-THERMOMETRY): measurements at 80–100 mK in a dilution refrigerator under strong microwave drive.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): Schottky fit, extended Tien-Gordon fit, RSJ simulation are used to support claims.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): main data on one device, one more device for reproducibility.
- `references/checklists/physics/methods/low-noise-electronics.md` (T-LOW-NOISE-ELECTRONICS): preamplifiers, oscilloscope averaging, "noise floor" statements in AC rectification.
- `references/checklists/physics/methods/sample-environment.md` (T-SAMPLE-ENVIRONMENT): QP data at a Fraunhofer minimum (B = 17 mT), field-free claim, hysteresis between sweep directions.

Techniques with no card: the superconducting diode effect and its efficiency metrics; photon-assisted tunnelling and microwave amplitude/phase calibration of a two-tone drive. Ad hoc items below cover them.

Cards considered and not used: CL-SUPERCONDUCTIVITY (the paper does not claim a material superconducts), T-QUANTUM-TRANSPORT (no conductance quantization, interference oscillations or shot noise claims), T-ELECTRON-MICROSCOPY (SEM only shows device layout).

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data availability, p. 10 |
| P-2 | Is the analysis/simulation code available or described well enough to re-implement? | C-AVAILABILITY 2 | Tien-Gordon and RSJ simulations, SI 5–7 |
| P-3 | Does each quantity have the same value wherever it appears (Vac at the ideal condition, VBD, RN·A, RSJ parameters, P*mw)? | C-CONSISTENCY 1 | Figs. 2, 3f, 8, 12, 14; SI 1, 3, 6; Methods |
| P-4 | Can derived numbers (βC, ωp, Ir, C, VBD, η) be recomputed from the given values? | C-CONSISTENCY 2 | SI 1, 4, 6 |
| P-5 | Does each figure show what the text says (e.g. "sinusoidal" ηS(θ), axes of Supp. Fig. 12)? | C-CONSISTENCY 3 | Figs. 3c, 12 |
| P-6 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 2a/b, 4a/Ext. 7, 8 |
| P-7 | Is there a control where the effect should be absent and is shown absent (single-tone drive, θ = 0, π)? | C-CONTROLS 1 | Ext. Fig. 6, Fig. 3c |
| P-8 | Were steps taken against expectation bias (e.g. how θ was defined)? | C-CONTROLS 2 | Methods |
| P-9 | Is each ordinary alternative for the headline interpretation tested (classical adiabatic rectification/ratchet vs quantum interference; heating)? | C-CONTROLS 3 | Title; SI 5–6 |
| P-10 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Efficiency comparison; absolute diode |
| P-11 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Throughout |
| P-12 | Does each conclusion correspond to a result stated no more strongly? | C-EVIDENCE 3 | Abstract, Conclusions |
| P-13 | Does any value exceed established limits or best reported values, and is that addressed? | C-EVIDENCE 4 | η ≈ 1 claims vs prior diodes |
| P-14 | Is each processing step (Gaussian smoothing, averaging, normalisation of Vac) described? | C-PROCESSING 1 | SI 3, 5.3; Methods |
| P-15 | Is unprocessed data shown alongside processed? | C-PROCESSING 2 | Figs. 2–4 |
| P-16 | Do the features survive changes in processing parameters (σ, averaging)? | C-PROCESSING 3 | SI 5.3 |
| P-17 | Is the number of devices/runs stated and what counts as one? | C-STATISTICS 1 | Devices 1–3 |
| P-18 | Are effect sizes given with uncertainties (ηS, ηQP, Isw)? | C-STATISTICS 2 | Figs. 2d, 3c |
| P-19 | Are choices of representative traces disclosed? | C-STATISTICS 3 | Figs. 2–4 |
| P-20 | Is scatter consistent with the measurement (switching-current stochasticity)? | C-STATISTICS 4 | Fig. 3 |
| P-21 | Does each reported quantity carry an uncertainty? | C-UNCERTAINTY 1 | Table 1, Figs. 2–4 |
| P-22 | Are calibration uncertainties propagated (Vac calibration into the ideal-diode condition)? | C-UNCERTAINTY 2 | SI 3 |
| P-23 | Is the calibration of each instrument described (microwave amplitude at f and 2f, phase)? | C-UNCERTAINTY 3 | SI 3; Methods |
| P-24 | Is the terminal configuration and bias mode (current vs voltage) stated for each data set? | T-TRANSPORT 1 | Figs. 1e, 2–4 |
| P-25 | Are excitation level and heating effects checked (microwave power, bias)? | T-TRANSPORT 6 | Figs. 2, 4 |
| P-26 | Which thermometer and is the electron temperature measured or assumed? | T-CRYOGENICS-THERMOMETRY 1, 3 | Methods; SI 5.3 (T = 200 mK in model) |
| P-27 | Is RF heating of the sample from the microwave drive assessed, and how are lines filtered? | T-CRYOGENICS-THERMOMETRY 5 | Methods |
| P-28 | Is the model form justified and are free parameters matched to the data (Schottky n, IS; TG T, σ, V1, V2)? | T-MODEL-FITTING 1 | Fig. 2c; Supp. Fig. 12 |
| P-29 | Are residuals or goodness of fit shown beyond visual overlay? | T-MODEL-FITTING 4 | Fig. 2c,d |
| P-30 | Which parameters were fixed and on what basis; do they match the experimental settings? | T-MODEL-FITTING 6 | Supp. Fig. 12; Fig. 3f |
| P-31 | How many devices were made/measured/showed the effect; is the headline from the best device? | T-REPRODUCIBILITY 1 | Ext. Fig. 8; Supp. Fig. 10b |
| P-32 | Are replicate devices from independent fabrication? | T-REPRODUCIBILITY 2 | Devices 2, 3 |
| P-33 | Where a claim rests on improving on values elsewhere, are conditions compared? | T-REPRODUCIBILITY 6 | Schottky and SC-diode comparisons |
| P-34 | Is the noise floor of the measurement chain stated against the signal ("within the noise floor")? | T-LOW-NOISE-ELECTRONICS 4 | Fig. 4a |
| P-35 | Is the gain chain calibrated and are values peak/rms stated? | T-LOW-NOISE-ELECTRONICS 8 | Fig. 4 |
| P-36 | Is a background/pickup check shown for rectified signals (e.g. drive on, sample response removed)? | T-LOW-NOISE-ELECTRONICS 2 | Fig. 4 |
| P-37 | How was the field at the sample determined, including remanent field at "B = 0"? | T-SAMPLE-ENVIRONMENT 1 | Field-free claim; Ext. Fig. 5b |
| P-38 | Are sweep directions stated and both shown for hysteretic data? | T-SAMPLE-ENVIRONMENT 3 | Figs. 3, 4c, Ext. 5a |
| P-39 | Is the diode efficiency defined and evaluated as in the literature it is compared with (ηS from switching currents; ηQP from I(V) and I(−V))? Benchmark: [C-001], [C-002] | ad hoc | Eqs. 2, 5 |
| P-40 | Is the polarity reversal shown to follow the drive symmetry (η odd in θ about 0, zero at θ = 0, π), as theory requires? Benchmark: [C-004] | ad hoc | Fig. 3c |
| P-41 | Are the microwave amplitude of each tone and the relative phase at the junction calibrated in situ, separately for f and 2f? Benchmark: [C-006] (phase-locked sources, phase monitored) | ad hoc | SI 3; Methods |
| P-42 | Is the regime (hf vs Δ, α = eV/hf) stated and is the quantum vs classical (adiabatic) picture distinguished? Benchmark: [C-004] (adiabatic and harmonic-mixing pictures) | ad hoc | SI 5–6 |
| P-43 | Is switching-current statistics (many sweeps, histograms) reported for an underdamped junction before quoting ηS? Benchmark: [C-003] (100 sweeps per point) | ad hoc | Fig. 3 |

Card items dropped as not applicable: T-TRANSPORT 2–5 (no resistivity conversion, Hall data or current-distribution claims); T-CRYOGENICS-THERMOMETRY 4, 6, 7 (thermometry details not central; no field-dependent temperature claims); T-MODEL-FITTING 2, 3, 5, 7, 8 (no fitted parameters with uncertainties or model comparison claims beyond P-28–P-30); T-REPRODUCIBILITY 3–5, 7; T-LOW-NOISE-ELECTRONICS 1, 3, 5, 6, 7 (no lock-in detection; DC and oscilloscope measurements); T-SAMPLE-ENVIRONMENT 2, 4, 5.

## Part B: Reference triage

Records were checked with `scripts/verify_citations.py` on all 28 references with an identifier (2026-12-13): all 28 match. One notice found: [6] carries a correction (doi:10.1088/1367-2630/ad23a0); it is background only.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [3] Borgongino et al., Nano Lett. 25, 14451 (2025) | Comparison/benchmark and prior demonstration of biharmonic Josephson diode; basis of "unlike SNS" comparison and of the efficiency comparison | Abstract; p. 2, 4, 6 | matches | none | high |
| [4] Strambini et al., Nat. Commun. 13, 2431 (2022) | Source of ηQP definition (Eq. 2); benchmark quasiparticle diode | Abstract; p. 2, 5 | matches | none | high |
| [5] Trahms et al., Nature 615, 628 (2023) | Background for QP diodes; relevant to novelty claim (diode involving both channels) | p. 2 | matches | none | medium (read for novelty) |
| [22] Scheer et al., NJP 27, 033013 (2025) | Theoretical basis: biharmonic SIS diode, θ = ±π/2 maximum symmetry breaking | p. 4 | matches | none | high |
| [32] Tien & Gordon, Phys. Rev. 129, 647 (1963) | Theoretical basis of photon-assisted QP model | p. 3; SI 5 | matches | none | high |
| [24] Shapiro, PRL 11, 80 (1963) | Shapiro steps at nhf/2e (textbook) | p. 3 | matches | none | low |
| [25] Dayem & Martin, PRL 8, 246 (1962) | Photon-assisted tunnelling observation (textbook) | p. 3 | matches | none | low |
| [28] Platero & Aguado, Phys. Rep. 395, 1 (2004) | Photon-assisted transport review | p. 3 | matches | none | low |
| [30] Deppe et al., JAP 95, 2607 (2004) | Source of specific capacitance 100 fF/µm² | SI 1 | matches | none | medium |
| [31] Kautz, PRB 42, 9903 (1990) | Retrapping-current formula | SI 1 | matches | none | medium |
| [29] Dolan, APL 31, 337 (1977) | Shadow evaporation method | Methods | matches | none | low |

Background, low priority (records matched unless noted): [1], [2], [6] (carries a correction notice, doi:10.1088/1367-2630/ad23a0), [7]–[14], [16]–[18], [20], [21], [23]; [15], [19] and [27] (book) have no identifier and were not checked.

### Incomplete or irregular citations

- Reference list numbering: no entry [26]; [32] (Tien & Gordon) appears twice; the text cites "[25, 27, 28, 32]" with [27] a textbook.
- [15] and [19] lack DOIs.

### Relevant work not cited

- Ustinov, Coqui, Kemp, Zolotaryuk, Salerno, "Ratchetlike dynamics of fluxons in annular Josephson junctions driven by biharmonic microwave fields", PRL 93, 087001 (2004), doi:10.1103/PhysRevLett.93.087001 [C-006]: an earlier experimental demonstration of rectification by a zero-mean biharmonic microwave drive with a controlled phase shift in a spatially uniform Josephson junction. A reader would expect it in the context of the novelty and mechanism claims. Record matches (verify_citations.py).

## Reading list carried to Phase 2

[3], [4], [22], [32], plus [5] for the novelty claim and the uncited Ustinov et al. (2004).
