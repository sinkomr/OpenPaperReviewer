# Phase 3: Group D, Electronic structure and mechanism

### D-01: Nodal surface without SOC

**Claim (verbatim).** "the bands along the kz =  plane are doubly degenerate, forming the nodal surface." (Theoretical Framework, p.11)

**Internal evidence.** (T S2z)^2 = exp(-i kz) = -1 at kz = pi gives a twofold degeneracy per spin without SOC; Fig. 4b shows linear crossings at A, L, H and a generic point. The text calls T001 a fractional translation; it is a full one, which does not affect the result.

**Literature.** Same kind of screw-axis nodal plane as in other hexagonal magnets [C-007].

**Alternatives.** Accidental degeneracy is excluded by the symmetry argument.

**Standard practice.** Adequate for a calculated band feature.

**Strongest reading.** As written, for the calculated spin-polarized bands without SOC.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a,b; paper: p.11
- **Summary:** The screw-plus-time-reversal argument is standard and the computed bands show the degeneracy.

### D-02: SOC gaps the nodal surface

**Check.** Fig. 4e and Fig. S3c (red arrows) show gaps on the kz = pi plane once SOC is included. The magnetization direction used is not stated here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e; paper: Fig. S3c
- **Summary:** The SOC band structure shows gaps at former crossings.

### D-03: Flat bands crossing E_F

**Claim (verbatim).** "These features originate from two flat bands crossing the Fermi level along the Γ–M–K–Γ path as shown in Fig. 4 (c)." (Theoretical Framework, p.13)

**Internal evidence.** In Fig. 4c the boxed flat segments run along M-K at about -0.05 to -0.15 eV and do not cross zero there. The spin-down bands cross E_F along Gamma-M and K-Gamma, where they disperse.

**Literature.** None needed.

**Alternatives.** The flat Fermi sheets in Fig. 4d show weak in-plane dispersion at fixed kz, which is a different property from a flat band.

**Standard practice.** Density of states would show whether there is a flat-band peak near E_F; none is given.

**Strongest reading.** Some spin-down bands are nearly flat along M-K, about 0.05-0.15 eV below E_F.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Would settle it:** A density of states and a band-width figure.
- **Summary:** The flat segments lie below E_F along M-K; crossings happen in dispersive parts.

### D-04: Gapped nodal surface enhances Berry curvature

**Claim (verbatim).** "The combined effects of broken nodal lines and emergent nodal surfaces enhance berry curvature, which is likely responsible for the observed enhancement of the ANE." (Theoretical Framework, p.13)

**Internal evidence.** No figure in the paper plots Berry curvature or decomposes alpha by k or band.

**Literature.** Ref. [16] shows Berry curvature along a path with a sharp peak near L, which lies on the kz = pi plane, and gapped nodal rings [C-001]. The peak is a point in favour, but neither work traces it to the nodal-surface gap; ref. [16] does not attribute any of it to a nodal surface or flat band, nor compute alpha.

**Alternatives.** Other gapped crossings away from kz = pi, including the kz = 0 nodal rings of ref. [16].

**Standard practice.** k-resolved Berry curvature and the ANC with and without the region concerned.

**Strongest reading.** SOC-gapped crossings exist on the kz = pi plane and could contribute.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp.11-14; C-001
- **Would settle it:** Decompose sigma(E) and alpha into kz = pi, kz = 0 and other regions.
- **Summary:** No Berry-curvature map or k-resolved contribution to alpha is shown for the nodal surface.

### D-05: Calculated ANC near E_F

**Check.** Fig. 2e at +0.015 eV peaks at about 1.6 A/mK near 125 K and is 1.57 at 150 K; Fig. 2b agrees. The value depends on temperature: about 0.7 at 300 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e
- **Summary:** The +0.015 eV curve reaches about 1.6 A/mK near 125 K.

### D-06: Quantitative agreement of theory and experiment

**Claim (verbatim).** "The close quantitative agreement between the calculated anomalous Nernst conductivity and experimental results" (Abstract, p.1)

