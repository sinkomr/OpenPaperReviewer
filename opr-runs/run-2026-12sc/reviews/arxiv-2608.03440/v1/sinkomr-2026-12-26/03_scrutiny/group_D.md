# Group D scrutiny

### D-01: Simulations reproduce the observation

**Claim (verbatim).** "numerical simulations based on this model reproduce the observed stabilization of the nonlinear cavity" (Sec. V; SM Sec. XII)

**Internal evidence.** Fig. 12 uses signal detuning 24.5 MHz from the pump (6.668 GHz), where d omega_s/d omega_c is nearly zero. The locked data lie 50-58 MHz below the pump. From Eq. 3 with Delta = -68 MHz: detuning 50.5 and 57.5 MHz give K n = -82.3 and -85.5 MHz and |d omega_s/d omega_c| = 0.096 and 0.102 (kappa = 7.6 MHz; 0.064 and 0.078 for 15 MHz). This is independent of K_c. Mapping the measured unlocked series through omega_s(omega_c) gives a predicted locked standard deviation of about 2.2 MHz, against 0.30 MHz measured.

**Literature.** Eqs. 2-3 are standard [C-001].

**Alternatives.** The bare-cavity noise during the locked record may have been smaller than in Fig. 3a; the pump frequency or detuning may differ from stated; the model may miss something. No quantitative comparison is made in the paper.

**Standard practice.** P-24 not met.

**Strongest reading.** The model produces strong quasi-static suppression qualitatively, very strong near one operating point; quantitative reproduction of the data is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. 3b, Fig. 12c
- **Would settle it:** Simulate at the measured pump power and frequency and compare predicted and measured residual noise, or measure suppression against pump power.
- **Summary:** The simulation shows suppression, but at 6.668 GHz, not the measured 6.634-6.642 GHz, where the same model predicts only about 10-fold.

### D-02: Feedback bandwidth about kappa

**Check.** Linearizing Eq. 10 at the simulated point with kappa = 7.6 MHz gives |T| = 0.048, 0.45 and 7.7 at omega_m/kappa = 0.16, 1 and 4, matching Fig. 12e. This holds within the model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 12e
- **Summary:** A linearized calculation reproduces the roll-off.

### D-03: Fast modulations are amplified

**Claim (verbatim).** "modulations of the cavity resonance frequency at rates exceeding the cavity linewidth are predicted to be amplified by the Kerr locking process" (Sec. V, p.4)

**Internal evidence.** Fig. 12e is T from Eq. 9 evaluated with n(t) and Delta(t). Above omega_m about kappa the photon number cannot follow, and T tends to 3.1, which equals the static derivative of Eq. 9 with respect to Delta at fixed n. A pole frequency of the linearized system is not defined for parameters changing faster than its decay.

**Literature.** None needed.

**Alternatives.** The physical response to fast modulation is sidebands on the scattered probe, which need a time-dependent scattering calculation.

**Standard practice.** No probe response or measurement is given.

**Strongest reading.** The feedback stops acting above about kappa; whether signals there are amplified is not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM Sec. XII, Eqs. 9, 12
- **Would settle it:** Compute the probe scattering with modulation, or modulate the flux at varying rates and measure.
- **Summary:** The amplification comes from evaluating a steady-state eigenfrequency with instantaneous values.

### D-04: Sensitivity preserved outside the bandwidth

**Claim (verbatim).** "suppressing low-frequency cavity noise while preserving sensitivity to signals outside the locking bandwidth." (Abstract; Sec. V)

**Internal evidence.** All measurements are of slow noise (samples every 213 ms). The high-frequency side rests on Fig. 12e, whose values above kappa are questioned under D-03.

**Literature.** None needed.

**Alternatives.** The pump also changes the mode (gain, line shape), which can change readout sensitivity.

**Standard practice.** A modulation-transfer measurement is what would show it (P-10).

**Strongest reading.** Within the linearized model the feedback does not act on modulations much faster than kappa/2pi (MHz scale), so such signals are not cancelled; this is predicted, not demonstrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 12e
- **Would settle it:** Apply a calibrated flux or mechanical tone above and below the bandwidth and measure its sideband with and without the lock.
- **Summary:** No signal outside the bandwidth was measured; only a model roll-off of the feedback is shown.

### D-05: Broad benefit

**Check.** The statement is modal. Passive pump self-locking has an optical analogue [C-003], which supports the plausibility of transfer.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. V; C-003
- **Summary:** A hedged outlook consistent with the mechanism.

### D-06: Passive stabilization without active feedback

**Check.** Fig. 6 and Sec. VII show a fixed microwave generator; no loop is present.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III; Fig. 6
- **Summary:** The set-up uses a fixed-frequency pump and no control loop.

### D-07: Red point corresponds to panels a-d

**Check.** Panel d amplitude 0.0065 MHz over panel a amplitude 1.1 MHz is 0.006; the red point is at 0.04. A 41 us period is omega_m/kappa = 0.003 for kappa/2pi = 7.6 MHz, not 0.16. Either the time axis or the marked point is wrong.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 12a-e
- **Would settle it:** Correct the time axis or marker.
- **Summary:** Panels a-d give T of about 0.006 at a 41 us period, not 0.04 at omega_m/kappa = 0.16.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
