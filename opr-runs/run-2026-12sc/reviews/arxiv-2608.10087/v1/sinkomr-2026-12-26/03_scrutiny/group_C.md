# Group C: Fluctuator model and sweep-rate data

### C-01: Charge-fluctuator model explains the observations

**Claim (verbatim).** "The observations can be explained by TLS coupling to electric field-polarised charge fluctuators in the defect bath." (Abstract)

**Internal evidence.** The model gives direction-dependent positions, a second crossing when a switching threshold falls between the two TLS positions, and random switching when the dwell time near the symmetry point is comparable to the relaxation time. Fig. 4b shows two discrete positions, as a two-state fluctuator requires.

**Literature.** The mechanism is established for strain tuning [C-001] and anticipated for electric-field sweeps [C-003].

**Alternatives.** A gate-line or dielectric charge lag would give continuous shifts proportional to sweep rate and common to all resonances; the data show discrete positions and unshifted neighbours. A slowly moving charge in the dielectric that is not two-state is not separated from the model for the conventional hysteresis alone.

**Standard practice.** A hold experiment (ramp to a voltage, wait, watch the switching) would test the model's time dependence directly (P-9); it is not done, and the claim as worded does not require it.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: pp. 3-4; C-001; C-003
- **Summary:** A field-polarised bistable fluctuator accounts for all three hysteresis forms; the wording claims sufficiency, not proof.

### C-02: Sharp threshold in Fig. 3b

**Claim (verbatim).** "This model predicts a sharp onset or termination of the TLS induced dip in Pe when the CF switching threshold overlaps with the TLS resonance. Such a threshold is observed in Fig. 3(b) between 24 h and 31 h" (p. 4, Fig. 3b)

**Internal evidence.** The inset of Fig. 3b shows a lower trace at a fixed voltage while the upper trace wanders, as expected if a fixed switching voltage cuts the resonance.

**Literature.** No outside source is needed.

**Alternatives.** A second, weakly field-dependent defect could give a flat line; its disappearance together with TLS-1's reconfiguration at 35 h argues against that.

**Standard practice.** A line cut showing the step width against the dip width would make the sharpness quantitative (optional).

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** The lower trace in Fig. 3b is flat and abruptly bounded, unlike the wandering upper trace; no line cut is shown.

### C-03: Sweep-rate dependence in one direction only

**Claim (verbatim).** "Sweep-rate dependence is not observed in (a), but is visible in (b), where TLS-1 appears at the lower-voltage location with higher probability for lower sweep rates." (Fig. 4 caption)

**Internal evidence.** Fig. 4c stays near 1.00 for the left position. In Fig. 4d the left-position and both-position fractions rise from 0.00-0.02 at 10 V/s to 0.24-0.36 at 0.5 V/s. The raw rasters show the same: isolated streaks at the lower position become frequent below 2 V/s. A rough row-by-row classification of the rasters for this review (Topic 2 of the methods file) finds the same trend.

**Literature.** No outside source is needed.

**Alternatives.** Drift is removed by interleaving. Detection loss at slow rates would not move dips to the other branch.

**Standard practice.** One defect in one 6 h run, about 50 sweeps per rate (inferred from the error bars). The classification rule is not given; the trend survives any reasonable rule.

**Strongest reading.** The claim as written, for TLS-1 in this run.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Interleaved rates show the up-sweep position unchanged and the down-sweep switching fraction rising as the ramp slows.

### C-04: Plotted left, right and both probabilities

**Claim (verbatim).** "the probabilities of TLS-1 appearing in the left, right, or both locations are plotted." (Fig. 4 caption, Fig. 4d)

**Internal evidence.** The marker centres in the PDF's vector drawing give, for down sweeps at 1/v = 0.1, 0.2, 0.5, 1, 1.5, 2 s/V: left 0.02, 0.02, 0.02, 0.10, 0.18, 0.24; right 0.98, 0.96, 0.94, 0.80, 0.78, 0.56; both 0.00, 0.04, 0.08, 0.14, 0.14, 0.36. The sums are 1.00, 1.02, 1.04, 1.04, 1.10, 1.16. All values are multiples of 0.02 and the error bars equal sqrt(p(1-p)/50), so N = 50. The dashed model curves sum to 1.000 at every point. In Fig. 4c (up sweeps) the sums are 1.00 to 1.02.

**Literature.** No outside source is needed.

**Alternatives.** If "left" and "right" meant any appearance, including sweeps with both, then "both" could not exceed either; at 0.5 V/s it is 0.36 against 0.24 for left. If "left" meant left only and "right" any appearance, Fig. 4d would be possible, but Fig. 4c (right 0.00, both 0.02 at several rates) would not. One rule keeps the totals possible in both panels: count the branch the CF starts in (left in c, right in d) as any appearance and the other branch as that branch only. It treats the two labels unequally, the caption does not state it, and the dashed right curve in d is the right-only probability of Eq. (1), so the right points would then be compared with the wrong curve.

**Standard practice.** Exclusive categories with stated counts, including sweeps with no detection, and the classification rule are the normal report (P-3).

**Strongest reading.** The raw maps show that switching in down sweeps becomes more frequent at slow rates; the three plotted numbers are not the three exclusive outcomes of Eq. (1), and no reading that defines left and right alike is consistent.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c,d
- **Would settle it:** The per-sweep classification table (left only, right only, both, neither) for each rate, with the detection rule and the code.
- **Summary:** The three plotted values sum to 1.16 at 0.5 V/s (and 1.10 at 0.67 V/s), so they are not the three exclusive outcomes the model describes, and no reading that treats left and right alike is consistent.

### C-05: Symmetry point near -4.6 V

**Claim (verbatim).** "We find Vsym ∼ −4.6 V" (p. 4, Eq. (1) and Fig. 4)

**Internal evidence.** The fit fixes (Vsym - Vr)/tau = 0.093 V/s from the dashed left curve (Vr the right-branch voltage). With the text's Vr = -4.7 V and tau = 5.4 s this gives Vsym = -4.2 V, and with Vr = -4.83 V read from Fig. 4b and tau = 3.3 s it gives -4.5 V.

**Literature.** No outside source is needed.

**Alternatives.** A field-dependent switching rate (barrier lowering), which the text mentions, would move the effective symmetry point.

**Standard practice.** An uncertainty and the branch voltages used would be expected (P-11).

**Strongest reading.** The model places Vsym somewhat above the right-branch resonance, of order -4.5 V, within several hundred millivolts.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (1), Fig. 4
- **Would settle it:** The fit inputs and the joint uncertainty of Vsym and tau.
- **Summary:** A symmetry point between the two branches and above them is inferred, but its value depends on unstated branch voltages and has no uncertainty.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04, C-05
- Registry changes made in this phase: none
