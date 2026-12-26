# Group E: X-gate optimisation

### E-01: Swarm score rises within a round

**Claim (verbatim).** "the best-scoring particle improved by ≈ 43% between iterations 0 and 10, with the median score across particles improving by nearly 500%." (p. 10)

**Internal evidence.** 0.642 to 0.917 is 43%; 0.117 to 0.697 is 496% (Fig. S6 caption). Both are relative to a randomly initialised swarm, in the fifth round, after the field change.

**Literature.** Not applicable.

**Alternatives.** The median gain reflects convergence from random starting points, not a gain over the tuned-up qubit.

**Standard practice.** Met for the arithmetic.

**Strongest reading.** As claimed, within round five.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c; S6 caption
- **Summary:** Arithmetic agrees; it describes round five only.

### E-02: Marked improvement in about 20 minutes

**Claim (verbatim).** "Using the PSO module of ANITA, it is possible to achieve a marked improvement in the visibility and coherence of Rabi oscillations on a time scale of ∼20 minutes, leading to the oscillations shown in Fig. 4d (right)." (p. 10)

**Internal evidence.** The optimiser raises the score at fixed field in two places: from an estimated 0.450 to 0.658 over rounds one to four (Fig. S7a caption; Fig. S6 caption), and within round five, at the new field, from a best of 0.642 and median of 0.117 at iteration 0 to 0.917 and 0.697 (Fig. S6 caption). The score measures the separation of the readout signal with and without an X rotation; it does not measure coherence. The oscillations of Fig. 4d (right) come from round five, and between rounds four and five the field was changed from (5.18, 20.00, 0.00) to (−19.80, 19.31, −0.82) mT (Fig. S6 caption), where no Rabi trace before optimisation is shown. The X time went from 3218 to 1396 ns at that change, and the random starting swarm at the new field (best 0.642) already scored about as high as the best of four optimised rounds at the old one (0.658). Five rounds comprise 14,312 evaluations against 5,632 in round five, so at a constant time per evaluation they take about 2.5 times round five (about 50 min if ∼20 min is one round). No decay time or visibility is quoted.

**Literature.** Ref. [69] [C-004] finds on a QARPET tile that coherence times of these hole qubits change several-fold with field orientation (T2* up to about 21 µs at sweet spots).

**Alternatives.** Field orientation as part of the gain in the Rabi traces: not excluded, and the round-four to round-five values point to it. More particles (rounds two and three had 126): explains poorer rounds, not the difference between rounds four and five.

**Standard practice.** Before and after at one field, with fitted decay time and visibility (P-11).

**Strongest reading.** Particle swarm optimisation raises the readout-contrast score at a fixed field (0.642 to 0.917 within round five, E-01). That it alone produced the longer-lived oscillations of Fig. 4d (right) relative to the left panel is not shown, because field and drive frequency also differ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S6 caption; Fig. S7a; Fig. 4d; C-004
- **Would settle it:** Rabi traces before and after one optimisation at the round-five field, with fitted T2Rabi and visibility and the wall time.
- **Summary:** The score gain is real at fixed field; the Rabi-trace and coherence gain is confounded with a field change.

### E-03: Fig. 4d left/right as before/after

**Claim (verbatim).** "Rabi oscillations measured for two Loss–DiVincenzo qubits directly after identifying Larmor resonances (left) and following optimisation (right). Marker colours correspond to lower and upper driving frequencies, as in (b)." (Fig. 4d caption, p. 9)

**Internal evidence.** Fig. 4b shows the resonances at 175 and 191 MHz. The Fig. S7 caption gives the drive frequencies of the optimised traces as 92.04 and 106.44 MHz and identifies its lower trace with the right-hand traces (it writes '4c'; the Rabi panel is 4d). The field of the optimised traces was (−19.80, 19.31, −0.82) mT, about 28 mT, not the 30 mT along the dot axis of the tune-up (p. 4). So the right-hand drive frequencies are not those of panel (b), and left and right differ in field and frequency as well as in pulse settings. The trace labelled 'before' in Fig. S7a has a period of about 6.4 µs, unlike Fig. 4d left (about 2.4 µs), which also shows they are different settings.

**Literature.** Not needed.

**Alternatives.** 'As in (b)' may mean only 'lower and upper', and both sentences of the caption are then literally true. The supplement captions (Figs. S6, S7) disclose the field and frequencies. Neither the Fig. 4d caption nor p. 10 does, and both present the panels as one before and after.

**Standard practice.** Panels compared as before/after share conditions, or differences are stated in the caption (P-7).

**Strongest reading.** The right-hand traces were taken following optimisation, and the colours do mark lower and upper drive frequencies. The panels are not a like-for-like before and after: field and drive frequencies also changed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b; Fig. 4d; Fig. S6 and S7 captions; p. 4
- **Would settle it:** State field and drive frequency for each panel, or show optimisation at the tune-up field.
- **Summary:** Right panel followed optimisation and a field change, at about half the frequencies of panel (b).

### E-04: Lightweight alternative to CMA-ES

**Claim (verbatim).** "For X gate calibration, ANITA offers a lightweight alternative to the CMA-ES algorithm used in Ref. [37]" (p. 9)

**Internal evidence.** No computing cost, evaluation count to a target or head-to-head result against CMA-ES is given. The run shown used 1,534 particles and 14,312 evaluations over five rounds (Fig. S7).

**Literature.** Ref. [37] was not opened (no open copy found); the finding does not rest on it.

**Alternatives.** 'Lightweight' may refer to implementation simplicity.

**Standard practice.** A comparison on equal budget.

**Strongest reading.** PSO is another derivative-free optimiser that works here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9; Fig. S7b caption
- **Would settle it:** Compare evaluations to a target score for both.
- **Summary:** No cost comparison is shown.

### E-05: Score invariant to offset and gain

**Check.** Thresholding at the mean of all shots and taking |S0 − S1| is unchanged by an offset or a non-zero gain applied to all shots of one evaluation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from Eq. 8-10.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
