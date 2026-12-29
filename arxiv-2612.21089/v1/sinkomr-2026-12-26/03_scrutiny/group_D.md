# Group D: Softening halo and compliance

### D-01: Red-shift and decay lengths

**Claim (verbatim).** "yields characteristic decay lengths of δ1 = 76.2 ± 41.7 nm on 43L and δ2 = 89.9 ± 42.7 nm on 59L (Fig. 4C and Table 1)" (Results, p10)

**Internal evidence.** A red-shift near the step is visible on 59L (≈ 0.5 GHz at 39 nm) and 43L (≈ 0.9 GHz at 127 nm). The lengths are weakly determined: 95 % intervals 36–180 and 45–208 nm; over 17 processing variants 57–96 and 30–96 nm, with the direct time-domain estimator giving 34.6 nm on 59L (Table S2). The 43L value depends on removing d⊥ < 125 nm; all strips give 247.8 ± 81.9 nm. The 59L points are not monotonic (dip near 150–175 nm, overshoot near 220–280 nm).

**Literature.** Zhang and Flannigan already reported softening at steps extending tens of nanometres [C-001].

**Alternatives.** Static bending or strain near the step, and the near-field mixing the paper invokes for 43L, could shape the profile.

**Standard practice.** The exclusion rule was chosen after seeing the dip (P-10).

**Strongest reading.** There is a near-step red-shift with a length of order tens to about 100 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4, Table S2, section S1
- **Would settle it:** Repeat fits on all scans with a stated, common exclusion rule.
- **Summary:** Red-shift seen; its length is poorly constrained and analysis-dependent.

### D-02: Fivefold to sixfold beyond welded

**Claim (verbatim).** "step-edge frequency softening extends fivefold to sixfold beyond welded Saint-Venant limits" (Abstract)

**Internal evidence.** 76.2/13.1 = 5.8 and 89.9/18.0 = 5.0. With the quoted 95 % intervals the ratios run 2.8–14 and 2.5–12. The pipeline applied to welded-truth synthetic data returns 18.8 and 26.0 nm, not 13.1 and 18.0 (Table S3), so against the like-for-like values the ratios are 4.1 and 3.5. The 34.6 nm time-domain variant is 1.9 times the welded value.

**Literature.** Slow decay of end effects in anisotropic strips is established [C-014].

**Alternatives.** The 13–18 nm reference is a static strip result, not the lateral scale of a dynamic mode (D-03).

**Standard practice.** A ratio needs the measurement bias and uncertainty carried into it (P-2).

**Strongest reading.** The fitted length in the primary scan exceeds the static welded value, probably by several times.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1, Table S2, Table S3
- **Would settle it:** The ratio with intervals, against welded-truth recovery, on each scan.
- **Summary:** Longer than the static reference, but 'fivefold to sixfold' is much sharper than the data.

### D-03: Softer interlayer shear compliance

**Claim (verbatim).** "revealing an order-of-magnitude softer boundary-layer interlayer shear compliance." (Abstract)

**Internal evidence.** C44 is not measured. It is obtained by setting the fitted frequency length equal to the decay length of a static, self-equilibrated end load in a uniform strip and solving for C44. No step in the paper shows that the breathing frequency follows that static field. The paper's own simulation does not: with uniform C33 the stepped plate blue-shifts 59L by 0.03 GHz and gives δ = 9.9 nm on 43L (the C44 of that run is not stated), and a red-shift of the observed sign appears only when ΔC33/C33 = −0.072 exp(−|x|/δ) is put in by hand with δ chosen in advance (47.8 and 65.6 nm, C44 = 1.75 GPa), recovering 48.5 and 59.2 nm (section S2). The length of the halo is then an input, not a consequence of soft shear. Even within the inversion, the 95 % upper value 3.63 GPa is only 5 times below 19 GPa.

**Literature.** The earlier study of softening at steps explained it by anisotropic bond dilation and incoherent atomic displacements with a finite-element model, without a reduced shear modulus [C-001].

**Alternatives.** A locally changed C33 (dilation) with its own lateral profile, photothermal gradients, static bending, and the finite lateral wavelength of a near-cutoff mode (of order 150–200 nm) can each set the length; none is excluded.

**Standard practice.** An inferred material constant needs a forward model in which that constant produces the observable, and an independent check (P-7, P-15).

**Strongest reading.** The data give a frequency-shift length; they do not determine an interlayer shear modulus.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: section S2, Eq. 2, Fig. 4D; C-001
- **Would settle it:** A stepped simulation in which only C44 near the step is varied, showing the measured f(d⊥); or a direct shear-mode measurement near a step.
- **Summary:** The modulus follows from an unverified static-to-dynamic mapping that the paper's own simulation does not bear out.

### D-04: Symmetric halos

**Claim (verbatim).** "reveals smooth, symmetric red-shifts of the vertical breathing frequency approaching the step from both terraces" (Results, p10)

**Internal evidence.** Both terraces red-shift. The profiles are neither smooth (Fig. 4A,B,C) nor demonstrably symmetric: the 43L and 59L lengths agree only after the 125 nm cut (uncut 43L: 248 nm), and their ± 42 nm errors could hide a factor of two.

**Strongest reading.** Both terraces show a near-step red-shift.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4, section S1
- **Would settle it:** A common fit range on both terraces with smaller errors.
- **Summary:** Bilateral red-shift holds; smoothness and symmetry do not.

### D-05: Interfacial slip stiffness

**Claim (verbatim).** "our inferred boundary-layer shear modulus (Ceff 44 ≈ 0.7 to 0.9 GPa) corresponds to Ks ≈ Ceff 44 /c0 ≈ 1.2 to 1.6 GPa/nm, more than an order of magnitude softer than rigid bulk interlayer shear (30.9 GPa/nm)" (Discussion, p16)

**Internal evidence.** 0.69/0.615 = 1.12 and 0.94/0.615 = 1.53 GPa/nm (not 1.2 to 1.6); 19.0/0.615 = 30.9. The number rests entirely on D-03.

**Strongest reading.** A restatement of the inverted modulus, with no independent support.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-03
- **Basis:** paper: p16
- **Would settle it:** As D-03.
- **Summary:** Derived from a modulus that is not established; small arithmetic slip.

### D-06: Riser activates slip

**Claim (verbatim).** "Removing lateral covalent confinement across 16 terminated sheets at a free riser, combined with depth-discontinuous photothermal stress (20) and potential transient carrier softening (40, 41), naturally activates this compliant shear-slip halo (32, 33)." (Discussion, p16)

**Internal evidence.** No stress estimate, fluence dependence or slip signature is given. An interlayer sliding strength of 25.3 MPa [C-010] is a failure threshold, not an elastic modulus; a slipping interface would not be described by a smaller constant C44.

**Literature.** Oviedo et al. report a zero-load shear strength of 25.3 ± 0.6 MPa [C-010]; the barrier value attributed to ref. 39 is not in its abstract [C-013].

**Strongest reading.** A possible microscopic picture, untested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: p16; C-010
- **Would settle it:** Fluence dependence of the halo and an estimate of the pump-induced shear stress.
- **Summary:** Speculative mechanism without a test in this work.

### D-07: Time dependence of the halo

**Check.** As worded it holds: the slope is −0.59 ± 0.51 nm/ps, p = 0.22 against the stationary null. The windowed lengths range from 8 nm to about 200 nm (Fig. S7B), so the test has little power.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S7, Table S4
- **Summary:** Stated cautiously and consistent with the data shown.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03
- Registry changes made in this phase: none
