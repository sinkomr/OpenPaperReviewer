# Scrutiny, group E: Negative bias, controls and availability

### E-01: Directed channel at negative bias

**Claim (verbatim).** "At negative bias, the excursion statistics single out a rare, directed channel through a state too seldom occupied to appear in the signal histogram." (Conclusions; SM App. 7)

**Internal evidence.** Counts 33 against 1 give p ≈ 4×10⁻⁹, which survives the choice among five edges. Level 4 has no histogram peak and is set at the densest point beyond 4.5 σ above level 3; its visits average about 28 ms (1-2 samples) and are the one case exempt from the single-sample filter. The imbalances 2→4 (+29) and 4→3 (+32) mean the pattern is mostly 2→4→3, that is, extra samples above level 3 at the start of a 2→3 step. Relabelling them as 2→3 gives a small net current through 1→2→3→1 that also conserves counts, so counts alone cannot separate the two readings. App. 8 shows that a fourth level exists at 0.705 V, and the fit at this bias prefers to keep it (Δ log-likelihood 370).

**Literature.** Not needed.

**Alternatives.** Speculation: a brief over-range excursion of the sensor signal on the (10)→(01) step. It is disfavoured by the lack of a similar excess on the larger (00)→(01) step (1→4 against 4→1: about 8 against 6) and by the level at 0.705 V. Not excluded.

**Standard practice.** P-5: show the raw level-4 events, their amplitudes and durations, and vary the threshold.

**Strongest reading.** In the trace as processed there is a strongly one-sided sequence through level 4.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: SM App. 7, 8; Eq. (S36)
- **Would settle it:** Amplitude and dwell-time distributions of the 33 events on the raw two-quadrature signal, compared with the 2→3 steps without them, and n± against the level-4 threshold.
- **Summary:** The 33:1 pattern in the labelled trace is clear; that the level-4 samples are visits to a charge state is not checked event by event.

### E-02: The fourth state is a charge state

**Check.** The level is resolved by a free mixture at 0.705 V, which supports its existence. It does not show that every level-4 label at the other biases is such a visit (E-01). The likelihood differences treat correlated samples as independent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S4; SM App. 8
- **Summary:** A separate level with 0.8 % weight appears at the predicted position at 0.705 V.

### E-03: Emulation benchmark

**Check.** Read from Fig. S3: all circles and bars lie below 1.0 in both panels, many below 0.2. The networks were redrawn when level placement failed, a rule the SM states. Ten cases do not establish a general bound (C-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S3
- **Summary:** All ten circles and their intervals are below the exact values.

### E-04: Availability of data and code

**Claim (verbatim).** "Data availability—The measurement traces as well as the code for analysis is publicly available on GitHub [66]." (p. 5)

**Internal evidence.** A repository address is given. Access to it was refused in this session, so its existence and content are not judged.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** P-1: an archived, versioned deposit with a DOI is preferable to a repository link.

**Strongest reading.** The paper states a location.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Data availability
- **Would settle it:** Open the repository; archive a tagged release with a DOI.
- **Summary:** The repository was not opened in this review.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
