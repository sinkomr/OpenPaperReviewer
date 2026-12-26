# Phase 3: Group B, Components and calibration

### B-01: Individual TWPA gain floor

**Claim (verbatim).** "These devices individually show approximately 17 dB of gain, with at least 15 dB gain spanning an octave from 1.5–3.2 GHz" (Sec. 3.1, Fig. 2)

**Internal evidence.** Digitised over 1.8-3.2 GHz the means are 18.3 and 17.4 dB, consistent with "approximately 17 dB". Troughs reach 11.7 dB (orange) and about 14 dB (blue), below the stated floor.

**Alternatives.** The troughs may include measurement noise; the paper gives no averaging or uncertainty (P-2).

**Strongest reading.** Ripple-averaged gain is at least about 15 dB from 1.5 to 3.2 GHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Would settle it:** Plot a ripple-averaged gain or state the minimum including ripple.
- **Summary:** Mean gain is 17-18 dB, but ripple troughs fall to about 12 dB, so "at least 15 dB" holds only for a smoothed value.

### B-02: Similarity of the two TWPAs

**Check.** The envelopes in Fig. 2 coincide to about 1 dB; digitised band means differ by 0.9 dB, within the ripple.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** The two gain envelopes overlap across 1-3.5 GHz.

### B-03: Working range

**Claim (verbatim).** "we therefore define the working range for this balanced TWPA from 1.8–3.2 GHz" (Sec. 3.2, Fig. 3)

**Internal evidence.** Fig. 3, read by eye (±1 dB): bare-hybrid leakage is about -11 dB at 1.8 GHz, -17 dB at 2.0 GHz and -22 to -23 dB from 2.2 to 2.4 GHz. The edge is therefore set where the hybrids are still a strong limit, and the "1.7 GHz" boundary for significant leakage understates this.

**Alternatives.** None needed; this is a definition, stated openly.

**Strongest reading.** 1.8-3.2 GHz is a usable band with leakage below about -10 dB; hybrid-floor performance starts near 2.1 GHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** Give the rejection threshold that defines the band.
- **Summary:** At the 1.8 GHz edge the bare hybrids already leak about -11 dB, well above the -20 dB the text cites.

### B-04: Hybrid floor bounds the rejection

**Claim (verbatim).** "Therefore, we do not anticipate the image or pump rejection ratio to exceed this level even with a pair of perfectly identical TWPAs" (Sec. 3.2)

**Internal evidence.** The bare-hybrid control (P-4) is good practice. The floor is frequency dependent (about -11 to -23 dB in band), and the paper's own pump value is -21.37 dB at 4.75 GHz, where Fig. 3 blue reads about -22 dB.

**Alternatives.** Arm errors of hybrids and TWPAs add as phasors, so a TWPA pair can partly cancel hybrid imbalance and beat the bare-hybrid level.

**Strongest reading.** The bare hybrids set the expected scale of leakage for a matched pair.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; paper: Sec. 3.3
- **Would settle it:** Separate TWPA and hybrid contributions, for example by swapping the two TWPAs between arms.
- **Summary:** A useful estimate, not a bound: errors can cancel, the floor varies with frequency, and the quoted pump rejection is past -20 dB.

### B-05: Phase imbalance bound

**Check.** For r = 1, Eq. 24 gives R = tan²(ε/2). Fig. 3 red in band (-14 to -18 dB) gives ε = 14 to 23 degrees, so "below 35°" holds. The DC and pump state of Fig. 3 are not stated, so this applies to that state.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; paper: Eq. 25
- **Summary:** With all leakage assigned to phase, -14 dB gives 23 degrees, inside the 35 degree bound.

### B-06: Electrical-length difference

**Claim (verbatim).** "This translates to about 0.05% difference in electrical length between the two TWPAs used in this experiment." (App. 6.2)

**Internal evidence.** The fit is for Lk,1 = 0.9995 Lk,2. With v = 1/sqrt(LC) (given in App. 6.2), electrical length θ = ωl·sqrt(LC), so Δθ/θ = ΔL/(2L) = 0.05%/2 = 0.025% at most (less if part of L is geometric).

**Alternatives.** The 0.05% would be right if it referred to inductance, which is what Sec. 4.1 says about sheet resistance.

**Strongest reading.** The inductances differ by 0.05%; the electrical lengths by about 0.025%.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. 6.2, Fig. 6 and Eq. 35
- **Would settle it:** Correct the number or state the different definition.
- **Summary:** An inductance ratio of 0.9995 gives a 0.025% length difference, since phase velocity goes as L^-1/2.

### B-07: Sheet-resistance variation

**Claim (verbatim).** "we estimate that the average normal-state sheet resistance of the superconducting film varied by about 0.05% between the two TWPAs" (Sec. 4.1)

**Internal evidence.** Matching Eq. 35 for the two lines gives the offset δI ≈ (r − 1)(I*² + I²)/(2I), with r the inductance ratio. The data therefore fix (r − 1)·I*² ≈ 0.0102 mA² (computed here from the plotted fit). With r − 1 = 5×10⁻⁴ this implies I* ≈ 4.5 mA. I* is never stated, so the 0.05% cannot be checked. A different NbTiN device by an overlapping group reports I* = 4.3 mA [C-009], so the value is plausible.

**Alternatives.** Lk ∝ Rn/Δ and also depends on width and thickness (Table 1); a Tc or linewidth difference would give the same shift.

**Strongest reading.** The two lines differ in kinetic inductance by about 0.05%, for I* near 4.5 mA.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. 6.2, Fig. 6, Eq. 36; C-009
- **Would settle it:** State the independently measured I* and its uncertainty.
- **Summary:** Fig. 6 fixes only the product of inductance mismatch and I*^2, and does not isolate sheet resistance from Tc or geometry.

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-06, B-07
- Registry changes made in this phase: none
