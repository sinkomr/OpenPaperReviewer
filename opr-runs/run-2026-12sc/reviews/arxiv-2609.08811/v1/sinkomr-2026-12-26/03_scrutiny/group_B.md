# Group B: Dual-trigger method and relation to earlier work

### B-01: Dual trigger maps n onto Δt

**Claim (verbatim).** "we preserve the precise arrival time of the detection event while mapping the photon number onto the time interval between the rising and falling edges, allowing clear separation of the events." (Abstract)

**Internal evidence.** Fig. 3 shows three islands near Δt ≈ 1.8, 7.9, 10.2 ns; Fig. 4a shows the valleys between them are about 10^-4 of the main peak or lower.

**Literature.** Tiedau et al. demonstrated the same time-over-threshold readout on a series-connected four-pixel array and found arrival time and pixel number both preserved [C-001].

**Alternatives.** Pile-up or baseline shift could broaden groups but the groups are observed separated.

**Standard practice.** P-20: n here is the number of fired pixels.

**Strongest reading.** As written, with n read as click number.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3, 4a; C-001
- **Summary:** Figs. 3 and 4a show three Δt groups while the rising-edge or vertex time is kept; the same scheme was demonstrated earlier.

### B-02: Sync jitter cancels in Δt

**Check.** (t_fall − t_sync) − (t_rise − t_sync) = t_fall − t_rise. The jitter values in Fig. 6, which are measured against sync, do not benefit from this.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III
- **Summary:** A sync offset common to both time stamps cancels in their difference.

### B-03: CFD time stamp invariant to amplitude

**Claim (verbatim).** "Consequently, the resulting time tag is defined by an effective constant fraction of 1 (i.e. 100 %) of the maximum amplitude, which is invariant to changes in the pulse amplitude." (Sec. III, p. 3)

**Internal evidence.** Asserted. Fig. 6b CFD delays 0, 0.04, 0.11 ns.

**Literature.** The PicoQuant manual was not reachable from this run; no source used.

**Alternatives.** A vertex (zero-crossing) time is amplitude independent only if pulse shape is unchanged; the added high-pass filter shapes the pulse, and fall time differs with n (Fig. 7c).

**Standard practice.** P-5.

**Strongest reading.** The CFD channel is much less amplitude dependent than the fixed threshold.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 6b
- **Would settle it:** The PicoHarp CFD settings (zero-cross level) and a time-walk curve against amplitude.
- **Summary:** The vendor manual could not be reached; Fig. 6b shows a residual 0.11 ns shift with n, so invariance holds at best approximately.

### B-04: Three islands and Δt windows

**Check.** Fig. 3 shows them. The windows quoted in the text (<6, 6–9.5, 9.5–12 ns) differ slightly from the fitted b12 = 6.48 ns. The levels are click numbers.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Three separated groups are visible in both panels.

### B-05: Higher certainty than earlier work

**Claim (verbatim).** "This provides a higher certainty, compared to results from previous works18 which provided a probabilistic photon number distribution." (Sec. III, p. 3)

**Internal evidence.** No number from [18] is given.

**Literature.** Schapeler et al. study a single commercial SNSPD, where classes overlap, and report a confidence that includes the input photon distribution; they also project rising- and falling-edge time tags to separate events [C-002]. That confidence is not the click-class posterior used here.

**Alternatives.** A higher figure here follows from a different detector (pixelated, so click classes separate) and a different definition of n.

**Standard practice.** P-21, P-25.

**Strongest reading.** A series detector separates click numbers more cleanly than pulse-shape PNR in a single wire separates absorbed photons; that was not quantified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** Both analyses applied to one data set with one confidence definition.
- **Summary:** No common metric is compared, and the cited work itself assigns events from rising- and falling-edge time tags.

### B-06: Event-by-event n versus earlier techniques

**Claim (verbatim).** "Most importantly, compared with previously shown techniques, once the boundaries are determined we can provide n on an event-by-event basis rather than a probability distribution." (Sec. IV, pp. 6–7)

**Internal evidence.** No comparison is made.

**Literature.** Tiedau et al. (cited as [19]) read a series-connected SNSPD with rising and falling edges, compute the time difference for every detection event, bin it, and analyse single-shot error [C-001]. Sauer et al. determine the photon number of individual events from both edges [C-003]. Read as arXiv preprints.

**Alternatives.** The statement could mean the statistical and probabilistic methods the paper discusses ([13], p. 1; [18], p. 3); the sentence says previously shown techniques without restriction, and [19], which the paper itself cites, identifies individual events with time windows [C-001].

**Standard practice.** P-25 fails.

**Strongest reading.** The present work applies a known dual-edge readout to another series device and adds a jitter study with CFD and edge timing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; C-003
- **Would settle it:** A statement of what differs from [19] and from later dual-edge work.
- **Summary:** Earlier dual-edge time-tagging work already assigns individual events, including on a series-connected SNSPD.

### B-07: Two levels on the rising edge in earlier work

**Claim (verbatim).** "Other works show an intrinsic photon-number-resolution by recording the events with two trigger levels on the rising edge17" (Sec. III, p. 2)

**Internal evidence.** Citation only.

**Literature.** The arXiv version of Los et al. sets one trigger level (700 mV after a sweep) and histograms arrival times [C-004]. The publisher link and a repository copy were not usable in this run.

**Alternatives.** The published version may differ.

**Standard practice.** P-25.

**Strongest reading.** [17] shows intrinsic PNR from rising-edge arrival times.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004
- **Would settle it:** The published text of [17].
- **Summary:** The preprint of [17] sweeps a single trigger level; the published version was not reachable.

## Group B summary

- Verdicts: 3 Supported, 0 Partially Supported, 1 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: splits or merges, or none: none
