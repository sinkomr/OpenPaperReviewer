# Phase 3: Group B, magnetism

### B-01: ferromagnetism and T_C

**Claim (verbatim).** "High-quality epitaxial films exhibit robust ferromagnetism with a Curie temperature of ~370 K" (Abstract; Fig. 3)

**Internal evidence.** Hysteresis loops establish ferromagnetism; dM/dT has a minimum near 370 K. But M(400 K, 500 Oe) ≈ 260 emu/cm³, about half the 2 K value. A Curie-Weiss estimate for a paramagnet 30 K above T_C (n ≈ 5.4×10²⁸ Fe/m³, µ_eff ≈ 2.8 µB assumed) gives of order 1 emu/cm³ at 500 Oe; critical fluctuations raise this but not plausibly a hundredfold.

**Literature.** Reported T_C values are about 372 K [C-011] and 380 K [C-014], agreeing with the transition.

**Alternatives.** The residual magnetization is ordinary evidence for a second ferromagnetic phase with higher T_C (see A-02); substrate or holder signal cannot be judged because no background treatment is given.

**Standard practice.** M(T) would normally extend until M reaches the background (P-8).

**Strongest reading.** A magnetic component orders near 370 K and dominates the loss of magnetization there.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(a); C-011; C-014
- **Would settle it:** M(T) to above the disappearance of the residual signal, with substrate background subtracted.
- **Summary:** A transition near 370 K is shown, but much of the moment survives to 400 K, so the films are not a single ferromagnet with T_C ≈ 370 K.

### B-02: strong magnetocrystalline anisotropy

**Claim (verbatim).** "strong magneto crystalline anisotropy." (Abstract; p. 10)

**Internal evidence.** Out-of-plane saturation needs about 1.3 T, in-plane about 0.2 T: the film is easier to magnetize in plane. The demagnetizing field µ0Ms of a film with Ms = 700 emu/cm³ is 0.88 T, so thin-film shape alone gives this sign and most of this size. The in-plane loops stop at 0.5 T, still rising slowly (about 480 emu/cm³ at 350 K, against 600 out of plane at 2 T), so the two saturation values cannot be compared.

**Literature.** No source is needed for the shape term.

**Alternatives.** Shape anisotropy; substrate-background correction; incomplete saturation. The c axis is 54° from the film normal (A-01), so neither measurement direction is along it.

**Standard practice.** Torque or angle-resolved magnetometry with demagnetization and domain variants accounted for (P-8).

**Strongest reading.** Some anisotropy beyond shape may exist (1.3 T exceeds 0.88 T).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b,c)
- **Would settle it:** Angle-dependent torque magnetometry fitted with shape and four domain variants.
- **Summary:** Direction-dependent magnetization is shown, but shape anisotropy accounts for most of it and the crystalline part is not separated.

### B-03: K_eff value

**Claim (verbatim).** "The effective magnetic anisotropy constant (Keff) was estimated to be 5.24 × 10⁵ J/m³ at 2 K (Fig. 3(d)), confirming the highly anisotropic nature of Fe₅Si₃." (p. 10, Fig. 3(d))

**Internal evidence.** Integrating the difference of the plotted in- and out-of-plane curves gives about 2×10⁵ J/m³ (±30 %, read at 350 K and scaled to the moments), with in-plane the easier direction. The shape term µ0Ms²/2 is 2.3×10⁵ J/m³ at 350 K and 3.1×10⁵ at 2 K. The printed values are close to the sum of the two (4.2×10⁵ against 4.43×10⁵ at 350 K), although for an in-plane-easy film the sum is not the usual intrinsic constant; this reading is a hypothesis, since the main text gives no formula and the SI was not available.

**Literature.** No source needed.

**Alternatives.** A different definition (anisotropy field × Ms/2, or shape-corrected K_u) could give a larger number.

**Standard practice.** The formula, its sign convention and an uncertainty are needed.

**Strongest reading.** The net anisotropy of the film as measured is of order 2×10⁵ J/m³, easy plane.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b-d)
- **Would settle it:** State the formula and the integrated areas.
- **Summary:** The area between the plotted loops is about 2×10⁵ J/m³, not 5.24×10⁵, and no method is shown.

### B-04: saturation magnetization

**Check.** Cell volume (√3/2)a²c = 186.7 Å³, two formula units: 93.4 Å³ each. 700 kA/m × 93.4×10⁻³⁰ m³ / 9.274×10⁻²⁴ J/T = 7.05 µB. 7.4 µB needs 735 emu/cm³. Fig. 3 shows about 685-710.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(b,c)
- **Would settle it:** Correct one of the two numbers.
- **Summary:** 700 emu/cm³ converts to 7.05 µB per formula unit, not 7.4.

### B-05: steps and topological textures

**Claim (verbatim).** "The discrete steps observed in the M–H loops are thus likely a consequence of abrupt polarity switching and collective dynamics of these topologically protected spin structures" (p. 11)

**Internal evidence.** Fig. 3(b) shows steps near ±0.2 T at low T, weaker at 350 K.

**Literature.** The cited skyrmion observation is in focused-ion-beam foils of CVD nanorods [C-011], not in these films.

**Alternatives.** Two phases or two anisotropy classes (four in-plane variants, a second phase), or instrumental steps at a field-range change: none excluded.

**Standard practice.** Imaging (MFM, Lorentz TEM) or first-order reversal curves (P-11).

**Strongest reading.** The loops have a two-step shape.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(b); C-011
- **Would settle it:** Magnetic imaging of the films at the step fields.
- **Summary:** Two magnetic components with different coercivities give the same steps; no texture is imaged in the films.

## Group B summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
