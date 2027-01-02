# Group E: Mechanisms and interpretation

### E-01: Clear evidence for bulk MSHE

**Claim (verbatim).** "The distinct angular dependences of the measured spin-torque signals provide clear evidence for the bulk MSHE, which depends on antiferromagnetic order." (Abstract, sentence 4)

**Internal evidence.** Both devices are fitted by the same function -sin2phi (a sin phi + b); only the coefficients differ. The strongest item is the V_A constant term: -0.010 (in-plane) against -0.073 (out-of-plane) relative to the reference.

**Literature.** MSHE in Mn3Sn, with sign reversal, is established [C-002].

**Alternatives.** Orientation dependence of SHE, interface scattering or device geometry (D-09). No thickness series addresses "bulk". No torque is measured for both octupole signs.

**Standard practice.** P-21 is not met.

**Strongest reading.** The device-to-device difference is consistent with MSHE.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3, Eqs. (6)-(9); C-002
- **Would settle it:** Torque sign change on octupole reversal in one device, and a thickness series.
- **Summary:** The data are consistent with an octupole-dependent torque; the angular forms are identical and neither bulk origin nor reversal is tested.

### E-02: Order-independent component is interfacial SSW

**Claim (verbatim).** "we identify the antiferromagnetic-order independent component originating from the interfacial SSW." (Abstract, sentence 5)

**Internal evidence.** The in-plane V_S constant term (-2.55 uV, well resolved) does not rotate with the octupole. Only a composition gradient is tested as an alternative (F-04).

**Literature.** [37] notes that an unbalanced perpendicular Oersted field gives symmetric peaks with the same sign for opposite fields, which is the signature of this term [C-003]. [30] attributes a similar torque in Mn3Sn/Py to SSW using Cu spacers and several metals [C-001].

**Alternatives.** Net perpendicular rf Oersted field from non-uniform current (the field at a strip edge can be as large as the in-plane Oersted field; a net value needs an asymmetry); other interface spin-orbit mechanisms such as spin precession [C-008]; crystal miscut rotating y spin into z. None is excluded. With the factor of D-01 the needed perpendicular field is about 23% of the in-plane one.

**Standard practice.** P-19 is not met; no spacer, thickness or interface variation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; C-003; C-001
- **Would settle it:** Insert a Cu spacer and vary interface treatment; compare devices of different width and contact symmetry.
- **Summary:** A constant, non-rotating term is measured in the in-plane device; that it is spin swapping is not shown.

### E-03: MSHE and SSW coexist and give rise to the polarization

**Claim (verbatim).** "The coexisting MSHE and SSW, with comparable magnitudes, give rise to the out-of-plane spin polarization." (Abstract, sentence 6 (coexistence part))

**Check.** This claim covers coexistence; the magnitude statement is E-04. That the two sum to the observed z torque holds by construction, since the out-of-plane constant term is defined as MSHE plus SSW. Evidence for each part is as in E-01 and E-02.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Fig. 4
- **Would settle it:** As E-01 and E-02.
- **Summary:** Field-even z-like torques exist and differ between devices; the division into MSHE and SSW is an assumption.

### E-04: Comparable magnitudes

**Claim (verbatim).** "MSHE and SSW, with comparable magnitudes" (Abstract, sentence 6 (magnitude part))

**Internal evidence.** Plotted values (FL, AD): MSHE (-0.014, -0.063), SSW (-0.077, -0.010); neither torque type is comparable (ratios 5.5 and 6), only the root-sum-squares (0.065, 0.078). With the factor of D-01: MSHE (-0.042, -0.063), norm 0.076; SSW (-0.23, -0.010), norm 0.23; SSW is about 3 times larger. Using the in-plane sin(phi) estimate (which also needs equal SHE), MSHE FL = -0.14 and SSW/MSHE is about 0.9 to 1.5. So the corrected numbers still allow the two to be of the same order. What is missing is support for equal SSW (D-09): without it the z torque of the out-of-plane device cannot be divided, and MSHE has no determined value.

**Strongest reading.** Out-of-plane torques of the order of the SHE torque are present; their division is open.

- **Headline:** yes
- **Blocked by:** D-09
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Eqs. (2),(3), Fig. 3, Fig. 4; C-003
- **Would settle it:** Apply the factor, then measure MSHE by octupole reversal in one device.
- **Summary:** The comparison rests on an untested equality of SSW in two differently oriented devices; without it the MSHE magnitude is not determined.

### E-05: MSHE partly compensates SHE

