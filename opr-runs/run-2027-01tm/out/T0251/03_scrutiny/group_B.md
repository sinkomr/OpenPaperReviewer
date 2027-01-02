# Phase 3: Group B, The hidden state

### B-01: Intrinsic Berry-dipole origin confirmed

**Claim (verbatim).** "We further confirm the intrinsic origin of V2ω baa and its connection to the Berry curvature dipole through a series of systematic experimental validations" (p. 4)

**Internal evidence.** ED Fig. 1 shows small longitudinal response, agreement of two probe pairs, an angular dependence compatible with Ma, and σ2ω against σaa. No current, frequency or thermal test is shown, and none of the tests is shown at nh, the density the memory is read at.

**Literature.** A standard demonstration shows V⊥ quadratic in V∥, reversal with current direction and scaling with σ² [C-006]. The symmetry problem of A-02 applies [C-001].

**Alternatives.** Contact rectification, thermoelectric voltages and skew or side-jump scattering can give second-harmonic transverse signals. The angle dependence argues against some; the SI may address others but was not available.

**Standard practice.** P-14 and P-15 are needed for a claim of intrinsic origin; P-14 in particular at nh. (P-13, P-14, P-15)

**Strongest reading.** A reproducible second-harmonic transverse signal with mirror-compatible angle dependence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 1g; Methods p. 19; C-001; C-006
- **Would settle it:** I–V, frequency and current-reversal data at nh in the ON state, and a scaling analysis with an inversion-breaking mechanism identified.
- **Summary:** The validations shown are two probe pairs, angle dependence and scaling; the scaling at ne fails and inversion breaking is not addressed.

### B-02: Methods criteria confirm Berry curvature origin

**Claim (verbatim).** "These criteria have been systematically examined in our measurements, as shown in Extended Data Fig. 1, confirming the Berry curvature origin of the observed responses." (p. 19; ED Figs. 1d,g)

**Internal evidence.** The criteria include quadratic I–V and σ2ω ∝ σaa. ED Fig. 1g, read at 400 dpi: σ2ω ≈ −1040 nm·mA/V² at σaa = 203 µS and ≈ −50 at 286 µS. A straight line through these has slope ≈ 12 and reaches σ2ω ≈ −3500 at σaa = 0, not zero. ED Fig. 1d (near n = 0) is close to proportional. ED Fig. 1 has no I–V panel.

**Literature.** The usual scaling has σ2ω = ησ + ξσ³ with no constant term [C-006].

**Alternatives.** What changes σaa is not stated. The range matches Rxx at ne between 50 and 100 K (ED Fig. 2d), where V2ω at ne also collapses (ED Fig. 2c), so the gap or order, not τ, is probably changing. A large σ³ term cancelling η could fit a narrow range but would then be an extrinsic contribution as large as the intrinsic one.

**Standard practice.** P-15: scaling must be taken where only τ changes. (P-14, P-15, P-9)

**Strongest reading.** Near n = 0 the scaling is compatible with a τ-linear term. At ne the relation is linear, as the ED Fig. 1 caption says, but offset; if the gap or order changes along the sweep, it neither confirms nor refutes a dipole origin.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: ED Fig. 1g; Methods p. 19
- **Would settle it:** State the variable behind ED Fig. 1g and fit σ2ω = ησ + ξσ³ over a range where the gap does not change; add the I–V panels.
- **Summary:** At ne, ED Fig. 1g is linear but far from proportional, so it does not test the stated criterion, and ED Fig. 1 has no quadratic I–V plot.

### B-03: New feature at nh with onset near 76 K

**Claim (verbatim).** "This nh feature emerges only at low temperatures, with an onset around 76 K" (p. 4; Figs. 2e,f)

**Internal evidence.** Fig. 2f: V2ω at nh steps from −24 to −10 µV (±1) at 76.5 K; Fig. 2c shows a simultaneous Rxx step of a few Ω. ED Fig. 3d shows a step at the same temperature in Device 2 and a small one in Device 3.

**Literature.** No outside source needed.

**Alternatives.** A thermal or wiring event would not be expected to recur at one temperature in separate devices.

**Standard practice.** The onset is a warm-up temperature; on the cooling-side trace of ED Fig. 2a the signal appears at about 62 K under a different protocol. Device 4 shows no identifiable step (see B-06). The OFF baseline also differs (about +5 µV in the cool-down trace, −8 µV above 76 K on warm-up), unexplained and comparable to the step; note only. (P-11)

**Strongest reading.** The claim as written, for the programmed ON state warming.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2c,f; ED Figs. 2a,b, 3d
- **Summary:** A sharp step at 76.5 K appears in V2ω and Rxx at nh on warming, and in Devices 2 and 3.

### B-04: Hidden state is an ordered phase

**Claim (verbatim).** "indicating the formation of an ordered phase, which we refer to as the hidden state" (p. 4)

**Internal evidence.** Step at TX, history dependence (Fig. 3) and differing Raman spectra (Figs. 5c,e).

**Literature.** None needed.

**Alternatives.** Gate-charge trapping is argued against by identical Rxx(n) in the two states (ED Figs. 5c,f).

**Standard practice.** Structural confirmation would be needed to say what the order is (D-01).

**Strongest reading.** A distinct metastable state forms; its nature is a separate claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; Fig. 3; Figs. 5c,e
- **Summary:** An abrupt, history-dependent step at a fixed temperature in linear and nonlinear transport is good evidence for a transition into a distinct state.

### B-05: Nonlinear signal is the more sensitive detector

**Check.** From Fig. 2f, (24 − 10)/(24 + 10) ≈ 43%, and from Fig. 2c a step of 3–5 Ω on 1.8 kΩ, 0.1–0.3%; the ratio is above 100. The paper does not define "normalized difference"; stating it would help.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2c,f
- **Summary:** Reading the steps gives a ratio of a few hundred, matching the quoted 45% against 0.13%.

### B-06: Reproduced across several devices

**Claim (verbatim).** "although V2ω baa nh is reliably reproduced across several devices, its behavior below 40 K is not entirely consistent" (p. 4; ED Fig. 3)

**Internal evidence.** ED Fig. 3d: Devices 2 and 3 step at about 76 K (Device 3 weakly). ED Fig. 3b: Device 4 jumps between about +100 and −550 µV point to point, with excursions above 60 K as large as the low-temperature signal.

**Literature.** None needed.

**Alternatives.** Device 4 scatter could hide a step.

**Standard practice.** Number of devices made, measured and showing the effect is not stated (P-11). (P-11, P-12)

**Strongest reading.** The feature is reproduced in three devices and memory in two.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: ED Figs. 3b,d, 4g
- **Would settle it:** A table of all devices measured with TX, nh, ne and whether hysteresis was seen.
- **Summary:** Devices 1–3 show the 76 K step; Device 4 scatters by hundreds of µV with no identifiable step; hysteresis is shown for Devices 1 and 2 only.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
