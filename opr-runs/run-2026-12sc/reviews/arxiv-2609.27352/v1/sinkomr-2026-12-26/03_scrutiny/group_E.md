# Group E: Modified GLAG analysis

### E-01: Printed model equation

**Claim (verbatim).** "The reduced upper critical field is described by" (Sec. IV, Eq. 5)

**Internal evidence.** Near T_c, ln t ≈ −(1−t) and ψ′(1/2) = π²/2, so ψ(1/2 + c h/t) − ψ(1/2) ≈ (π²/2) c h; h = 1−t needs c = 2/π². With c = π²/2 one gets h = 4(1−t)/π⁴ = 0.041(1−t). Numerical solution confirms; with 2/π² the curves reproduce Fig. 5c.

**Literature.** Standard dirty-limit pair-breaking equation.

**Alternatives.** Typesetting inversion of the fraction.

**Standard practice.** Equations should reproduce the computation (P-6).

**Strongest reading.** The computation appears right; the printed equation is not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 5 and the definition of h
- **Would settle it:** Correct the fraction in Eq. 5.
- **Summary:** Eq. 5 prints the coefficient π²/2; with h as defined, the slope at Tc requires 2/π². As printed the initial slope would be 0.041, not 1. The plotted curves evidently use the correct form.

### E-02: Improved fit

**Claim (verbatim).** "the modified GLAG model provides a substantially improved description of the low-temperature Hc2(T) for both field orientations." (Sec. IV; Abstract; Fig. 5c)

**Internal evidence.** Own solution of Eqs. 5-6 (coefficient 2/π²), slopes 5.56 and 1.92 T/K taken from the WHH curves: rms 0.04 T (∥, w = 0.99) and 0.03 T (⊥, w = 0.88).

**Literature.** Model of [18]; its full text was not obtained [C-016].

**Alternatives.** Any one-parameter upward-curvature model may do as well; judged in E-03.

**Standard practice.** w is one added parameter; no uncertainty (P-2).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5c, Eqs. 5-6
- **Summary:** Recomputation with the corrected coefficient reproduces the data to about 0.04 T rms with w = 0.99 and 0.88.

### E-03: Diffusivity variation may contribute

**Claim (verbatim).** "suggesting that spatial variations in electronic transport properties may contribute to its anomalous temperature dependence." (Abstract)

**Internal evidence.** Support is the fit alone. w ≤ 1 keeps D ≥ 0; w = 0.99 spans D/D0 from 0.01 to 1.99. The largest enhancement the semicircle form allows is 1.21 × the orbital value (own calculation), about what the in-plane data need. ⊥ needs w = 0.88 (16-fold).

**Literature.** Upward curvature also arises from two-gap superconductivity, discussed for MgB2 in [19] [C-006]. [18] not read [C-016].

**Alternatives.** Multiband superconductivity; an anisotropic gap; quasicrystal-specific critical states. None tested.

**Standard practice.** Compare alternative models and give independent evidence of inhomogeneity on the ξ ≈ 4-13 nm scale (P-12).

**Strongest reading.** The paper claims only that variations "may contribute" (Abstract) and calls this "A possible origin" (Sec. IV). A physically motivated model that reproduces the curves supports that much; it does not show the mechanism acts or exclude others.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c, Sec. IV
- **Would settle it:** Fit a two-band dirty-limit model to the same data and test the D distribution by a local probe or controlled disorder.
- **Summary:** As a stated possibility it holds: a distributed-diffusivity form reproduces the data. The in-plane fit sits at the model limit, no alternative was fitted and no distribution was measured, so it is not a test.

### E-04: Orbital pair breaking dominates

**Claim (verbatim).** "The modified-GLAG analysis indicates that 𝐻c2 is predominantly determined by orbital pair breaking for both field orientations." (Sec. IV)

**Internal evidence.** Eq. 5 is orbital-only by construction.

**Literature.** No outside source needed.

**Alternatives.** Not applicable.

**Standard practice.** A fit with a paramagnetic term would be needed (P-5).

**Strongest reading.** Pauli limiting is weak in-plane, from D-03.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 5
- **Would settle it:** Include a Maki/spin-orbit term in the distributed-diffusivity fit.
- **Summary:** Eq. 5 contains no paramagnetic or spin-orbit term, so its fit cannot weigh them against orbital breaking. The conclusion itself is plausible from the in-plane Pauli excess.

## Group E summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
