# Group B: ST-FMR detection of the out-of-plane component

### B-01: Spin-degenerate antiferromagnets generate no transverse component

**Claim (verbatim).** "In a spin-degenerate antiferromagnetic channel, propagation may attenuate the injected spin, but 𝛔𝑚 remains parallel to 𝛔𝑠 , without generating a transverse component" (p6)

**Internal evidence.** Asserted with the sketch of Fig. 2a. The paper's own response tensor (Eqs. 17-21) is a projector D D^T built from a quantization axis; it needs an axis, not a momentum-dependent splitting.

**Literature.** Magnon torque through Cr2O3, a collinear antiferromagnet, is large when the Néel vector n is parallel to the injected spin and suppressed when perpendicular [C-003, full text]. With unequal transmission along and across n, σ_m = T∥(σ_s·n)n + T⊥[σ_s − (σ_s·n)n], which has a component transverse to σ_s whenever n is tilted. That step is this review's derivation, not a statement of the source.

**Alternatives.** A tilted Néel axis or an anisotropic interface in a degenerate antiferromagnet.

**Standard practice.** The premise would need a source or a control (P-9).

**Strongest reading.** A degenerate antiferromagnet with isotropic spin transmission keeps σ_m ∥ σ_s.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 17-21; C-003
- **Would settle it:** The same measurement on a collinear antiferromagnet, or on BiFeO3 with the cycloid suppressed, with a tilted Néel axis.
- **Summary:** Anisotropic transmission along a tilted axis gives a transverse component without any splitting.

### B-02: Epitaxial quality

**Check.** XRD shows only substrate, BiFeO3 and SrRuO3 (00l) reflections and the reciprocal-space maps show the layers (ED Fig. 3a,b).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown by XRD and reciprocal-space mapping.

### B-03: Two variants and cycloid

**Check.** ED Fig. 3c shows stripe domains of similar widths and ED Fig. 3d a modulated NV image with two propagation directions. The NV period and the field of view relative to the PFM image are not quantified. The text cites ED Fig. 3b for the NV result (p28); it is in 3d.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Images show the two-variant stripe and cycloid structure.

### B-04: SrRuO3 above its Curie temperature

**Check.** SI Fig. S2f shows the resistivity kink near 150 K; measurements are at room temperature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Room temperature is well above the SrRuO3 transition.

### B-05: SrRuO3/Py control

**Claim (verbatim).** "Measurements of 11 nm SRO/5 nm Py control sample further exclude SRO as the source of the unconventional spin torque" (p8)

**Internal evidence.** ED Fig. 6e: ξz stays at or below about 0.001 at all seven angles, against 0.014 with BiFeO3 at 90°.

**Alternatives.** The control does not address torques created at the SrRuO3/BiFeO3 or BiFeO3/Py interfaces.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: ED Fig. 6e
- **Summary:** The control shows a z torque an order of magnitude smaller.

### B-06: Out-of-plane magnon spin generated during propagation

**Claim (verbatim).** "an injected in-plane-polarized spin current generates an out-of-plane magnon spin component during propagation." (Abstract)

**Internal evidence.** ED Fig. 4: a sin 2φB term in V_A (fit amplitude from 0 µV at φE = 0° to about 9 µV at 60-90°) and a term of the same symmetry in V_S. It is absent in SrRuO3/Py (B-05). The data support a torque with z-like symmetry in the trilayer.

**Literature.** Ref. 42, on SrRuO3/40 nm BiFeO3/Py on the same substrate type, reports an unconventional σ_x torque and V_A components consistent with the conventional field-like torque only, with no σ_z [C-001]. Its conventional efficiency is 0.010-0.023; here, with twice the BiFeO3, it is 0.046-0.051. Thicker films and other growth runs may differ; the paper does not discuss the difference.

**Alternatives.** (1) Generation at the BiFeO3/Py or SrRuO3/BiFeO3 interface rather than during propagation: no thickness series is shown. (2) Spin transmission is not shown to go through the BiFeO3 as magnons at all: ξy with 80 nm of BiFeO3 (ED Fig. 5) is equal to ξy with no BiFeO3 (ED Fig. 6d), so an insulating antiferromagnet transmits the whole conventional torque with no measurable loss. This is not commented on. (3) A BiFeO3/Py control without SrRuO3 is not in this paper (ref. 42 reports one at 40 nm [C-001]).

