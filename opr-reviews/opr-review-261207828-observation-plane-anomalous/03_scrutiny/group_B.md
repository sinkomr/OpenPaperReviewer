# Group B: LCMO film, samples and measurements

Re-read for this group: p. 2-3, Figs. 2 and 3 (rendered at 100-400 dpi), SM I-II, Figs. S1-S2.

### B-01: Trilayer growth by PLD

**Check.** SM I gives substrate preparation, temperature, fluence, oxygen pressures, anneal and cooling (P-35 complies). It does not give the CRO and LCMO thicknesses or how they were set (P-36 departs); Dai et al., for the same heterostructure family, use 16/32/16 unit cells [C-003], but this paper does not say which stack was measured. The method statement itself holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: XRD consistent with (110)O growth

**Check.** Fig. S1 shows only (110)O and (220)O reflections with fringes; the claim is worded modestly ("consistent with"). A symmetric scan cannot by itself establish in-plane epitaxy or exclude minor phases below detection (P-33, P-34 departs, optional here because the claim is modest and Dai et al. report RSMs on the same system [C-003]).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-03: H-odd hysteretic S_xy tracks M-H

**Claim (verbatim).** "The pronounced H-odd hysteretic signal (red dots) closely tracks the M–H curve measured by SQUID magnetometry (gray line), consistent with an ANE response [37–39]." (p. 2)

**Internal evidence.** Fig. 2b: S_xy switches between about +5.0 and -4.2 nV/K at about +/-100 Oe, with the same coercive field and squareness as the M loop. Error bars are about 0.3 nV/K, so the step is about 30 times the scatter. Fig. 3a repeats this at seven temperatures. The tracking is clear.

**Literature.** The same trilayer family shows an in-plane anomalous Hall loop that tracks the in-plane M [C-003], consistent with an M-odd transverse response.

**Alternatives.** That the signal tracks M is not in doubt; what produces it is judged under C-04.

**Standard practice.** Sample dimensions, contact positions, and whether the SQUID loop is from the same piece are not stated (P-25, P-28 not enough detail). The paramagnetic NdGaO3 substrate background in the SQUID loop (P-29) is not discussed; it would add a linear slope and does not affect the comparison of switching fields.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b, Fig. 3a,b

### B-04: S_IPANE = 4.5 nV/K at ~95 K

**Claim (verbatim).** "According to Fig. 2b, the magnitude of the IPANE in LCMO at ∼ 95 K is estimated to be SIPANE = 4.5 nV/K" (p. 2)

**Internal evidence.** Reading Fig. 2b: (5.0 + 4.2)/2 = 4.6 nV/K, in agreement. Fig. 3d near 95 K reads about 4.5 nV/K. No uncertainty is given (P-21 departs). S_xy is defined as -V_y/Delta T_x (p. 2). That ratio equals the transport coefficient E_y/grad T_x only if the voltage-contact separation equals the thermocouple separation, or a geometric factor is applied; neither the dimensions nor the factor are stated (P-22, P-25 departs). Fig. 2c gives E_y/grad T_x of about 103/15.3 = 6.7 nV/K at ~150 K, close to the Fig. 3d value of about 6.1 nV/K, which suggests the factor is near one or was applied, but this cannot be checked.

**Literature.** Not applicable.

**Alternatives.** A geometric factor different from one would rescale every LCMO value by the same amount; it would not create the effect.

**Standard practice.** Report dimensions, contact and thermocouple positions, and an uncertainty that includes the thermocouple calibration in field and the geometry (P-22, P-23).

**Strongest reading.** The M-odd transverse thermovoltage ratio at ~95 K is about 4.5 nV/K; its conversion to a transport coefficient and its uncertainty are not documented.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a-c, Fig. 3d
- **Would settle it:** the sample, contact and thermocouple dimensions with an uncertainty budget for S_xy.

### B-05: Remanence difference removes M-even contributions

