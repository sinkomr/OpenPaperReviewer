# Group E: Model-data comparison

### E-01: Positions of extrema

**Claim (verbatim).** "the model reproduces the positions of the observed extrema" (Abstract; III.D)

**Internal evidence.** Read from a 900 dpi crop (±0.005 meV): data extrema at ε_g>0 are 0.11 (min), 0.20 (max), 0.32 meV (min). Fig. 5e and a recomputation give 0.065, 0.16, 0.277 meV: all about 0.04-0.047 meV lower, about one data step. The offsets are about equal to the data's gate step (~0.042 meV). A common axis offset would not remove them without cost: the data change sign near -0.005 meV and the model near +0.033 meV, so shifting the model by +0.044 meV would move its crossing to about +0.08 meV. The dashed lines drawn on the data (0.074, 0.166, 0.282) mark the model positions; at 0.07 meV the data has a local maximum where the model has its minimum.

**Literature.** Not applicable.

**Alternatives.** An energy-axis offset could give a common shift; none is stated or fitted, and the zero crossing argues against one of this size.

**Standard practice.** Fit residuals and an offset parameter with uncertainty (P-28).

**Strongest reading.** The model has a min-max-min sequence with spacing like the data's, displaced by about 0.04 meV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5d, 5e
- **Would settle it:** A refit with stated offset and residuals plotted on the data.
- **Summary:** Model extrema are displaced by ~0.04 meV; marker lines do not fall on the data's extrema.

### E-02: Amplitude agreement

**Claim (verbatim).** "and their amplitudes to within a factor of about three, placing the device" (Abstract)

**Internal evidence.** Extremum values, model/data: 7.5/1.8 = 4.2, 2.1/1.2 = 1.75, 6.1/3.4 = 1.8. At the model's first position (0.065 meV) the data is -1.3 pA: ratio about 5.5. III.D and the Fig. 5 caption say 'within an order of magnitude'. Below the plotted range the recomputed model gives +14 pA at 0.010 meV, +22 pA at 0 and +43 pA at -0.049 meV, against data of about 0 to +1, +1 and +4 pA; Fig. 5e starts at 0.025 meV.

**Literature.** Not applicable.

**Alternatives.** None.

**Standard practice.** Show the model over the whole measured range (P-19).

**Strongest reading.** Over the plotted range two of the three extrema agree within a factor of two and the first only within about four; near zero detuning the model is far larger and of opposite sign at 0.03 meV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5d, 5e; III.D; Fig. 5 caption
- **Would settle it:** Overlay model and data on one axis over all ε_g.
- **Summary:** The first extremum differs by more than a factor of four and the untruncated model diverges much further near zero detuning.

### E-03: Agreement within uncertainties

**Claim (verbatim).** "the model reproduces the positions of the observed extrema, and their amplitudes to within the experimental uncertainties." (I, p. 3)

**Internal evidence.** Differences at the extrema are 5.7, 0.9 and 2.7 pA against error bars of about ±0.2 to ±0.3 pA; positions differ by about 0.04 meV, one gate step. Summed squared residuals over ε_g>0 (read points, unweighted): paper's curve about 100 pA², a flat zero line about 45 pA². The abstract says 'within a factor of about three', III.D and the Fig. 5 caption 'within an order of magnitude'. III.D also says of the extremum positions that there is 'a very good agreement within the experimental uncertainties'; no horizontal uncertainty is given (see E-01).

**Literature.** Not applicable.

**Alternatives.** None.

**Standard practice.** A goodness-of-fit statistic (P-28).

**Strongest reading.** Agreement is qualitative only.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5d, 5e; I; III.D
- **Would settle it:** Residuals with error bars.
- **Summary:** Amplitude differences are many times the error bars, contrary to the Introduction's wording.

### E-04: Fitted parameters

**Claim (verbatim).** "we use a least squares fitting approach to obtain the fit parameters to be 𝛤𝐸 = 39 GHz, 𝛾 = 5.4 MHz, and 𝑇𝐿 = 0.62 K" (III.D, p. 13)

**Internal evidence.** No uncertainties, residuals or weighting. Recomputation: changing γ from 0 to 5.4 MHz changes the curve by at most 0.07 pA over ε_g = 0.03-0.6 meV (0.5 pA at 50 MHz), below the error bars, so γ is not determined. T_L = 0.62 K sits just above the imposed lower bound 0.6 K; an unweighted refit to the read points goes to that bound, and with the bound relaxed to 0.36 K goes to T_L ≈ 0.37 K (Γ_E ≈ 66 GHz) with a much smaller residual (38 against 81 pA²). That solution puts T_L only about 20 mK above the fixed T_R, so it is not a credible alternative temperature; it shows that the trace does not determine T_L within this model. The refit is approximate (read points, unweighted).

**Literature.** Relaxation in dots depends strongly on whether the transition is spin-allowed [C-012]; the spin character of this excited state is not identified, so γ has no external check.

**Alternatives.** Other parameter sets describe the data as well or better.

**Standard practice.** Correlations and confidence intervals (P-28).

**Strongest reading.** At most an upper bound on γ could follow from a model that fitted; this one does not fit.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SM VII, Fig. 5e
- **Would settle it:** Profile likelihood for each parameter with error-weighted residuals and no T_L bound.
- **Summary:** γ is unconstrained, T_L is held by its bound, and no uncertainties are given.

