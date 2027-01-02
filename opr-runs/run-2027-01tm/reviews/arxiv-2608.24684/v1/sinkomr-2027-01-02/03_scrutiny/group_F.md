# Group F: Theory

### F-01: corrugation large at small angle only

**Claim (verbatim).** "at small twist angles (θ < 1°; Fig. 5, A to C), both out-of-plane and in-plane atomic corrugations are pronounced ... This effect is not observed in RG/hBN with large twist angles (θ > 1° ...), where lattice relaxation is negligible" (p. 8)

**Internal evidence.** Fig. 5A, B (0.3 deg) and E, F (1.3 deg) use the same colour scales. Out-of-plane h is about 0.02 Å with ridges near 0.05 Å at 0.3 deg, and about 0.02–0.06 Å with spots near 0.09 Å at 1.3 deg. The in-plane |u| at 1.3 deg is as large as at 0.3 deg or larger. Since the 1.3 deg cell is smaller, the strain (about |u| times 2π/period) is larger still: with G = 4π/(√3 λ) = 0.50 nm⁻¹ (14.4 nm) and 0.82 nm⁻¹ (8.8 nm), equal |u| gives about 1.6 times more strain at 1.3 deg. The axes of Fig. 5 also show cells about 46 nm (0.3 deg) and 10.5 nm (1.3 deg) on a side, so the ratio in the plotted cells is about 4. These sizes match a/theta, the period without lattice mismatch (47 and 10.8 nm), not the RG/hBN periods with the paper's 1.7 % mismatch (14.1 and 8.8 nm).

**Literature.** Experiment finds relaxation in monolayer graphene on hBN to become weak below a 10 nm period [C-010], which is the expectation the text states; the paper's own calculation does not show it. Ab initio theory includes both relaxation strains [C-012]. A model of R5G/hBN finds the transverse displacement largest near 0.6–0.9 deg and the strain decaying quickly from layer to layer [C-009].

**Alternatives.** A plotting or labelling error in Fig. 5E, F would remove the conflict; nothing in the paper indicates one. The cell sizes raise the separate possibility that the calculation omitted the mismatch.

**Standard practice.** Plot strain, or its divergence, for both angles and give the relaxation method (P-16).

**Strongest reading.** Fig. 5 shows nonzero corrugation of the top layer at both angles.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5A, B, E, F; p. 8
- **Would settle it:** The relaxation outputs and the strain fields for both angles, from the calculation.
- **Summary:** The paper's own panels show corrugations at 1.3 deg at least as large as at 0.3 deg.

### F-02: several-meV potential, absent at large angle

**Claim (verbatim).** "leading to an estimated on-site potential variation of several meV. This effect is not observed in RG/hBN with large twist angles" (p. 8, Fig. 5C, G)

**Internal evidence.** Fig. 5C shows V between about −1.2 and −4.8 meV, mostly −2.4 to −4: a mostly uniform offset with stripes, peak-to-peak variation of a few meV. Fig. 5G is blank (V = 0 apart from edge dots), although E and F show corrugation at least as large as at 0.3 deg (F-01). The formula for V is not given.

**Literature.** One study of relaxation in R5G/hBN sets the deformation potential to zero because of screening [C-009].

**Alternatives.** Numerical artefacts: the stripes in C and the holes and edge points in C and G do not follow the moiré symmetry.

**Standard practice.** State the deformation-potential coupling, screening and strain used, and show the divergence of u (P-16). Methods are in the unavailable supplement.

**Strongest reading.** The authors' calculation returns a few-meV potential variation at 0.3 deg and none at 1.3 deg.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-01
- **Basis:** paper: Fig. 5C, E–G
- **Would settle it:** The expression and parameters for V and the input strain fields.
- **Summary:** The zero result at 1.3 deg is not explained by the plotted strains, and the method is not available.

### F-03: hBN electrostatic potential ruled out

**Claim (verbatim).** "this effect exists in all RG/hBN samples regardless of twist angle. Thus, the contribution of hBN-substrate-induced electrostatic energies can be ruled out" (pp. 7–8)

**Internal evidence.** No calculation of the substrate electrostatic potential on the top layer is shown.

**Literature.** An STM and continuum-model study finds that spectra on an RG/hBN moiré require a moiré potential on the top layer [C-013].

**Alternatives.** That an effect exists at all twist angles does not make it independent of twist angle. A potential with wavevector G at the hBN interface decays upward roughly as exp(−G d) if screening is neglected. With d = 1.0–1.34 nm (3–4 interlayer spacings of 0.335 nm), the transmission is about 0.51–0.60 at 14.4 nm and 0.33–0.44 at 8.8 nm; screening by intervening layers would reduce both and can sharpen the contrast. The interface potential itself also changes with relaxation.

**Standard practice.** Calculate the top-layer potential from the substrate for each angle (P-5, P-16).

**Strongest reading.** The substrate potential is present in all devices.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 7–8; C-013
- **Would settle it:** A self-consistent calculation of the top-layer potential versus twist angle with hBN electrostatics.
- **Summary:** Presence at every angle does not imply independence of angle; the main alternative is not excluded.

