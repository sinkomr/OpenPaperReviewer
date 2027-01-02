# Phase 3: Group A, Symmetry, device and transport

### A-01: Symmetry requirement for M_c

**Check.** Recomputed: E_a E_a is even under Ma, Mb, C2a and C2b, while the axial component M_c is odd under each, so any one of them forbids α_caa.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 1
- **Summary:** Each of Ma, Mb, C2a and C2b reverses M_c while leaving E_a E_a unchanged.

### A-02: Only Ma in ideal multilayer WTe2

**Check.** C-007 states that the only crystalline symmetry of bilayer Td-WTe2 is the mirror Ma; C-001 uses the same symmetry for few-layer devices.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-007; paper: Fig. 2a
- **Summary:** Agrees with the Ma et al. description of few-layer Td-WTe2.

### A-03: Ma typically broken in devices

**Claim (verbatim).** "in realistic devices, this residual symmetry is typically weakly broken due to interface and strain effects" (p. 1)

**Internal evidence.** Asserted by citation. The paper then tests it (A-07, A-08).

**Literature.** [58] reports substrate interference and biaxial strain in MoSe2 second-harmonic generation [C-009]; [60] reports piezoresponse of suspended Bi2O2Se [C-010]; [61] reports interface-induced loss of rotational symmetry in MoS2/black phosphorus [C-011]; [59], on WTe2 devices, analyses them with Ma intact [C-003]. None of what was read shows that Ma is typically broken in WTe2.

**Alternatives.** Not applicable.

**Standard practice.** Device-specific evidence is needed; general symmetry lowering by an interface in other materials is not it.

**Strongest reading.** Interfaces and strain can lower symmetry in layered materials.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-009; C-010; C-011
- **Would settle it:** Angle-resolved nonlinear Hall or polarized SHG data on this device showing the loss of Ma.
- **Summary:** Cited works do not show that mirror Ma is typically broken in WTe2.

### A-04: Ma forbids b-axis nonlinear Hall response

**Check.** J_a is odd and E_b E_b even under Ma. C-001 observes the response vanishing for current along the mirror line (b).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001; paper: p. 2
- **Summary:** With mirror normal a, J_a cannot be driven by E_b E_b.

### A-05: Crystal axis identification

**Check.** Fig. 2c shows a two-fold 212 cm⁻¹ pattern. Fig. 2d gives lower resistance along a (about 82 Ω against 110 Ω), consistent with WTe2. The Raman selection-rule assignment itself is in the unavailable SM.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b-d
- **Summary:** Two-fold Raman pattern shown; lower a-axis resistance is consistent with the assignment.

### A-06: Ohmic contacts

**Check.** Both traces are straight to about 450 µA. The optical runs extend to 1000 µA and beyond, outside the range shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Summary:** Both I–V traces are linear to about 450 µA.

### A-07: Nonlinear Hall signals in both directions

**Claim (verbatim).** "Clear signals of the nonlinear Hall effect were observed in both directions" (p. 2, Fig. 2e)

**Internal evidence.** The a-axis points follow a quadratic to about 95 nV at 40 mV. The b-axis points scatter from about −20 to +25 nV around a fit reaching about 27 nV; below 15 mV they straddle zero, and above about 23 mV all are positive (about 10–25 nV).

**Literature.** C-001 finds the response vanishes for current along the mirror line in few-layer WTe2.

**Alternatives.** Noise and offsets; see A-08 for misalignment.

**Standard practice.** Error bars, reversed-current and swapped-probe checks (P-3) are not shown.

**Strongest reading.** A clear a-axis signal and a weak, noisy but visible signal along b.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2e
- **Would settle it:** Repeated b-axis sweeps with error bars and sign reversal on swapping contacts.
- **Summary:** Clear along a; weak and noisy along b, visible only at the higher voltages.

### A-08: b-axis signal as evidence of Ma breaking

**Claim (verbatim).** "its presence serves as robust evidence for mirror symmetry (Ma ) breaking" (p. 2)

**Internal evidence.** One weak b-axis trace (A-07), 0.28 of the a-axis fit. The authors can reply that it is positive at high drive and too large for a slight misalignment.

**Literature.** C-001 models the angular dependence of few-layer WTe2: any current component perpendicular to the mirror line produces a response, and it vanishes only for exactly parallel current. It needed a 16-contact disc to establish this.

**Alternatives.** (i) Current not exactly along b, mixing in the a-axis response; the flake appears unetched (Fig. 3b), so the current path is not well defined. How large an angle is needed depends on unknown tensor coefficients (C-001, angular formula); for comparable coefficients it would be about 15° (this review's estimate), so misalignment alone may not suffice. (ii) Transverse probes offset, picking up longitudinal second harmonic. (iii) Noise. Nothing in the main text excludes any of them.

**Standard practice.** Angle dependence or at least an alignment uncertainty (P-24).

**Strongest reading.** A small transverse second-harmonic voltage is probably present along b; it does not by itself show that Ma is broken.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e; C-001
- **Would settle it:** Angular dependence of the nonlinear Hall voltage on a disc device: a finite response for current exactly along the mirror line.
- **Summary:** A weak b-axis signal is present, but leakage from the a-axis response through current path or probe geometry is not excluded.

## Group A summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-08
- Registry changes made in this phase: none
