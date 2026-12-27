# Phase 3: Group D, Detection regime

### D-01: Threshold switch, not single-photon

**Claim (verbatim).** "Power-dependent switching statistics show that, in its present geometry, the device is an energy-threshold switch rather than a single-photon detector." (Abstract; p. 7; Fig. 4)

**Internal evidence.** Fig. 4a-b show two powers; Fig. 4c shows mean amplitude from 50 to 170 nW. No switching rate or probability is plotted against power, although the abstract cites "switching statistics".

**Literature.** The usual test is the power law of count rate against incident power [C-001]. In a single-photon nanowire the pulse amplitude is set by the bias current and the load [C-003], so it should not depend on absorbed power; the paper argues this (pp. 7-8).

**Alternatives.** A single-photon process of very low per-photon efficiency would also give a switching probability near one half at 10^4 photons per pulse; only the rate-versus-power slope tells them apart. The two fractions also fit a Poisson photon process: 0.48 at 50 nW means 0.65 events per pulse, hence 0.89 at 170 nW ("nearly every"). Amplitude growth, the paper's strongest argument, can reflect several events along the 8 µm bridge or how the mean over noisy pulses was taken.

**Standard practice.** P-18 not met.

**Strongest reading.** No single-photon sensitivity is demonstrated, and pulses keep growing with power up to 170 nW, unlike a standard SNSPD. Whether the switching is a threshold in absorbed energy or a low-efficiency photon process is open.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a-d, pp. 7-8; C-001; C-003
- **Would settle it:** Switching rate versus incident power over two or more decades at fixed bias and trigger level.
- **Summary:** Single-photon operation is not shown; a threshold regime is not established without count rate versus power.

### D-02: Threshold of 10^4 photons

**Check.** Data start at 50 nW, where half the pulses already produce a response above noise; the paper itself says the extrapolated onset of 35-40 nW depends on amplification and noise and is not intrinsic. What is shown is that about 1.1 × 10^4 computed absorbed photons give a detectable pulse about half the time in this readout. The number is then used to project single-photon sensitivity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 7-8, Fig. 4a, 4c
- **Would settle it:** Rate versus power below 50 nW with a measured spot size.
- **Summary:** About half of pulses are detected at the lowest power; no threshold is measured.

### D-03: Incident photons

**Check.** Recomputed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 5
- **Summary:** 150 nW/2.5 MHz = 60 fJ; /2.33 eV = 1.6 × 10^5.

### D-04: Detection fraction at two powers

**Check.** The raster trace cannot be counted by eye; the rate plateau 1.2 × 10^6 /s over 2.5 × 10^6 /s agrees.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, Fig. 4d
- **Summary:** The 48% plateau of Fig. 4d agrees.

### D-05: Amplitude grows with power

**Check.** Shown; whether the mean includes periods without a pulse is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Summary:** Fig. 4c rises from about 46 to 53 mV between 130 and 170 nW.

### D-06: Absorbed photons

**Check.** 4.3 fJ of 20 fJ incident is 21%, which needs a spot comparable to the bridge; the calculation is not available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8; paper: SI S1 not supplied
- **Would settle it:** Spot size, position and absorptance used.
- **Summary:** The absorbed fraction (about 21% of incident) rests on missing material.

### D-07: Rate saturation bias

**Check.** Saturation near 11 µA is shown. With Ic(10.1 K) ≈ 11.7 µA from Fig. 1f this is 0.94 Ic, and the last point (11.35 µA) is 0.97 Ic, beyond the 0.95 Ic range quoted for dark counts.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f, Fig. 4d
- **Would settle it:** Quote Ic for the device state used in Fig. 4d.
- **Summary:** 11 µA is about 0.94 Ic at 10.1 K.

### D-08: Bias dependence of switching energy

**Check.** The paper adds that part of the rise may be pulse amplitude growing with bias.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d, p. 9
- **Summary:** Stated with the trigger-level caveat.

## Group D summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
