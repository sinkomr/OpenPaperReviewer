# Group C: Landau framework and magnetostructural coupling (powder diffraction)

### C-01: Landau minimisation gives strain proportional to M^2

**Claim (verbatim).** "the equilibrium strain ϵ and magnetic order parameter M are obtained by minimizing the Landau free energy with respect to the corresponding thermodynamic variables [29]" (Sec. III)

**Internal evidence.** SM Sec. II derives, correctly for a mean-field free energy, strain = -(lambda/C_EL) M^2 (SM Eq. 4) and an order parameter exponent of exactly 1/2 (SM Eq. 13: "β = 1/2"). The main text then writes Eq. 2 with a generic beta and uses measured non-mean-field values (0.19-0.36), so the derivation supports the proportionality of strain to M^2 at mean-field level, and does not itself yield the exponent relations used later.

**Literature.** [C-008] (opened, arXiv version) gives the same free energy for the magnetostriction of a ferromagnet in field and obtains "ε = -λM^2/C_EL = N M^2" by minimising with respect to strain. Beyond mean field, the strain that couples through the term lambda * strain * M^2 follows the thermal average of M^2, which contains fluctuation terms and is energy-like (the reviewer's reasoning, not drawn from an opened source); near a transition the spontaneous strain then need not scale with the same exponent as the square of the order parameter, so Eq. 1 becomes an assumption to be tested, not a result.

**Alternatives.** Biquadratic coupling of the octahedral rotation to M^2 (equivalent in form); an energy-like scaling of the strain.

**Standard practice.** Critical analysis of magnetoelastic strain normally compares strain with the measured order-parameter intensity directly (P-13).

**Strongest reading.** At mean-field level, strain is proportional to M^2. Applying the same relation with fluctuation-dominated exponents is an assumption.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, SM Sec. II (Eqs. 4, 13); C-008
- **Would settle it:** a plot of the structural quantity against the measured intensity (proportional to M^2) over the full range.

### C-02: Continuous lattice parameters

**Check.** Fig. 2c,d and SM Fig. 5a,b show a(T), c(T), c/a and V smoothly varying from 15 to 375 K with no discontinuity. The "flux-grown crystals" were measured as ground powder (Sec. II), a wording point only.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-03: c-axis anomaly at TN

**Claim (verbatim).** "The c-axis lattice parameter exhibits a distinct anomalous response within the 200–240 K range, which coincides with the onset of antiferromagnetic (AFM) order at TN [38, 39]." (Sec. IV.B.1)

**Internal evidence.** Fig. 2d shows c rising on cooling with a small plateau-like feature between about 190 and 240 K. The size of the feature is about 0.001-0.002 A out of 25.81 A (relative 5e-5 to 1e-4, read from the plot), of the order of the plotted error bars. SM Fig. 5 states that the volume and c/a are conventional smooth thermal curves "across the bulk magnetic transition". No smooth-background subtraction, significance estimate or derivative with an uncertainty is given for the c-axis.

**Literature.** [C-007] (abstract only; the full text was not reached) reports local lattice distortions that strengthen on cooling from room temperature; its abstract does not mention a c-axis anomaly at TN. [39] (Crawford et al. 1994) was not opened. The citation therefore could not be shown to support the sentence.

**Alternatives.** A small curvature change from a smooth background; refinement correlations.

**Standard practice.** A small anomaly needs an uncertainty, a defined background and ideally a second dataset (P-3, P-13, P-23).

**Strongest reading.** c(T) has a feature of order 1e-4 relative size near 200-240 K that is visible in Fig. 2d; its magnetic origin is plausible but its significance is not quantified.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, Fig. 3c inset, SM Fig. 5
- **Would settle it:** c(T) with an uncertainty from repeated refinements or an independent dilatometry curve.

### C-04: Octahedral rotation increases abruptly below about 245 K

**Claim (verbatim).** "As shown in Fig. 3(a), θoct remains nearly constant upon cooling until it undergoes an abrupt, continuous expansion below ∼ 245 K." (Sec. IV.B.2)

**Internal evidence.** Fig. 3a plots about 25 points between 150 and 270 K: roughly 8.3 deg above 245 K, rising to about 9.2 deg at 150 K. The scatter between neighbouring points is of order 0.05-0.1 deg, similar to the first 20 K of the claimed rise. There are no error bars, and the Rietveld software, constraints and definition of the angle (for example from the Ir-O1-Ir angle) are not given. SM Table I, for five temperatures, reports Rwp of 14-15.5 %, goodness of fit 62-66, a negative Uiso for Sr at 15 K (-0.00095), identical O1 and O2 Uiso at four temperatures, and an O1 Uiso that falls from 0.0101 to 0.0023 between 100 and 200 K while the O1 position moves, signs of strong parameter correlation. X-ray powder data are weakly sensitive to oxygen positions in the presence of Ir and Sr.

Absolute values: the neutron structure [C-006] has a rotation of 11.8(1) deg and an in-plane Ir-O of 1.981 A at 4 K, while Fig. 3a gives 8.3-9.2 deg and Fig. 3b 1.9625-1.9645 A. As a reviewer's check, the SM Table I O1 coordinates give (assuming the in-plane neighbour Ir at (0, 3/4, 1/8) of the I41/acd origin-2 setting, which the table does not state) a rotation of 10.8 deg at 15 and 100 K, 10.6 deg at 200 K, 9.4 deg at 300 K and 9.6 deg at 375 K, with an Ir-O1 distance of 1.973, 1.973, 1.974, 1.969 and 1.973 A (recomputed, Low confidence because of the assumed site). On that basis Table I supports a rotation change of about 1.2 deg between 200 and 300 K, but its absolute rotation and bond length differ from the values plotted in Fig. 3 by roughly 1.5 deg and 0.01 A, and the 0.002 A range of the plotted bond length is smaller than that discrepancy.

**Literature.** [C-006] (opened): "the rotation of the octahedra with respect to the c axis about 11.8(1) at 4 K" and in-plane Ir-O 1.981 A. [C-006] also observed that a structural (forbidden) reflection shows "no sign of transition to 600 K" and "The lack of anomaly near TN"; this concerns the intensity of a symmetry-forbidden reflection, not the rotation, and is not used here as a basis. [14], [20], [40] were not opened.

**Alternatives.** Refinement artefacts from correlated oxygen positions and displacement parameters; a different definition of "rotation" in Fig. 3a; a smooth thermal change in the rotation plus noise; background effects in the powder pattern.

**Standard practice.** Oxygen-dependent structural parameters are normally taken from neutron or high-quality refinements, reported with uncertainties and consistent between tables and figures (P-3, P-26, P-27).

**Strongest reading.** Refined oxygen positions in the powder data show an increase of the rotation of the order of 1 deg on cooling through TN. Its magnitude, absolute value and uncertainty are not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b, SM Table I; C-006
- **Would settle it:** the rotation and bond length with uncertainties from the same refinements as SM Table I, and an independent determination (neutron diffraction or single-crystal X-ray data).

### C-05: The c-axis baseline

**Claim (verbatim).** "we extracted the anomalous out-of-plane lattice strain (∆cmag) by subtracting the extrapolated high-temperature (T > 340 K) nonmagnetic linear baseline from the measured c-axis parameter (Fig. 3(c), inset) [37]." (Sec. IV.B.2)

**Internal evidence.** The baseline comes from the 340-375 K window (35 K wide) and is extrapolated linearly down to 200 K, about 140 K. The c(T) curve in Fig. 2d is curved over 15-375 K, as expected for lattice anharmonicity, so a straight extrapolation from a short window is arbitrary at the 1e-4 relative level of the anomaly (C-03). No sensitivity of beta to the window or to a curved baseline (for example a Gruneisen-Debye form) is shown. The citation [37] is, per its record, a study of La1.67Sr0.33NiO4; no check of the method on a non-magnetic reference was made.

**Literature.** [37] was not opened beyond its record.

**Alternatives.** A different baseline would change both the onset temperature and beta.

**Standard practice.** A magnetic contribution is normally separated with a physical background model or a non-magnetic isostructural reference, with the result shown for more than one choice (P-6, P-9, P-11, P-22).

**Strongest reading.** Subtracting a short-window linear baseline yields a deviation that turns on near TN. Its form, and the exponent derived from it, depend on that choice.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c inset, Fig. 2d, Sec. IV.B.2
- **Would settle it:** the exponent from fits using several baseline windows and a curved baseline, or from a non-magnetic reference compound.

### C-06: Rotation exponent consistent with 2D XY h4

**Claim (verbatim).** "The fit yields TN = 243 K and β = 0.186, consistent with the critical exponent associated with the 2D XY h4 universality class." (Sec. IV.B.2)

**Internal evidence.** Table II: beta = 0.186 +/- 0.022, TN = 243.26 +/- 2.26 K; the fit curve in Fig. 3a runs through the data from 150 to 245 K, with a flat baseline above. The form is (TN - T)^(2 beta) so the fitted exponent is 0.372 +/- 0.044 (recomputed). That excludes the 3D XY value 2 beta = 0.69 by about 7 sigma, while the 2D XY h4 window (2 beta from 0.25 to 0.46, using the end values in [C-001]) contains it. Two caveats: beta is obtained by assuming rotation is proportional to M^2 (see C-01), so the result is "an exponent of 0.37 for the rotation" and only becomes a beta for M under that assumption; and the fit range (150-270 K) is as wide as t = 0.38. The uncertainty rests on 4 free parameters (TN, exponent, amplitude, baseline) and points with no error bars (C-04).

**Literature.** [C-001] (opened) quotes the 2D XY h4 window as beta between 0.231 and 1/8; its own measured value is 0.195(4), close to the present 0.186.

**Alternatives.** Any quantity that grows below TN with exponent near 0.37 would fit.

**Standard practice.** Exponents derived from a derived quantity with scatter should be given with sensitivity to the transition temperature and window (P-24).

**Strongest reading.** The refined rotation follows a power law of exponent about 0.37 below TN near 243 K, whose size excludes 3D-like mean-field-type behaviour and is compatible with the square of a 2D XY h4 order parameter.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: Table II, Fig. 3a; C-001
- **Would settle it:** the same fit with sensitivity to TN and window, on rotation values with uncertainties.

### C-07: c-strain exponent

**Claim (verbatim).** "As shown in Fig. 3(c), ∆cmag develops near TN and increases upon cooling, following a critical scaling form ∆cmag ∝ (TN − T)2β with β = 0.258." (Sec. IV.B.2)

**Internal evidence.** Table II gives beta = 0.258 +/- 0.11 (43 % relative uncertainty), so 2 beta = 0.52 +/- 0.22 covers 3D-like (0.69), 2D XY (0.46) and 2D XY h4 values alike (recomputed). Fig. 3c has about 10 points below TN between 200 and 240 K and scatter above TN of order +/-0.1 on a baseline of 1.0. The ordinate is labelled "Delta(dc/dT)" (in A/K) with values 0.85-1.35, the legend reads "dc(T)/dT - High-T slope", and the caption calls it the spontaneous magnetoelastic strain "Delta(dc/dT)". The text, however, says Delta c_mag (a length) follows (TN - T)^(2 beta). A slope difference and a length differ by one derivative: if the fitted variable is the slope difference, its exponent is that of Delta c minus one, so the stated beta would not be the exponent of Delta c. Values of order 1 in A/K are not possible for a slope of c(T) (the slope is of order 1e-5 A/K from Fig. 2d); the plotted quantity must be normalised or in other units, which are not given.

**Literature.** None cited.

**Alternatives.** A smooth anomaly of any origin with onset near 240 K.

**Standard practice.** Plot the quantity that is fitted, with units and error bars (P-3, P-18).

**Strongest reading.** A small deviation of the c-axis behaviour from the high-temperature trend grows below about 240 K; its exponent is not constrained to better than +/-43 %, and it is unclear which quantity was fitted.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Fig. 3c (ordinate, legend and caption), Table II, Sec. IV.B.2
- **Would settle it:** the stated quantity (Delta c) with uncertainties fitted against (TN - T), with the baseline choice varied.

### C-08: Distortions scale quadratically with the order parameter

**Claim (verbatim).** "we observe that spontaneous structural distortions scale quadratically with the magnetic order parameter." (Abstract)

**Internal evidence.** The paper's route is: fit the rotation and c-strain to (TN - T)^(2 beta), obtain 0.19 and 0.26, and note that these lie within or near 2D XY h4. The quadratic relation is built into the fit form (Eq. 1), so the exponents test universality-class consistency, not the quadratic relation itself. The direct test, plotting the distortion against the measured magnetic intensity (proportional to M^2, Eq. in IV.A) over the same temperatures, is not shown, although both datasets exist. Recomputed: the rotation exponent 0.372 +/- 0.044 is within 1.0 sigma of twice the intensity exponent from Table I (2 beta1 = 0.50 +/- 0.12), a mild consistency; the c-strain exponent (0.52 +/- 0.22) is uninformative. The structural data are from powder and the magnetic data from a crystal. There is no control that separates magnetic from ordinary thermal contributions (for example a non-magnetic isostructural reference, or behaviour above TN).

**Literature.** [C-008] gives the Landau form (mean-field). [41], [42] were not opened. [C-001] gives the magnetic exponent.

**Alternatives.** A smooth structural trend unrelated to M; baseline and refinement artefacts (C-04, C-05).

**Standard practice.** A proportionality between two measured quantities is shown by plotting one against the other and testing linearity (P-13).

**Strongest reading.** The rotation grows below TN with an exponent compatible with twice the magnetic-intensity exponent; the c-axis data are too uncertain to add to this.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-06, C-07
- **Basis:** paper: Eq. 1, Table I, Table II, Fig. 3a,c; C-008
- **Would settle it:** a plot of rotation against (1 2 0) integrated intensity on the same temperature scale.

### C-09: The lattice distortion inherits 2D XY-like criticality

**Claim (verbatim).** "Importantly, the lattice distortion inherits the characteristic 2D XY-like critical behavior of the underlying antiferromagnetic order." (Abstract)

**Internal evidence.** The evidence is C-06 (rotation exponent 0.37) set beside B-07 (magnetic intensity exponent 0.25 +/- 0.06 for 2 beta1 = 0.50 +/- 0.12). The paper itself ties the 2D XY-like component to Pk1 and the 3D-like component to Pk2, both of which contribute below 225 K; the rotation is not shown to track Pk1. "Inherits" implies that the distortion follows the order parameter rather than coincidentally resembling it; no test separates the two.

**Literature.** [C-001] (opened): beta = 0.195(4) for the magnetic intensity, near the 0.186 here.

**Alternatives.** Both quantities simply have small apparent exponents over a wide window; a rotation that tracks the full M^2 (Pk1+Pk2) instead of the 2D component.

**Standard practice.** As C-08 (P-6, P-13).

**Strongest reading.** The temperature dependence of the refined rotation near TN is compatible with that of the magnetic intensity, whose exponent is itself 2D XY h4-like in the literature.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-07, C-06
- **Basis:** paper: Table I, Table II, Fig. 2a, Fig. 3a; C-001
- **Would settle it:** the direct plot of C-08 with the Pk1 and Pk2 intensities separately.

### C-10: Structural "leveling" matches the 3D crossover

**Claim (verbatim).** "Crucially, this structural leveling directly matches the crossover to the 3D long-range antiferromagnetic interaction driven by the interlayer coupling." (Sec. IV.B.1)

**Internal evidence.** The evidence is a minimum of the numerical derivative of d(Ir-O1) near 210 K (Fig. 3b inset). The bond length itself varies by about 0.002 A over the range and scatters by about 0.0005 A between 5-K steps, so its derivative is noisy; the inset curve oscillates with comparable amplitude at lower temperatures (near 170-190 K) and has no error bars. The Fig. 3 caption labels the 210 K minimum as "T3D", whereas the text and Table I put T3D at 225-227 K and call 210 K "T2D-3D". With a 5-K step, a derivative minimum at one point is not a determination of a crossover.

**Literature.** None.

**Alternatives.** Noise; refinement artefacts (C-04).

**Standard practice.** A feature in a derivative is evaluated against its noise (P-3, P-23).

**Strongest reading.** The Ir-O1 bond length shows a rise between about 245 and 200 K followed by a plateau; a feature at 210 K in its derivative is not distinguished from noise.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b and inset, Fig. 3 caption, Table I
- **Would settle it:** the derivative with uncertainty propagated from the refinement, and a smoother parametric fit of the bond length.

### C-11: Mechanism of the a-axis contraction

**Claim (verbatim).** "Mechanistically, the continuous contraction of the in-plane (a) lattice parameter brings adjacent inplane Ir sites closer together, optimizing the Ir − O1 − Ir basal bond geometry and enhancing 5d − 2p orbital overlap [43–45]." (Sec. IV.B.2)

**Internal evidence.** Fig. 2c and SM Fig. 5a,b show the a-axis contracting smoothly on cooling with no anomaly at TN (SM: "smooth, conventional thermal contraction profiles across the bulk magnetic transition"). The sentence therefore describes ordinary thermal contraction, which occurs at all temperatures, and no measurement of orbital overlap or hybridisation is shown. Its role in the magnetostructural argument is not stated.

**Literature.** [43]-[45] concern strain, electronic structure and pseudo-Jahn-Teller effects (titles from Crossref; not opened).

**Alternatives.** The statement is a general expectation, not a result.

**Standard practice.** A mechanism proposed for an observed anomaly should be tied to the anomaly (P-8).

**Strongest reading.** The a-axis contracts smoothly on cooling; no orbital-overlap effect is shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c, SM Fig. 5
- **Would settle it:** a calculation or measurement connecting the observed bond geometry to the overlap.

## Group C summary

- Verdicts: 1 Supported, 7 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-06, C-09
- Registry changes made in this phase: none
