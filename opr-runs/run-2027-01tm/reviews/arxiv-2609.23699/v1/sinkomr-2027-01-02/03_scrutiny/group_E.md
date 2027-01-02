# Phase 3: Group E, Angle-dependent magnetoresistance

### E-01: rotation axis

**Claim (verbatim).** "the crystal was rotated about the y-axis, continuously varying the field direction from the in-plane to the out-of-plane orientation." (Sec. VI, Fig. 4(a))

**Internal evidence.** Rotation about y moves H in the x–z plane, so 90° would be H∥x = I. Yet 90° gives the H∥y value (41%) and 0° the H∥z value (28%), and Fig. 3 has I∥x. Fig. 4(a) draws H obliquely and does not settle it.

**Literature.** Not needed.

**Alternatives.** If H really reached H∥I at 90°, the equality with H∥y would mean no transverse–longitudinal difference; then Fig. 3(a) is mislabelled.

**Standard practice.** State the plane and angle zero. (P-26)

**Strongest reading.** H was rotated from c to the in-plane direction perpendicular to I (most consistent reading).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3, Fig. 4(a,b), Sec. VI
- **Would settle it:** A statement of the rotation plane and a corrected Fig. 4(a).
- **Summary:** The 90° and 0° sweeps reproduce H∥y and H∥z, so the rotation was in the y–z plane, about the current axis x.

### E-02: twofold ADMR

**Claim (verbatim).** "Angle dependent measurements further reveal a pronounced twofold MR anisotropy with additional higher order contributions." (Abstract; Fig. 4(c,d))

**Internal evidence.** Maxima at 90° and 270°, cusps at 0° and 180°, about 7% at 2–9 K. The plotted fit has A0, A2, A4, A6 ≈ 4.39, −3.05, −0.70, −0.21% (digitized). The two half-turns agree to within reading accuracy (5, 9 K); no symmetrization is stated.

**Literature.** Anisotropy between c and ab is also visible in [C-001] field sweeps.

**Alternatives.** An angle offset or wobble changes phase, not periodicity.

**Standard practice.** State any symmetrization; the amplitude conflict is E-03. (P-18)

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c,d)
- **Summary:** The curves repeat every 180° and need harmonics beyond cos 2θ; the meaning of those terms is judged separately.

### E-03: ADMR against field sweeps

**Claim (verbatim).** "The ADMR reaches a maximum value of approximately 7% at 2 K and gradually decreases with increasing temperature." (Sec. VI, Fig. 4(c))

**Internal evidence.** Fig. 4(b), 2 K, 12 T (digitized, ±0.7): 0° 28.5, 30° 37.4, 45° 37.2, 60° 38.5, 75° 38.1, 90° 41.3% (mean of the +12 and −12 T ends; 90° from −12 T only). ρ(0 T) does not depend on θ, so ρ(θ)/ρ(0°) − 1 = (1+MR_θ)/(1+MR_0) − 1 = 6.9, 6.8, 7.8, 7.5, 10.0% (±0.8). Fig. 4(c) gives 3.4, 5.1, 6.0, ≈6.7, 7.0% at the same angles. At 30° they differ by a factor of two. The ADMR definition is not given; normalizing to ρ(0 T) instead makes the mismatch larger (about 9 and 13 points at 30° and 90°). The temperature trend (6.9, 6.7, 6.7%) is slight.

**Literature.** Not needed.

**Alternatives.** Different runs, crystals or contacts; remounting offset; a different ADMR definition; processing of the angular data.

**Standard practice.** Define ADMR and check it against sweeps. (P-3, P-4, P-26)

**Strongest reading.** A several-percent anisotropy with ρ larger in plane; its angular dependence is not established, because two data sets in the paper disagree.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b), Fig. 4(c)
- **Would settle it:** Raw ρ(θ) at 12 T with the ρ(H) points at the six angles from the same mounting.
- **Summary:** The 12 T values in Fig. 4(b) imply about 10% at 90° and 7% at 30°, against 7% and 3.4% in Fig. 4(c).

### E-04: origin of the twofold term

**Claim (verbatim).** "The twofold symmetry of the ADMR data is the usual term that originates from the relative angle between the applied in-plane current and the external field." (Sec. VI)

**Internal evidence.** With rotation in the y–z plane and I∥x (E-01), H ⊥ I always. The twofold term is then the difference between H∥c and H∥ab (crystal, shape and magnetic anisotropy).

**Literature.** Not needed: geometry.

**Alternatives.** Fermi-surface (orbital) anisotropy; anisotropic MR from M relative to c.

**Standard practice.** State the mechanism consistent with the geometry. (P-26, P-8)