### E-05: Device regime

**Claim (verbatim).** "placing the device in the regime of slow relaxation and strong excited-state coupling." (Abstract)

**Internal evidence.** The only support is the fit. It does not describe the data (E-02, E-03), γ is unconstrained and T_L bound-limited (E-04), source-only heating is assumed (D-08) and the fitted values violate the validity condition (B-03). Fit bounds for Γ_E (3-100 GHz) and γ were chosen using the theory's expectation.

**Literature.** None independent.

**Alternatives.** Rectification, drain heating, or a different level structure.

**Defence pass.** The strongest reply uses the model, not the fit: additional zeros need a fast excited level and slow relaxation (III.B-C, Figs. 3, 4), and a sign change is resolved in Fig. 5d at 60 mVpp. A scan of Eqs. S3-S6 (Γ_G = 2.93 GHz, ΔE = 226 µeV, T_R = 347 mK, Γ_E up to 2 THz, T_L = 0.37-0.8 K) supports this: a positive lobe between two negative ones occurs only for Γ_E of at least about 28 GHz (about 10 Γ_G), with γ below Γ_E, and only for T_L up to about 0.7 K. That is a statement about the model, not a placement of this device. It needs the excited-state origin (D-08, D-09) and a cool drain: with T_R of 0.5 K or more the same model gives no additional zeros, and [32] finds the drain heating with the source [C-003]. So the reply does not rescue the claim.

**Standard practice.** An independent determination of γ or Γ_E (excited-state current step) (P-14).

**Strongest reading.** If the sign change is an excited-state effect described by this model, then Γ_E is at least about 10 Γ_G and γ is below Γ_E. That rests on the sign change, not on the fitted values, and neither premise is established. The paper itself notes that a more precise model needs independent T_L and T_R (III.D).

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-04
- **Basis:** paper: III.D, SM VII, Fig. 5e
- **Would settle it:** Independent measurement of the excited-state tunnel and relaxation rates (bias-spectroscopy step heights, pulsed-gate time dependence) and a fit that passes a goodness-of-fit test.
- **Summary:** The fit cannot place the device, and the sign change does so only under unshown assumptions about origin and drain temperature.

### E-06: Orders of magnitude

**Check.** 39/2.93 = 13.3 agrees. Γ_G/γ = 2.93 GHz / 5.4 MHz = 543, which is 2.7 orders of magnitude, not at least three.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: III.D, IV
- **Would settle it:** Correct the sentence.
- **Summary:** The quoted numbers give a ratio of 540 for Γ_G, below 1000.

### E-07: Sign of the excited-state energy

**Claim (verbatim).** "𝛥𝐸 is defined as 𝐸𝐸 − 𝐸𝐺 ." (SM VI, p. 23)

**Internal evidence.** For an excited state of the N-electron dot the removal energy is E(N+1) - E*(N) = E_G - ΔE, so the second level lies below E_G. With E_E = E_G + ΔE as written, Eqs. S3-S6 give a curve with extrema of order ±400 pA near -0.2 to -0.3 meV; with E_E = E_G - ΔE they reproduce Fig. 5e (-7.2, +2.2, -6.3 pA).

**Literature.** Standard electrochemical-potential bookkeeping [C-006].

**Alternatives.** A different sign convention for ε_g would have to be stated.

**Standard practice.** Not applicable.

**Strongest reading.** The plotted curve evidently used E_E = E_G - ΔE; the text is wrong.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM VI, Fig. 5e
- **Would settle it:** Correct the definition and release the code.
- **Summary:** The written definition does not reproduce Fig. 5e; the opposite sign does.

### E-08: Fit constraint from Ref. [32]

**Claim (verbatim).** "Based on our results reported in [32] for a similar experimental setup, we constrain 𝑇𝐿 to vary over the range 0.6 – 1.0 K." (SM VII, p. 24)

**Internal evidence.** The fit also holds T_R at 347 mK, the zero-drive value.

**Literature.** [32] [C-003]: T_S at 20 and 40 mVpp ranges from about 0.45 to 1.25 K depending on Γ_eff, and T_D rises to about 0.4-1.0 K; no 60 mVpp data are shown there (interpolated to Γ_eff = 1.47 GHz, T_S is about 1.2 K and T_D about 1 K already at 40 mVpp). With a drain that warm (T_R of 0.5 K or more at T_L = 0.62 K, and likewise at T_L = 0.8-1.17 K with T_R = 0.6-0.97 K) Eqs. S3-S6 give no additional zeros for any Γ_E tried. So the 0.6-1.0 K window is not a result of [32] for this drive and Γ_eff = 1.47 GHz, and a fixed T_R is contrary to what [32] reports.

**Alternatives.** A different wiring or device could heat differently; not stated.

**Standard practice.** Fit T_R as well (P-27).

**Strongest reading.** [32] makes heating of order 1 K plausible for both leads.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-003; paper: SM VII, Fig. 5e
- **Would settle it:** Refit with T_R free, or measure both temperatures at 60 mVpp.
- **Summary:** [32] does not give the window at this drive and shows the drain heats, unlike the fixed T_R.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 3 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05
- Registry changes made in this phase: none
