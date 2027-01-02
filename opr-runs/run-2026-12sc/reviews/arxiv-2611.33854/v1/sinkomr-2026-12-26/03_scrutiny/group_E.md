# Group E: Die-to-die comparison

### E-01: Resolves die-to-die differences

**Claim (verbatim).** "The broadband Q distribution further resolves small coherence differences between identically designed qubits on two dies of the same wafer." (Abstract)

**Internal evidence.** Per-qubit medians (Fig. 4d, days 1/2, ±0.02 M): d1 1.09/1.09, 1.22/1.24, 1.20/1.21; d2 1.07/1.07, 1.22/1.18, 1.16/1.10. Die means of these are 1.18 and 1.13 M (4 %). Qubits on one die differ by up to about 13 %. With the qubit as replicate (3 per die), the die difference is 0.04 ± 0.06 M (standard error), t ≈ 0.7, exact permutation p = 0.5 (with three against three it cannot fall below 0.1). Paired by qubit index, d1 is higher in all three two-day means (by 0.02, 0.03 and 0.08 M; paired t ≈ 2.4 on 2 degrees of freedom, p ≈ 0.14), which also does not establish a die difference. Pooled KS D between dies is 0.04 and 0.08; the 1-day repeats give 0.01 and 0.04. Whether pooled CDFs are cut to the common band is not stated.

**Literature.** Prior benchmarking notes that temporal fluctuation makes it unclear whether reported coherence improvements are typical [C-005].

**Alternatives.** Qubit-to-qubit scatter (which TLS each qubit happens to have) explains the die difference; nothing excludes it. Different frequency ranges per qubit are a smaller possible contributor.

**Standard practice.** A die difference is tested against qubit-to-qubit variation, with qubits or dies as replicates (P-25, P-16). The KS floor counts frequency points and cannot do this.

**Reply considered (defence pass).** The abstract speaks of differences between identically designed qubits, not between dies, and p. 4 draws the conclusion for copies of a qubit ("resolve fabrication uniformity above the variation of repeated sweeps on one copy"). Fig. 4d supports that (E-05): medians span 1.08–1.24 M against at most 6 % over 1 day. The claim therefore stands once worded as a qubit-to-qubit difference; only the die-level reading fails, and that is not what this sentence states; the die-level statements are judged under E-03 and E-04. The verdict is therefore Supported (changed in Phase 7).

**Strongest reading.** Within one thermal cycle, individual qubits on these dies differ in median Q by more than their 1-day changes. A difference between the two dies is not established, and resolution across cycles or setups is not shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,d; p. 3–4
- **Would settle it:** More qubits per die (or more dies) analysed with the qubit as the unit, giving an interval on the die difference.
- **Summary:** Qubit-to-qubit differences are resolved within one cycle; no difference between the dies is shown.

### E-02: 1-day repeat within 6 %

**Check.** Largest change read from Fig. 4d is d2 q3, 1.16 to 1.10 M (5–6 %).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 4d agrees.

### E-03: Dies differ by 10 % at fixed index

**Check.** From Fig. 4d the d1–d2 differences at fixed index are 2 %, 2 % (q1), 0 %, 5 % (q2) and 3 %, 10 % (q3), days 1 and 2. 10 % is the largest of the six, not the typical value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4d
- **Would settle it:** Listing all six differences, or writing 'at most 10 %'.
- **Summary:** 10 % is a maximum, reached for one qubit index on one day.

### E-04: Dies separate more than repeats

**Claim (verbatim).** "The CDFs separate further in KS distance between dies than over the 1-day repeat." (Fig. 4 caption)

**Internal evidence.** The text gives D between dies 0.04 and 0.08 on the two days, and 1-day repeats 0.01 (d1) and 0.04 (d2). On day 1 the die distance equals the d2 repeat distance. The statement holds for day 2 and against d1's repeat, and on average (0.06 against 0.025).

**Literature.** None needed.

**Alternatives.** The larger day-2 value includes d2's own change between days.

**Standard practice.** A distance between pooled groups needs a null that includes qubit-to-qubit variation, for example all 3 + 3 regroupings of the six qubits (P-25).

**Reply considered (defence pass).** The text on p. 3–4 gives all four distances (0.04 and 0.08 between dies, 0.01 and 0.04 over 1 day), so the reader can see the tie, and the paper's conclusion (p. 4) rests on qubit medians (Fig. 4d), not on this caption sentence. Rewording the caption leaves every conclusion standing.

**Strongest reading.** Between-die distances are equal to or larger than the 1-day repeat distances.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4 caption; p. 3–4
- **Would settle it:** KS distance between dies compared with the distances for the other regroupings of the six qubits.
- **Summary:** On day 1 the between-die distance equals one die's repeat distance.

### E-05: Copies resolve non-uniformity

**Check.** Fig. 4d medians span 1.08–1.24 M (14 %) across copies, against at most 6 % for a 1-day repeat on one copy. One wafer, six qubits, 1 day.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Copy-to-copy spread exceeds the 1-day repeat change.

## Group E summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