### F-04: interlayer hopping ignored

**Check.** The near-constant interlayer spacing is asserted; no spacing data are shown, and the method is in the unavailable supplement. A related model finds relaxation effects decaying quickly with layer number [C-009].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7
- **Would settle it:** Layer-resolved spacings from the relaxation.
- **Summary:** Supporting calculation not available.

### F-05: pseudo-field shifts Dirac points

**Check.** A strain pseudo-gauge field enters as a vector potential, off-diagonal in sublattice, and not as an on-site term; [C-009] writes it that way. It still changes the bands.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard strain theory.

### F-06: ref. 54: pseudo-field renormalizes bands and Berry curvature

**Check.** [C-009] computes that lattice relaxation, entering through a pseudo-gauge field and modified hopping, changes the bands and Berry curvature of pentalayer RG/hBN. The identifier printed for ref. 54 is wrong.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited work reports this.

### F-07: ref. 54: deformation potential renormalizes bands

**Check.** [C-009] states that a deformation-potential term should also be considered, but that screening is known to effectively set it to zero, and takes it as zero. It therefore does not support a renormalization by the deformation potential; it assumes the opposite. This is the term the paper's mechanism rests on.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-009 (Sec. III and supplement); paper: p. 8
- **Would settle it:** A justification, with source, of the unscreened or partly screened coupling used in the paper.
- **Summary:** The cited work sets the deformation potential to zero.

### F-08: isolated |C| = 1 band at small angle only

**Claim (verbatim).** "an isolated |C| = 1 Chern band can be obtained in small-angle regime (Fig. 5D) ... This is absent, however, in the large-angle case (Fig. 5H)." (p. 8)

**Internal evidence.** The cells drawn in Fig. 5 do not match the RG/hBN periods (F-09); whether the bands used them is not stated. Fig. 5D shows an isolated band labelled C = 1 at ν = 1, D = 0.9 V/nm, for 0.3 deg; Fig. 5H (1.3 deg) shows no isolated band of that kind and no Chern number. No calculation without corrugation is shown, so the role of corrugation is not isolated. Parameters are in the unavailable supplement.

**Literature.** Other work finds a |C| = 1 Hartree-Fock band with relaxation near 0.77 deg [C-009]; experiment finds the ν = 1 Chern state up to about 1.1 deg in hexalayer devices [C-005].

**Alternatives.** The difference between the angles could come from bandwidth and interaction scale at different periods, without corrugation.

**Standard practice.** Show the bands with corrugation switched off at both angles, and interaction parameters (P-4).

**Strongest reading.** One calculation at 0.3 deg returns an isolated C = 1 band.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5D, H
- **Would settle it:** Calculation details and corrugation-on versus -off results.
- **Summary:** The calculation cannot be checked and has no corrugation-off control.

### F-09: mechanism: corrugation-induced charge redistribution

**Claim (verbatim).** "Theoretical modeling attributes this mechanism to atomic-corrugation-induced charge redistribution." (Abstract; p. 8)

**Internal evidence.** Five problems. (0) Cell: the Fig. 5A–C axes show a single moiré cell about 46 nm on a side for 0.3 deg; with the paper's 1.7 % mismatch the period is about 14 nm, and the paper puts the maximum at ~15 nm (p. 3). Fig. 5E–G show about 10.5 nm instead of 8.8 nm. Either the axes are wrong or a different lattice was calculated. (1) No charge density or its redistribution is calculated or plotted. (2) Size: the potential in Fig. 5C varies by a few meV, against measured offsets of about 12–21 mV (Fig. 2D, I, O), a factor of roughly 3–10. (3) Pattern: Fig. 5C shows stripes, not the C_BN/C_N versus C_B contrast of Figs. 2 and 4. (4) Period dependence: rests on a blank Fig. 5G that conflicts with Fig. 5E, F (F-01, F-02). The main alternative, the substrate potential, is dismissed without calculation (F-03).

**Literature.** The cited relaxation study takes the deformation potential as screened to zero [C-009]. STM modeling of RG/hBN instead uses electrostatic moiré potentials on both outer layers [C-013].

**Alternatives.** Substrate electrostatics transmitted or Coulomb-imprinted on the top layer, which is period dependent (F-03); interaction-driven screening; site-dependent tip gating.

**Standard practice.** A mechanism claim needs the calculated top-layer LDOS or potential compared with the measured one, in size, phase and period dependence (P-16).

**Strongest reading.** The authors' model gives a few-meV on-site variation at 0.3 deg that they relate to strain.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** F-01, F-02, F-03
- **Basis:** paper: Fig. 5; p. 3; Fig. 2D, I, O; C-009
- **Would settle it:** A full calculation of site-resolved top-layer LDOS versus twist angle, with substrate electrostatics and screened strain coupling, overlaid on the data.
- **Summary:** The model misses the size and pattern of the data, its period dependence conflicts with its corrugations, and its plotted cells do not match the RG/hBN moiré periods.

## Group F summary

- Verdicts: 2 Supported, 0 Partially Supported, 3 Unsupported, 2 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: F-01, F-02, F-03, F-08, F-09
- Registry changes made in this phase: none
