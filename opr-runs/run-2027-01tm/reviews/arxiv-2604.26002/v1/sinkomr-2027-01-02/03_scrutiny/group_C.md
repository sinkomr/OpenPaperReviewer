# Group C: Noise data, defect #A

### C-01: Calibration: F* = 1 outside the gap

**Claim (verbatim).** "The effective Fano factor extracted from our fit is F∗ = 1 outside the gap, consistent with elastic quasi-particle tunnelling with a Poissonian statistics" (p. 2)

**Internal evidence.** Fig. 2c,f and Fig. 3g–i approach 1 at large bias. Read values: 0.97 from −4.3 to −2.5 mV (Fig. 2c), 1.03–1.07 near −2 mV (Fig. 3i). The clean-region reference data are in the Supplement.

**Literature.** [45] reports F = 1 to a few percent outside the gap with the same circuit design [C-005]. [52] studies quasiparticle charge in nanowire SIS junctions and finds a dip to about 0.6 near 2Δ [C-008]; it is a loose support for Poissonian tunnelling well outside the gap.

**Alternatives.** Agreement at large bias tests mainly the gain, where the noise is large and junction behaviour smooth; it does not test the model where the dynamical resistance changes fast.

**Standard practice.** P-4, P-13: see C-03.

**Strongest reading.** Outside the gap F* is 1 within a few percent at the defects shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2c,f, 3g–i; C-005
- **Summary:** Holds to a few percent on the plotted data.

### C-02: Bias of ±0.5 mV probes the zero-bias peak

**Check.** Fig. 2a: conductance is near zero between the peak and about 1 mV, so the current at ±0.5 mV flows through the peak. From the peak height 1.45 µS and T = 0.5 K a thermally broadened resonance has linewidth Γ ≈ 1 µeV (G = (2e²/h)·πΓ/4kT), far below 500 µeV, so the large-bias limit applies. Reviewer's estimate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the gapped conductance.

### C-03: F* = 1 curve fails inside the gap

**Claim (verbatim).** "Clearly, a fit assuming F∗ = 1, which is expected for a true Majorana due to a perfect Andreev process, fails to describe the measured noise inside the gap (Fig. 2b)" (p. 3; Fig. 2b)

**Internal evidence.** Fig. 2b inset (10⁻⁶ V², reading ±2): near +0.7 mV data 233, curve 225 (data above by 8); near −0.7 mV data 230, curve 232 (below by 2 to 3); within 0.1 mV of zero the data lie 6 to 14 below (minima 178 and 184). At 0 mV the current vanishes, so F* cannot account for that difference: only thermal noise and the circuit model enter. The misfit there is as large as the positive-side excess and several times the negative-side deficit. The text does not mention it. Position #2 (Fig. 2e) agrees at 0 mV within about 2.

**Literature.** [45] states that for low junction resistance a transimpedance correction using the dynamical resistance is needed [C-005]; at position #1 the dynamical resistance drops to about 0.7 MΩ at 0 mV, against tens of MΩ in the gap.

**Alternatives.** A circuit or dynamical-resistance model error; broadening of dI/dV by the lock-in modulation; a current or conductance offset. None is tested in the main text. The excess on the positive side is flat over 0.2–1 mV, where the dynamical resistance is large and the correction small, which argues against the 0 mV misfit carrying over directly.

**Standard practice.** P-12: a model used to claim few-percent departures should reproduce the zero-current point, or the difference should be explained. P-6: the model is not given.

**Strongest reading.** On the positive side the measured noise exceeds the F* = 1 curve, which is enough for the curve to fail inside the gap (p. 3 itself calls the negative-side deviation relatively small; position #2, Fig. 2e, agrees at 0 mV and shows the positive excess). The negative-side deficit is not resolved against the model's own misfit, and the 0 mV residual needs an explanation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b inset; C-005
- **Would settle it:** The noise model written out, fitted with its uncertainty band, and shown to reproduce the 0 mV point.
- **Summary:** Positive-side excess is visible; negative side is within the model misfit seen at 0 mV.

### C-04: Sizes of enhancement and reduction

**Claim (verbatim).** "at +0.5 mV the noise is significantly enhanced (F∗ > 1), by approximately ∼ 40%, whereas, at −0.5 mV, the noise is slightly reduced (F∗ < 1) by roughly ∼ 10%" (p. 3; Fig. 2c)

**Internal evidence.** Fig. 2c read at 900 dpi: near +0.5 mV F* = 1.31 ± 0.05 (scatter between points), error bars about ±0.15; near −0.5 mV F* = 0.95 ± 0.03, error bars about ±0.1. So about 30% and 5%, not 40% and 10%. Values of 1.48 occur near +0.8 mV.

**Literature.** Not applicable.

**Alternatives.** Correlated calibration error would not average down across neighbouring points.

**Standard practice.** P-2: the error bars are not defined.

**Strongest reading.** At +0.5 mV F* is near 1.3; at −0.5 mV it is consistent with 1 point by point, with neighbouring points lying mostly below 1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Would settle it:** Tabulated F*(±0.5 mV) with uncertainties.
- **Summary:** Quoted percentages are larger than the plotted values at the stated voltages.

### C-05: Current-dependent measurements

**Claim (verbatim).** "Current dependent measurements at fixed voltage … confirm the robustness of our findings and rule out spurious sources of noise" (p. 3)

**Internal evidence.** Referred to Supplement Sec. VI only.

**Literature.** Not applicable.

**Alternatives.** Cannot be assessed.

**Standard practice.** P-5: a noise-against-current slope at fixed voltage would be a useful independent check.

**Strongest reading.** None from the material available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3
- **Would settle it:** The Supplement.
- **Summary:** The data are not in the material reviewed.

### C-06: Position #2 behaves the same way

**Claim (verbatim).** "The results (Fig. 2d-f) for the split peak are near-identical: outside the gap, F∗ = 1, while inside the gap at the two YSR peaks, the noise is either enhanced (F∗ > 1) or reduced (F∗ < 1), depending on the bias polarity" (p. 3; Fig. 2d–f)

**Internal evidence.** Fig. 2f: positive side 1.3–1.8, above 1 beyond the error bars for most points; negative side 0.8–1.05 with error bars ±0.2–0.4, so single points are consistent with 1. Fig. 2e inset shows the data below the curve on the negative side by a few units and above by about 5 on the positive side.

**Literature.** Same mechanism as [48] [C-002].

**Alternatives.** As for C-03; at this position the 0 mV point agrees with the curve.

**Standard practice.** P-2, P-11.

**Strongest reading.** Enhancement on the positive side at position #2; a weak, marginal reduction on the negative side.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d–f
- **Would settle it:** Averaged F* over the plateau with its systematic uncertainty.
- **Summary:** Enhancement is clear; reduction is marginal.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
