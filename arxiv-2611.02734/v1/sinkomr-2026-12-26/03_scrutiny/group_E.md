# Phase 3: Group E: Prospects

### E-01: Mirror aperture

**Claim (verbatim).** "the setup is expected to have an effective aperture area equivalent to that of a circle approximately 300 mm in diameter" (Sect. 6)

**Internal evidence.** π(150 mm)²/18.4 mm² = 3840, as stated. The setup described has a 280 × 280 mm plate and an 80 mm window; the present horn reaches 47% of its geometric area.

**Literature.** No source is given for the mirror's performance.

**Alternatives.** The stated 300 mm is an equivalent (effective) diameter, so the physical mirror would have to be larger unless its efficiency is near one; an external mirror, a larger window or a new plate might allow it; the paper says only that a mirror is under construction.

**Standard practice.** A projection normally states the optical design and assumed efficiency.

**Strongest reading.** A larger collecting area is planned; its effective value is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sects. 2, 6
- **Would settle it:** The mirror design, plate and window sizes, and simulated A_eff.
- **Summary:** No optical design or efficiency is given for a 300 mm equivalent aperture, far larger than the present 80 mm window.

### E-02: Loading temperature

**Claim (verbatim).** "The loading temperature is expected to be much lower than room temperature" (Sect. 6)

**Internal evidence.** Fig. 5 gives P_in ≈ 7.25e-17 W per 20 kHz, k_B T Δν with T ≈ 263 K. The projection assumes 40 K.

**Literature.** No source given.

**Alternatives.** Spillover onto warm absorbers or window could keep the load high; nothing shown excludes it.

**Standard practice.** A ray or physical-optics estimate of spillover would support it.

**Strongest reading.** A lower load is plausible if the beam terminates on cold surfaces.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Sect. 6
- **Would settle it:** A spillover calculation or a measured load with the mirror.
- **Summary:** An optical argument only; the present setup's implied load is about 260 K.

### E-03: Broadband spectrometer

**Check.** Takeuchi et al. [C-018] report an RFSoC spectrometer with 4 GHz instantaneous bandwidth and 16 kHz resolution (read as arXiv v1).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited paper reports 4 GHz bandwidth at 16 kHz resolution.

### E-04: Projected sensitivity

**Claim (verbatim).** "we expect to achieve a sensitivity of χ ≲ 3.9 × 10−12 over a broad DPDM mass range (0.7–1.1 meV, corresponding to 170–260 GHz) with a one-day measurement" (Sect. 6; Fig. 6)

**Internal evidence.** Scale the present estimator (cubic baseline, 1.89σ, α = 1/3) to A = π(150 mm)², T_sys = 180 K, 86,400 s: σ = 1.1e-20 W from the ideal radiometer, χ ≈ 6.8e-12; scaling the achieved noise gives about 8e-12. An ideal estimate with no baseline fit, one line width (10⁻⁶ν) and 1.645σ gives 4.0e-12, which may be how the number was made (a reconstruction).

**Literature.** None cited.

**Alternatives.** A 263 K load raises χ by 1.5. No further aperture-efficiency factor is applied, because the 300 mm is stated as an effective aperture.

**Standard practice.** A projection states confidence level, α, bandwidth and analysis losses (P-15).

**Strongest reading.** With the planned hardware performing as assumed, of order 1e-11.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sect. 6, Figs. 5, 6
- **Would settle it:** Publish the projection formula and inputs, using the same estimator as the measured limit.
- **Summary:** Scaling the paper's own analysis with its assumptions gives about 7–8e-12, not 3.9e-12, before optical caveats.

## Group E summary

- Verdicts: 1 Supported, 0 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02
- Registry changes made in this phase: none
