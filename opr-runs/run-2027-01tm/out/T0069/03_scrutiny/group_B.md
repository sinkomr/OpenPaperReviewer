# Scrutiny, group B: Crystal field, elasticity and order

### B-01: C44 softens towards TN

**Claim (verbatim).** "As the temperature decreases, C44 increases monotonically, and then turns to decrease below 40 K." (Sec. II B; Fig. 3(a))

**Internal evidence.** Fig. 3(a) shows a maximum of about 45.8 GPa near 40 K and a minimum of about 42.4 GPa just above 3 K, with a dense, smooth data set.

**Literature.** Softening of a transverse mode towards a quadrupolar transition is the signature used in comparable Dy compounds [C-012].

**Alternatives.** Bond or transducer effects would not follow the crystal-field susceptibility over 3 to 100 K.

**Standard practice.** Absolute-value and relative-resolution uncertainties are not given.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(a); C-012
- **Summary:** The softening is large, smooth and shown directly.

### B-02: Size of the softening

**Claim (verbatim).** "A pronounced softening of 6 % is observed towards TN" (Sec. II B; Abstract; Conclusion)

**Internal evidence.** Read from Fig. 3(a): (45.8 - 42.4)/45.8 = 7.4 % from the 40 K maximum, and (46.05 - 42.4)/46.05 = 7.9 % from the fitted background (reading +/- 0.05 GPa, about +/- 0.2 %). 6 % is obtained only from a reference near 8-10 K (45.1-45.3 GPa). The reference is not stated.

**Strongest reading.** A softening of 6 to 8 %, depending on the reference.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(a)
- **Would settle it:** State the reference temperature or background used.
- **Summary:** The figure gives about 7.4 % from the maximum; 6 % needs an unstated reference.

### B-03: Gamma-3 mode barely softens

**Check.** Fig. 3(b) shows a change of under 0.1 GPa (about 0.3 %) against about 3.4 GPa in C44, supporting the conclusion that the Gamma-5 channel dominates.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Change is about thirty times smaller than in C44.

### B-04: Crystal-field fit to the elastic constants

**Claim (verbatim).** "Both elastic constants C44 and (C11 − C12 )/2 above TN are well reproduced by the fitting" (Sec. II B; Methods; Table II)

**Internal evidence.** I recomputed the model (J = 15/2, x = -0.36, W = -1.7 K). With O_yz = (JyJz + JzJy)/2 and the Table II values, C44 is 45.69, 45.82, 45.22, 43.62 and 42.68 GPa at 80, 40, 8, 4 and 3.5 K, which follows the plotted fit. The g' printed in Fig. 3(a), 1.50e-2 K, disagrees with Table II (2.15e-2 K); with 1.50e-2 K the model gives 44.4 GPa at 4 K and does not follow the curve. For (C11 - C12)/2 the normalisation of the operator is not stated; with O_v = Jx^2 - Jy^2 and g' = +0.25 K the denominator 1 - g' chi_s crosses zero near 20-30 K, which the smooth curve cannot come from. Another normalisation removes this.

**Alternatives.** Fit quality does not by itself fix parameters: background (three parameters) and two couplings per mode are free, with no uncertainties.

**Standard practice.** Operator definitions and parameter uncertainties (P-4).

**Strongest reading.** C44 is well reproduced with the Table II values; the (C11 - C12)/2 parameters cannot be checked from what is written.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a), Table II, Methods
- **Would settle it:** Definitions of the quadrupole operators, and correction of the g' printed in Fig. 3(a).
- **Summary:** C44 fit reproduces with Table II; the figure's g' disagrees and the Gamma-3 parameters need an unstated convention.

### B-05: Positive quadrupole coupling and concomitance

**Claim (verbatim).** "the coupling constant of the quadrupolar intersite interaction, gi′ , is found to be positive, indicating that the ferroquadrupolar order is concomintantly accompanied by the antiferromagnetic transition" (Sec. II B)

**Internal evidence.** A positive g' means ferro-type coupling. It says nothing about the temperature at which order sets in. From the Table II C44 parameters, my estimate of the softening instability (total coupling g' + g^2 N0 kB/C0 = 0.0222 K times chi_s = 1) is about 2.4 K, below TN = 3.2 K.

**Literature.** The same sign argument is used for DyNi3Ga9 [C-012].

**Alternatives.** The magnetic order can drive the transition and induce the quadrupole as a secondary order parameter.

**Strongest reading.** Ferro-type Gamma-5 coupling; concomitance is shown by the measured hardening at TN, not by the sign of g'.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table II, Fig. 3(a); C-012
- **Would settle it:** Compare the fitted ordering temperature with TN, with uncertainties.
- **Summary:** The sign shows ferro-type coupling, not that it coincides with the magnetic transition.

### B-06: Vital role of ferroquadrupolar order

