# Group B: Model and its validity

### B-01: Rate equations

**Check.** Eqs. (1)-(4) are the standard three-state equations for a spinless dot with an excited state. An independent implementation reproduces the zeros and lobes of Figs. 2c, 3 and 4. Spin degeneracy is left out (see D-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Equations are correct for the spinless model stated and reproduce the plotted curves.

### B-02: Arbitrary biases

**Check.** Not expanding the Fermi functions removes the linear-response restriction. The model still needs sequential tunnelling, broadening below k_BT, and here ignores bias dependence of the tunnel rates, which the paper states for the gate only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: II; C-006
- **Would settle it:** Statement of the bounds on bias and temperature.
- **Summary:** Holds for any bias only within the sequential, narrow-level regime.

### B-03: Sequential-tunnelling validity condition

**Claim (verbatim).** "... and (iii) 𝑘𝐵 𝑇𝐿 and 𝑘𝐵 𝑇𝑅 are larger than the intrinsic lifetime broadening of both levels [25,48,49]." (II, p. 4)

**Internal evidence.** The paper states the condition and never checks it. With the rate Γ used as in I = eΓ/2, each level has total escape rate 2Γ and width ħ·2Γ. For Γ_E = 50 GHz: 6.58e-16 eV·s × 1.0e11 /s = 66 µeV; even ħΓ_E = 33 µeV. k_BT = 0.86 µeV at 10 mK, 8.6 µeV at T_R = 0.1 K. For Γ_G = 5 GHz the width is 6.6 µeV against 0.86 µeV at 10 mK. Fitted device values: Γ_E = 39 GHz gives 51 µeV against k_BT_R = 30 µeV and k_BT_L = 53 µeV.

**Literature.** [49] lists k_BT larger than the intrinsic lifetime broadening as a condition of the method [C-006].

**Alternatives.** If Γ were meant as a linewidth over h rather than a rate, the current formula eΓ/2 would not follow.

**Standard practice.** Either show the condition holds or use a broadened-level (transmission) calculation (P-24).

**Strongest reading.** The simulations with Γ_E = 50 GHz are a formal rate-equation exercise outside the stated regime; line shapes would be broadened by 4 to 8 times k_BT_R.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: II, Figs. 2-5; C-006
- **Would settle it:** A calculation with lifetime broadening included for the Fig. 4a and Fig. 5e parameters, showing whether the extra zeros survive.
- **Summary:** The stated condition k_BT > level broadening fails for Γ_E = 50 GHz at the simulated temperatures, and for the fitted device values.

## Group B summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
