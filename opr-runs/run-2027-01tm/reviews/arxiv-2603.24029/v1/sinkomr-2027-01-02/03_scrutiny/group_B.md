# Group B: Method and analysis model

### B-01: Orientation-dependent comparison by ST-FMR

**Check.** Figs. 2 and 3 show ST-FMR for the two orientations.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Abstract, sentence 3
- **Summary:** Data for one in-plane and one out-of-plane device are shown.

### B-02: Easy plane constrains the octupole

**Check.** Consistent with the easy-plane description in [28] [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** Standard easy-plane picture, also used by the cited Mn3Sn studies.

### B-03: Lineshape voltages and torques

**Check.** Eqs. (2),(3) agree with [37] and Eqs. (2),(3) of [30] [C-003, C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (2),(3); C-003
- **Summary:** Matches the standard relations, including the sqrt(1+Meff/Hr) factor in V_A.

### B-04: Each contribution identified by symmetry

**Claim (verbatim).** "Thus, each torque component can be identified by its symmetry with respect to the angle" (Sec. III, p. 3)

**Internal evidence.** In Eqs. (6),(7) the SHE and MSHE terms both carry sin(phi) (with the common sin 2phi). In Eqs. (8),(9) the MSHE and SSW terms are both constant. Each device has the same two-parameter form -sin2phi (a sin phi + b). The paper itself notes that MSHE and SHE cannot be separated by symmetry in the in-plane geometry (p. 4). The sentence adds "and the magnetic octupole reversal", but no torque is measured with the octupole reversed at fixed geometry.

**Alternatives.** Separation rests on assuming SHE and SSW identical in two devices (D-09).

**Strongest reading.** The in-plane constant term contains SSW alone and the out-of-plane sin(phi) term SHE alone, so two of the sources have their own angular term in one device. MSHE is reached only by comparing devices and assuming equal SSW (p. 4).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (6)-(9), p. 4
- **Would settle it:** A torque measurement with the octupole reversed in one device (P-21).
- **Summary:** Symmetry isolates SSW in one device and SHE in the other; MSHE needs the two-device comparison and an equal-SSW assumption.

### B-05: x-polarized torque negligible

**Claim (verbatim).** "we do not include the spin torque induced by spin current arising from the x spin polarization [30,38], as its contribution is found to be negligibly small in our fittings." (Sec. III, p. 3)

**Check.** A refit of the extracted points with an added sin2phi cos phi term gives 0.23 +/- 0.11 uV in Fig. 3c (2 sigma) and 0.10 +/- 0.18 uV in Fig. 3a; in V_A it is below 2 sigma. 0.23/21.3 = 0.011, small beside SSW (0.077) but comparable with xi_z^FL[MSHE] = 0.014. The paper shows no fit with the term. Mn3Ge x polarization is reported in [25] [C-012].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,c; C-012
- **Would settle it:** Publish the fit including the x terms.
- **Summary:** Small against the reference and SSW terms, but up to the size of the reported MSHE field-like term.

### B-06: Reference torque is Oersted

**Check.** Also the convention of [30] [C-001]. It makes xi a ratio to the Oersted torque, which scales with current-carrying thickness; see D-09.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** Usual ST-FMR normalisation, also used by [30]; not tested here.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
