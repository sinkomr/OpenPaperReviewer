# Group D: Detuning ILC

### D-01: Spread in voltages and fill levels

**Check.** Fig. 3 shows flattop voltages from about 9.15 to 12.3 MV and different fill shapes. The quoted QL values give f1/2 from 31 to 50 Hz, matching the stated range. Their mean is 39.6 Hz against the stated 39.9 Hz (QL is rounded).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 3 and consistent with the QL values.

### D-02: Vector sum flat

**Check.** The dashed trace holds 10.0 MV from 15 to 35 ms, and the mean of the seven flattop values is 10.0 MV. Fig. 3 is after 100 pulses and vector-sum RF feedback was enabled at pulse 53, so unless it was off for this record the flatness is partly or mainly the RF loop's work; the sentence does not claim otherwise.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Observed as stated; not by itself evidence for the piezo ILC.

### D-03: RMSE below 10 Hz after 30 pulses

**Claim (verbatim).** "the detuning RMSE shows a decay in all cavities below 10 Hz after 30 pulses." (Fig. 4)

**Internal evidence.** C2, C3, C4, C7 and C8 fall from above 20 Hz; C3 and C2 are the last to get under 10 Hz, at about pulse 32 (C3 reads slightly above 10 Hz at pulse 31). C5 and C6 are already at about 8 to 9 Hz at pulse 0. No sample after pulse 32 exceeds 10 Hz. All of this is before the RF feedback is switched on at 53.

**Literature.** Not applicable.

**Alternatives.** The metric comes from the observer of [5], which needs calibrated, offset-free RF signals and a known bandwidth [C-004]; a bias common to the estimate and the loop would not show (P-10). Drift or a manual retune cannot explain the smooth trial-by-trial decay from pulse 0.

**Standard practice.** The RMSE time window, and a run with learning off, would normally be given (P-3, P-4). One run (P-7).

**Strongest reading.** As written, "after about 30 pulses".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 4 shows the decay; the last cavities cross at about pulse 32.

### D-04: RMSE between 3 and 6 Hz after RF feedback

**Claim (verbatim).** "After enabling vector-sum RF feedback at pulse 53, RMSEs level out between 3 and 6 Hz." (Fig. 4)

**Internal evidence.** Digitised for pulses 60 to 200, per-cavity medians are 2.7 to 4.4 Hz; single pulses run from 1.6 to 8.1 Hz; about two thirds of the recovered samples lie within 3 to 6 Hz, about a quarter below and a few percent above. C2 and C3 drop sharply at pulse 53-57 (from 6-9 Hz to about 5 Hz), so part of their final level is associated with the RF loop. A rise of all cavities around pulses 130 to 145 is not discussed.

**Literature.** Not applicable.

**Alternatives.** For the drop at 53: reduced ponderomotive coupling or steadier field under feedback, or continued learning. The data do not separate them (P-9).

**Standard practice.** A mean and spread per cavity would be quoted (P-2).

**Strongest reading.** As written, as an approximate band for the typical level.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Typical levels lie in or slightly below the quoted band.

### D-05: Tracking RMSE below 10 Hz for all seven cavities

**Claim (verbatim).** "In multi-cavity operation, detuning ILC reduced the tracking RMSE below 10 Hz for all seven cavities" (Conclusion)

**Internal evidence.** Fig. 4: every cavity is below 10 Hz from about pulse 32 to 200; five start above 20 Hz. C5 and C6 were below 10 Hz before learning, and were further reduced. The result holds before and after RF feedback is enabled.

**Literature.** Estimator: [5] [C-004].

**Alternatives.** Estimator bias (P-10); not excluded by an independent measurement, but a reduction of this size seen from the first pulses is hard to produce by bias alone.

**Standard practice.** One run, one module, 40 ms table, 10 MV, f1/2 31-50 Hz (P-7); the paper states the short learning horizon and lists longer horizons, narrower bandwidth and higher voltage as future work. No time-domain detuning traces are shown.

**Strongest reading.** As written, for this run and these settings.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 4 shows all seven below 10 Hz from about pulse 32.

### D-06: Feasibility for vector-sum RF regulation

**Claim (verbatim).** "demonstrating its feasibility for vector-sum RF regulation." (Conclusion)

**Internal evidence.** Fig. 4 shows the piezo ILC running alongside vector-sum RF feedback from pulse 53 to 200 without instability, and Fig. 3 a flat 10 MV vector sum. No RF amplitude or phase regulation error, drive power or comparison with the loop off is given.

**Literature.** [2] ran vector-sum long-pulse operation with piezo control on this test bench [C-002].

**Alternatives.** The flat vector sum may be due to the RF feedback (D-02).

**Standard practice.** Forward power with and without ILC would show the practical benefit (P-3); not needed for feasibility.

**Strongest reading.** Feasibility at 10 MV, 10 ms fill, 20 ms flattop, 1 Hz; not at the 500 ms pulses of the motivating scenario.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Stable joint operation with detuning a small fraction of the bandwidth.

## Group D summary

- Verdicts: 6 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