**Strongest reading.** The twofold term reflects inequivalence of c and ab. The same section already ties the angular dependence to magnetic anisotropy and moment orientation, and the Conclusion rests only on that, so removing this sentence leaves the conclusions standing (Minor).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3, Fig. 4(a,b)
- **Would settle it:** Confirm the rotation plane.
- **Summary:** In the geometry that the field sweeps require, H stays perpendicular to the current at every angle, so the current–field angle cannot produce the twofold term.

### E-05: symmetry of the fourfold term

**Claim (verbatim).** "The four-fold symmetric component observed in the ADMR is not anticipated on the basis of the point-group symmetry of the hexagonal lattice, which permits only two-fold and six-fold angular contributions." (Sec. VI)

**Internal evidence.** In P6/mmm the mirror z→−z with Onsager reciprocity gives ρ(θ) = ρ(180°−θ) = ρ(180°+θ) and nothing more, so cos 2nθ is allowed for all n. The 5 and 9 K data are close to a|sin θ| + b, and the 2 K data lie near 7%|sin θ|. Since |sin θ| = 2/π − (4/π)Σ cos 2nθ/(4n²−1), it has A4/A2 = 0.20 and A6/A2 = 0.086; the plotted fit has 0.23 and 0.07. The fit also misses the cusp (0.4% at 0°, data 0). Even for in-plane rotation, a current along a lowers the symmetry of ρxx and permits cos 4φ.

**Literature.** Ghosh et al. fit up to eightfold terms in Fe-based HoFe6Sn6 and DyFe6Sn6 [C-006].

**Alternatives.** Non-sinusoidal angular law (for example response to one field component) explains the terms without a separate fourfold mechanism.

**Standard practice.** Symmetry analysis for the actual rotation plane. (P-8, P-9)

**Strongest reading.** The angular dependence is not a pure cos 2θ. The paper leaves the origin of the fourfold term open (Sec. VI), and the Abstract and Conclusion claim only a twofold anisotropy with higher-order terms, which stands (Minor).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(c,d), Sec. VI
- **Would settle it:** Rotation in defined planes with a symmetry-based expansion.
- **Summary:** For a rotation from c to ab all even harmonics are allowed, and a |sin θ|-like line shape alone produces fourfold and sixfold terms of the observed size.

### E-06: sixfold term

**Claim (verbatim).** "The small sixfold component observed in the ADMR is likely associated with the underlying magnetocrystalline anisotropy." (Sec. VI)

**Internal evidence.** A6 ≈ −0.21% (fit). The rotation is about an in-plane axis.

**Literature.** Not needed.

**Alternatives.** Third term of the |sin θ| series (E-05).

**Standard practice.** In-plane rotation. (P-8)

**Strongest reading.** A small cos 6θ Fourier term is present in the fit.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(d), Sec. VI
- **Would settle it:** In-plane field rotation.
- **Summary:** The rotation does not sample the sixfold in-plane axes; the paper itself says an in-plane study is needed.

### E-07: meaning of A0

**Claim (verbatim).** "Here, A0 simply shows the temperature dependence of the zero field resistivity" (Sec. VI)

**Internal evidence.** The data are 0 at θ = 0° at every temperature and the fit has A0 = 4.39% at 2 K, about the mean of the curve.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** Define the fitted quantity. (P-2)

**Strongest reading.** A0 is the constant Fourier term.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(c,d)
- **Would settle it:** Define ADMR.
- **Summary:** A0 is the angle average of a curve normalized to zero at θ = 0, not a zero-field quantity.

### E-08: fourfold precedents

**Claim (verbatim).** "Such anomalous four-fold contributions, despite the underlying hexagonal symmetry, have also been reported in other 166-family kagome compounds [42] as well as in several other systems [9, 43–45]." (Sec. VI)

**Internal evidence.** Citation statement.

**Literature.** [C-006] reports C4 in RFe6Sn6; [C-013] reports fourfold AMR in Mn3Ga (abstract). [C-008] is a study of field-linear Hall response and [C-009] of twofold (and sixfold) c-axis resistivity; neither reports a fourfold term in the text searched. [C-014] (abstract) concerns planar Hall effect and does not mention one.

**Alternatives.** Supplementary material of [9] or [44] was not searched.

**Standard practice.** Cite only sources with the feature. (P-9)

**Strongest reading.** Fourfold terms are reported in [42] and [43].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; C-013; C-008; C-009
- **Would settle it:** Replace or qualify refs 9, 44, 45.
- **Summary:** Refs 42 and 43 report fourfold terms; the opened texts of refs 9 and 44 do not.

### E-09: 50 K sign change

**Check.** Fig. 4(c): 50 K minima (≈ −1.15%) at 90° and 270°, maxima at 0° and 180°, opposite to 2–9 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(c)
- **Summary:** At 50 K the anisotropy changes sign, which is a 90° shift of the cos 2θ term.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 5 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
