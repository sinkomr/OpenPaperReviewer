# Group B: RF spectrum, phase transfer, stability

### B-01: Mode splitting of about 11 kHz

**Check.** Fig. 4 peaks sit 11.28 ± 0.03 kHz (Fermilab) and 10.82 ± 0.03 kHz (DESY) apart; Fig. 5b gives ≈ 11 kHz. The same cavity's earlier report gives ~11 kHz [C-007].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Figures and the earlier report agree on about 11 kHz.

### B-02: No measurable change after transport

**Claim (verbatim).** "no measurable change in the mode splitting was observed after the transportation of the cavity between Fermilab and DESY, demonstrating good mechanical stability of the tuned configuration" (§V, p. 8)

**Internal evidence.** Fig. 4, read at 300 dpi, shows 11.28 kHz at Fermilab and 10.82 kHz at DESY: a difference of 0.46 ± 0.05 kHz (4 %), well above the reading uncertainty and thousands of times the loaded linewidth (about 0.3 Hz, from Q0 ≈ 1e10 and Qext = 1.6e10). Page 3 itself notes a "slight discrepancy". So a change was measured; what is uncertain is its cause (B-03).

**Literature.** The earlier report of these tests attributes the spacing difference to frequency jitter [C-007].

**Alternatives.** A real change from transport or thermal cycling; a sweep artefact; different pressure or temperature. The paper argues for the second.

**Standard practice.** Splitting with an uncertainty from repeated narrow sweeps or two-mode tracking at each site (P-2).

**Strongest reading.** The splitting stayed near 11 kHz, within about 0.5 kHz, so the tuning was not lost.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4, p. 3
- **Would settle it:** repeated single-sweep splitting values, with uncertainty, from both sites.
- **Summary:** Fig. 4 shows a 0.46 kHz difference, so stability holds only at that level.

### B-03: Discrepancy attributed to stitched sweeps

**Claim (verbatim).** "The slight discrepancy in mode splitting between the Fermilab and DESY spectra is attributed to minor environmental instabilities occurring between the multiple sweeps at Fermilab that were stitched together" (p. 3)

**Internal evidence.** The mechanism is credible: df/dp = 42.8 Hz/mbar (Fig. 7) means an 11 mbar change between two segments would move one peak relative to the other by 0.46 kHz. No pressure log, overlap of segments or repeat sweep is shown. The Fermilab trace does show secondary peaks, which the text also ascribes to drift.

**Literature.** [C-007] gives the same explanation, again without a test.

**Alternatives.** A real shift in cell tuning.

**Standard practice.** Re-measure each peak back to back (P-5).

**Strongest reading.** Drift between sweeps could explain the difference.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, Figs. 4, 7
- **Would settle it:** the pressure record during the stitched Fermilab sweeps.
- **Summary:** A plausible explanation that is asserted and not tested.

### B-04: Anti-resonance seen only from the driven cell

**Check.** Fig. 4 shows the dip in S21 and not in S31, and Fig. 5 shows the extra phase feature only in S21. This is what two coupled oscillators give: the driven-cell response has the two mode terms with equal sign, the other cell with opposite sign.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown in the data and expected from coupled-oscillator theory.

### B-05: Phase ambiguity from cell 1

**Check.** Fig. 5a shows S21 phase stepping between about +77° and −103° at both modes and at the anti-resonance, so one phase setpoint has three solutions. The reported Fermilab lock instability is what this predicts.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The repeated phase values are plain in Fig. 5a.

### B-06: Cell-2 pickup gives stable locking

**Claim (verbatim).** "In contrast, signals acquired from cell 2 showed a unique phase evolution for each mode, enabling stable frequency locking" (§V, p. 8)

**Internal evidence.** Fig. 5b shows a monotonic ladder; the two resonances sit at phases 180° apart, so they are distinguishable. That part is established. For locking, p. 5 states that with the cell-2 reference the loop did not switch lock points, but no lock record is shown, and the π-mode could not be held alone: the 0-mode stayed excited and no π-mode Q0 was obtained.

**Literature.** None cited.

**Alternatives.** Not interpretive.

**Standard practice.** A time record of loop error and both mode amplitudes (P-6).

**Strongest reading.** Cell-2 pickup removes the phase ambiguity; the authors report that the loop then kept its lock point.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b, p. 5
- **Would settle it:** a recorded π-mode lock with both mode powers against time.
- **Summary:** Unambiguous phase is shown; stable locking is asserted and the π-mode measurement still failed.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: B-02 and B-06 headline set to no