**Claim (verbatim).** "Concomitantly, the transverse ultrasonic mode shows remarkable softening of 6 %, indicating that the Dy 4f ferroquadrupolar order plays a vital role in the phase transition." (Abstract)

**Internal evidence.** C44 softening and hardening at TN show strong coupling of the Gamma-5 quadrupoles to the transition. The fit parameters put the quadrupole-only instability near 2.4 K, below TN (B-05). No quadrupolar order parameter or lattice symmetry below TN is measured.

**Literature.** Comparable softening with ferro-coupling has been read as dominant ferroquadrupolar order [C-012].

**Alternatives.** Magnetically driven order with an induced trigonal quadrupole would produce the same softening and hardening.

**Standard practice.** Order symmetry from diffraction or strain measurements (P-6).

**Strongest reading.** Gamma-5 quadrupole-strain coupling is strong and takes part in the transition. Whether quadrupolar order is primary, or ferro with the trigonal pattern of Fig. 3(e), is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a), Table II; C-012
- **Would settle it:** Determine the low-temperature lattice symmetry and strain (high-resolution diffraction or dilatometry).
- **Summary:** Quadrupole coupling is involved; that ferroquadrupolar order drives the transition is not shown.

### B-07: Crystal-field level scheme

**Check.** Diagonalising the stated Hamiltonian gives a ground quartet and a second quartet at 71 K, then states above 500 K; the calculated 14 T magnetizations (8.8, 7.7, 6.1 muB for [111], [110], [001]) match the dashed curves of Fig. 3(c). The 8-level entropy at 50 K is 15.6 J/K mol against 16.3 measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Level scheme and calculated curves reproduce from the stated parameters.

### B-08: Saturation moments agree with calculation

**Check.** The extrapolation is only in the supplement, which is not on arXiv. At 14 T the measured values (about 9.6, 8.1, 5.8 muB) differ from the model curves by up to 0.8 muB.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II B
- **Would settle it:** Supplementary Fig. S1.
- **Summary:** The extrapolation is in a supplement that was not available.

### B-09: Distortion axis inferred from stress

**Claim (verbatim).** "the compressive uniaxial stress applied along [111] (σ//[111]) markedly enhances TN , suggesting that the quadrupolar order is accompanied by a lattice distortion along the [111] direction." (Sec. II B)

**Internal evidence.** Fig. 5(a): the midpoint of the jump moves from about 3.07 K to 3.37 K for [111] and to 3.31 K for [1-10]. Stress along an axis that is not a threefold axis raises TN almost as much, so the enhancement does not select [111].

**Alternatives.** Any compressive Gamma-5 strain component couples to a trigonal or a lower-symmetry quadrupole order.

**Standard practice.** Stress along [001], which has no Gamma-5 component, is the discriminating control (P-6, P-7).

**Strongest reading.** Stress with a Gamma-5 component raises TN. The sentence is a hedged suggestion; the abstract and Sec. IV do not state the axis, and the domain model takes m//<111> from the magnetization (Sec. II B, Fig. 3(c)), so the conclusions stand without this inference.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(a)
- **Would settle it:** The TN shift under stress along [001], or direct diffraction of the distorted cell.
- **Summary:** Stress along [1-10] raises TN almost as much, so TN does not identify a [111] distortion.

### B-10: Moment direction and the earlier refinement

**Claim (verbatim).** "The magnetic structure shown in Fig. 3e is therefore consistent with the experimental data reported in Ref. [43]." (Sec. II B)

**Internal evidence.** The moment direction (along <111>, not parallel to q) comes from the 8 K magnetization anisotropy in the paramagnetic state; no refinement of the ordered moment is made.

**Literature.** The cited study, read as its preprint, describes the zero-field structure as an "ab-plane spin configuration" obtained by Rietveld refinement [C-001]. A moment in a cube (ab) plane has no c component, while every <111> direction has one of 1/sqrt(3). The paper describes that work as proposing moments in the (111) plane; the preprint's main text puts the ferromagnetic sheets in (111) but calls the zero-field spin configuration ab-plane. The published version and supplement were not opened and may differ.

**Authors' reply considered.** The paper says the earlier data show only that m is not perpendicular to (111), not that it lies in it. Even so, a <111> moment not parallel to q = (111) lies 19.5 degrees out of that plane (sin = 1/3), and no calculated intensities show that this fits the data.

**Alternatives.** Order in a lower-symmetry quadrupolar state can tilt the moment away from the paramagnetic easy axis.

**Standard practice.** Refinement on the same samples (P-6).

**Strongest reading.** <111> is the easy axis above TN; the ordered moment direction is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; paper: Sec. II B
- **Would settle it:** A magnetic-structure refinement with enough reflections to fix the moment direction, compared explicitly with the published result of [43].
- **Summary:** No comparison shows that a <111> moment fits the cited data, whose preprint puts zero-field spins in an ab plane.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-04, B-06, B-10
- Registry changes made in this phase: none
