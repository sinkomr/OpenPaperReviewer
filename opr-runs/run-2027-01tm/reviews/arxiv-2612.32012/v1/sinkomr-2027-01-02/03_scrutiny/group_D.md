# Scrutiny, group D: scaling analysis

### D-01: intrinsic regime from σ–σ plot

**Claim (verbatim).** "fall in the intrinsic regime and exhibit only weak dependence on 𝜎𝑥𝑥 , indicating that the giant AHE in Fe2Ge is predominantly originated from the intrinsic mechanism" (Sec. III, p. 13)

**Internal evidence.** σxx = 1.5-2.6e4 Ω⁻¹cm⁻¹. B//c AHC stays within about 456-511. B//ab AHC falls 370 → 227.

**Literature.** The moderately dirty regime has σxy insensitive to scattering [C-006]; this does not separate side-jump from intrinsic [C-010].

**Alternatives.** Side-jump; temperature dependence of M; extrinsic terms of either sign.

**Standard practice.** Linear-scale σ against σxx and M normalization (P-10).

**Strongest reading.** Skew scattering is unlikely to dominate for B//c.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a,c; C-006; C-010
- **Would settle it:** Vary disorder at fixed temperature.
- **Summary:** The conductivity range is the intrinsic/side-jump regime, but the in-plane-field AHC varies by about 40%, hidden by a plot spanning 18 decades vertically.

### D-02: scaling linearity

**Claim (verbatim).** "𝜌𝑥𝑦 exhibits an approximately linear dependence on 𝜌𝑥𝑥 over the temperature range from 2 K to 320 K for both configurations" (Sec. III, p. 13)

**Internal evidence.** Red points follow the line. Blue points above x ≈ 6.5e-9 fall below it, by about 0.25 µΩ cm at the last point. The paper says a few points deviate.

**Literature.** The proper-scaling analysis separates residual and thermal resistivity [C-009]; it presumes ρAH proportional to a magnetization that is effectively constant in that study.

**Alternatives.** M(T) change (1.50 → 1.04 µB/f.u. in-plane) bends the curve.

**Standard practice.** Normalize by M(T); give intercept and uncertainties.

**Strongest reading.** Linear for B//c; only over the lower part of the range for B//ab.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4d, Fig. 4a; C-009
- **Would settle it:** Refit ρA/M against ρxx² with stated window.
- **Summary:** Holds for B//c; the B//ab points bend below the line at high temperature, and M there changes by 30%.

### D-03: c-axis intrinsic AHC

**Check.** This claim covers the B//c slope, 523.30. End points (1.45e-9, 0.67e-6) and (4.2e-9, 2.12e-6) give 1.45e-6/2.75e-9 = 527. The intercept is about -0.09 µΩ cm (about -67 Ω⁻¹cm⁻¹ at 2 K). No uncertainty; five figures are unwarranted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The B//c slope reproduces from the plotted points (about 525); the in-plane value is judged in D-04.

### D-04: in-plane intrinsic AHC

**Claim (verbatim).** "201.52 Ω-1·cm-1 for B//c-axis, I//ab-plane and B//ab-plane and I//c-axis, respectively" (Sec. III, p. 13 (in-plane value))

**Internal evidence.** Fig. 4d B//ab spans ρxx² = 2.3-8.6e-9 (ρ = 48-93 µΩ cm); Fig. 1d I//c spans 38-78 (ρ² = 1.4-6.0e-9). Its low-T points, 0.86-0.93 µΩ cm, match total ρ⊥ (Fig. 3b, ≈0.85) and not ρA (Fig. 3c, 0.69-0.80). With Fig. 1d and 3c values: slope = (1.73-0.69)e-6/(6.0-1.44)e-9 = 228 from 2 K, or (1.73-0.78)e-6/(6.0-1.52)e-9 = 212 from about 30 K, both near 201.52; but σ(2 K) = 478 instead of the ≈370 of Fig. 4a, and σ(320 K) = 288 instead of ≈227. The formula for σ with anisotropic ρxx, ρzz is not given.

**Literature.** None needed.

**Alternatives.** A second specimen with different resistivity, or use of √(ρxx·ρzz); neither is stated (√(38·38) gives the same 38 at 2 K, so it does not explain 48).

**Standard practice.** State inputs (P-2, P-6).

**Strongest reading.** The in-plane-field intrinsic AHC is about 200-230 Ω⁻¹cm⁻¹; its share of the total at low T is uncertain (about 40% with Figs. 1d and 3c, 54% with Fig. 4).

**Defence.** The slope itself survives a refit with Figs. 1d and 3c, so the verdict is Partially Supported. Severity stays Major: the total in-plane-field AHC, and with it the stated anisotropy, changes with the choice of inputs (at 2 K, 478 against 456 for B//c).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, Fig. 3b,c, Fig. 4a,d
- **Would settle it:** Publish ρxx(T), ρA(T) and the conversion formula for this specimen.
- **Summary:** Figs. 1d and 3c give a similar slope, 210-230, but the resistivities and Hall values plotted in Fig. 4d do not match them, so 201.52 and the in-plane conductivities cannot be reproduced.

### D-05: intrinsic nodal-line origin

**Claim (verbatim).** "the giant AHE is predominantly contributed by the intrinsic Berry curvature associated with nodal-line features in momentum space within canted ferromagnetic state" (Abstract)

**Internal evidence.** For B//c the ρ² slope (523) accounts for the total (456-511) with a small negative remainder. For B//ab, 201.5 of 370 at 2 K is 54%. The AHC for B//c is read in the saturated state, M//c, but Fig. 5 uses moments 65° from c (25° from y). The computed σxy = 228 is 44% of 523. Which states contribute to the integrated AHC is not decomposed; Fig. 5c shows Ωz on one plane only.

**Literature.** ρ² scaling contains side-jump as well as the Berry term [C-007, C-010].

**Alternatives.** Side-jump; other band features; broad-band Berry curvature.

**Standard practice.** Calculation at M//c with an energy- and k-resolved decomposition (P-11).

**Strongest reading.** For B//c the AHE is dominated by a scattering-independent (intrinsic plus side-jump) term.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d, Fig. 5, Sec. III p. 14; C-010
- **Would settle it:** Compute σxy with M//c and show the share from the gapped nodal lines.
- **Summary:** Scaling favours a mainly ρxx²-type term for B//c; the link to nodal lines rests on a calculation for a different magnetization direction giving under half the value.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