**Standard practice.** Thickness dependence or a non-magnetic insulating spacer is the usual test of magnon transport (P-10); neither is here.

**Strongest reading.** A damping-like torque with z symmetry appears in SrRuO3/80 nm BiFeO3/Py and not in SrRuO3/Py. That it is a magnon spin component produced in transit is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: ED Figs. 4, 5, 6; C-001
- **Would settle it:** ξy and ξz against BiFeO3 thickness, with BiFeO3/Py and non-magnetic-spacer controls from the same growth.
- **Summary:** A z-type torque is seen; its magnon-transport origin is not established.

### B-07: Separation of the torques by field angle

**Claim (verbatim).** "We separate the two torques by analyzing the magnetic-field angle 𝜑𝐵 dependence of the ST-FMR" (pp7-8)

**Internal evidence.** ED Fig. 4 shows raw amplitudes and fits for seven devices at 6 GHz, which is well done. The V_S fits also contain a V_DL^x (σ_x) term of 1-2 µV, nonzero at φE = 90° among others, where it should vanish by the (010) mirror (and about zero at 45°, where a sin 2φE term would peak). Neither ξx nor this term is reported, although ref. 42 finds σ_x to be the unconventional component in this stack at 40 nm [C-001].

**Alternatives.** A field misalignment or sample inhomogeneity could produce the σ_x term; the Methods mention an angle offset but not its values.

**Strongest reading.** y and z terms are separated by the fit; a further term of 1-2 µV is present and unexplained, comparable with the z term at 15-30°.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 4; C-001
- **Would settle it:** A table of all fitted coefficients, angle offsets and ξx against φE.
- **Summary:** The fit includes an unreported σ_x term, partly where symmetry forbids it.

### B-08: rf current calibration

**Claim (verbatim).** "we calibrated 𝐼𝑟𝑓 to be 2.26 mA for 6 GHz and 6.27 mA for 7 GHz" (SI p3)

**Internal evidence.** SI Fig. S2a shows the same resistance rise at 6 and 7 GHz, and Fig. S2c plots I_rf of about 2.7-2.9 mA for both frequencies at every angle. The text values disagree with the figure. The heating data themselves (SI Fig. S2a,b) give about 2.6 mA. Eq. S3 with I_rf = 2.26 mA, ρ_Py = 70, ρ_SRO = 421 µΩ cm, t = 5 and 11 nm and w = 16 µm gives J = 2.26e-3 × 70/(421×5 + 70×11) nm⁻¹ / 16 µm = 3.4×10⁹ A/m², not the quoted 1.5×10¹⁰ A/m².

**Alternatives.** Misprints. A rough estimate from Eq. S1 (V = 13 µV, Δ = 5-6 mT, R_AMR = 2.85 Ω) gives ξy ≈ 0.047 with J ≈ 4×10⁹ A/m², so the plotted efficiencies appear to use a value near the figure's, not the quoted J.

**Strongest reading.** The calibration method is described; the quoted numbers are inconsistent with it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Note 1, Fig. S2a,c, Eq. S3
- **Would settle it:** The I_rf and J_rf used for each device.
- **Summary:** The quoted currents and current density disagree with the paper's own figure and equation.

### B-09: sin φE dependence of ξz

**Claim (verbatim).** "the extracted unconventional torque efficiency 𝜉𝐷𝐿 follows a 𝑠𝑖𝑛𝜑𝐸 dependence (Fig. 2g)" (p8)

**Internal evidence.** Points read from Fig. 2g (×10⁻²) at 0, 15, 30, 45, 60, 75, 90°: 0.03, 0.17, 0.22, 0.67, 1.28, 1.30, 1.42. A sin φE curve through the 90° value predicts 0, 0.37, 0.71, 1.00, 1.23, 1.37, 1.42: the 15° and 30° points are lower by factors of about 2 and 3. A weighted one-parameter fit A sin φE with the plotted error bars (0.02, 0.025, 0.045, 0.03, 0.195, 0.19, 0.20) gives A = 0.87 and χ² = 52 for 6 degrees of freedom; the 30° point is about 4.7 standard errors low. The raw 6 GHz V_DL^z amplitudes in ED Fig. 4 show the same step (2.1 µV at 30°, 9 µV at 90°). The red curve is drawn on a separate, freely scaled right axis, not fitted.

