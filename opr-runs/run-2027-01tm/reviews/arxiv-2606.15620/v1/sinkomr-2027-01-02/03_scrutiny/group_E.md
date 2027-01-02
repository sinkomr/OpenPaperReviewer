# Scrutiny: group E, Hall effect

### E-01: Negative Hall sign

**Check.** All three curves are negative to 4 T. Antisymmetrisation is not described. In a two-band system the sign reflects densities and mobilities together, so 'dominate' means a larger n mu^2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 11
- **Summary:** Negative rho_xy is shown for the pristine crystal.

### E-02: Linearity at 30 and 50 K

**Claim (verbatim).** "At elevated temperatures (30 K and 50 K), ρxy exhibits approximately linear field dependence, consistent with single-band electron transport." (Fig. 11 caption, p. 11)

**Internal evidence.** Traced from Fig. 11: rho_xy(4 T)/rho_xy(2 T) = 3.4 at 5 K, 2.3 at 30 K, 2.3 at 50 K; linear would give 2.0. The caption also says the 5 K deviation is at high fields and the text says low fields. The text puts linearity above about 50 K.

**Strongest reading.** The curvature is much weaker at 30 and 50 K than at 5 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 11
- **Would settle it:** Quote the fit residual to a straight line.
- **Summary:** The 30 K and 50 K curves are visibly curved, less than at 5 K.

### E-03: Electron density

**Claim (verbatim).** "Analysis of the high-field linear slope of ρxy(B) yields an electron carrier density of approximately ne ~ 3 × 1019 cm-3" (Sec. III.E, p. 10)

**Internal evidence.** From Eq. (5), the slope tends to 1/[e(n_h - n_e)] only when |n_h - n_e| mu_e mu_h B >> n_e mu_e + n_h mu_h; 1/(n_e e) applies to one band. The traced 5 K curve is still curving at 4 T, and its temperature is not stated for the slope. Calculation: slope about 3.5 x 10^-7 Ohm m/T near 4 T gives 1/(eR) = 1.8 x 10^19 cm^-3; -87/4 gives 2.9 x 10^19. No two-band fit values are reported although fit lines are drawn.

**Literature.** Zhu et al. find n = 6.6 and p = 6.9 x 10^19 cm^-3 [C-004].

**Strongest reading.** An effective Hall density of order 10^19 cm^-3.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (5); C-004
- **Would settle it:** Report the two-band fit parameters.
- **Summary:** A high-field slope does not give n_e in a nearly compensated two-band system.

### E-04: Hall evidence for multiband transport

**Claim (verbatim).** "Nonlinear Hall resistivity provides independent evidence for the underlying multiband character of transport in this system." (Abstract; Sec. III.E)

**Internal evidence.** The curvature supports more than one carrier type in the pristine crystal. Hall data are shown for no doped crystal, so it cannot support the x = 0.1 breakdown, as the conclusion of Sec. III.E implies.

**Literature.** Multiband transport in WTe2 is established [C-007, C-004].

**Alternatives.** Field-dependent mobility can also curve rho_xy.

**Standard practice.** Hall data for each composition (P-9).

**Strongest reading.** Pristine WTe2 shows multiband Hall response at 5 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 11; paper: Sec. III.E
- **Would settle it:** Hall measurements at x = 0.05 and 0.1.
- **Summary:** Holds for pristine WTe2 only; it says nothing about the doped crystals or their angular anisotropy.

### E-05: Electron-dominated band structure

**Claim (verbatim).** "indicate that electron carriers dominate the overall transport response, consistent with the electron-dominated band structure of WTe2 reported by ARPES [16] and quantum oscillation studies [26]." (Sec. III.E, p. 10)

**Internal evidence.** The paper's introduction uses [16] for near-perfect compensation.

**Literature.** Pletikosic et al. report hole and electron pockets of about the same size [C-005]; Zhu et al. report compensation within 4 % [C-004].

**Strongest reading.** The Hall sign here is electron-like.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-005; C-004
- **Would settle it:** Remove or reword.
- **Summary:** Both cited works report compensated electron and hole populations.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
