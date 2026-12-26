# Group A: Preparation, apparatus and analysis

### A-01: sample preparation

**Check.** Standard preparation, consistent with the same group's earlier description of its preparation [C-009]; atom number and T/TF are given without uncertainty, which nothing depends on.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Routine preparation, stated clearly.

### A-02: lattice spacing and recoil

**Check.** Recomputed: d = 1064 nm / (2 sin 10°) = 3.064 µm; ER/h = h/(8 m d²) with m = 6.015 u gives 883.5 Hz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both values recompute from the stated geometry.

### A-03: interaction suppressed at 528 G

**Check.** The |1⟩–|2⟩ zero crossing is measured at 527.18(2) G [C-005], so 528 G is within 1 G of it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Agrees with the measured zero crossing.

### A-04: phase step

**Check.** π × 160 MHz × 0.34 m / c = 0.570 rad, and 1/34 of it is 0.017 rad. This is a geometric calculation; no interferometric measurement of the step is shown (P-3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the stated frequency step and path difference.

### A-05: residual detuning verified

**Check.** No interference-phase data or bound on the detuning is given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Appendix A
- **Would settle it:** the measured lattice phase against time across a switch, with a bound on drift.
- **Summary:** Verification is asserted without data.

### A-06: momentum-scale calibration

**Claim (verbatim).** "The parameters ∆ and σ0 are calibrated from the initial s-band dominated profile, yielding ∆ = 120.8 ± 1.6 µm and σ0 = 15.4 ± 1.04 µm." (p.3)

**Internal evidence.** In Eq. (4) the first band covers |x − xc| < ∆/2, so ∆ = 120.8 µm puts the s-zone edges at ±60 µm. Fig. 2(a2) and (b2), enlarged at 400 dpi, draw the s zone to ±73 µm and every further zone about 73 µm wide (±145, ±218, ±290, ±362 µm), and the red fit falls to half height near those edges. That corresponds to ∆ ≈ 145 ± 5 µm, not 120.8.

**Literature.** For free flight over 9 ms a zone half-width ħkL t/m is 97 µm. Magnetic-field curvature shortens this, as the group's earlier work describes [C-004], so an empirical calibration is reasonable; the paper does not mention the effect or give the trap frequency.

**Alternatives.** A misprinted ∆ with a correct fit is the simplest reading, since the drawn fits follow the data. A different ∆ used for some fits cannot be excluded from the figures.

**Strongest reading.** The fits use a zone half-width near 73 µm, and the quoted ∆ is wrong or defined differently from Eq. (4).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (4) against Fig. 2(a2), (b2)
- **Would settle it:** the ∆ used in the fit code and the TOF calibration.
- **Summary:** The quoted ∆ disagrees by about 20% with the zones drawn in Fig. 2.

### A-07: initial s-band fraction

**Check.** Zone areas estimated from Fig. 2(a2) give about 80% in the s zone, consistent with 82.5%. The ±1.0% is a fit uncertainty on an averaged profile; the baseline outside the five zones is visibly uneven (left about 0.0015, right about 0) and not discussed (P-6).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Matches the figure within reading accuracy.

### A-08: initial state used in the model

**Claim (verbatim).** "The initial density operator is constructed from the measured band fractions and the occupied quasimomentum ensemble" (App. B)

**Internal evidence.** Eq. B3 puts 0.825 in s and 0.175 in p. The Fig. 3(c) theory curves start near p = 13% and d = 4–5%. A recalculation (05_methods.md) with (s, p, d) = (0.825, 0.128, 0.047) reproduces the Fig. 3(c) plateaus and the Fig. 4(c) values at τhold = 0; with Eq. B3 the Fig. 3(c) curves at early times are off by about 4 points in p and d. The Fig. 6 theory starts at 11.5 ER, which is Eq. B3's energy (0.825×8.69 + 0.175×25.5 = 11.6 ER). Eq. C2 describes a third form, with all measured bands.

**Literature.** Not applicable.

**Alternatives.** A rounded or older B3 printed in the text would explain it.

**Strongest reading.** An incoherent measured mixture was used, but not the one printed, and not the same one in all figures.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. B3 against Fig. 3(c) and Fig. 6
- **Would settle it:** the list of initial band fractions used for each figure.
- **Summary:** Figure curves start from a different mixture than Eq. B3 states.

## Group A summary

- Verdicts: 5 Supported, 0 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none directly
- Registry changes made in this phase: none
