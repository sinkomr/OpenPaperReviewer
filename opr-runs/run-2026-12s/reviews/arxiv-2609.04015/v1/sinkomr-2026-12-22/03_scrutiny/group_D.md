# Group D

### D-01: End-to-end run from a broad question

**Check.** Figs. 7 and 8 and Tables S10, S11 show a scan, three generated criteria, 13 loops and a stop. The task sentence is given in Sec. 3.4. That the loops answer how domain structure affects switching dynamics is not claimed here; only one waveform timing (0.5 Hz, 30 ms) was used.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.4, Figs. 7, 8, Table S10
- **Summary:** The run is documented.

### D-02: Waveform adaptation

**Check.** Table S10 and Fig. 8B show peak bias 3.5, 4.0, 4.5 V, then held. Only the amplitude changed, and only over the first three decisions, as S4.2 states. Whether 4.5 V saturates is taken up in D-05.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S10, Fig. 8B
- **Summary:** Bias amplitude was changed twice.

### D-03: Stops when new evidence ceases

**Claim (verbatim).** "terminates the experiment when additional measurements cease to provide new evidence." (Abstract; Sec. 3.4, 3.5)

**Internal evidence.** The agent stopped at decision 14 of a cap of 25. The support offered is falling criterion-space novelty (D-04) and band coverage. The digest at the final decision (Note S1) shows the last three loops still moved pooled medians of imprint, width and height by 14, 15 and 24% of the interquartile range.

**Literature.** No source needed.

**The paper's reply.** The digest calls the last-three-loop shifts 'settled', with no threshold stated. Sec. 3.5 argues more spectroscopy was unlikely to add diversity or supply the missing low-low state. The second point holds for that one contrast (E-01, a later analysis), not for the other open questions. Sec. 4 lists validity of stopping decisions as future evaluation, but the abstract states it unqualified.

**Alternatives.** The agent may stop on marginal band counts that fill up with any ten or so points; the model's choice may also differ between runs.

**Standard practice.** P-18, P-21: no stopping criterion was fixed, and no continuation past the stop or repeat run tests it.

**Strongest reading.** The system stopped on its own before the cap, with reasons it derived from coverage of its own criteria.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Note S1, Fig. 8C, Table S10
- **Would settle it:** Continue to the cap (or replay on a dense SS-PFM grid) and show later loops add nothing.
- **Summary:** It stopped; that new evidence had ceased is not shown.

### D-04: Falling novelty indicates saturation

**Claim (verbatim).** "As the trajectory progressed, the novelty of newly sampled locations in criterion space generally decreased, indicating progressive saturation of the accessible representation" (Sec. 3.4; Fig. 8C)

**Internal evidence.** Novelty recomputed from Table S10 as nearest-earlier-loop distance reproduces Fig. 8C (first three mean 0.57, last three 0.12 for loops 2-13; loops 2-4 values 0.70, 0.30, 0.71). Shuffling the order of the same 13 points 100,000 times gives a decline in 99.5% of orders, median first three 0.54 and last three 0.11; a decline at least as large as observed occurs in 43%. The paper's 0.41 for 'the first 3 loops' differs from this calculation, probably by a different convention for loop 1.

**Literature.** None needed.

**Alternatives.** Nearest-neighbour distance to a growing set shrinks for any sequence in a bounded space, including random picks.

**Standard practice.** P-5, P-14: no null or random-sampling reference.

**Strongest reading.** The measured points became denser in criterion space.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8C, Table S10
- **Would settle it:** Compare the curve with random or max-min sampling of the same maps.
- **Summary:** The decline is what almost any ordering of these points gives.

### D-05: Loops suitable for interpretation; confidence tracks quality

**Claim (verbatim).** "the acquired loops remained suitable for interpretation. 11 of 13 off-field loops were classified as good and two as noisy, with agent confidence broadly following the deterministic signal-quality measures" (Sec. 3.4; Fig. 8D, E)

**Internal evidence.** Table S11: 11 good, 2 noisy. Width is 4.45 V at 3.5 V, 5.20 V at 4.0 V and 5.54-7.23 V at 4.5 V; coercive voltages reach 63-81% of the peak bias, and saturation is not demonstrated (Sec. 3.4 reports incomplete saturation at 4.0 V and only 'usable' loops at 4.5 V). The 3.5 and 4.0 V widths are one site each, so window and site are not separated. All off-field loops run counter-clockwise and all on-field loops clockwise (S11 caption), which is not discussed.

**The paper's reply.** S3.2 uses the off-field branch to remove the electrostatic drive, the waveform was fixed for comparability, the two noisy loops have the two lowest confidences, and Sec. 3.5 puts the weight on what the run can and cannot distinguish rather than on the loop values. Off-field loops can still come from injected charge [C-001], but no abstract or Sec. 5 conclusion rests on the loops being ferroelectric. From Fig. 8D, confidence against height/noise has Spearman 0.42 (p = 0.15), and 0.03 among the 11 good loops.

**Literature.** PFM loops can arise from charge injection and electrostatic forces [C-002]; on-field loops carry an electrostatic term linear in bias, and voltage-window dependence of coercive bias is a warning sign [C-001].

**Alternatives.** Minor (unsaturated) loops; electrostatic or injected-charge contribution; neither is tested.

**Standard practice.** P-19, P-20: no saturation, read-bias or AC-amplitude test.

**Strongest reading.** The loops have usable shape for relative comparison at one fixed window. The confidence trend rests on the two noisy loops; this calls for a caveat, not a change of conclusion.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S11, Fig. 8D, E; C-001; C-002
- **Would settle it:** Off- and on-field loops at rising peak bias until width and height level off, plus a read-bias or cKPFM check.
- **Summary:** Saturation and non-ferroelectric origins are untested; the confidence trend rests on the two noisy loops.

### D-06: Selector reimplementation matches 11/13

**Check.** Fig. 9A shows tie counts, not the match; loops 10 and 11 have 73 and 44 tied maxima, so the two misses are presumably these, and the tie rule is not stated. The maps and code needed to check were not held.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9A
- **Would settle it:** The deposited maps and notebook; a stated tie-break.
- **Summary:** Needs the deposit; ties make the pick depend on an unstated rule.

### D-07: Validity map changes the picks

**Check.** Fig. 9B shows ten non-zero displacements, six red.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 9B
- **Summary:** Figure matches the counts.

### D-08: Bounds are enforced

**Check.** Sec. 6.1 describes limits; no rejection log or code is shown, and the code repository was not opened. The loops at +/-10 V in Fig. 5B are outside the 1-8 V bound, and whether they were acquired through the workflow is not said.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 6.1, Fig. 5B
- **Would settle it:** The validator code and a log; provenance of the Fig. 5 loops.
- **Summary:** Enforcement is not evidenced in the paper.

### D-09: Full traces are in the SI

**Check.** The SI has a summary trail (Table S10) and a folder listing; S4.2 says the full reasoning is archived in decision JSON files, which the SI does not reproduce. S4.1 also refers to 'the stated reasoning in Table S10', but Table S10 has no reasoning column.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.5, S4.2
- **Would settle it:** Include the reasoning texts in the SI, or correct the sentence.
- **Summary:** SI holds a summary, not the reasoning.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: D-01, D-04
- Registry changes made in this phase: none
