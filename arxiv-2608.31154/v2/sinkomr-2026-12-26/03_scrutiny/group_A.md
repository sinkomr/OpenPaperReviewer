# Group A: Circuit, bias and averaging

### A-01: Parasitic terms average out under dc bias

**Claim (verbatim).** "Here we instead engineer it using a dc-voltage-biased SQUID, such that these parasitic terms average out." (Abstract, p. 1; expanded p. 2)

**Internal evidence.** The rotating-wave argument removes static first-order Kerr, cross-Kerr and inductive shifts. The K/2π ≲ 10 kHz bound at |cos(πΦ/Φ0)| = 0.036 (EJ/h ≈ 0.47 GHz) is meaningful: the static quartic term would give K/2π = EJ·φa⁴/2h = 0.47 GHz × 0.18⁴/2 ≈ 246 kHz, at least 25 times larger (review calculation). The paper's own data also show what does not average out: memory frequency shifts of several MHz versus bias (Fig. 4c), κφ/2π up to 12.1 MHz and κa/2π up to 0.82 MHz (Table S3).

**Literature.** Ref. [53] predicts that residual Kerr terms are strongly suppressed under dc bias, and treats drive by spurious impedance as a residual [C-001].

**The paper's own caveat.** The text states that spurious modes add detuning at second order (p. 3) and attributes extra loss and dephasing to the environment (p. 5). The abstract's sentence carries neither limit, so the finding stays Major.

**Alternatives.** A small measured Kerr at weak coupling could also reflect the small EJ; the static estimate above excludes that at 0.47 GHz but says nothing for 1 to 6 GHz, where no bound is given.

**Standard practice.** A demonstration would bound K (and ideally cross-Kerr) across the EJ range (P-4); cross-Kerr to the buffer is not measured.

**Strongest reading.** Static first-order self-Kerr is suppressed by at least about 25 at EJ/h ≈ 0.47 GHz. The full set of parasitic effects does not average out in this device.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c; paper: Table S3; C-001
- **Would settle it:** Kerr, detuning, dephasing and loss measured at the two-photon working point over the EJ range used for dissipation.
- **Summary:** First-order Kerr averaging is supported at one weak-coupling flux; large EJ-dependent loss, dephasing and frequency shifts remain.

### A-02: Mode frequencies pinned at bare values

**Claim (verbatim).** "At finite bias, however, this inductive detuning is one of the terms modulated at ωJ and averages to zero in the rotating frame, so the memory and buffer frequencies become flux-independent" (p. 2)

**Internal evidence.** Fig. 2a shows the buffer splitting symmetrically about a nearly fixed centre. No figure shows memory frequency against flux at finite bias. Fig. 4c shows bias-dependent memory shifts of MHz, and Sec. VIII C reports a fitted detuning Δa that grows at the strongest couplings. The sentence that follows in the paper already warns of second-order detuning.

**Alternatives.** None needed for the buffer.

**Strongest reading.** The first-order inductive shift cancels; second-order, EJ-dependent shifts remain, as the paper says.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; paper: Sec. VIII C
- **Would settle it:** A memory spectroscopy versus flux at fixed finite bias.
- **Summary:** Buffer frequency is consistent with this; no finite-bias memory flux sweep is shown and residual detunings grow with EJ.

### A-03: Buffer filter and linewidth

**Check.** Lorentzian fit of the emission-derived Re Z gives the quoted linewidth. Evidence: Fig. S6, Table S1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S6
- **Summary:** Lorentzian fit of the emission-derived Re Z gives the quoted linewidth.

### A-04: Memory leakage into buffer line

**Check.** Qbuff = 4×10⁶ at 4.04 GHz gives 1.0 kHz. Evidence: Fig. S9.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S9
- **Summary:** Qbuff = 4×10⁶ at 4.04 GHz gives 1.0 kHz.

### A-05: Voltage noise does not affect dissipation engineering

**Claim (verbatim).** "We show that proper filtering reduces it to values that do not affect multi-photon dissipation engineering." (Introduction, p. 1)

**Internal evidence.** The paper writes κφ = (∂δω/∂ωJ) σJ (p. 5), so the residual noise σJ/2π = 1.5 MHz dephases the memory. At the working point of Fig. 3 (|cos| = 0.192) Table S3 gives κφ/2π = 0.87 MHz against κ2/2π = 0.48 MHz. The conclusion proposes hardware to eliminate dephasing due to bias-voltage noise.

**Literature.** Ref. [53] requires κφ < 4|g2|²/κb and a matching bandwidth 4|g2 α|²/κb [C-001].

**Severity.** The paper itself states that the residual noise dephases the memory (p. 5) and that a better bias setup is needed to eliminate this (Conclusion). The sentence in the introduction needs that caveat; the two-photon loss was observed with the noise present (Fig. 3b-c).

**Alternatives.** The fitted κφ may include contributions other than σJ (claim D-05); either way the noise-induced part is not zero.

**Standard practice.** A noise-on/noise-off comparison is possible here: the authors report σ falling to about 300 kHz with the pulse tube off (S III C) but use it for no dynamics measurement.

**Strongest reading.** Noise of 1.5 MHz is small compared with κb, so two-photon loss can still be observed. It does affect the memory coherence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c inset; paper: Conclusion; C-001
- **Would settle it:** Two-photon rate and dephasing versus a deliberately varied voltage-noise amplitude (pulse tube on and off).
- **Summary:** The noise leaves the swap observable, but the paper's own dephasing mechanism is this noise times the bias sensitivity.

### A-06: Noise condition attributed to ref. [53]

**Claim (verbatim).** "so that bias-voltage noise should not inhibit the engineered dissipation [53]." (p. 3)

**Internal evidence.** At the working point κ2|α|²/2π = 0.48 × 4.1 ≈ 2.0 MHz, comparable with σJ/2π = 1.5 MHz, and κφ/2π = 0.87 MHz exceeds 4g2²/κb/2π = 0.57 MHz (review calculation from g2max, κb and Table S3).

**Literature.** The source states the frequency-matching bandwidth 4|g2α|²/κb and the dephasing limit κφ < 4|g2|²/κb [C-001].

**Severity.** The dissipation itself was observed with this noise present (Fig. 3b-c), and the consequence for coherence is stated on p. 5 and in the Conclusion. The criterion and its attribution need correcting; the measured result stands.

**Alternatives.** The paper's σJ ≪ κb condition may be what is needed only for adiabatic elimination; it does not address dephasing.

**Standard practice.** Compare the noise with the rate that the noise competes with.

**Strongest reading.** σJ ≪ κb does not stop the buffer from absorbing; it is not the condition the cited work gives for useful stabilization.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; paper: Table S3
- **Would settle it:** Evaluate ref. [53]'s two conditions at the measured working point and state the margin.
- **Summary:** Ref. [53] sets the noise tolerance by κ2 (bandwidth 4|g2α|²/κb; κφ < 4|g2|²/κb), not by κb.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
