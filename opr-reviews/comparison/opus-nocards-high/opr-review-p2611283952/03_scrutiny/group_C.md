# Phase 3: Group C: Powder diffraction: magnetostructural coupling

Passages, figures, tables and SM items were re-read before writing each block. Single agent; date 2026-12-15.

### C-01: Lattice parameters evolve continuously

**Check.** Fig. 2(c, d) and SM Fig. 5(a, b) show a and c changing without jumps from 375 to 15 K; c increases on cooling. Lattice parameters from synchrotron powder data are routinely precise to this level.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(c, d); SM Fig. 5

### C-02: c-axis anomaly at 200–240 K

**Claim (verbatim).** "The c-axis lattice parameter exhibits a distinct anomalous response within the 200–240 K range, which coincides with the onset of antiferromagnetic (AFM) order at TN [38, 39]." (Sec. IV.B.1, p. 5; Fig. 2(d))

**Internal evidence.** Fig. 2(d) shows c(T) with a flattening at about 25.8095 Å between roughly 190 and 215 K and a change of slope near 240 K; the deviation is about 0.001 Å, a few times the error bars shown near 230–260 K (about 0.0005–0.0007 Å).

**Literature.** The abstracts of [39] Crawford et al. [C-012] and [38] Zafar et al. [C-011] do not mention a c-axis anomaly at TN, so the citation could not be checked for this point.

**Alternatives.** Refinement noise; the c-axis error bars are visibly larger near 230–260 K than elsewhere.

**Standard practice.** An anomaly of this size is normally shown against a fitted non-magnetic baseline with error bars (P-23).

**Strongest reading.** c(T) changes slope and flattens between about 200 and 240 K by about 0.001 Å.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d)

### C-03: Octahedral rotation grows below about 245 K

**Claim (verbatim).** "As shown in Fig. 3(a), θoct remains nearly constant upon cooling until it undergoes an abrupt, continuous expansion below ∼ 245 K." (Sec. IV.B.2, p. 6; Fig. 3(a))

**Internal evidence.** Fig. 3(a) shows θoct ≈ 8.3° from 245 to 270 K rising to about 9.2° at 150 K, without error bars. Its inset shows the Ir–O1–Ir angle falling from about 164° near 280 K, so the change begins above 245 K in the inset. The absolute values disagree with the paper's own SM Table I: from O1 x = 0.296639 and a = 5.48907 Å at 200 K, the rotation is arctan(4 × 0.046639) = 10.57° and d(Ir–O1) = 1.974 Å, against about 8.9° and 1.9645 Å read from Fig. 3(a, b) at 200 K; at 15 K the table gives 10.78°. SM Table I also reports GOF 61.8–66.4, a negative Sr Uiso at 15 K and O Uiso values that fall as temperature rises, signs that the oxygen parameters are poorly determined in this X-ray refinement.

**Literature.** The accepted rotation of the IrO6 octahedra in Sr2IrO4 is 11.8(1)° [C-007]; the SM Table I values are near it, the Fig. 3 values are about 3° lower.

**Alternatives.** Refinement instability or correlations (oxygen parameters from X-ray data dominated by Ir and Sr) could produce apparent changes of about 1°; the figures and the table may come from different refinement models.

**Standard practice.** Rotation angles from Rietveld refinement are normally reported with esd's, from a refinement with physical displacement parameters, and checked against accepted values (P-30, P-12, P-13).

**Strongest reading.** In the refinement used for Fig. 3, the rotation increases by about 0.9° between 245 and 150 K; the absolute scale conflicts with the SM table and the literature, and no esd's are given.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a, b); SM Table I; C-007
- **Would settle it:** Sequential refinement results with esd's from one stated model (ideally with neutron data for oxygen), reconciled with SM Table I.

### C-04: α(Ir–O1) minimum at TN

**Claim (verbatim).** "The extracted αIr−O1 (see Fig. 3(b)-inset) exhibit a sharp negative drop to its absolute minimum precisely at TN = 240 K." (Sec. IV.B.1, pp. 5–6; Fig. 3(b) inset)

