# Group D scrutiny

### D-01: Ramsey falls faster than echo

**Check.** Fig. 3e: Ramsey about 67 to 7 µs, echo about 117 to 60 µs over the range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 3e.

### D-02: gain should not degrade coherence

**Check.** In Eq. (S27) the gain term does not act on the g-f coherence, and SI V.D.4 finds no dependence in simulation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the model.

### D-03: low-frequency noise affects Ramsey

**Check.** Fig. S10 shows shorter times in the four-day average than in 4-minute runs. Reviewer estimate: the g-f Stark shift is 4ggain/λ ≈ 7 MHz at 133 kHz, so a fractional power drift of order 0.4 % would give the averaged Ramsey time. Pump drift itself was not measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Slow noise is shown and pump drift is large enough to cause it, though not measured.

### D-04: noise over multiple days

**Claim (verbatim).** "low-frequency noise processes acting over multiple days degrade the measured T2gf ." (p.5)

**Internal evidence.** Fig. S10: median per-run 22.9 µs against 7.49 µs averaged. This shows noise slower than about 4 minutes. No analysis against run time separates hours from days. Within single runs T2 is still about one third of the echo time and one fifth of the g-e value.

**Literature.** Not needed.

**Alternatives.** Drift over tens of minutes would give the same result.

**Standard practice.** P-19.

**Strongest reading.** Noise slower than a run degrades the averaged value, and a loss remains within runs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S10, p.34-35
- **Would settle it:** Plot the fitted Ramsey frequency of each run against time.
- **Summary:** A timescale longer than a run is shown, not one of multiple days.

### D-05: averaged T2 likely underestimates

**Check.** Per-run fits give a median 22.9 µs (Fig. S10b). The per-run fits are noisy, and the statement is hedged.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Interleaved calibration would plausibly recover part of the loss.

### D-06: individual dephasing rates below average

**Claim (verbatim).** "almost all individual values, including the median, lie below the κfϕ obtained from the signal averaged across all 84 runs" (p.34)

**Internal evidence.** Fig. S10a: true above about 20 kHz. At 0 and 5 kHz the median (about 2 kHz) lies above the average (about 1-1.5 kHz).

**Literature.** Not needed.

**Alternatives.** Per-run fit bias at low signal to noise, which the low-gain points suggest.

**Standard practice.** P-20.

**Strongest reading.** True at the higher gain values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S10
- **Would settle it:** Fit simulated data at the per-run noise level.
- **Summary:** It fails at the lowest gain values, which suggests some bias in per-run fits.

### D-07: other quantities show no difference

**Claim (verbatim).** "repeating the same analysis procedure for relaxation times, echo coherence times, and gate fidelities yields no significant difference between the median and 84-run averaged result." (p.35)

**Internal evidence.** No values or figure are given.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** P-19.

**Strongest reading.** Nothing is shown either way.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.35
- **Would settle it:** Tabulate median and average for each quantity.
- **Summary:** Asserted without data.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
