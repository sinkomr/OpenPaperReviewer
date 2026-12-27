# Phase 3, Group E: Magneto-structural scaling

Passages re-read before judging: Sec. III (Eqs. 1-2, p. 3), Sec. IV.B.1 and IV.B.2 (pp. 5-6), Table I, Table II, Fig. 3 (re-viewed as images), SM Sec. II (Eqs. 2-14). Sources opened for this group: [25], [24], [18], [17], [14], [13]/[40], [20], reviews [3], and outside the paper's list C-012 to C-015. Statistical comparisons are "my recomputation under stated assumptions" with the reference exponents listed in the header of Group C. For a quantity with power-law exponent p and an order parameter with exponent b, the implied coupling power is n = p / b. The extension of Pelissetto and Vicari's energy-like singular form (C-015, Eq. 1.46: constant + linear + |t|^(1-alpha) terms) to a strain is my own reasoning and is flagged as such.

### E-01: canting-rotation locking makes theta_oct a direct indicator of the magnetic configuration

**Claim (verbatim).** "The intrinsic geometric locking between the in-plane pseudospin-canting angle (ϕ) and the structural octahedral rotation angle (θoct ) establishes θoct as a direct structural indicator for the magnetic configuration [14, 20, 40]." (Sec. IV.B.2, p. 6)

**Internal evidence.** No canting measurement is made. The paper's own data show the rotation present at 8.3 degrees at 250-270 K (9.4-9.6 at 300-375 K by my recomputation from SM Table I), above any magnetic order, so the rotation exists without the magnetic configuration.

**Literature.** [14] (C-016): the canting "is solely determined by lattice distortions"; [13]/[40] (C-017): the canting angle "follows the octahedral rotation angle"; [20] (C-011): "pseudospin-lattice coupling is essential". The locking is static and runs from lattice to spin.

**Alternatives.** The change of rotation below TN (not the rotation itself) may reflect exchange striction, an energy-like response, which is not a measure of the order-parameter magnitude.

**Standard practice.** Measure the canting alongside the rotation through TN (P-7, P-11, P-13).

**Strongest reading.** The canting is locked to the rotation in the ordered state; the rotation's change below TN is not shown to be a direct indicator of the order parameter.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.B.2, p. 6; C-011; C-016; C-017
- **Would settle it:** The canting angle measured against temperature in the same crystal (for example by resonant diffraction azimuth or neutron) alongside the rotation.

### E-02: Landau relations, strain proportional to M squared

**Claim (verbatim).** "the equilibrium strain ϵ and magnetic order parameter M are obtained by minimizing the Landau free energy with respect to the corresponding thermodynamic variables [29], and one obtains: ϵ = N M 2 ," (Sec. III, p. 3; Eqs. 1-2; SM Sec. II)

**Internal evidence.** Minimizing Eq. 1's free energy gives epsilon = -(lambda/C_EL) M squared (SM Eq. 4), a standard result. The same derivation gives M proportional to (TC - T)^(1/2) with beta = 1/2 (SM Eq. 13), so "one obtains" Eq. 2 with a free beta is not what the minimization produces; the paper then fits beta = 0.186-0.258 and describes the result as following from this theory.

**Literature.** [28] (a textbook) and [29] were not opened. Pelissetto and Vicari (C-015) note that in the critical region the singular part of a quantity coupled to the energy-like operator follows |t|^(1-alpha), with alpha near zero for 3D XY (-0.0151, C-012): a strain proportional to M squared in this sense would have exponent near 1 (my extension).

**Alternatives.** If fluctuations are included, the strain follows the energy-like singular form, not the square of the average order parameter.

**Standard practice.** State that the Landau exponent is 1/2 and how fluctuations change the strain exponent (P-24, P-34).

**Strongest reading.** Landau theory gives strain proportional to M squared with beta = 1/2; a free beta is an ansatz.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p. 3; Eqs. 1-2; SM Sec. II (Eq. 13); C-015
- **Would settle it:** State that the minimization gives epsilon proportional to M squared with beta = 1/2, and state the fluctuation (energy-like) form that applies if the exponents differ.

### E-03: structural distortions scale quadratically with the order parameter

**Claim (verbatim).** "we observe that spontaneous structural distortions scale quadratically with the magnetic order parameter" (Abstract, p. 1; Introduction, p. 2; Sec. IV.B.2, p. 6)

**Internal evidence.** Table II: the rotation change follows (TN - T)^(2 beta) with beta = 0.186 +/- 0.022 and TN = 243.26 +/- 2.26 K; the c-axis form gives 0.258 +/- 0.11. The fit parametrises the exponent as twice a beta, so quadratic coupling is assumed, not tested. The exponent of the rotation is 2 beta = 0.372 +/- 0.044. The narrow component's intensity exponent is 2 beta1 = 0.50 +/- 0.12, so if the rotation is M to the power n then n = 1.49 +/- 0.40, compatible with 1 (1.2 sigma) and with 2 (1.3 sigma). Against the (3 2 -4) intensity exponent, 0.668 +/- 0.014, the rotation's 0.372 is 6.4 combined sigma away, so quadratic scaling with the bulk order parameter fails; against the bulk beta alone the implied n is 1.1 +/- 0.13, linear. The paper's own SM derivation gives a strain exponent of 1, 14 sigma from 0.372. No plot of rotation against measured magnetic intensity is shown.