**Internal evidence.** The inset minimum (about −6.6 × 10⁻⁵ K⁻¹) is at the 240 K grid point; it reflects the step in d(Ir–O1) between 235 and 245 K in the main panel, which is the largest feature of the data. With 5 K steps, a numerical derivative locates the step only to within about ±5 K, so "precisely" overstates the resolution. TN is 244 ± 0.8 K in Table I and 243 K in the rotation fit, not 240 K.

**Literature.** None needed.

**Alternatives.** Noise in a numerical derivative; the step is large enough to stand above it.

**Standard practice.** Derivatives of refined parameters need the esd's propagated (P-4).

**Strongest reading.** The largest drop in d(Ir–O1) lies between 235 and 245 K, close to the magnetic transition.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b) and inset; Table I
- **Would settle it:** The derivative computed with propagated esd's, from data at finer temperature steps near TN.

### C-05: α dip at 210 K matches the 3D crossover

**Claim (verbatim).** "the derivative increases before showing a second pronounced dip around T2D−3D = 210 K. Crucially, this structural leveling directly matches the crossover to the 3D long-range antiferromagnetic interaction driven by the interlayer coupling." (Sec. IV.B.1, p. 6; Fig. 3(b) inset)

**Internal evidence.** The 210 K dip in α (about −3.5 × 10⁻⁵ K⁻¹) is one point. In the main panel d(Ir–O1) at 195–210 K alternates by about 0.0003 Å between neighbouring points, the same size as the scatter at 160–195 K, where α also swings between about −2 and +1.8 × 10⁻⁵ K⁻¹. The dip is about twice that scatter, with no esd's. The caption calls the 210 K mark "T3D" while the text calls it T2D−3D.

**Literature.** None cited.

**Alternatives.** Point-to-point refinement noise amplified by numerical differentiation.

**Standard practice.** A feature in a derivative should exceed the propagated uncertainty and survive smoothing or a change of step (P-23, P-4).

**Strongest reading.** α(Ir–O1) has a single-point dip at 210 K comparable to its scatter elsewhere.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-09
- **Basis:** paper: Fig. 3(b) and inset
- **Would settle it:** Propagated uncertainties on α and a test that the 210 K feature survives a change of differentiation step.

### C-06: Rotation exponent β = 0.186 is 2D XYh4

**Claim (verbatim).** "The fit yields TN = 243 K and β = 0.186, consistent with the critical exponent associated with the 2D XY h4 universality class." (Sec. IV.B.2, p. 6; Fig. 3(a); Table II)

**Internal evidence.** The fitted curve in Fig. 3(a) is set mainly by the drop between 245 K (8.35°) and 240 K (8.53°) and the scatter of ±0.05° between 150 and 210 K; the data carry no error bars, so the quoted ±0.022 cannot include the refinement uncertainty. The fit runs from 150 to 270 K (reduced temperature up to about 0.38). The exponent comes from assuming Δθ ∝ (TN − T)^{2β}, that is, Δθ ∝ M² (C-07).

**Literature.** The 2D XYh4 window is 1/8 ≤ β ≤ 0.23 [C-003], so 0.186 lies within it. Vale et al. found the magnetic β = 0.195(4) in the same window [C-002], close to this structural value; the paper's own magnetic β1 is 0.25 ± 0.06, which it assigns to 2D XY.

**Alternatives.** An effective exponent from a wide range and a step-like change; an underestimated uncertainty.

**Standard practice.** P-24 (critical-region fit), P-3 (esd's of θoct carried into β).

**Strongest reading.** Under the assumption Δθ ∝ M², the rotation gives an effective β ≈ 0.19 with an onset near 243 K, inside the 2D XYh4 window.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a); Table II; C-003; C-002
- **Would settle it:** θoct with esd's at finer temperature steps near TN, fitted in the critical region, with the exponent's dependence on the fit range.