**Check.** Eqs. (S1)-(S3): PNE and anisotropic magneto-Seebeck terms are even in M; the half-difference between the two remanent states at H = 0 cancels them and any M-independent offset, provided the thermal conditions are the same in both states. The logic is correct. It does not remove M-odd contaminations, which are treated under C-04.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-06: Linear in grad T_x near 150 K

**Check.** Fig. 2c: five E_y points from about 1 to 15 K/mm lie on a line through the origin within their error bars. At 0.5 W the mean temperature rose by about 30 K (p. 3), and the S_IPANE(T) curve varies by about 10 % between 130 and 180 K (Fig. 3d), so the test is of approximate linearity, as claimed. The heater-on Delta T in Fig. S2 (0.26 microvolt IPANE amplitude at about 7 nV/K implies Delta T of about 37 K) is large relative to T; the paper does not say what Delta T was used for the loops (P-24 not enough detail).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-07: Power proportional to grad T_x

**Check.** Fig. 2c (orange) shows P linear in grad T_x up to about 0.5 W. This is consistent with a constant effective thermal conductance; it does not separate losses through wires and radiation (P-24), which the claim does not need.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-08: 360 deg periodicity of S_IPANE(theta)

**Claim (verbatim).** "SIPANE exhibits a clear 360◦ periodicity, consistent with a dipolar response and distinct from the 180◦ periodicity of the PNE[20, 38, 43]." (p. 3)

**Internal evidence.** Fig. 2d: 13 points every 30 deg follow one sinusoid of amplitude about 7 nV/K; S(theta + 180) is close to -S(theta) at every pair (30/210: +3.7/-3.6; 90/270: +6.2/-6.5). Fig. S2, from raw V_y at 2000 Oe, separates a first harmonic (amplitude about 0.26 microvolt) from a second harmonic (about 0.55 microvolt). Because S_IPANE is by construction the M-odd part, its antisymmetry under theta to theta + 180 is partly built in; the non-trivial content is the single-sinusoid shape and the phase (B-09). The field used for Fig. 2d, and how S_IPANE(theta) was extracted away from the easy axis (SM II says only that the high-field procedure "also applies"), are not stated (P-14).

**Literature.** PNE is second-harmonic [C-008 reports its sin theta cos theta form in a manganite film], consistent with the separation.

**Alternatives.** Any M-odd, M-linear contamination (field misalignment, out-of-plane gradient, canting) is also first-harmonic; see B-10 and C-04. The claim as written only distinguishes IPANE from PNE, which it does.

**Standard practice.** Residuals of the harmonic fits are not shown (P-40); optional.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, Fig. S2

### B-09: Maximum for M along y, zero for M along x

**Claim (verbatim).** "The signal is maximized when M aligns with the y axis and vanishes when M lies along the x axis, as expected: the C2x-enforced condition Qxz = 0 renders SzANE = Qxz µ0 Mx = 0 for M ∥ x." (p. 3)

**Internal evidence.** Fig. 2d: the fit maximum is near 95-100 deg and the zero crossings near 10-15 deg and 190-195 deg, so within about 15 deg of the predicted 90 deg and 0 deg. The C2 along x = [001] is consistent with the monoclinic P21/m symmetry Dai et al. find for this trilayer (C2 along [001], one mirror normal to it) [C-003].

**Literature.** [C-003] supports the symmetry assignment.

**Alternatives.** The 10-15 deg offset is addressed in B-10.

**Standard practice.** P-7 complies.

**Strongest reading.** As written, to within about 15 deg.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; C-003

### B-10: Phase offset from sample misalignment

**Claim (verbatim).** "the small phase offset from zero likely arises from slight sample misalignment." (p. 3)

**Internal evidence.** Asserted; no measurement of the sample angle is reported.

