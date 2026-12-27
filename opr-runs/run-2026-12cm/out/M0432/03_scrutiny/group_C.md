# Group C: Long wires and the electron-phonon model

### C-01: long wires strongly suppressed

**Claim (verbatim).** "In these devices, as expected, the excess noise is greatly suppressed relative to the magnitude that would be expected if one naively calculated the shot noise." (p. 19)

**Check.** Fig. 7 shows F ≈ 0.022 and 0.016 at 3 K, far below 1/3. The SiO2 points at 3.5, 10, 20 and 30 K were recomputed from raw spectra to within about 5-10% [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7; C-005
- **Summary:** Plain in the figure and reproduced from raw data for the SiO2 wire.

### C-02: model shape fails on SiO2

**Claim (verbatim).** "For the SiO2/Si substrate case, the functional form for 𝑆!,%7P%== (𝐼) from the electron thermalization with phonons model does not agree well with the observed excess noise" (p. 19)

**Check.** Clear at 3-7 K: the curves bend downward and the data do not. At 20 and 30 K the curve with fitted Γ follows the points closely (Fig. 8e, f), with modest deviations; the text also says the fits improve. "Any of the temperatures" is therefore stronger than the figure shows at high T. The low-T comparison also carries the zero-bias problem (A-05).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Would settle it:** Report residuals and χ² per temperature.
- **Summary:** Holds at low T; at 20-30 K the fitted curves follow the data closely.

### C-03: model underpredicts at high T

**Claim (verbatim).** "In long wires, the simple model of electron-phonon energy loss known to be quantitatively effective below a few Kelvin underpredicts the excess noise in the high bias, high temperature limit." (abstract)

**Recomputed.** Uniform-temperature limit with Γ = 5e9 K⁻³m⁻²: SiO2 wire, 30 K, 169 µA: E = 3.7 kV/m, (eE/k_B)² = 1.8e15, ΔT = 3.7e5/(5 T⁴) = 0.09 K, S_V = 3.3e-21 V²/Hz against 1.14e-19 measured (35 times). Si wire, 40 K: ΔT = 0.018 K, 5e-22 against about 8e-21 (15 times).

**Independent check from the deposit.** The dV/dI rise gives an electron temperature from R(T) at 169 µA of 32.9 K at a 30 K bath and 24.7 K at 20 K; the noise gives 33.2 and 24.7 K [C-005]. This supports real heating, not an artefact of the noise measurement. The paper does not use this check.

**Alternatives.** Hot phonons or substrate, weaker electron-phonon coupling, or a different power law all raise T_e; the claim as written only says the simple model at the low-T Γ falls short, which stands.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 8, 9; C-005; C-006
- **Summary:** Shortfall is 15-35 times, and resistance thermometry confirms the heating on SiO2.

### C-04: Si wire close to the model

**Claim (verbatim).** "The 3 K data is reasonably well matched using Γ ≈ 7 × 10" (p. 21)

**Check.** The 7e9 curve passes within about 10% of the points and undershoots at the highest bias, as stated; the value is near the 5e9 of the literature [C-006]. Γ comes from a coarse list of values with no uncertainty. (The text calls the fall to 5e8 at 40 K slow; it is a factor of 14 from 3 K.)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 9(a); C-006
- **Summary:** Curve with a near-literature Γ follows the 3 K data.

### C-05: substrate ratios

**Claim (verbatim).** "At maximum bias, the excess noise in the SiO2/Si substrate device exceeds that of the Si substrate case by about 2.5× at 3 K, and 9× at 20 K." (p. 22; Fig. 9 caption)

**Recomputed from the plotted points.** 3 K: 4.75/2.23 = 2.13. 20 K: 1.68/0.248 = 6.8 (±0.4 reading). 5 K: 2.3; 10 K: 3.4. The growth with temperature holds; the two quoted factors do not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 8(a,e), 9(a,e)
- **Would settle it:** Correct the factors or say how they were computed.
- **Summary:** Figures give 2.1 and 6.8, not 2.5 and 9.

### C-06: other exponents do not fit

**Claim (verbatim).** "We note that modification of the e-ph power law exponent (in Eq. (3)) to 4 or 6 does not yield fits consistent with the data for a fixed Γ for either of the devices." (p. 22)

**Check.** No curve, χ² or Γ is shown, so the statement cannot be judged from the paper. Huard et al. is cited for the model family but not for this test.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 22
- **Would settle it:** Show the n = 4 and 6 fits with residuals.
- **Summary:** Asserted with no results shown.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
