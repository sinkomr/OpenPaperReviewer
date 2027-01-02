# Group C: Phase ILC

### C-01: Phase ILC overcame the ponderomotive drop

**Claim (verbatim).** "In single-cavity operation, phase ILC overcame the ponderomotive drop" (Conclusion)

**Internal evidence.** Fig. 2: from a flat drive phase the voltage is stuck near 1.6 MV at i = 0 and collapses at i = 50 and 100; at i = 125, 200 and 1000 it reaches about 10.5 MV at 100 ms. At i = 1000 the trace is smooth.

**Literature.** Phase modulation to fill in resonance is established [C-001].

**Alternatives.** A manual change of Δf0 (stated: "adapted manually") could contribute; the paper does not say when it was changed. A drive-amplitude change from the amplifier-linearising ILC could also help; neither would by itself produce the trial-by-trial phase tracking seen.

**Standard practice.** One cavity, not named, one run (P-7). i = 200 is worse than i = 125 near 50 ms (about 9.1 against 9.7 MV), so convergence is not monotonic and this is not discussed (P-8). Neither is needed to show that the drop was overcome.

**Strongest reading.** In one demonstration on one XM50.1 cavity at f1/2 of about 16 Hz, the drop was overcome.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Voltage traces show collapse at early pulses and a smooth fill at pulse 1000.

### C-02: Convergence was slow

**Check.** At 1 Hz repetition, 100 to 125 pulses (about 2 minutes) were needed to get past the drop and the smooth state is shown only at 1000 pulses (about 17 minutes).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Over a hundred pulses before the drop is overcome.

### C-03: Substantial residual phase errors

**Claim (verbatim).** "with substantial residual phase errors." (Conclusion)

**Internal evidence.** Fig. 2 at i = 1000: phase difference of about 5 to 13° over most of the 100 ms pulse, going to 0 at the end.

**Literature.** [2] quotes a regulation target of 0.01° for the vector sum [C-002]; that target is for closed-loop regulation on the flattop, not feed-forward filling, but it shows that degrees-level errors are not small.

**Alternatives.** A static offset in Δf0 or in the phase calibration could produce part of the error.

**Standard practice.** An RMS value and its trend with i would quantify it (P-2, P-8).

**Strongest reading.** Errors of order 10° remain.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Errors near 10° remain after 1000 pulses.

### C-04: Errors of more than 20° after 1000 trials

**Claim (verbatim).** "substantial phase tracking errors of more than 20° remain even after 1000 trials." (Phase ILC results)

**Internal evidence.** In Fig. 2 the i = 1000 trace (brown) has a slowly varying part no larger than about 13° (±1°). It passes 20° only in narrow spikes near 48.5 ms, reaching about 23°. Errors of 20 to 50° are seen at i = 125 and i = 200.

**Literature.** Not applicable.

**Alternatives.** The statement may refer to the spikes, to data outside the plotted window, or may have been read from the i = 200 trace; the paper does not say.

**Standard practice.** A stated metric (RMS or maximum over a window) would remove the ambiguity (P-2, P-6).

**Strongest reading.** After 1000 trials a slowly varying error of up to about 13° remains, with brief spikes to about 23°.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2, i = 1000
- **Would settle it:** RMS and maximum of the i = 1000 phase error over the pulse.
- **Summary:** Only brief spikes exceed 20°; the sustained error is at most about 13°.

### C-05: Discontinuities in the drive phase

**Check.** The drive phase is not plotted anywhere. Fig. 2 shows phase-difference spikes, which are not the same quantity.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** A plot of the learned drive phase at i = 1000.
- **Summary:** The drive phase with its discontinuities is not shown.

### C-06: Initialisation through Eq. (4) gives the drop and faster convergence

**Claim (verbatim).** "overcoming the ponderomotive drop is possible by adequate initialization of the drive phase through Eq. (4). Then, convergence is faster" (Phase ILC results)

**Internal evidence.** No data with a non-flat start are shown. The conclusion says "Further evaluation with non-flat phase initialization is required".

**Literature.** Model-based phase modulation improved filling at FLASH [C-001]; that was not ILC.

**Alternatives.** An inaccurate k or f1/2, or a Δf0 inconsistent with the phase formula (see A-04), could make a model start no better.

**Standard practice.** A side-by-side run from both starting points (P-3).

**Strongest reading.** A plausible expectation that remains to be tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** Fig. 2 repeated with an Eq. (4) start.
- **Summary:** Stated as a result but no initialised run is shown.

### C-07: SEL remains preferable

**Check.** A self-excited loop follows the cavity resonance by construction, while the ILC shown needs more than a hundred pulses (Fig. 2). No SEL comparison is shown; the preference is a reasonable judgement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows from how a self-excited loop works and the slow ILC convergence.

## Group C summary

- Verdicts: 4 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
