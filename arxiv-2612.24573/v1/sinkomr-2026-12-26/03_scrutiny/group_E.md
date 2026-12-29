# Phase 3: Group E, Comparison, synthesis claims and significance

### E-01: Trade-off resolved

**Claim (verbatim).** "This resolves the trade-off between count rate and timing jitter imposed by nanowire recovery dynamics and their interplay with readout circuitry." (Sec. 3)

**Internal evidence.** Fig. 3c: the instrument-subtracted width grows from about 26 ps at 3 Mcps to about 79 ps at 1 Gcps and about 125 ps at 1.7 Gcps. After offline correction it is 47 ps at 1 Gcps against 28 ps at 5 Mcps. The abstract's weaker word "mitigates" fits better, and even that lacks a control for the readout (A-03).

**Literature.** No outside source is needed.

**Alternatives.** Not applicable: the dependence is measured.

**Standard practice.** Conclusions no stronger than results (P-10).

**Strongest reading.** Parallel operation and offline time-walk correction reduce, but do not remove, the rise of jitter with rate (73 → 47 ps at 1 Gcps).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b, 3c, 4c
- **Would settle it:** A flat corrected jitter-versus-rate curve would be needed; report the corrected curve over all rates.
- **Summary:** Jitter still rises severalfold with count rate; it is reduced by correction, not resolved.

### E-02: No DC-coupling noise penalty

**Claim (verbatim).** "so that the detector, not its electronics, sets the operating point, without the noise penalty of DC coupling." (Sec. 3)

**Internal evidence.** No noise or DC-coupled measurement.

**Literature.** DSOC's 118 ps array jitter is dominated by measurement noise with its TDC and clock, and its prototype channel reached 40 ps [C-003]; a DC-coupled or inductively shunted chain in [32] gave 20.9 ps on one nanowire [C-002]. Neither isolates a penalty of DC coupling.

**Alternatives.** Differences between systems come from TDC, amplifier and device.

**Standard practice.** Same device, both couplings.

**Strongest reading.** The system reaches low jitter with AC coupling.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3; C-002, C-003
- **Would settle it:** Compare noise and jitter on one device with AC- and DC-coupled first stages.
- **Summary:** No DC-coupled comparison is made, and the cited works do not quantify such a penalty.

### E-03: Gcps with sub-50-ps under simultaneous operation

**Claim (verbatim).** "we demonstrate a 32-channel SNSPD system that combines Gcps throughput with sub-50-ps timing jitter under simultaneous multichannel operation." (Sec. 1 (and title))

**Internal evidence.** Channel 25 was excluded for a connector fault, so 31 channels ran together (Sec. 2.2). Sub-50 ps rests on D-05: 62 ps measured, 47 ps derived offline. Above about 1 Gcps the uncorrected width exceeds 100 ps (Fig. 3c) and no corrected values are given.

**Literature.** Comparable arrays reported Gcps counting with higher or estimated jitter [C-002].

**Alternatives.** Not applicable.

**Standard practice.** Title-level figures carry their conditions.

**Strongest reading.** A 32-channel device, 31 channels live, at 1 Gcps: 62 ps measured FW50%M after offline correction, about 47 ps estimated detector share.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-05
- **Basis:** paper: Sec. 2.2, 2.3, App. C
- **Would settle it:** Real-time corrected, directly measured combined jitter at 1 Gcps.
- **Summary:** 31 channels operated; sub-50 ps is a derived value at 1 Gcps, not at higher rates.

### E-04: Benchmark conditions of Ref. 32

**Check.** The source states the 46 ps value is estimated from one nanowire. Basis: C-002.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** The source states the 46 ps value is estimated from one nanowire.

### E-05: Prior 10 Gcps

**Check.** Abstract gives 11.7 Gcps obtained by per-pixel characterization. Basis: C-008.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-008
- **Summary:** Abstract gives 11.7 Gcps obtained by per-pixel characterization.

### E-06: QKD detector figures

**Check.** The published source states these values. Basis: C-004.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-004
- **Summary:** The published source states these values.

### E-07: DSOC figures

**Check.** 118 ps rising by about 35% gives about 160 ps. Basis: C-003.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003
- **Summary:** 118 ps rising by about 35% gives about 160 ps.

### E-08: Combined performance ranks high

**Claim (verbatim).** "This work demonstrates an advanced SNSPD system in terms of the combined performance of count rate, timing resolution, and experimentally demonstrated parallel-channel operation." (Sec. 3, Fig. 5)

**Internal evidence.** Fig. 5 labels its axis "Jitter FWHM" but plots this work's instrument-subtracted FW50%M (47 ps) from sequential records, beside values that include instruments (DSOC). At the measured 62 ps (which includes laser and TDC) no measured point would have both a higher rate and lower jitter, although the QKD detector's 58 ps at 320 Mcps would be slightly lower.

**Literature.** DSOC [C-003], the QKD detector (58 ps at 320 Mcps) [C-004] and a 28-pixel array (<80 ps at 200 Mcps) [C-005] support the measured points. The 55 ps point of [33] could not be checked (abstract gives no jitter). [32] gives 46 ps at 1 Gcps as an estimate [C-002].

**Alternatives.** Not applicable.

**Standard practice.** Like-for-like metrics.

**Strongest reading.** Among measured, simultaneously operated systems in Fig. 5, this one has high rate and low jitter; against [32]'s estimate it is comparable, not better.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; C-002, C-003, C-004, C-005
- **Would settle it:** Plot measured widths for all entries, or mark which are instrument-subtracted.
- **Summary:** Even at 62 ps no measured system plotted is both faster and lower in jitter; Fig. 5 mixes derived and measured widths.

### E-09: New route

**Claim (verbatim).** "These results open a new route to high-throughput, high-time-resolution single-photon detection for photonic sensing, communication, and quantum optical systems." (Abstract)

**Internal evidence.** The system results stand in the narrowed forms above. No application measurement (communication, sensing) is made.

**Literature.** The readout principle is from [39] [C-001].

**Alternatives.** Parallelism and time-walk correction, both established, account for much of the performance.

**Standard practice.** Control for the new ingredient.

**Strongest reading.** A multichannel system with this readout reaches Gcps counting with tens-of-ps timing; it is a candidate route.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-03
- **Basis:** paper: Figs. 2–4; C-001
- **Would settle it:** The control of A-03.
- **Summary:** A working fast array is shown; the contribution of the readout route to it is not isolated.

### E-10: Multimode-fibre compatibility

**Claim (verbatim).** "the use of MMF coupling offers a practical approach to interfacing the detector with optical systems requiring flexible multimode optical connections." (Sec. 3)

**Internal evidence.** A single-mode fibre feeds the 50 µm fibre, which likely excites few modes; a lens gives a 17 µm spot.

**Literature.** None cited.

**Alternatives.** With full mode filling the spot and the efficiency could differ.

**Standard practice.** SDE with a mode-scrambled or overfilled input.

**Strongest reading.** The array works behind a 50 µm fibre with this launch.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1
- **Would settle it:** SDE with a mode-scrambled launch.
- **Summary:** Coupling was through an MMF fed by a single-mode fibre, so filled-mode operation was not tested.

## Group E summary

- Verdicts: 3 Supported, 6 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
