# Group B: Instrument and IF calibration

### B-01: LO coverage

**Claim (verbatim).** "95–118 GHz output drove a WR2.8 ×3 frequency tripler so that the chain could cover 285–365 GHz" (Sec. II-A)

**Internal evidence.** Calculation: 3 × 95 = 285 GHz; 3 × 118 = 354 GHz, not 365. The synthesiser range 15.8-20.3 GHz times 18 gives 284-365 GHz, so the "118" is the likely slip.

**Literature.** Not needed.

**Alternatives.** Typographical error.

**Standard practice.** Internal consistency (P-14).

**Strongest reading.** The ×18 chain reaches 285-365 GHz.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. II-A
- **Would settle it:** The correct multiplier output range (about 95-122 GHz from the synthesiser figures).
- **Summary:** 3 × 118 GHz is 354 GHz, not 365.

### B-02: purpose of the pump sweep

**Check.** Figs. 1, 3 and 4 show nine settings from 43 to 85 µA around the stated optimum of about 75 µA (text: 40-90 µA). The sweep was made as described.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The pump sweep is shown.

### B-03: direction of the mismatch bias

**Claim (verbatim).** "The shot-noise calibration was not corrected for this mismatch, which biases the inferred TIF low." (Sec. II-A)

**Internal evidence.** None; asserted.

**Literature.** None opened that settles it.

**Alternatives.** Calculation, for the simplest model: if only a fraction (1-|Γ|²) of the junction noise reaches the amplifier, P = kB B G [(1-|Γ|²) Tshot + Ta + c], with c ≥ 0 any noise reflected back by the junction. A two-point fit to Eq. 3 then returns TIF' = (Ta + c)/(1-|Γ|²) ≥ Ta. This is a bias upward, not downward. Amplifier noise waves make Ta depend on the source match but keep it above the amplifier's minimum noise temperature, so values near zero (Fig. 2) are not explained by this alone. Other causes would be a shot-noise slope larger than eV/2kB implies, or drift between the two bias points.

**Standard practice.** Correct for the match or bound the effect (P-23).

**Strongest reading.** The uncorrected TIF is unreliable at its minima. TIF cancels from the crossing temperature, so TRF is not affected.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II-A, Eqs. 2-3, Fig. 2
- **Would settle it:** A mismatch-corrected calibration (measured junction reflection coefficient), or the model behind the stated sign.
- **Summary:** No model is given, and the simplest one gives the opposite sign.

### B-04: mean TIF

**Check.** A trace of Fig. 2 over 4-16 GHz gives about 15 K, consistent with 14 K within the tracing accuracy. The paper says the calibration is uncorrected.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Matches the plotted curve; calibration caveat stated by the paper.

### B-05: backend usable to 16 GHz

**Check.** Fig. 2 shows TIF rising and IF power falling above about 16 GHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 2.

## Group B summary

- Verdicts: 3 Supported, 0 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
