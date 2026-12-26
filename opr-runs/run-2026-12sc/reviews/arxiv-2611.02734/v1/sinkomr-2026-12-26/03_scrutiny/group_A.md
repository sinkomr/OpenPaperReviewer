# Phase 3: Group A: Premises and context

### A-01: Conversion at a metal surface

**Check.** Horns et al. [C-002] derive emission of an ordinary wave from a mirror surface; Caputo et al. [C-001] restate it; Arias et al. [C-003] set out the mixing.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard kinetic-mixing result, stated in the cited sources.

### A-02: Frequency at 1 meV

**Check.** 1e-3 eV / 4.1357e-15 eV s = 241.8 GHz. The quoted search masses also convert correctly: 242.94935 GHz × h = 1.0047578 meV and 242.94983 GHz gives 1.0047598 meV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 1 meV/h = 241.8 GHz.

### A-03: Emission direction

**Check.** Jaeckel and Knirck [C-004] show emission at an angle of order v to the normal; v/c ≈ 1e-3 gives 0.06°, within the stated bound.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Deviation is of order v/c ≈ 1e-3 rad ≈ 0.06°.

### A-04: Line width

**Check.** Integrating the paper's template (v_c = v_E = 220 km/s) gives a mean frequency shift of 163 kHz at 242.95 GHz, fraction 6.7e-7. The abstract of [6] [C-005] does not itself settle the width, so the support is the calculation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The paper's own velocity model gives a mean shift of 6.7e-7.

### A-05: Power normalization

**Check.** P = α χ² ρ c A: ρc = 0.39 GeV/cm³ × c = 1.87e4 W/m²; × 1/3 × 1e-18 × 1.8e-5 m² = 1.12e-19 W, as printed. α = 1/3 is the random-orientation average for one polarization; its use in the limit is judged in D-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed 1.12e-19 W for the stated reference values.

### A-06: Prior constraints

**Check.** Vinyoles et al. [C-006] give solar bounds; Knirck et al. [C-007] and Ourahou et al. [C-008] report dish-antenna searches in this mass range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited works report such constraints and searches.

### A-07: Amplifier noise above 100 GHz

**Claim (verbatim).** "a commercially available amplifier covering 200–260 GHz has a noise figure exceeding 6 dB, corresponding to a noise temperature above approximately 860 K" (Sect. 1)

**Internal evidence.** 290 K × (10^0.6 − 1) = 865 K, so the conversion is right.

**Literature.** The manual [C-009] is on a host this session cannot reach; no other copy was found.

**Alternatives.** A different product or revision could quote another figure.

**Standard practice.** A vendor specification is adequate support for this motivating statement.

**Strongest reading.** The arithmetic holds; the specification itself is unchecked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sect. 1
- **Would settle it:** Open the cited manual, p. 4.
- **Summary:** The vendor manual could not be opened; only the dB-to-kelvin conversion was checked.

### A-08: SIS noise performance

**Check.** hν/k = 11.66 K at 243 GHz. Nakajima et al. [C-010] report single-sideband receiver noise of 40–100 K over 205–240 GHz, about 4–10 times hν/k.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Cited receiver reports 40–100 K SSB at 205–240 GHz.

## Group A summary

- Verdicts: 7 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-04, A-05, A-07
- Registry changes made in this phase: none