### C-07: Structural distortions scale as M²

**Claim (verbatim).** "we observe that spontaneous structural distortions scale quadratically with the magnetic order parameter." (Abstract; Sec. IV.B.2, p. 6)

**Internal evidence.** The quadratic relation is not measured: the structural data are fitted with (TN − T)^{2β}, which presumes Δθ ∝ M², and the resulting β is compared with magnetic exponents. The comparison is only partly consistent. The rotation gives β = 0.186 ± 0.022 and TN = 243.3 K (Table II); the persisting (1 2 0) component gives β1 = 0.25 ± 0.06 and TN = 244 K (1.0σ apart), but the dominant 3D order, which carries about 71 % of the (1 2 0) intensity and all of (3 2 4̄), has β = 0.334 ± 0.007 and vanishes at 225–227 K (6.4σ from the rotation exponent, and 16–18 K below the structural onset). The structural data are from a powder ground from other crystals of the batch (Sec. II), whose TN was not measured. No plot of structural distortion against magnetic intensity, which would test linearity in M² directly, is given. The c-strain leg is not usable (C-09).

**Literature.** Lowest-order coupling λεM² giving ε ∝ M² is standard Landau theory (SM Sec. II); Vale et al. [C-002] is cited for quadratic coupling but reports magnetic critical scattering, not lattice data.

**Alternatives.** A different power of M (for example linear coupling to a secondary order parameter) would give a different exponent ratio; the data's uncertainties do not exclude it. Specimen-to-specimen TN differences (B-08) make the TN coincidence uncertain.

**Standard practice.** A direct test plots Δθ against I(T) of the same specimen, or measures both on one sample (P-10, P-20); P-8 (alternatives).

**Strongest reading.** The octahedral rotation of the powder grows below about 243 K with an effective exponent that, read with the standard M² coupling, matches the minority (1 2 0) component within 1σ; it does not match the dominant 3D order.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Tables I–II; Fig. 2(a); Fig. 3(a); Sec. II
- **Would settle it:** Δθoct plotted against the magnetic intensity (Pk1, Pk2 and (3 2 4̄)) measured on the same specimen, testing linearity.

### C-08: Lattice inherits 2D XY critical behaviour

**Claim (verbatim).** "Importantly, the lattice distortion inherits the characteristic 2D XY -like critical behavior of the underlying antiferromagnetic order." (Abstract; Sec. IV.B.2, p. 6)

**Internal evidence.** Two structural exponents are offered: 0.186 ± 0.022 (rotation), assigned to 2D XYh4, and 0.258 ± 0.11 (c strain), whose uncertainty spans 0.15–0.37 and so every class from XYh4 to 3D Heisenberg. The magnetic order they are said to inherit from is assigned to 2D XY with β1 = 0.25 (B-07), a different class from XYh4. That the antiferromagnetic order is 2D XY-like in the first place is not established (B-07, B-08), and the c-strain fit is unreliable (C-09).

**Literature.** XYh4 window 0.125–0.23 and 2D XY 0.23 [C-003].

**Alternatives.** The structural exponent may simply be an effective exponent of a step-like change; agreement within large uncertainties is weak evidence of shared universality.

**Standard practice.** P-25: the shared class should be tested with exponents precise enough to separate classes; P-10: the magnetic class should be established independently.

**Strongest reading.** The octahedral rotation has an effective exponent in the 2D XYh4 window and an onset near the higher magnetic transition; that the lattice shares the magnetic order's universality class is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-08
- **Basis:** paper: Tables I–II; Fig. 3(a, c); C-003
- **Would settle it:** Magnetic and structural exponents measured on one specimen with uncertainties small enough to separate 2D XY, XYh4 and 3D classes.

### C-09: c-axis strain develops at TN with β = 0.258

**Claim (verbatim).** "As shown in Fig. 3(c), ∆cmag develops near TN and increases upon cooling, following a critical scaling form ∆cmag ∝ (TN − T )2β with β = 0.258." (Sec. IV.B.2, p. 6; Fig. 3(c); Table II)

