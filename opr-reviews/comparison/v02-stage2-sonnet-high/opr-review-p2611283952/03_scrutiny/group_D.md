# Phase 3: Group D, magneto-structural scaling

### D-01: Rotation-angle change scales as (TN - T)^(2 beta), beta = 0.186

**Check.** Table II gives β = 0.186 ± 0.022 and TN = 243.26 ± 2.26 K, and the curve in Fig. 3(a) follows an exponent of 2β = 0.372, so the fit is reported as stated. The rotation angle is not measured but derived from the refined Ir-O1 distance and a (about 8.3 deg at 255 K), which is 2.5-3.5 deg below the neutron value of 11.8(1) deg [C-007]. The change Δθ = 0.9 deg over the range is also much larger than the 0.36 deg between room temperature and 10 K quoted in the literature [C-010]. The exponent is a fit parameter of a derived quantity from a Rietveld refinement with GOF about 62-66; the uncertainty of 0.022 does not carry the uncertainty of the oxygen positions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The fit is reported as shown; the absolute angles differ from neutron values, which limits the physical reading and is raised under D-04.

### D-02: Consistent with the 2D XY-h4 class

**Check.** The 2D XY model with fourfold anisotropy has a β window of 0.125-0.23 [C-008], and a measured order-parameter value of 0.195(4) has been assigned to it [C-001]. The value 0.186 ± 0.022 lies in that window, so the sentence "consistent with" is correct as worded. Consistency is not discrimination: the 2D XY-h4 window is wide, and the paper uses 2D XY (0.25) for β1 in Group B and XY-h4 here, two classes whose exponents differ by about one combined sigma.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 0.186 lies in the published 2D XY-h4 window; the weakness is discrimination, handled in D-05.

### D-03: Delta c_mag scales as (TN - T)^(2 beta) with beta = 0.258

**Claim (verbatim).** "∆cmag develops near TN and increases upon cooling, following a critical scaling form ∆cmag ∝ (TN − T )2β with β = 0.258." (Sec. IV.B.2)

**Internal evidence.** The data in Fig. 3(c) are not a length change. They are labelled "dc(T)/dT - High-T slope" (the legend of Fig. 3c) on an axis in angstrom per kelvin, yet the baseline is 1.0 and the values reach 1.33, so the quantity is neither a difference that vanishes above TN nor a strain. The scaling form for a length change is applied to this derivative. The baseline is a straight line fitted to 340-375 K, and the data depart from it below about 340 K, so a part of the departure is not from the magnetic order. Scatter above TN is 0.83-1.06, about as large as the signal of about 0.3. Table II gives β = 0.258 ± 0.11 (43%) and TN = 240.38 ± 1.87 K, so the exponent is compatible with 3D XY (0.349) at 0.8 sigma and with the 2D XY-h4 value alike.

**Literature.** [37] is a nickelate study that rescales the unit-cell volume onto the high-temperature c/a, not a linear fit over 340-375 K [C-011].

**Alternatives.** A mis-set baseline, thermal-expansion curvature below 340 K and refinement noise all give an apparent onset.

**Standard practice.** A magnetostrictive length change needs an independent thermal-expansion baseline (a nonmagnetic analogue or a Grüneisen fit) and a stated fit range (P-17, P-22, P-26).

**Strongest reading.** The c-axis derivative departs from a high-temperature line below about 340 K, with a shape that a power law with a very wide exponent range can follow.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c) and inset, Table II, SM Fig. 5; C-011
- **Would settle it:** Δc_mag defined from c(T) against an independent baseline, with a fit range and baseline sensitivity shown.
- **Summary:** The plotted quantity is a derivative ratio, not Δc_mag, with a baseline the data leave 100 K above TN.

### D-04: Spontaneous structural distortions scale quadratically with the magnetic order parameter

**Claim (verbatim).** "we observe that spontaneous structural distortions scale quadratically with the magnetic order parameter." (Abstract; Sec. IV.B.2)

**Internal evidence.** The claim is that strain is proportional to M^2. It would be shown by plotting the distortion against M^2 (or against the magnetic intensity, I ∝ M^2, A-05) and finding a straight line. No such plot appears. What the paper does is fit separate power laws with free exponents and compare them. The fitted exponents are 0.372 ± 0.044 for the rotation angle (D-01), 2β1 = 0.50 ± 0.12 for the (1 2 0) persisting component (B-05), and 2 × 0.334 = 0.668 ± 0.014 for the 3D reflection (B-08), the last about 6.4 sigma above the angle exponent. The agreement with one of three magnetic exponents at one sigma is a coincidence between free fits, not a quadratic law. Which "magnetic order parameter" is meant, the 2D or the 3D one, is not stated. The Landau derivation in SM Sec. II gives a mean-field exponent of 1/2 for M, which none of the fits shows. The c-axis scaling is the one in D-03 and is not usable here. Also the rotation angle is derived (D-01) and 2.5-3.5 deg from the neutron value.