**Literature.** [25] (C-001) has no strain data. [41] (C-020, BaFe2As2) gives the textbook Landau form (a secondary distortion follows the square of the order parameter through a term epsilon phi^2) and tests it by plotting the squared distortion against the squared order parameter; in its own material the distortion tracked the order parameter itself, so the scaling has to be shown, not assumed. The published [42] was not reached (C-021; a possibly corresponding preprint has no Landau analysis). C-015: a quantity tied to the energy-like operator would follow |t|^(1-alpha), near 1 for 3D XY (C-012) and 1.13 for 3D Heisenberg (C-013), not 0.37 (my extension).

**Alternatives.** (1) Linear coupling to the 3D order parameter: 0.372 against 0.349 for 3D XY is 0.5 sigma. (2) Energy-like (exchange-striction) response. (3) The exponent comes from a window limited to 150-243 K with TN and baseline free. The paper excludes none.

**Standard practice.** Rotation against the measured intensity on the same sample and temperatures, a straight-line test through zero, fixed TN, corrections to scaling (P-11, P-12, P-19, P-22, P-24).

**Strongest reading.** The rotation develops below about 245 K, where the narrow RXD component sets in, with an effective exponent 0.372 +/- 0.044; neither the order of the coupling nor the order parameter it couples to is determined.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.B.2, p. 6; Table I; Table II; Fig. 3(a, c); C-012; C-015
- **Would settle it:** Plot the rotation change against the measured magnetic intensity from the same crystal over the same temperatures and show a straight line through zero.

### E-04: the lattice distortion inherits 2D XY-like critical behaviour

**Claim (verbatim).** "the lattice distortion inherits the characteristic 2D XY -like critical behavior of the underlying antiferromagnetic order" (Abstract, p. 1; Sec. IV.B.2, p. 6)

**Internal evidence.** Table II exponents 0.186 +/- 0.022 (rotation) and 0.258 +/- 0.11 (c strain). The rotation is 1.0 sigma from the narrow component's 0.25 +/- 0.06, 2.0 sigma from 2D XY (0.231), 2.8 from 2D Ising, and 6-8 from the 3D classes if the coupling is quadratic (E-03); the c-axis value is within 2.2 sigma of every class from 2D Ising to mean field. The onset near 243 K matches the narrow component's TN (244 +/- 0.8 K) and not T3D (225-227 K), which is the best evidence for a link to the in-plane order. "Inherits" says more than a matching exponent does.

**Literature.** [25] (C-001) report beta = 0.195(4) for the order parameter, [18] 0.18(1) (C-003) and [17] 0.18(2) (C-004): the rotation's 0.186 equals the published bulk exponent for this compound, whereas the paper's own bulk (3 2 -4) value is 0.334. [24] (C-002) gives no exponent.

**Alternatives.** The lattice may follow the bulk order parameter (published beta near 0.19) under quadratic coupling, or the order parameter linearly with exponent 0.37; or a smooth crossover from an exchange-striction response.

**Standard practice.** Lattice and order-parameter exponents on one crystal over the same reduced-temperature window, with corrections to scaling (P-11, P-12, P-19, P-22, P-23).

**Strongest reading.** The rotation and c-axis anomalies set in near 240-245 K, with exponents compatible with the narrow component and with 2D XY(h4), and with other classes under different coupling assumptions.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.B.2, p. 6; Table II; Table I; C-001; C-014
- **Would settle it:** Strain and order-parameter exponents measured on the same crystal over the same reduced-temperature range, with corrections to scaling.

### E-05: TN = 243 K and beta = 0.186 consistent with the 2D XY h4 class

**Claim (verbatim).** "The fit yields TN = 243 K and β = 0.186, consistent with the critical exponent associated with the 2D XY h4 universality class." (Sec. IV.B.2, p. 6; Table II)

**Internal evidence.** Table II gives 243.26 +/- 2.26 K and 0.186 +/- 0.022. The value sits inside the XY(h4) window 0.125-0.23 (C-014), but that window runs from the Ising to the XY limit. The class assignment presupposes quadratic coupling: with linear coupling the exponent 0.372 +/- 0.044 matches 3D XY. The fit window (150-243 K) and the correlation of TN, baseline and exponent are not examined, and the quoted error is statistical.

**Literature.** [25] (C-001) gives 0.195(4) for the order parameter, which it places in this class; [18] (C-003) and [17] (C-004) obtain 0.18 for the 3D order. Taroni et al. (C-014): weak h4 gives about 0.23, stronger h4 gives 0.125-0.23.

**Standard practice.** TN fixed at an independent value, a stated reduced-temperature window, a test with corrections to scaling (P-3, P-10, P-19, P-22, P-23).

**Strongest reading.** The fit values are as reported and fall inside the XY(h4) window; the class is not selected by them.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.B.2, p. 6; Table II; Fig. 3(a); C-001; C-003; C-004; C-014
- **Would settle it:** Fit with TN fixed at the independently measured value, over a stated reduced-temperature window, with and without corrections to scaling.

