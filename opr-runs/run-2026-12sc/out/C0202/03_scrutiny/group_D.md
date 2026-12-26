# Phase 3: Group D, Dephasing and protection

### D-01: Swap coherence exceeds flux-limited T2*

**Claim (verbatim).** "The swap coherence times exceed the qubit T2∗ limited by flux noise" (Abstract)

**Internal evidence.** Fig. 4(b) compares Γv = Γosc − Γrelax with a predicted 1/T2*. The swap coherence time is 1/Γosc = 1/(Γv + Γrelax), which is shorter than 1/Γv. Digitising Figs. 4(a) and S3, with 1/T2* = (∂ω01/∂Φ)/(2π × 5 GHz/Φ0) µs⁻¹, Γosc exceeds 1/T2* for about 10–16 of 69 matched chevrons (median Γosc·T2* ≈ 0.4). At the paper's longest anchor, 2 µs, the count rises to about 26 of 69, still a minority; the median would reach 1 for T2* near 2.4 µs. The same digitisation reproduces the paper's medians (Γv 0.18, 1/T2* 0.74 µs⁻¹) and √AΦ (32 µΦ0).

**Literature.** No outside source bears on it.

**Alternatives.** The authors could reply that S3 brackets the anchor (0.5, 1, 2 µs) and that Tosc exceeds the predicted T2* for most chevrons at all three; that holds in the digitisation. The bracket is still centred on a measurement that is not shown, so a real T2* longer than 2 µs at these qubits is not excluded; see D-02.

**Standard practice.** T2* measured on each qubit at the operating frequencies (P-10).

**Strongest reading.** For most chevrons, though not all, the fitted Tosc is longer than the T2* predicted from a 1 µs anchor.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); S3; Fig. S3
- **Would settle it:** Ramsey T2* at each chevron frequency, plotted against Tosc.
- **Summary:** T2* is predicted from one anchor, not measured, and the plotted rate is the excess Γv, not 1/Tosc.

### D-02: Dressed gap protects against 1/f noise

**Claim (verbatim).** "indicating that the dressed gap protects them from low-frequency 1/f noise" (Abstract)

**Internal evidence.** Γv falls below the predicted linear-coupling rate for 77 of 88; Γosc rises off resonance in two chevrons (Fig. S1). The paper's own ratio medians are 1.75, 3.5, 7.0 for anchors 2, 1, 0.5 µs, so a true T2* near 3.5 µs would put the median ratio at 1. At the nominal anchor the quadratic model falls short of Γv by about an order of magnitude (implied √AΦ 33 against 8.2 µΦ0), so what sets Γv is open.

**Literature.** Linear coupling vanishing at the gap minimum is established [C-008, C-009].

**Alternatives.** Long T2* at these bias points, or TLS-side noise, would change the reading. In Fig. S1(a) the off-resonance data at −0.2 to +0.3 MHz lie below the Ramsey-based curve by factors of up to about three.

**Standard practice.** Measured T2*, and Γosc against detuning for more than two chevrons (P-3, P-10).

**Strongest reading.** Protection is expected from the avoided crossing and is consistent with the data; its size relative to these qubits' actual T2* is not measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); Figs. S1, S4; C-008; C-009
- **Would settle it:** Ramsey T2* on the same qubits and biases, and detuning dependence of Γosc across the sample.
- **Summary:** The mechanism is sound theory, but the quantitative test depends on an unshown T2* calibration.

### D-03: Anchor from independent Ramsey measurements

**Claim (verbatim).** "We anchored the noise amplitude to the T2∗ ≈ 1 µs measured in independent Ramsey experiments at ∂f01 /∂Φ ≈ 5 GHz/Φ0" (p. 4; S3)

**Internal evidence.** One number with 'approximately', no qubit, device, date or uncertainty. S3 says T2* is not measured at every chevron and uses anchors 2, 1, 0.5 µs.

**Literature.** No outside source can supply it.

**Alternatives.** T2* may differ between the four device groups, as flux noise depends on geometry.

**Standard practice.** A table of measured T2* with flux susceptibility per qubit (P-10).

**Strongest reading.** A value of order 1 µs is asserted.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4; S3
- **Would settle it:** The Ramsey measurements behind the anchor, per qubit.
- **Summary:** The Ramsey data, qubits and spread are not given anywhere in the paper.

### D-04: 77 of 88 below the linear-coupling rate

**Check.** 86 of 88 points digitised: medians 0.18 and 0.72 µs⁻¹; 9 lie clearly above the line by the marker-centre count against 11 implied. Agrees within overlap. The 1/T2* values are predictions (D-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(b)
- **Summary:** Digitised medians and count agree within overlap.

### D-05: Quadratic coupling accounts for half

**Claim (verbatim).** "simulations of the residual quadratic coupling account for the measured Γv on about half of the cases, with the amplitude anchored instead to T2∗ = 0.5 µs" (p. 4; S3)

**Internal evidence.** S3 gives column medians of 1.45, 1.09, 0.57, 0.31 for the 1/e-time estimate at the 0.5 µs anchor, and calls it 'an upper bound on the prediction'. From the CDFs, about 40–50% of chevrons reach a ratio of 1. At the 1 µs anchor far fewer do, and the long-time slope (S6) gives less.

**Literature.** Eq. S6 agrees with a direct long-time integration of quadratic 1/f coupling [C-009].

**Alternatives.** Markovian transitions and TLS-local noise can supply the remainder, as the paper says.

**Standard practice.** Monte Carlo of the untruncated phase, which S3 names as future work.

**Strongest reading.** Even as an upper bound at doubled amplitude, qubit quadratic coupling reaches the measured Γv in at most about half the cases.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: S3; Fig. S4(b)
- **Would settle it:** Stating 'at most' and the nominal-anchor fraction in the main text.
- **Summary:** 'About half' holds only for an estimate S3 calls an upper bound, at twice the nominal amplitude.

### D-06: Residual dephasing scales as 1/2g

**Check.** Integrating (1/2)∫₀^∞ df ln(1 + (a/f)²) with a = (∂ω/∂Φ)²AΦ/(2g) gives πa/2, which equals eq. S6. It is a prediction for the qubit-noise part; the data are not shown to follow a 1/2g law.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: eq. S6; C-009
- **Summary:** Direct integration of the quadratic 1/f term reproduces eq. S6.

### D-07: Implied flux noise is high

**Check.** Recomputed from digitised Fig. S3: 32 µΦ0 (69 points). The paper reads it as an upper bound.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S3
- **Summary:** Digitisation gives a median of 32 µΦ0.

### D-08: Off-resonance rise toward pure dephasing

**Check.** Γosc rises outward in both panels of Fig. S1, clearly in (b). In (a) the rise is one-sided until ±0.4 MHz. No Γϕ for qubit or TLS is measured; the curve uses a predicted 1/T2*.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S1
- **Would settle it:** Measured Γϕ and more chevrons.
- **Summary:** A rise is seen in two chevrons with large errors; Γϕ is not measured.

### D-09: Alternative to symmetry-point explanation

**Check.** [12] says its coherent defects were probably near symmetry points [C-001]; [36] finds TLSs free of pure dephasing there [C-007]. The paper does not measure TLS asymmetry, so the two explanations are not discriminated; they can both operate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; C-007
- **Summary:** The cited reports say this, and the text offers an alternative without claiming to exclude it.

## Group D summary

- Verdicts: 4 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
