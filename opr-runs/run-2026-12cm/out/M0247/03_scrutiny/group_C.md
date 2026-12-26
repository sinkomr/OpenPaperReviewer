# Group C: Power dependence and decay times (Fig. 3)

### C-01: fmin power dependence

**Check.** Fig. 3a: traces at higher P2 decay more slowly and none shows a second maximum after the pulse.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Monotonic slowing with no second maximum.

### C-02: feeding at fmin

**Check.** The data are consistent with added feeding below the loss rate, as written; direct amplification (B-05) is equally consistent and the sentence does not exclude it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Worded as consistency, and the traces fit it.

### C-03: second maximum at 8 GHz

**Check.** Second maxima near 5.46 µs grow with P2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Clear at 37 dBm and above in Fig. 3b.

### C-04: transient reservoir

**Check.** The maximum comes about 60 ns after pulse 2 ends, so magnons still arrive after the drive stops. The reservoir itself is not observed; the paper says "suggests".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Delayed maximum after switch-off points to a stored source.

### C-05: fit procedure

**Claim (verbatim).** "They were extracted by fitting the BLS intensity to an exponential function after the population maximum, within individually selected decay intervals that appeared approximately linear on a semilogarithmic scale." (Text, p. 4)

**Internal evidence.** The procedure is stated only in outline. The traces are not single exponentials: fits to the plotted traces change with the interval (C-07).

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** State each interval, or one common rule, the number of repetitions, any background subtraction and the fit residuals (P-5, P-6, P-11).

**Strongest reading.** An exponential fit on hand-chosen intervals was used.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4; Fig. 3 caption
- **Would settle it:** A table of fit intervals and repetitions for the 19 powers, with τ under one common rule.
- **Summary:** Intervals, repetition number and aggregation are not stated, so τ cannot be recomputed exactly.

### C-06: moderate increase at fmin

**Check.** Fig. 3c: 0.122 to 0.19–0.21 µs. Refits of the plotted 46 dBm trace give medians of 0.20–0.22 µs against 0.122 µs without pulse 2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** About 1.6-fold in Fig. 3c; at least that in refits of the traces.

### C-07: decay time more than doubled

**Claim (verbatim).** "at fp2 /2 = 8 GHz it more than doubles at intermediate powers." (Text, p. 4; abstract; conclusion)

**Internal evidence.** Fig. 3c (marker positions read from the vector paths): reference 0.122 µs; 0.253 ± 0.029 µs at 39 dBm and 0.249 ± 0.029 µs at 40 dBm, ratios 2.08 and 2.05. The lower ends of the bands give 1.8. The other 17 powers at 8 GHz give ratios below 1.95. Refits of the plotted reference trace reproduce 0.122 µs (median for window lengths 0.2–0.5 µs). The plotted 40 dBm trace is not one exponential after its second maximum (5.46 µs): it drops steeply, flattens near 5.6–5.85 µs, then steepens again. Fits from 5.46 or 5.5 µs to 5.85–6.2 µs give 0.18–0.22 µs (1.5–1.8 times the reference). Fits confined to the flatter stretch (from 5.55–5.6 µs to 5.8–5.9 µs), which are straighter on a logarithmic scale, give 0.25–0.31 µs (2.1–2.5 times).

**Literature.** Not needed.

**Alternatives.** The Fig. 3c value is compatible with the plotted trace under the paper's stated rule (an interval that appears linear, p. 4). A fit of the whole decay, an equally ordinary rule, gives less than 2. The intervals are not given and the data record is closed (E-05). The value quoted is also near the largest of 19 powers on a noisy curve (P-6).

**Standard practice.** A factor quoted in an abstract needs a stated, common fit rule and its sensitivity to the interval (P-5, P-7).

**Strongest reading.** Pulse 2 at 16 GHz clearly lengthens the decay, by about 1.5 to 2.5 times depending on the part fitted; "more than double" holds for a selected stretch, not for the decay as a whole.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; Fig. 3c; p. 4
- **Would settle it:** The fit intervals and per-repetition traces at 39 and 40 dBm, with τ under one stated rule over several intervals.
- **Summary:** The factor depends on the fit interval: above 2 on the flattest stretch of the plotted 40 dBm trace, 1.5–1.8 over the whole post-maximum decay.

### C-08: nonmonotonic τ

**Check.** Fig. 3c: 0.253 ± 0.029 at 39 dBm against 0.181 ± 0.019 µs at 46 dBm. Median refits of the plotted traces also fall from 0.21 µs (37 dBm) to 0.165 µs (46 dBm).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fall from 39 to 46 dBm is about two band widths and appears in refits.

### C-09: control parameters

**Check.** The dependence on P2 is shown at two frequencies and differs between them. "Frequency" rests on three values, two of which lengthen the decay.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** τ changes with P2 and with the choice of frequency.

## Group C summary

- Verdicts: 7 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05, C-07
- Registry changes made in this phase: none