**Literature.** Yoneda et al. note that one-fold in-plane signals are hard to separate from field misalignment and out-of-plane temperature gradients, and that the gradient term peaks at phi = 0 [C-002]. In this geometry a residual grad T_z gives E_y proportional to M_x grad T_z, a cos theta term 90 deg out of phase with the IPANE sin theta term; adding it shifts the zero crossing exactly as observed. Manganite films are known to give large M-odd transverse voltages from very small cross-plane gradients [C-008].

**Alternatives.** Sample misalignment; a grad T_z contribution (about 7 nV/K x tan 12 deg, roughly 1.5 nV/K, would suffice); a field-misalignment out-of-plane component. Nothing in the paper separates them.

**Standard practice.** Fit both cos theta and sin theta first harmonics and test the cos theta term against a deliberate change of grad T_z (P-47).

**Strongest reading.** The offset is small; its cause is not identified.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; C-002; C-008
- **Would settle it:** repeat Fig. 2d with an intentionally changed out-of-plane gradient (or the sample flipped) and with the sample angle measured.

### B-11: Second harmonic about twice the first

**Check.** Fig. S2: second-harmonic amplitude about 0.55 microvolt, first about 0.26 microvolt; ratio about 2.1, as stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-12: Loops vanish near 240 K

**Check.** Fig. 3a (237.97 K) and Fig. 3b (240.0 K) show no loop; Fig. 3d M falls to near zero by about 238 K. Dai et al. give T_C of about 250 K for related trilayers [C-003]. Consistent.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-13: Coercive fields in excellent agreement

**Claim (verbatim).** "The coercive fields extracted from these loops show excellent agreement (Fig. 3c)" (p. 3)

**Internal evidence.** Fig. 3c: both H_c(T) curves fall from about 105-110 Oe at 70 K to about 30 Oe at 230 K with the same shape, but H_c from S_xy lies above H_c from M by roughly 5-10 Oe (5-10 %) over most of the range. The trend agreement is strong; "excellent" overstates a systematic offset that the paper does not discuss. Possible sources are a remanent-field offset in one magnet, different sweep rates, or different pieces of film (P-43, P-44 not enough detail).

**Literature.** Not applicable.

**Alternatives.** As above.

**Standard practice.** State the field calibration and sweep protocol of both instruments.

**Strongest reading.** The two H_c(T) curves agree in shape and to within about 10 %.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Would settle it:** the magnet remanent-field calibration and sweep rates for both measurements, or SQUID and thermoelectric loops on the same piece in one instrument.

### B-14: S_IPANE grows with magnetic order

**Check.** Fig. 3d: between about 240 and 160 K, S_IPANE and M rise together and overlap when scaled. The qualitative statement is supported.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-15: Low-temperature decrease and the Mott relation

**Claim (verbatim).** "Upon further cooling into the low-temperature regime, SIPANE decreases, consistent with the behavior expected from the Mott relation [44–46]." (p. 3)

**Internal evidence.** Fig. 3d: S_IPANE falls from about 6.3 nV/K at 160 K to about 2.8 nV/K at ~75 K while M saturates. The decrease is shown. Loops below ~95 K are not shown in Fig. 3a. No resistivity, Hall or Seebeck data are given, so the Mott relation is not tested.

**Literature.** Weischenberg et al. show the transverse thermoelectric coefficient follows from the Mott-type integral and that its temperature dependence can be non-monotonic and change sign [C-001]; a decrease on cooling is one of several possible behaviours, so "consistent" is a weak test.

**Alternatives.** Changes in S_xx sigma_xy (A-07), in carrier scattering, or in the CRO-layer contribution.

**Standard practice.** A Mott-relation test fits S_xy(T) with measured rho_xx, rho_xy and S_xx (P-27).

**Strongest reading.** S_IPANE decreases below ~160 K; its relation to the Mott formula is not tested.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; C-001
- **Would settle it:** rho_xx(T), in-plane anomalous Hall rho_yx(T) and S_xx(T) on the same film, fitted with the Mott relation.

## Group B summary

- Verdicts: 11 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-05, B-13 (C-03, C-04)
- Registry changes made in this phase: none