### E-06: rotation scaling supports quadratic coupling, as expected in Ginzburg-Landau theory

**Claim (verbatim).** "This behavior supports a quadratic coupling between the octahedral distortion and the magnetic order parameter (∆θoct ∝ M 2 ), as expected from minimizing the magnetoelastic free energy within Ginzburg–Landau theory [25, 41, 42]." (Sec. IV.B.2, p. 6)

**Internal evidence.** The expected quadratic coupling is the paper's SM derivation, which gives strain proportional to M squared and M with exponent 1/2 (Eq. 13), so a strain exponent of 1, not 0.372 +/- 0.044. The observed exponent therefore does not follow from the cited theory; it needs fluctuations, and then the energy-like form (C-015, my extension). The paper's Ehrenfest argument itself ties the derivative of a structural quantity to the magnetic specific heat, an energy-like link (D-04). The fit cannot separate coupling powers (E-03).

**Literature.** [25] (C-001) contains no strain. [41] (C-020) supports the Landau expectation for a secondary distortion and shows how it is tested (one quantity plotted against the other), which the paper does not do; in its own material the observed scaling was the opposite of the expected form. The published [42] was not reached (C-021).

**Alternatives.** Linear coupling to M, or an exchange-striction response, give the same exponent.

**Standard practice.** Strain against measured order parameter at fixed temperatures (P-11, P-19, P-24).

**Strongest reading.** A power-law onset of the rotation is compatible with a magnetoelastic coupling; its quadratic form is not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.B.2, p. 6; SM Sec. II (Eq. 13); C-015
- **Would settle it:** Strain against the measured order parameter squared at fixed temperatures near TN, compared with the energy-like singular form.

### E-07: the 2D XY h4 model is relevant because of pseudospin-lattice fourfold anisotropy

**Claim (verbatim).** "The 2D XY h4 model is highly relevant here, as strong pseudospin-lattice coupling introduces a fourfold anisotropy breaking symmetry (h4 ) term that locks spin orientations along specific crystallographic axes, lifting the continuous in-plane spin-rotational symmetry [24, 25, 33]." (Sec. IV.B.2, p. 6)

**Internal evidence.** The sentence is asserted and no anisotropy is measured.

**Literature.** [25] (C-001) fits a 2D XY h4 picture to the order parameter. [24] (C-002) reads its data as an isotropic 2D Heisenberg system. [20] (C-011): "a formerly overlooked in-plane anisotropy is fundamental", with "pseudospin-lattice coupling is essential", and the review [3] (C-018) states that the field-rotation behaviour "is incompatible with four-fold symmetric anisotropy ... and instead is well described by a pseudospin-lattice coupling": the in-plane anisotropy is not simply the fourfold h4 term, so the XY(h4) class is a hypothesis. [33] (1974) was not opened.

**Standard practice.** Show the symmetry of the in-plane anisotropy (P-7, P-23).

**Strongest reading.** XY(h4) is one candidate class, supported by one cited paper.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.B.2, p. 6; C-001; C-002; C-011; C-014; C-018
- **Would settle it:** A measurement of the in-plane anisotropy symmetry (twofold or fourfold) in these crystals, for example from torque or azimuthal diffraction.

### E-08: c-axis strain exponent 0.258 consistent with quadratic dependence

**Claim (verbatim).** "following a critical scaling form ∆cmag ∝ (TN − T )2β with β = 0.258. This behavior is consistent with a quadratic dependence on the AFM order parameter (∆cmag ∝ M 2 ), providing further complementary evidence of magnetostructural coupling in Sr2IrO4." (Sec. IV.B.2, p. 6; Fig. 3(c); Table II)

**Internal evidence.** Table II: 0.258 +/- 0.11 with TN = 240.38 +/- 1.87 K, a 43 percent error that fits every class from 2D Ising to mean field within 2.2 sigma. The text applies the form to the strain, but Fig. 3(c) shows the fit through the slope anomaly (legend: dc/dT minus the high-temperature slope): a strain proportional to (TN - T)^(2 beta) with 2 beta = 0.5 would have a slope diverging at TN, whereas the plotted fit rises smoothly from 1 at TN. If the plotted curve is the slope, the strain exponent is 1 + 0.516 = 1.5. The baseline problem of D-07 applies.

**Literature.** None cited.

**Alternatives.** A step or kink in thermal expansion at TN (Ehrenfest), which is a smooth onset, or smooth curvature of the lattice constant.

**Standard practice.** Show the strain in Angstrom with uncertainties and fit it directly (P-3, P-10, P-16, P-19, P-24).

**Strongest reading.** A power-law curve with large uncertainty can be drawn through the slope anomaly of c(T); it is not shown to describe the strain or its dependence on M.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.B.2, p. 6; Fig. 3(c) and inset; Table II
- **Would settle it:** The strain in Angstrom with uncertainties against temperature, with the scaling form fitted to the strain itself and the baseline refitted.

## Group E summary

- Verdicts: 0 Supported, 5 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-03, E-04
- Registry changes made in this phase: none