**Internal evidence.** Measured (Fig. 2c) against calculated (Fig. 2e), A/mK. 75 K: 0.29 against 0.5 (0 eV) and 1.3 (+0.015 eV). 150 K: 1.52 against 1.02 and 1.57. 300 K: 0.87 against about 0.70 for both. So +0.015 eV matches at 150 K but is 4.5 times high at 75 K; 0 eV is 1.7 times high at 75 K and 35 % low at 150 K; negative shifts are low at 150 K. The measured peak (140-160 K) is sharper than any curve.

**Literature.** Ref. [16] gives the film normal as (11-21), not the c axis, and computes the Hall response with magnetization along [010] [C-001]. This paper does not say that alpha_zx is the component probed.

**Alternatives.** Agreement at one or two temperatures can be produced by choosing the shift.

**Standard practice.** One stated chemical potential over the whole range, and the tensor component projected on the film geometry (P-24, P-25).

**Strongest reading.** The calculation gives an ANC of the same sign and order as measured, within a factor of about 1.5 at 150-300 K for a shift of 0 to +0.015 eV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2c, 2e; C-001
- **Would settle it:** Calculate alpha for the (11-21) film geometry at one chemical potential fixed independently, for example from sigma_xy.
- **Summary:** Same order of magnitude, but no single chemical potential reproduces alpha(T), and the tensor geometry is unaddressed.

### D-07: Band topology is the primary origin

**Claim (verbatim).** "establishes the topological electronic structure as the primary origin of the observed thermomagnetic transport" (Abstract, p.1)

**Internal evidence.** alpha is the larger part of S_xy (C-06). The comparison with theory is only approximate (D-06), and no extrinsic contribution is measured.

**Literature.** Ref. [16] supports a mainly intrinsic AHE [C-001].

**Alternatives.** Extrinsic alpha; conventional ferromagnetic ANE of comparable size.

**Standard practice.** Disorder scaling or an independently fixed chemical potential.

**Strongest reading.** Intrinsic Berry curvature of the bands can account for much of the measured ANC.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2c-2g; C-001
- **Would settle it:** Same as D-06 plus films of varied resistivity.
- **Summary:** An intrinsic band contribution of the right size is plausible; 'primary origin' is not isolated.

### D-08: Nodal surface and flat bands drive the ANE

**Claim (verbatim).** "arises from a sharply energy-dependent Berry curvature generated by the coexistence of Weyl nodal lines, nodal surfaces, and nearly flat bands near the Fermi level" (Conclusion, p.14)

**Internal evidence.** The title and conclusion attribute the ANE to nodal surfaces and flat bands. The evidence is a list of band features (Fig. 4) beside a total alpha(E) (Fig. 2). There is no Berry-curvature map, no k- or band-resolved alpha, no calculation with a feature removed, and no density of states. The flat segments sit below E_F (D-03). The body itself says only "likely responsible".

**Literature.** Ref. [16] shows Berry curvature from gapped nodal rings and Weyl points, with a sharp peak near L on the kz = pi plane [C-001]; it computes no alpha. In CoNb3S6 a nodal-plane origin was argued with dedicated calculations [C-007].

**Alternatives.** Gapped crossings elsewhere in the zone, nodal rings at kz = 0, many-band sums with no single dominant feature (alpha(E) in Fig. 2a oscillates throughout the whole 2 eV window).

**Standard practice.** A k-resolved or energy-window decomposition that assigns a stated fraction of alpha to each feature.

**Strongest reading.** The calculated band structure contains nodal lines, a nodal surface and nearly flat segments, and its total alpha is of the measured order. That is not evidence that those features drive the response.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 2, 4; C-001
- **Would settle it:** k-resolved Berry curvature near E_F and the fraction of alpha from kz = pi and from the flat segments.
- **Summary:** The features are shown in the bands, but nothing shows that they generate the computed Nernst response.

### D-09: Peak value and its energy

**Check.** Fig. 2a shows the 9.4 A/mK peak at -0.95 eV; near +0.95 eV the curve is close to zero. A value 0.95 eV from E_F also has no bearing on the measured transport.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Would settle it:** Correct the sign.
- **Summary:** The peak in Fig. 2a is at -0.95 eV, not +0.95 eV.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
