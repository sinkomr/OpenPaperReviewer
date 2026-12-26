# Phase 3: Group E, Intermediate fields and phase boundaries

### E-01: Linear intermediate-field recovery

**Check.** Fig. 3(c) shows linear behaviour from about 0.3 to 1 Hc2 at four temperatures. Points at low field depart strongly, and some lie below the axis limit of -1 (from Fig. 2(b), κxy/κxy(n) reaches about -7 at 0.2 T); the clipping should be stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(c)
- **Summary:** Above about 0.3 Hc2 the data follow straight lines up to Hc2.

### E-02: Intercept sign change as signature of the small hole gap

**Claim (verbatim).** "its sign reversal below 3.5 K is a direct signature of the smaller superconducting gap on the hole band: in a single-band superconductor, a linear mixed-state recovery of κxy /H should simply vanish as H, T → 0 without changing sign." (p. 4)

**Internal evidence.** Intercepts are about +0.19, +0.04, -0.36, -0.30 at 4.5, 3.5, 2.4, 2.1 K, extrapolated from above 0.3 Hc2; the paper itself says they are not the zero-field response. No derivation shows that a single band cannot give a negative intercept, and a two-carrier metal can do so through band-dependent lifetimes.

**Literature.** Lifetime-driven Hall anomalies below Tc are known [C-010].

**Alternatives.** Band-dependent τ(H,T) in vortex states; multiband anisotropy.

**Standard practice.** Show the single-band and two-band calculations (P-3).

**Strongest reading.** The intercept changes sign, consistent with two carrier types weighted differently.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c); paper: SM item 2
- **Would settle it:** A vortex-state calculation of the intercept with both assignments and with lifetime differences.
- **Summary:** The intercept is an extrapolation across fields where the data depart from the line, and the single-band expectation is asserted.

### E-03: Mean-field gap suppression is not linear near Hc2

**Check.** From Eq. (16), dR/dy is proportional to -y²/4 at small y, so 1 - R ∝ y³ ∝ (1 - H/Hc2)^(3/2); checked numerically. The same substitution, with Hc2(T), is what reproduces the curves of Fig. 3(a) (D-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (16)
- **Summary:** Differentiating Eq. (16) gives dR/dy = -y^2 e^y/(1+e^y)^2, so 1 - R goes as y^3.

### E-04: Caroli-Cyrot origin of the linear recovery

**Claim (verbatim).** "At intermediate fields, vortex-state transport gives way to a linear Caroli–Cyrot recovery of κxy /κxy(n) toward the normal state" (p. 4, conclusion)

**Internal evidence.** The SM says ℓ ≤ ξ0 "rigorously justifies" the Caroli-Cyrot expansion. By A-06, ℓ is 6-9 ξ0.

**Literature.** Ref. [37] is titled for dirty superconducting alloys and longitudinal thermal conductivity; it could not be opened [C-012].

**Alternatives.** Clean-limit vortex scattering; Doppler or core-state effects.

**Standard practice.** Derive the Hall response in the applicable regime (P-10).

**Strongest reading.** The data are linear in field; the mechanism is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM item 2; C-012
- **Would settle it:** A theory for κxy valid at ℓ/ξ of 6-9, or evidence that ℓ is much shorter than the mobilities imply.
- **Summary:** The cited theory is for dirty alloys and the paper's numbers put the crystals on the clean side.

### E-05: Bulk superconductivity and phase boundaries

**Check.** The ZFC signal and the jump in Fig. 1(a) show bulk superconductivity. A 2 mm × 0.44 mm disk along its axis has a demagnetizing factor near 0.7, giving an enhancement of about 3, as plotted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S2; paper: Fig. 1(a)
- **Summary:** Sharp transition, specific-heat jump, and a demagnetizing enhancement of the expected size.

## Group E summary

- Verdicts: 3 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