**Headline status.** The abstract's angular statement is carried by C-05; this block judges the exact functional form given in the results, so it is not counted as a headline claim.

**Alternatives.** The error bars are standard errors over frequencies only; device-to-device scatter is not included, since each angle is a different device. Larger errors would weaken the rejection but would then also weaken the test: adding 0.1×10⁻² in quadrature to every point gives χ² ≈ 17, and 0.2×10⁻² gives χ² ≈ 6, which is consistent with a sine. A phase shift from unequal domain populations (Eq. 23, ED Fig. 7) does not rescue the fit: one common phase leaves χ² ≈ 55, and matching the 30° point alone would need a domain fraction near 0.7, outside the 0.4-0.6 that ED Fig. 7 plots.

**Strongest reading.** ξz is zero within noise at 0°, rises monotonically and saturates near 60-90°.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g; ED Fig. 4
- **Would settle it:** Replicate devices at 15-45°, angles beyond 90° including negative, and a fit with the residuals shown.
- **Summary:** The plotted points depart from sin φE by up to a factor of three.

### B-10: Conventional efficiency nearly isotropic

**Check.** ED Fig. 5 shows ξy between 0.046 and 0.051; the cos²φE curve is a weak modulation with one point (45°) above it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The spread is within about 10 %.

### B-11: Weak signal for thinner BiFeO3

**Claim (verbatim).** "We observed that the out-of-plane magnon spin polarization is weak for heterostructures with thinner BFO" (p28)

**Internal evidence.** No data.

**Literature.** Ref. 42 [C-001] reports no out-of-plane component for 40 nm BiFeO3, and its 20 nm control concerns the σ_x torque, attributed there to a loss of domain order. It does not report a thickness trend of a z component.

**Strongest reading.** Ref. 42 saw no z component at 40 nm.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** The thickness series itself.
- **Summary:** No data are shown and the cited paper does not report this trend.

### B-12: Transport fingerprint of odd-parity splitting

**Claim (verbatim).** "The agreement between this prediction and the measured 𝜉𝐷𝐿 provides the transport fingerprint of the odd-parity magnon spin splitting in cycloidal BFO." (p8)

**Internal evidence.** The prediction used (Eqs. 17-23) is the projector (σ_s·D)D averaged over two variants.

**Literature.** Ref. 42's symmetry analysis uses the (010) mirror of the two-variant ensemble to decide which unconventional torques are allowed [C-001].

**Alternatives.** Four independent reasons the observation does not single out the splitting. (1) Geometry: Δω = 2χc δk·q with q in the film plane, while the magnon current flows along z (p6, p20). A current along z is carried by states with ±k∥q equally, so the odd, sign-carrying part of the splitting averages out of it. Its magnitude could still act on spin transverse to D through dephasing; that would be the same for either parity and either sign, and the paper does not model it. (2) Parity: the response tensor D D^T is even in D, as the Methods state (p24); the sign is supplied by a separate factor χ that the paper does not derive. (3) Symmetry: the two-variant film has the (010) mirror, so a response linear in the in-plane current can produce a z component only from the current component along [010], that is, exactly ∝ sin φE, for any mechanism. The angular law is not a test of the splitting. (4) A tilted quantization or Néel axis without momentum-dependent splitting gives the same tensor (B-01). In addition the data do not follow sin φE closely (B-09).

**Standard practice.** A fingerprint of a momentum-odd splitting needs a measurement that resolves momentum, for example in-plane nonreciprocal transport along ±q or spectroscopy (P-12, P-15). The conclusion states that spectroscopy remains future work; the claim is not reworded accordingly.

**Defence pass.** The authors can point to the spin-wave kernel (Eqs. 24-28), which matches the projector, and to the conclusion's statement that spectroscopy remains to be done. The kernel is even under D → −D and built on a model in which the axis is fixed (A-07), and the caveat on p14 does not reword the fingerprint claim, so the verdict and severity stand.

**Strongest reading.** The angular dependence is compatible with the mirror symmetry of the two-variant film and with a D-axis projector.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eqs. 9, 17-23; pp6, 20, 24; C-001
- **Would settle it:** Magnon transport along +q and −q in a single-variant film with opposite handedness, or momentum-resolved spectroscopy of the two branches.
- **Summary:** The angular law follows from mirror symmetry alone, and the response used is blind to the parity and sign of the splitting.

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-09, B-12
- Registry changes made in this phase: none
