# Phase 3: Group C

### C-01: Matching condition

**Check.** For a source with impedance Z_A and a resistive load R the delivered fraction of available power is 4·R·ReZ_A/|R+Z_A|², which equals 1 at ImZ_A = 0 and R = ReZ_A; since R is real, |R+Z_A*| = |R+Z_A|.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard circuit result.

### C-02: Bow-tie impedance

**Check.** Digitized Fig. 3A: resistance 70–101 Ω, reactance −28 to +14 Ω over 100–200 GHz. "Nearly constant" is loose but adequate for loads of hundreds of ohms.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Agrees with Fig. 3A.

### C-03: Slot resonance at 170 GHz

**Claim (verbatim).** "The slot antenna shows a resonance at 170 GHz, where the radiation resistance is maximized and the reactance crosses zero." (p. 4, Fig. 3A)

**Internal evidence.** Fig. 3A, digitized: the resistance maximum is 525 Ω at 172 GHz, but the reactance at 170 GHz is +257 Ω and crosses zero at 182.5 GHz.

**Literature.** Not needed.

**Alternatives.** None: this is a reading of the paper's own curve.

**Standard practice.** Text and figure should agree (P-9, P-11).

**Strongest reading.** The resistance is maximal near 170 GHz.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3A
- **Would settle it:** Correct the text, or the figure.
- **Summary:** At 170 GHz the plotted reactance is about +260 Ω; zero is near 182 GHz.

### C-04: Resistance ratios

**Check.** 2500/515 = 4.85, 1000/515 = 1.94, 600/93 = 6.45, using the resistances of Fig. 3B and digitized ReZ_A. The bow-tie value uses 0.6 kΩ; the gate voltage actually held in the sweep is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed values agree.

### C-05: Expected 25% difference from matching

**Claim (verbatim).** "From these ratios, one would expect the responsivity of bow-tie detector #3 to be about 25% lower than that of slot-coupled detector #2." (p. 4)

**Internal evidence.** With Eq. (1) and the plotted impedances at 170 GHz: q(#2) = 4×2500×515/(3015² + 257²) = 0.563; q(#3) = 4×600×93/(693² + 9²) = 0.465; ratio 0.83, that is 17% lower. 25% follows only from q ∝ ReZ_A/R (4.8/6.3 = 0.76).

**Literature.** Not needed.

**Alternatives.** Rounding does not close the gap.

**Standard practice.** Numbers should follow from the stated equation (P-10).

**Strongest reading.** Matching alone predicts a modest difference, far below the measured factor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1), Fig. 3A
- **Would settle it:** State the approximation used.
- **Summary:** Eq. (1) gives about 17%, not 25%; the conclusion is unchanged.

### C-06: Directivities at 170 GHz

**Check.** Inset read as 2.7 (slot) and 0.87 (bow-tie), consistent with "3" and "0.8" to the rounding used.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Agrees within rounding.

### C-07: Anisotropy toward the substrate

**Claim (verbatim).** "Simulations show that both radiation patterns are highly anisotropic and directed toward the substrate. This anisotropy is more pronounced for the slot antenna." (p. 4)

**Internal evidence.** No radiation patterns are shown; only D toward the substrate. The bow-tie D_bot falls below 1 above about 168 GHz, to 0.24 at 190 GHz, so in that direction it radiates less than an isotropic source. The slot D_bot exceeds the bow-tie value above about 137 GHz, between 104 and 121 GHz and below about 103 GHz, but not from 121 to 137 GHz.

**Literature.** [C-009] (abstract) computes the patterns of a lens-coupled double slot with the lens geometry and finds that coupling depends on the lens extension length.

**Alternatives.** Lobes of a 1 mm bow-tie may split off the normal at these wavelengths, which would not show in D_bot.

**Standard practice.** Plot the patterns, with the lens (P-15).

**Strongest reading.** Above about 137 GHz the slot has the larger directivity along the normal into the substrate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B inset
- **Would settle it:** Polar patterns for both antennas at several frequencies.
- **Summary:** Holds along the normal above ~137 GHz; patterns not shown.

### C-08: Simulated maxima

**Check.** Digitized Fig. 3C: 38.0 and 22.4 at 190 GHz. The maximum sits where the bow-tie D_bot is smallest and the curves are piecewise linear with 5 GHz steps there.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the plotted curves.

### C-09: Model–experiment agreement

**Claim (verbatim).** "We consider the agreement satisfactory given the simplifying assumptions of the model." (p. 4)

**Internal evidence.** The paper compares a simulated maximum at 190 GHz (38, 22) with a measured value at 160 GHz (50, 10). At equal frequency (digitized; measured #1, #2 against model): 120 GHz 5.4, 1.6 against 0.19, 0.078; 140 GHz 26, 8.3 against 0.65, 0.30; 160 GHz 40, 10 against 2.1, 1.2; 180 GHz 30, 6.8 against 12.5, 7.8; 190 GHz 33, 6.3 against 38, 22. From 145 to 200 GHz the measured #1 ratio stays at about 30–40 and the #2 ratio falls from about 11 to 5; the modelled #1 ratio rises about fortyfold from 145 to 190 GHz. Below 145 GHz (#1) and 157 GHz (#2) the model predicts that the bow-tie should win.

**Literature.** [C-009] (abstract) analyses a lens-coupled slot antenna with the lens geometry included.

**Alternatives.** Equal responsivity per absorbed watt is assumed; same-antenna devices #1/#2 differ 3–6× against 1.5–1.8 in the model from 160 to 200 GHz. Infinite substrate, omitted lens, doped-Si loss, readout line and contact capacitance are other candidates.

**Standard practice.** Compare at equal frequency and report the discrepancy (P-8, P-15).

**Strongest reading.** Model and measurement both exceed 1 above about 160 GHz and are of the same order for part of 175–200 GHz. The paper states two simplifications (p. 4: equal responsivity per absorbed power; infinite substrate), but its conclusion goes on to call the design validated and the difference explained by directivity, so the finding is not reduced to Minor on that ground.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2C against Fig. 3C
- **Would settle it:** A simulation including lens, finite substrate and readout structures, compared frequency by frequency with calibrated responsivity.
- **Summary:** At equal frequency model and data differ by up to ~40× and disagree on which antenna wins.

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-06, C-08, C-09
- Registry changes made in this phase: none
