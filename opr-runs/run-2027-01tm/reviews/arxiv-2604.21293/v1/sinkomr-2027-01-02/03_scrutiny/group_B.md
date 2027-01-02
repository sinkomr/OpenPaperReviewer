## Group B: Harmonic voltages and current dependence

### B-01: Fifth and seventh harmonics are seen

**Check.** Fig. 2b,c show 5ω signals of up to 3.5 µV and 7ω signals below 0.8 µV at 5 µA, above the scatter, with θ and θ+180° agreeing. Supplementary Fig. 13 shows that a bare 2 kΩ resistor in series gives none, which rules out the source and the lock-in as their origin. The word "Hall" in the claim means here voltages on the transverse probes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Harmonics are visible and absent in the series resistor.

### B-02: Current power law of each order

**Claim (verbatim).** "The higher odd-order NLHE is observed, which nonlinear Hall voltage satisfies a current dependence of V(2n+1)ω ∝ (I ω)2n+1" (p. 4; pp. 6–7; Fig. 2 caption)

**Internal evidence.** No exponent is fitted in the main text. Digitizing Fig. 2a (enlarged, ±0.5 µV), V3ω at 2.5 µA is −3.9 (330°), −5.6 (300°), −2.1 (270°), +2.8 (240°) and +5.0 µV (30°), 0.18–0.26 of the values at 5 µA, where I³ gives 0.125 and I² gives 0.25. Log–log slopes from about 2 µA to 5 µA are mostly 1.9 to 2.6. For 5ω the slopes are about 3 (2.7–3.5), not 5. The 7ω traces are noisy but sit far above an I⁷ curve anchored at 5 µA.

The supplementary fits show the same. In Supplementary Fig. 2 the I⁹ and I¹¹ curves stay at zero up to about 3.5–4 µA while the data depart from zero from about 2.5–3 µA. In Supplementary Fig. 17 (6SL) the I³, I⁵ and I⁷ curves run visibly below the data at middle currents and overshoot at the top. The thin flake S3 is the best case for the claim: up to 1–1.7 µA its fits (Supplementary Fig. 12a–d) follow the data much more closely, although the 3ω value at 0.5 µA is still about 0.17 of that at 1 µA (I³ gives 0.125).

**Literature.** A perturbative response of order N has V proportional to I^N [C-001].

**Alternatives.** A nonlinearity that is no longer small at these currents (heating or electron heating that saturates) would give exponents below N and harmonics of all odd orders. Not tested.

**Standard practice.** Log–log plots with fitted exponents (P-19).

**Strongest reading.** Odd harmonics grow faster than linearly with current, more steeply for 5ω than for 3ω, and approach the stated law at best in one flake at low current. That weaker statement is not a form of the claimed power law, so this headline claim does not stand.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 2a–c; Supplementary Figs. 2, 12 and 17
- **Would settle it:** log–log plots of the raw data with fitted exponents, extended to currents where each slope reaches a constant.
- **Summary:** Plotted traces follow roughly I² (3ω) and I³ (5ω), not I³ and I⁵.

### B-03: Higher odd-order nonlinear Hall effect observed

**Claim (verbatim).** "we report the observations of the higher odd-order (third-, fifth-, seventh-order) nonlinear Hall effect in magnetic topological insulator Mn(Bi1-xSbx)2Te4 thin flakes" (Abstract)

**Internal evidence.** Transverse harmonic voltages are shown on one 5SL device and reported on three more (Supplementary Figs. 8, 12, 17). A series resistor gives none (Supplementary Fig. 13) and they do not change from 17 to 137 Hz (Supplementary Figs. 6, 9). The orders do not follow their power laws (B-02). The transverse probes carry mostly longitudinal-type first-harmonic voltage: −2.0 mV at 330°, about −0.4 kΩ, against a zero-field Hall resistance near 0.07 kΩ.

**Literature.** Third-harmonic Hall work in MnBi2Te4 separates the Hall part by its parity in magnetic field [C-002].

**Alternatives.** Resistive or electron heating, not excluded (E-01). Any nonlinearity of an anisotropic resistance appears on transverse probes.

**Standard practice.** Power laws, heating estimate and reversal with magnetization (P-19 to P-21); the last is absent.

**Strongest reading.** Odd-harmonic voltages that originate in the sample circuit, not in the instruments, appear on transverse probes below about 20 K in Sb-doped MnBi2Te4 flakes. That they are a Hall response of the stated orders is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3; Supplementary Figs. 6, 13; C-002
- **Would settle it:** the part of V3ω and V5ω that reverses with magnetization, with fitted exponents and a longitudinal harmonic comparison.
- **Summary:** Harmonics are real; their identity as (2n+1)th-order Hall responses is not shown.

### B-04: Maximum amplitudes

**Check.** Fig. 2a–d give |V3ω| = 25 µV at 120° and 300°, |V5ω| 3.5 µV and |V7ω| about 0.7–0.8 µV at 5 µA, matching the text within reading error. No uncertainty is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches Fig. 2.

### B-05: Ninth and eleventh harmonics

**Check.** Supplementary Fig. 2 shows 9ω at 5 K and 4 K and 11ω at 1.8 K reaching about 0.14, 0.45 and 0.65 µV, above a scatter of about 0.05 µV. The signals are present; their fitted power laws do not follow the data (B-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Signals above scatter in Supplementary Fig. 2.

### B-06: Second harmonic is small

**Claim (verbatim).** "The second-order nonlinear Hall response (V2ω) is negligibly small compared to the odd-order responses" (p. 6)

**Internal evidence.** Supplementary Fig. 1 shows V2ω rising to about 0.8 µV against 18 µV of V3ω at 330°, 5 µA and 5 K on device S1. At the same angle and current V7ω is about 0.6 µV (Fig. 3c) and V9ω at 5 K about 0.13 µV, so V2ω is small beside the third harmonic (and several times below the fifth, 3 µV) but not beside the seventh and ninth. The 6SL device has a large second harmonic (Supplementary Fig. 20); the claim is about the 5SL device.

**Strongest reading.** At 330° in S1, V2ω is about 5% of V3ω.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supplementary Fig. 1; Fig. 3c
- **Summary:** Small beside the third harmonic, but larger than the seventh and ninth; shown at one angle.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03
- Registry changes made in this phase: none