**Internal evidence.** Δc_mag is defined as c minus a linear fit to T > 340 K (p. 6). In the inset of Fig. 3(c), the data already lie below that line at 250–300 K (by roughly 0.001–0.002 Å at 250–275 K), so c − baseline develops from well above TN, not near TN. The main panel is not Δc_mag: its axis reads "Δ dc/dT (Å/K)" and its legend "dc(T)/dT − High-T slope", with values 0.83–1.33, which cannot be a slope in Å/K (c changes by only about 0.015 Å over 360 K, Fig. 2(d)); it looks like a normalized slope ratio. If a derivative was fitted with (TN − T)^{2β}, the exponent of Δc itself would be 2β + 1, not 2β. Above TN the plotted values scatter from 0.83 to 1.06, comparable to the rise below TN (to about 1.33).

**Literature.** The cited baseline method [37] uses the rescaled temperature dependence of the cell volume as the smooth high-temperature reference, not a linear extrapolation [C-013].

**Alternatives.** Ordinary anharmonic (non-linear) thermal expansion, which a linear baseline from 340–375 K does not capture, gives a growing deviation on cooling with no magnetic origin.

**Standard practice.** Magnetostriction is normally isolated with a physical (Debye/Grüneisen-type) baseline and shown as the quantity that is fitted, with units (P-17, P-19, P-15).

**Strongest reading.** The slope of c(T) changes near 240 K; the size, onset and exponent of a magnetic c-axis strain are not established.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c) and inset; Sec. IV.B.2; Table II; C-013
- **Would settle it:** Δc_mag computed with a physical non-magnetic baseline, plotted with esd's and units, and fitted directly.

### C-10: c strain is quadratic in M

**Claim (verbatim).** "This behavior is consistent with a quadratic dependence on the AFM order parameter (∆cmag ∝ M 2 ), providing further complementary evidence of magnetostructural coupling in Sr2 IrO4 ." (Sec. IV.B.2, p. 6)

**Internal evidence.** Rests entirely on the β = 0.258 ± 0.11 fit of C-09; with that uncertainty the exponent would be consistent with almost any class, so even a reliable fit would add little.

**Literature.** None needed beyond C-09.

**Alternatives.** As for C-09.

**Standard practice.** As for C-07.

**Strongest reading.** The c-axis slope changes near TN, consistent with some magnetoelastic coupling; quadratic dependence is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-09
- **Basis:** paper: Fig. 3(c); Table II
- **Would settle it:** As for C-09.

### C-11: System lies near the ab-canted / c-collinear boundary

**Claim (verbatim).** "Moreover, the co-evolving octahedral rotation and tetragonal distortion (apical to basal bond length ratio) places this system near the phase boundary separating the ab-canted and c-collinear magnetic regimes (blue box in Fig. 1(e))." (Sec. IV.B.2, p. 6; Fig. 1(e))

**Internal evidence.** The blue box in Fig. 1(e) sits at about 8° rotation and a ratio near 1.06–1.07, matching Fig. 3(a) (8.3–9.2°) and SM Fig. 5(d) (1.06–1.077). With the rotation from the paper's own SM Table I (10.6–10.8° at 15–200 K) or the accepted 11.8° [C-007], the point moves further into the ab-canted region of the same diagram. The placement therefore depends on the rotation values disputed in C-03.

**Literature.** [13] (Liu et al.) checked as a record only.

**Alternatives.** Refinement bias in θoct (C-03).

**Standard practice.** P-12, P-13: a value far from accepted ones needs comment.

**Strongest reading.** With the rotation values of Fig. 3(a), the point plots near the boundary; with other values from the paper and literature it does not.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(e); Fig. 3(a); SM Table I; C-007
- **Would settle it:** Rotation angles reconciled with SM Table I and literature, with esd's, then placed on the diagram.

## Group C summary

- Verdicts: 2 Supported, 5 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-07, C-08
- Registry changes made in this phase: none
