# Group D: Position reconstruction

### D-01: event-by-event reconstruction and fiducial volumes

**Claim (verbatim).** "position information encoded in pulse shapes and amplitudes can be extracted from reconstructed quantities to enable event-by-event position reconstruction and fiducial volume definition." (Abstract)

**Internal evidence.** The inner/outer amplitude ratio varies with radius (Figs. 2, 5) and a network separates inner from outer illumination with AUC 0.91-0.95 (Fig. 6). Fig. 18 shows the predicted radius near 1.5-2 mm for true radius below 1 mm and saturating near 4.3-5 mm beyond 4.5 mm; the authors say in App. C that it is better read as an inner/outer estimator. Only radius is reconstructed, not x, y or depth, and pulse shapes beyond amplitude, delay and baseline are not used.

**Alternatives.** The baseline input can carry drift, which in ordered scans is tied to position (P-16). The split in Table III is by event; whether pixels or runs are shared between training and test is not stated.

**Standard practice.** Hold out whole pixels and a separate run; report the AUC without the baseline input.

**Strongest reading.** Event-level coarse radial (inner versus outer) classification, usable to define lateral fiducial cuts.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 6, 18; App. C
- **Would settle it:** Radial residuals on held-out pixels from a separate run, without the baseline input.
- **Summary:** The data support a coarse inner/outer radial classifier, not general event-by-event position reconstruction.

### D-02: Diff vs Sum is the best analytic cut

**Check.** In Fig. 19 the Diff vs Sum and Inner vs Outer curves coincide at 100 V and at tight cuts at 0 V; they differ only for permissive 0 V cuts, as App. D says. "Best" holds there only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 19, App. D
- **Would settle it:** Uncertainties on the curves.
- **Summary:** It is better only for permissive 0 V cuts.

### D-03: best reconstruction near the channel boundary

**Check.** Fig. 18 follows the unit line between about 2 and 4 mm and departs at both ends.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown directly in Fig. 18.

### D-04: interpolation to 90 V

**Check.** The held-out 90 V AUC of 0.924 lies within the training-voltage range 0.914-0.948 (Fig. 6). The 90 V event count and date are not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The unseen voltage performs like the training ones.

### D-05: 100 V degradation from noise and baseline shift

**Claim (verbatim).** "The somewhat degraded performance at 100 V is consistent with the higher noise level and observed baseline shifts in that dataset." (VI.B)

**Internal evidence.** AUC 0.914 against 0.946-0.948. A voltage drift is shown (Fig. 10); no noise comparison between the voltage data sets is given, and no test restricted to the stable period.

**Alternatives.** Trapping and impact ionisation at higher field also smear amplitudes.

**Standard practice.** Evaluate the pre-shift subset alone (P-5).

**Strongest reading.** A plausible cause.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 6, 10
- **Would settle it:** AUC for the 100 V data before the shift only.
- **Summary:** The proposed cause is not tested.

### D-06: time-delay cut limited by timing resolution

**Claim (verbatim).** "The time-delay-based cut exhibits the poorest overall performance, a consequence of the limited timing resolution of the data acquisition system (1.6 µs)." (App. D)

**Internal evidence.** At 0 V the dt curve lies well below the random line on both panels (Fig. 19). Coarse timing alone drives a cut toward random, not below it; a classifier systematically worse than random carries information with the selection inverted, for instance the sign or direction of the Table I inequality.

**Alternatives.** Sign or ordering error in the cut at 0 V; the 0 V delay map (Fig. 15) does show position structure.

**Standard practice.** Check the reversed cut.

**Strongest reading.** Timing limits this cut at HV; at 0 V something else is also wrong.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I, Figs. 15, 19
- **Would settle it:** The 0 V curves with the inequality reversed.
- **Summary:** Resolution alone cannot put a cut below random.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
