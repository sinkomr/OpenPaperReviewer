# Group E: Negative nonlocal conductance and mechanism

### E-01: Competing CAR and ECT

**Claim (verbatim).** "and find signatures consistent with competing crossed Andreev reflection and elastic co-tunnelling processes." (Abstract)

**Internal evidence.** The sole evidence is the change of sign in Fig. 4. No length, field or gate dependence is used to test it, and the signal is largely one-sided (B-03). The paper says these processes 'could' govern the response and that self-gating complicates the reading. Across 10 µm even the quoted bulk 1.6 µm would suppress a coherent amplitude by about exp(-10/1.6) ≈ 0.002, and a 30 nm Al film has a much shorter length (C-011).

**Literature.** Feng et al. saw CAR over 1.5 µm with an estimated coherence length below about 110 nm and already called it surprisingly long (C-001). Tikhonov and Khrapai argue that the sign of the nonlocal conductance does not fix CAR against ECT when self-gating acts (C-002); Feng et al. reply that a sizeable CAR is still required (C-003).

**Alternatives.** Negative differential resistance or switching in the common ground path (dV_s/dV_R < 0 flips the plotted sign); measurement crosstalk; bias-dependent junction conductance. The monotonic model of Eq. (7) cannot produce the first, which does not test the real junction.

**Standard practice.** A CAR claim normally shows length, field or gate dependence and reciprocal elements (P-22, P-23). Items: P-9, P-12, P-22, P-23.

**Strongest reading.** A negative nonlocal conductance of unidentified origin occurs at gap-scale bias; CAR is a possibility that is not excluded.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; paper: pp.5-6; C-001; C-002
- **Would settle it:** A length series down to sub-micrometre ribbons with the ground-path I-V measured, showing the negative part decaying with length.
- **Summary:** Negative nonlocal conductance is seen, but nothing identifies it with CAR competing with ECT over 10 µm.

### E-02: Sign formula

**Claim (verbatim).** "The sign of the nonlocal conductance is determined by the relative strength of ECT versus CAR processes for charge carriers injected with energy E set by the voltage Vν applied to electrode" (p.5)

**Internal evidence.** The expression G = (2e²/h)(T_he - T_ee) is positive when CAR dominates for current counted into the device. The plots count the nonlocal current the other way (A-04), so negative plotted values correspond to CAR, the reverse of a direct reading of the printed formula. The paper gives the self-gating caveat.

**Literature.** Matches Maiani et al. (C-004); Tikhonov and Khrapai give the same expression and warn about conventions (C-002).

**Alternatives.** Not applicable.

**Standard practice.** State the convention beside the formula (P-21). Items: P-21, P-22.

**Strongest reading.** The formula is right in its own convention, without self-gating.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.5; C-004; C-002
- **Would settle it:** A stated sign convention.
- **Summary:** Holds for inflow-positive current and fixed potentials; the plotted data use the opposite sign, and the paper does not say so.

### E-03: Andreev states extend the range

**Claim (verbatim).** "Such states may overlap, effectively mediating nonlocal transport and enabling CAR/ECT processes over length scales that exceed the expected coherence length" (p.6)

**Internal evidence.** Stated as a possibility; no bound states along this ribbon are measured.

**Literature.** Hess et al. model an Andreev band in a Rashba nanowire with roughly periodic bound states, discussing lengths up to about ten localization lengths (C-006). It shows that overlap can carry nonlocal signals, not that it does so here.

**Alternatives.** See E-01.

**Standard practice.** Spectroscopy of bound states or a length series. Items: P-12, P-23.

**Strongest reading.** Overlapping bound states can in principle extend nonlocal signals.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006
- **Would settle it:** Evidence for an Andreev band in this ribbon.
- **Summary:** The cited theory is for a Rashba-nanowire Andreev band over a limited number of localization lengths.

### E-04: Length exceeds coherence length

**Claim (verbatim).** "We emphasize that the device length of 10 µm significantly exceeds the superconducting coherence length of Al (≈ 1.6 µm)." (p.5)

**Internal evidence.** No coherence length is measured.

**Literature.** 1.6 µm is the bulk Al value (C-010). A study with 30-35 nm Al leads estimates 96 nm (C-011).

**Alternatives.** Not applicable.

**Standard practice.** Use a film value from the measured critical field. Items: P-15.

**Strongest reading.** The ribbon is far longer than any relevant Al coherence length, more so than stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-010; C-011
- **Would settle it:** ξ from the film's perpendicular critical field.
- **Summary:** The inequality holds, but 1.6 µm is the bulk clean value; a 30 nm film has a much shorter length.

### E-05: Interplay governs low bias

**Claim (verbatim).** "we can conclude that the low-bias (i.e., where voltage division and heating effects can be neglected) transport properties of the device are governed by a complex interplay of Andreev processes and self-gating effects." (p.5)

**Internal evidence.** The model does not reproduce the negative regions, no self-gating term is fitted, and no symmetry analysis is made. The conclusion is drawn from the pattern depending on both biases.

**Literature.** Tikhonov and Khrapai show that with self-gating the conductance no longer maps onto CAR and ECT (C-002); that is a general possibility, not a test of this device.

**Alternatives.** Common-path nonlinearity and instrumental effects, as in E-01.

**Standard practice.** A symmetry decomposition of the matrix, as in [30] (P-22). Items: P-9, P-14.

**Strongest reading.** The low-bias nonlocal signal is linked to superconductivity (B-05) and depends on both biases, which in the framework of C-002 cannot be described without self-gating, if instrumental and ground-path effects are set aside. The paper's conclusion (p.6) speaks only of possible mechanisms, so this sentence needs a caveat.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-002
- **Would settle it:** Symmetric and antisymmetric decomposition of all four elements against the relations of [30], with electronics exchanged.
- **Summary:** Dependence on both biases argues against a bias-independent scattering picture; the specific interplay is not modelled or tested.

## Group E summary

- Verdicts: 0 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
