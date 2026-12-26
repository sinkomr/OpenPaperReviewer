# Phase 3: Group D, Phononic-crystal reflector

### D-01: Band gap in simulation and experiment

**Claim (verbatim).** "In agreement with these simulations, the measured SAW transmission decreases by approximately 15 dB within the bandgap relative to the band edges" (p. 8, Fig. 3A, B)

**Checks.** Fig. 3A: about -17 dB beside the gap, -32.5 dB inside. Fig. 3B inset: gap about 306.5-310.5 MHz against a measured 305-310 MHz; "centered around 307 MHz" holds to about 1.5 MHz. (checklist P-25)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 8, Fig. 3A, B
- **Summary:** A 15 dB dip at 307 MHz falls in the simulated gap.

### D-02: Exponential decay inside the crystal

**Claim (verbatim).** "resulting in an exponentially decaying acoustic amplitude inside the phononic crystal, as experimentally verified by spatially mapping the SAW-induced surface tilt" (p. 8, Fig. 3D)

**Checks.** Fig. 3D bottom shows the signal weakening over 700 µm after filtering and masking. No line profile, decay length, fit or map at a pass-band frequency is given, so loss by scattering or filtering is not separated by these data. Reflection itself is supported by S11 (Fig. S3). (checklist P-8, P-10)

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8, Fig. 3D
- **Would settle it:** Envelope profile with fit, at an in-gap and a pass-band frequency.
- **Summary:** Decay is visible, but no amplitude profile, fit or off-gap reference shows that it is exponential.

### D-03: Switchable reflector

**Claim (verbatim).** "The resulting transmission contrast between the amorphous and crystalline configurations of approximately 10 dB at 307 MHz demonstrates a non-volatile switchable acoustic reflector." (p. 9; Abstract)

**Checks.** Fig. 3A: -32.5 against -22 dB at 307 MHz, 10.5 dB. Fig. S3: resonances with FSR 511 kHz (3.89 mm cavity, 3979 × 1.96e-6 / 2 = 3.90 mm) in the crystalline state, weak in the amorphous. One device; one switching state each is shown. (checklist P-11, P-18)

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 9; Abstract
- **Summary:** The gap dip disappears on amorphization and S11 resonances from the crystal weaken.

### D-04: Cause of the 2 dB broadband decrease

**Claim (verbatim).** "The overall transmission decreases slightly (≈ 2 dB), consistent with the higher acoustoelectric attenuation of amorphous GeTe" (p. 8)

**Checks.** Pillars cover π×2.4²/6.4² = 44 % of a path of up to 0.79 mm. At the stated 6.58e-2 S/m (σ = 2e-9 S at 30 nm) α = 0.067 × 2 × 1e-3 = 1.3e-4 dB/µm, giving about 0.05 dB. Only the much higher plotted band (A-04, upper end 5e-8 S) reaches about 1 dB. In Fig. 2C the amorphous film transmits 1.8 dB better than the crystalline one. No alternative (changed scattering by the pillars, measurement-to-measurement drift) is tested. (checklist P-7, P-15)

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2C, p. 36 and the estimate in this block
- **Would settle it:** FE transmission of the amorphous crystal with the measured conductivity.
- **Summary:** The stated film conductivity predicts about 0.05 dB, and the delay line shows the opposite sign.

### D-05: Residual dip

**Check.** The 2-3 dB dip is visible in Fig. 3A. No amorphous-state simulation is shown, which would test it (note).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** A hedged explanation; with screening removed, mechanical loading is the obvious remaining cause.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
