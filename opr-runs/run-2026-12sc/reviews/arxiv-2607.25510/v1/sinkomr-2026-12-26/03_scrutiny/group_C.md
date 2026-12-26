# Group C: Vortex-centre spectra

### C-01: Clean non-split ZBP at large tip height

**Check.** Fig. 2(a) shows one maximum at V = 0, about 1.13 against minima near 0.93 at ±0.8 mV at 0.1 nA; Fig. 5 shows it localized near the core. 'Non-split' holds only down to the resolution, which is not stated (3.5kT = 0.12 meV at 0.4 K; larger for the fitted Teff). One vortex is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a), Fig. 5
- **Summary:** Visible in the data, within an unstated energy resolution.

### C-02: ZBP turns into a dip as setpoint rises

**Check.** Fig. 2(a) shows G(0)/G(5 mV) falling from about 1.13 (0.1 nA) through 0.8 (5–8 nA) to 0.36 (50 nA), and the local maximum giving way to a minimum. This is direct data. It is one vortex and one series, tip height is inferred from setpoint, and reversibility is not shown (A-01); the claim of what was observed stands, its cause is judged in E-01.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a)
- **Summary:** The evolution is directly visible for this vortex.

### C-03: Single-channel fit captures the crossover

**Check.** Fig. 2(c) reproduces G(0) across setpoints and the change of curvature. With one free λi per spectrum and weights of 13–46 at 0 and ±0.3 mV against about 1 elsewhere (Fig. 7(a)), this agreement is partly by construction. Finite-bias misfit is large (Fig. 2(b)), which the paper states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b,c), Fig. 7(a)
- **Summary:** True for the low-bias region the fit is weighted to.

### C-04: Quantitatively captured by the two-gap analysis

**Claim (verbatim).** "quantitatively captured by our two-gap TBA analysis" (Sec. I, p. 2)

**Internal evidence.** The sentence in Sec. I is about the vortex-centre peak-to-dip flow, and the paper's "two-gap" analysis of that data is Eq. (5), Fig. 4(b). Fig. 4(b) against 4(a), read ±0.01: zero-bias values follow the data from 1.13 to about 0.56 within a few hundredths; the 50 nA minimum is 0.42 against 0.36. The asymmetric shoulder at 50 nA (1.08 near +2.3 mV) is not reproduced. The fit has one λ per spectrum and hand-built weights (Fig. 7(c)), and no residuals or uncertainties are given.

**Literature.** Not needed.

**Alternatives.** A flexible model can follow zero-bias trends without its mechanism being right; that bears on the interpretation (C-06, D-04), not on whether the flow is reproduced.

**Standard practice.** Residuals or a goodness of fit would be expected (P-7).

**Strongest reading.** The two-channel fit reproduces the vortex peak turning into a dip, at the level visible by eye. The superconducting-gap fit is much poorer and is judged under D-02.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. I, Fig. 4(a,b), Fig. 7(c)
- **Summary:** The two-channel vortex fit follows the zero-bias flow closely; no goodness of fit is given and the 50 nA shoulder is missed.

### C-05: Opposite to the flow of an isolated MZM

**Claim (verbatim).** "opposite to the protected flow of an isolated MZM" (Abstract)

**Internal evidence.** Fig. 2(a) shows normalized conductance only. G(0)/G(5 mV) falls; absolute G(0), G(5 mV) and their values against 2e²/h are not given. The fit attributes most of the zero-bias density of states to a flat background (bv = 3.75 against a peak of 1), and the normalized dip mixes its suppression with that of the peak.

**Literature.** Ref. [39] predicts that for r < 1/2 the Majorana conductance rises toward 2e²/h as the crossover scale exceeds T; at weak coupling it goes as y²T^(2r−1), still growing with coupling [C-001]. Ref. [41] predicts the MZM peak grows as the tip approaches while a trivial zero-bias state splits [C-002].

**Alternatives.** A weak MZM in parallel with a large DCB-suppressed background could leave a normalized dip. Tip-induced vortex motion or a tip-induced change of state could remove an MZM peak (A-01). The peak's contrast over its surroundings does vanish by about 8 nA, which argues against a strongly coupled MZM dominating.

**Standard practice.** Comparison with the prediction needs absolute conductance against setpoint and the separated peak component (P-16).

**Strongest reading.** The zero-bias feature does not show the growth predicted for a dominant, isolated, strongly coupled MZM.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a), Table I; C-001; C-002
- **Would settle it:** Absolute G(V) in units of 2e²/h against setpoint, with background-subtracted peak weight, on a reversible series.
- **Summary:** Holds for a dominant strongly coupled MZM; a subdominant one, or a tip-induced change, is not excluded by normalized spectra.

### C-06: Fit places junction in filter regime and supports trivial flow

**Claim (verbatim).** "This independently places the junction in the Majorana-filter regime and quantitatively supports the trivial boundary flow identified above." (Sec. V, p. 4)

**Internal evidence.** rv^s = 0.193 from the vortex fit, far below 0.5. But the fit assumes a trivial ansatz and λi forced to increase with setpoint (App. E), so it cannot test which way the flow goes. Weights emphasize the zero bias. No uncertainty on r. The intro quotes rv ≃ 0.18 (the two-channel value) for the vortex.

**Literature.** Not needed.

**Alternatives.** A competing ansatz (MZM term plus background) was not fitted, so agreement does not discriminate.

**Standard practice.** Model comparison and an r fixed from independent data are expected (P-2, P-15).

**Strongest reading.** Within the trivial model r comes out near 0.2, consistent with r < 1/2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: App. E, Table I, Fig. 7(a)
- **Would settle it:** Fit with r fixed from an independent reference and compare trivial and MZM-containing models.
- **Summary:** r < 1/2 is plausible; a fit that assumes the trivial flow cannot independently support it.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-05
- Registry changes made in this phase: none
