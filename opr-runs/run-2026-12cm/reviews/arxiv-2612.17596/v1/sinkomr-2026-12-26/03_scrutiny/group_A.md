# Phase 3: Group A, Platform and single-lattice cavity

### A-01: Continuous high-precision control

**Claim (verbatim).** "we develop an open-access Fabry-Pérot microcavity that enables continuous, high-precision control of lateral displacement, twist angle, and cavity separation between coupled photonic lattices." (Abstract)

**Internal evidence.** The hardware (stages for x, y, z, tip, tilt, rotation) is described. Data exist at four displacements, twist angles 0°, 30°, 45°, 90°, and two cavity lengths in Fig. 1. No step size, resolution, repeatability, hysteresis, twist accuracy or drift number is given. 'Nanometer-scale precision' (p.4) is asserted. The paper reports drift-induced energy shifts (p.7); measured minus simulated lowest-band energies in Fig. 3 are about +50 to +60 meV (read ±10 meV).

**Literature.** Continuous in-situ twist control has been shown in other hardware (MEMS photonic crystal) [C-002], so the capability is plausible.

**Alternatives.** Discrete settings reached by repositioning and realigning would give the same figures; nothing in the main text shows a continuous sweep. Supplementary S2 and S3 may show sweeps of separation and displacement; not available.

**Standard practice.** A demonstration of precision tuning normally shows a continuous map (energy against Δ, θ and length), repeat visits to one setting, and a drift trace (P-18, P-3).

**Strongest reading.** A tunable open cavity in which displacement, twist and length can each be set to several different values.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.3-4, p.7, Figs. 2-3; C-002
- **Would settle it:** Swept maps in Δ and θ with encoder-independent calibration, return-to-setting repeatability and drift rate.
- **Summary:** Several settings shown; continuity and precision are not quantified.

### A-02: One device for all parameters

**Claim (verbatim).** "all parameters are tuned on one and the same device, which removes the sample-to-sample variations inherent to separately fabricated structures" (p.2)

**Internal evidence.** Figs. 2 and 3 use two lattices that are moved and rotated. Fig. 1C uses a planar top mirror; for polaritons the planar mirror is replaced by a lattice mirror with 8.5 pairs (p.10), where the other experiments state five pairs (p.4). The mirrors and active medium therefore differ between experiments, and the number of devices is not stated.

**Literature.** No outside source needed.

**Alternatives.** Not applicable.

**Standard practice.** A list of substrates and mirrors per figure (P-8, P-12).

**Strongest reading.** Within one mirror pair, displacement and twist are varied without refabricating lattices.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4, p.10
- **Would settle it:** A table of mirror, perovskite flake and device used in each figure.
- **Summary:** Holds within a mirror pair; mirrors change between experiments.

### A-03: Single-lattice band structure

**Check.** Fig. 1C shows a flat lowest band and higher branches separated by a clear gap, reproduced by Fig. 1E.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1C
- **Summary:** Gapped one-dimensional lattice dispersion is visible.

### A-04: Back-folding at long cavity

**Check.** Recomputed: FSR = hc/(2L) = 1.2398 eV µm / (2 × 4.4 µm) = 0.141 eV, matching 140 meV (L is the quoted ~4.4 µm; mirror penetration would lower it slightly). Fig. 1D shows mode families about 0.14 eV apart.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1D
- **Summary:** Free spectral range agrees with the stated length.

### A-05: Simulation shows reproducibility

**Claim (verbatim).** "Remarkable agreement with experimental spectra is obtained demonstrating the high reproducibility of the experimental conditions." (p.4, Fig. 1E,F)

**Internal evidence.** Agreement between one spectrum and a simulation tests the model of the structure. It says nothing about whether the experimental condition can be set again. No repeat measurement is shown.

**Literature.** No outside source needed.

**Alternatives.** Agreement is expected for any stable single acquisition with fitted or nominal parameters.

**Standard practice.** Reproducibility is shown by repeating the measurement after detuning and returning (P-12, P-18).

**Strongest reading.** The simulation reproduces the main features of Fig. 1C and 1D.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.4, Figs. 1C-F
- **Would settle it:** Repeated spectra after moving away and returning to the same setting.
- **Summary:** Simulation agreement is not a reproducibility test.

### A-06: Stable subwavelength operation

**Claim (verbatim).** "this configuration permits stable operation at subwavelength mirror separations" (p.3–4)

**Internal evidence.** No spectrum at a subwavelength separation is identified, and no separation or stability trace is given. The only stated length is ~4.4 µm (Fig. 1D).

**Literature.** No outside source needed.

**Alternatives.** Contact or near-contact of mesas cannot be distinguished from a stable subwavelength gap without a length readout.

**Standard practice.** A length series with fitted gap and a stability trace (P-18).

**Strongest reading.** Short-cavity operation with a single longitudinal mode in the window is shown (Fig. 1C).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.3-4
- **Would settle it:** Fitted air gap and its time trace at the shortest setting.
- **Summary:** No subwavelength separation is documented.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