**Literature.** The cited Landau references [41], [42] were not opened. The experimental work [C-001] reports the order-parameter exponent for the magnetic signal only.

**Alternatives.** Coincidence of exponents between independently fitted curves; a linear coupling to a second order parameter; a common temperature dependence from the two quantities both being driven by thermal fluctuation of the in-plane order.

**Standard practice.** Show the distortion against M^2 on one temperature grid, with the exponent fixed by the relation (P-6, P-12, P-14, P-23). Not done.

**Strongest reading.** The rotation angle rises below about 243 K with a power-law shape whose exponent agrees within errors with that of the 2D-sensitive magnetic component, and not with the 3D one.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-03, B-05
- **Basis:** paper: Figs. 2(a), 3(a), 3(c), Tables I and II, SM Sec. II; C-001
- **Would settle it:** A plot of Δθ against the magnetic intensity of the 2D and 3D reflections on a common temperature grid, with a fitted slope.
- **Summary:** Separate free-exponent fits agree at one sigma with one magnetic exponent, but no direct comparison tests a quadratic law.

### D-05: The lattice distortion inherits 2D XY-like critical behaviour

**Claim (verbatim).** "the lattice distortion inherits the characteristic 2D XY -like critical behavior of the underlying antiferromagnetic order." (Abstract; Sec. IV.B.2)

**Internal evidence.** The rotation exponent β = 0.186 ± 0.022 is 7 sigma below 3D XY (0.3485) and lies in the 2D XY-h4 window, so the rotation does not follow a 3D XY exponent. The magnetic exponent with which it is compared, β1 = 0.25 ± 0.06, is itself consistent with 3D XY at 1.65 sigma (B-05), and the rotation (0.186) and the magnetic (0.25) values differ by about one combined sigma. The c-axis exponent (0.258 ± 0.11) is compatible with all of these (D-03). The two transition temperatures used differ too, TN = 243 K here and 244 K for the magnetic fit, but 225-227 K for the 3D reflection. So the distortion is shown to be steeper than a 3D XY mean-field-like variation, and "inherits" is not shown beyond a similar exponent from a derived quantity.

**Literature.** [C-001] and [C-007] report 0.195 and 0.18 for the magnetic order parameter. These equal the rotation exponent more closely than the paper's own β1. [C-002] reports predominantly isotropic Heisenberg behaviour. None of the cited work measures a structural exponent.

**Alternatives.** A fluctuation-driven exponent for any strongly anisotropic 2D magnet; baseline-dependent exponent from the free fit; an apparent small exponent from a distribution of TN.

**Standard practice.** Class transfer needs matching exponents on both quantities from a common temperature grid and a second exponent (P-7, P-12, P-14, P-24).

**Strongest reading.** The rotation angle has a small exponent near 0.19, in the 2D XY-h4 window and unlike 3D XY, similar to published magnetic values.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-05, B-07, D-04
- **Basis:** paper: Tables I and II, Figs. 2(a), 3(a); C-001; C-002; C-007; C-008
- **Would settle it:** A second structural exponent measured on a direct-probe quantity, with the rotation and magnetic order parameter compared on one temperature grid.
- **Summary:** A small rotation exponent fits 2D XY-h4 and not 3D XY, but one exponent from a derived angle does not show inheritance.

### D-06: In-plane contraction optimises the Ir-O1-Ir geometry and enhances overlap

**Check.** The sentence is a mechanism given without a calculation or a measurement of overlap, hopping or bandwidth. The paper's own results run the other way: the in-plane Ir-O1-Ir angle falls (C-03) and the Ir-O1 bond lengthens (C-04) on cooling, both of which usually reduce the overlap, while the in-plane lattice parameter shrinks by about 0.3% (Fig. 2c). The bond angle and length are the quantities that enter the overlap, so the statement is not supported and is in tension with C-03 and C-04. The cited works [43]-[45] were not opened for this claim.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c), Fig. 3(a,b)
- **Would settle it:** A hopping or bandwidth calculation using the refined bond angle and length.
- **Summary:** A mechanism asserted without calculation, and the paper's bond angle and length trends point against it.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04 (D-05, G-01), D-01 (D-03, D-04, D-05)
- Registry changes made in this phase: none