**Claim (verbatim).** "This behavior suggests that τ_z^FL[MSHE] partially compensates τ_y^AD[SHE], in agreement with the previous report for Mn3Sn [28]." (Sec. III, p. 4)

**Check.** In-plane sin(phi) ratio 0.020 against 0.065 out-of-plane. The reduction may be MSHE, but the calculated spin Hall elements for the two orientations differ by 6.4 [C-004], and a Nernst voltage would also enter the in-plane term (E-06). [28] reports such compensation in Mn3Sn [C-002], which does not establish it here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,c; C-004
- **Would settle it:** Independent SHE measurement in the in-plane orientation.
- **Summary:** It assumes the conventional SHE is the same in both crystal orientations.

### E-06: All three coexist in the spin torques

**Claim (verbatim).** "The fitting results clearly indicate that all three mechanisms, namely the SHE, MSHE, and SSW, coexist and contribute to the observed spin torques." (Sec. III, p. 4)

**Check.** The fits show two terms per device. Spin pumping with inverse spin Hall voltage and resonant-heating Nernst voltages share the angular dependence of the rectification signal [C-016]. Here m_Py = (sin phi, cos phi) with rf Oersted field along y gives heating proportional to sin^2 phi, and a Nernst voltage from an octupole that follows m_Py proportional to sin^2 phi cos phi, which equals the sin2phi sin phi term assigned to SHE and MSHE in Eq. (6). It is absent for an octupole fixed along a. Fig. 2c shows octupole-dependent voltages of several uV. The in-plane residual rms is 0.73 uV (0.47 out-of-plane).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Fig. 3a; C-016
- **Would settle it:** Transverse plus longitudinal ST-FMR [C-016], or a power and frequency study.
- **Summary:** Two angular terms per device are fitted; the fits do not show three mechanisms, and non-torque voltages are not considered.

### E-07: SSW suppresses the SHE torque

**Claim (verbatim).** "As a result, the magnitude of the in-plane torque originating from the SHE is suppressed by the competing contributions from both MSHE and SSW." (Sec. III, p. 4)

**Check.** Eq. (6): tau_y sin phi + tau_z[SSW]. The constant term is a separate z-spin torque. With the fitted signs (a > 0, b < 0) the two partly cancel for 0 < phi < 180 deg and add for 180 < phi < 360 deg (Fig. 3a: |fit| 3.0 uV at 225 deg against 2.5 uV for SSW alone).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (6), Fig. 3a
- **Would settle it:** Reword: only the MSHE term shares the SHE angular dependence.
- **Summary:** In Eq. (6) the SSW term has a different angular dependence; it does not change the SHE torque and adds to it for half of the angles.

### E-08: MSHE comparable to SHE, opposite sign

**Claim (verbatim).** "The spin torques arising from the MSHE are comparable in magnitude but have opposite signs to those arising from the conventional SHE." (Sec. III, p. 4)

**Check.** Plotted: SHE 0.065, MSHE AD -0.063, FL -0.014. With D-01: SHE 0.19, MSHE AD -0.063 (1/3). Signs depend on the conditions of D-09.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. (2),(3), Fig. 4; C-003
- **Would settle it:** As D-01 and D-07.
- **Summary:** The comparison rests on D-09, and with the required factor the SHE anti-damping ratio is about three times the MSHE one.

### E-09: MSHE magnitude measured by comparing orientations

**Claim (verbatim).** "we can experimentally determine the magnitude of the MSHE by comparatively measuring devices with in-plane and out-of-plane crystallographic orientations." (Sec. III, p. 4)

**Check.** Depends on D-09. The in-plane cross-check of D-07 disagrees for Eqs. (6),(8) as written and depends on how the residual is modelled. [28] used resonance-field shifts and reversal for Mn3Sn [C-002].

- **Headline:** no
- **Blocked by:** D-09
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-004
- **Would settle it:** As D-09.
- **Summary:** The comparison rests on an untested equality of SSW between differently oriented devices.

### E-10: SSW gives a giant field-like torque

**Claim (verbatim).** "the sizeable magnetic-octupole-independent SSW is also observed, which generates a giant in-plane field-like torque." (Sec. III, p. 4)

**Check.** The plotted ratio is 0.077 of the Oersted torque (about 0.23 with D-01). No torque efficiency or conductivity is given to compare with other materials. Origin as E-02.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** Report a torque efficiency with current densities.
- **Summary:** A sizeable field-even term is seen; "giant" has no stated benchmark and SSW origin is not shown.

## Group E summary

- Verdicts: 0 Supported, 5 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02, E-04
- Registry changes made in this phase: none
