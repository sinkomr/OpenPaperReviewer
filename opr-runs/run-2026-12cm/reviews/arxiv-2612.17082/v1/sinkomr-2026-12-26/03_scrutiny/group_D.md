# Group D: NARMA2 benchmark

### D-01: NARMA2 computing capability

**Claim (verbatim).** "We demonstrate the capability of our system for reservoir computing across timescales using the NARMA2 benchmark." (§2.4, p. 10)

**Internal evidence.** Fig. 4B shows close tracking; Fig. 4F gives filtered NMSE 0.04-0.07 for t_write ≥ 1 ms. The paper gives no input-only baseline. Reviewer estimate (simulation, standard NARMA2, u uniform in [0, 0.5], which the paper does not state): 5-fold regression on u(t) alone gives 1%-trimmed NMSE ≈0.38 (untrimmed 0.42), on u(t…t−2) ≈0.20 (0.21), on ten lags ≈0.15 (0.17), and a cubic expansion of three lags ≈0.05 (0.06). So the measured readout adds memory and nonlinearity that a linear model of the input does not have, and is comparable to a small polynomial model.

**Literature.** The cited reservoirs report 0.023-0.06 [C-003, C-004, C-005].

**Alternatives.** Read windows follow a constant-on switch (§4.6), so without memory in sample or instrument they would carry no information about u(t).

**Standard practice.** P-8: an input-only baseline should be reported; its value depends on the unstated input range.

**Strongest reading.** The device solves NARMA2 at usable accuracy over several write times.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4B, 4E, 4F; §4.6
- **Summary:** Errors are well below those of a linear readout of the input alone (reviewer estimate).

### D-02: Error below 7×10⁻² from 1 to 1000 Hz

**Claim (verbatim).** "solves the NARMA2 task with an error below 7×10⁻² between 1 - 1000 Hz" (Abstract; Fig. 4F)

**Internal evidence.** Fig. 4F is below 0.07 for t_write from about 1 ms to 1 s (values 0.043-0.068). Fig. 4E suggests matching best read times of ~1 ms to ~1 s, so step rates of roughly 1 Hz to a little under 1 kHz; the paper does not tabulate step duration. The value is "filtered": the worst 1% of squared errors are removed (§4.6), which the abstract and §2.4 text do not say. It is also the minimum over 12 read times, chosen on the same cross-validation folds. Folds are shuffled, not chronological. The highest points (0.066, 0.068) are within a few per cent of 0.07; in the reviewer simulation, trimming 1% lowers NMSE by about 10%.

**Literature.** Trimmed NMSE is not the quantity reported by the cited benchmarks as far as their read texts show [C-003].

**Alternatives.** Selection of the best of 12 noisy values biases the minimum low; shuffled folds let slow drift be interpolated.

**Standard practice.** P-4: report untrimmed NMSE, chronological folds and the rate of each point.

**Strongest reading.** A 1%-trimmed NMSE below 0.07 is reached for t_write of about 1 ms to 1 s when the read time is chosen per point.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §4.6; Fig. 4F
- **Would settle it:** Untrimmed NMSE with contiguous-block cross-validation at each plotted point, and the step duration.
- **Summary:** The figure is a 1%-trimmed NMSE, best over 12 read times; margin to 0.07 is small.

### D-03: Best NMSE and comparison with other reservoirs

**Claim (verbatim).** "Our system reaches a best-case NMSE of 4x10⁻² at twrite ≈ 10⁴ µs, tread ≈ 3x10³ µs (Fig. 4F), which is on par with other ion-based and optoelectronic reservoir computing approaches." (§2.4, p. 11)

**Internal evidence.** Fig. 4F gives ≈0.043 (filtered), best of the whole grid.

**Literature.** Cited works: 0.023 [C-003, preprint], 0.054 [C-004], 0.062 for water [C-005]. The paper cites Nishioka 2025 [24] for range only; it reports NMSE 0.0057 training and 0.0073 test [C-001, preprint], about six times lower.

**Alternatives.** Task details (input range, lengths, splits) differ between studies.

**Standard practice.** Comparisons should use the same metric (P-4).

**Strongest reading.** The error is of the same order as several reported ion-gating and electrochemical reservoirs, not the best.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-003; C-004; C-005
- **Would settle it:** Quote the untrimmed value and include the lowest published figures.
- **Summary:** Within the spread of the three cited works, but trimmed, and a much lower value in another cited paper is omitted.

### D-04: Operating point for any data rate

**Claim (verbatim).** "a good operating point with sufficient NMSE can be found for any desired data rate between 10² and 10⁶ microseconds" (§2.4, p. 11)

**Internal evidence.** Fig. 4F: best NMSE ≈0.25 at t_write 10² µs, ≈0.09-0.12 at 2-5×10² µs, below 0.07 from ~10³ µs. "Sufficient" is not defined, and "data rate … microseconds" mixes units (it means period). Read and write times set the period together, so they cannot be tuned independently at a fixed rate.

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** P-5.

**Strongest reading.** Errors below about 0.07 for write times from ~1 ms to 1 s.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4F
- **Would settle it:** Define the required error and plot NMSE against step period.
- **Summary:** At 10² µs write time the best value is about 0.25.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
