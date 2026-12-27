# Group F: Significance and positioning

### F-01: None of the closest implementations opened reports simultaneous

**Claim (verbatim).** "these implementations do not combine microwave detection with simultaneous topographic imaging" (Introduction, p. 3)

**Internal evidence.** Asserted.

**Literature.** [31] mentions tuning-fork height control only as future work [C-001]; [37] abstract mentions no topography [C-004].

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** As written, for the implementations examined.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** C-001; C-004
- **Summary:** None of the closest implementations opened reports simultaneous topography; the search was not exhaustive.

### F-02: No temperature dependence, noise measurement or sensitivity figure is

**Claim (verbatim).** "the current detection sensitivity is limited primarily by the probe temperature" (Sec. 6, p. 10)

**Internal evidence.** All data are at one SQUID temperature, 2.9 K. No sensitivity in A/sqrt(Hz) or W is given.

**Literature.** [31] reports a sensitivity figure from measured voltage noise [C-001].

**Alternatives.** Coupling efficiency, readout noise and PID bandwidth can limit sensitivity. Defence: Sec. 2 (p. 5) attributes the floor to thermal fluctuations, citing [49]–[51], without a test (B-04); no result or headline claim depends on the sentence, which needs only a "may".

**Standard practice.** A noise measurement versus temperature.

**Strongest reading.** A detection threshold exists at 2.873 GHz; its origin is undetermined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2, p. 5; Sec. 6
- **Would settle it:** Threshold versus SQUID temperature.
- **Summary:** No temperature dependence, noise measurement or sensitivity figure is reported.

### F-03: A cited work [31] already reports passive, DC-tracked GHz imaging

**Claim (verbatim).** "Previous approaches to circumvent these limitations often require additional microwave signals or complex detection electronics, while others remain restricted to lower frequencies or encounter parasitic resonances" (Introduction, p. 3)

**Internal evidence.** The paper cites [30], [31] among studies that "largely focused on static signals and low-frequency excitations" (p. 3).

**Literature.** [31] is titled for ultra-broadband Josephson microwave microscopy: a junction on a quartz tip, Shapiro steps, detection to above 200 GHz, voltage tracking at fixed bias to image CPW standing waves, sub-µm resolution, no external field [C-001]. Its frequency-tracking mode does use an extra microwave source. It has no topography.

**Alternatives.** Not applicable.

**Standard practice.** A comparison of bandwidth, resolution and sensitivity with the closest prior work.

**Strongest reading.** The hedged sentence ("often", "others") holds for earlier approaches in general; it and p. 3 do not single out one that shares the DC-readout Josephson principle and exceeds the present band and resolution. The paper's stated difference, simultaneous topography (p. 3), still holds (F-01), so no conclusion changes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: Introduction, p. 3
- **Would settle it:** A direct comparison with [30] and [31].
- **Summary:** A cited work [31] already reports passive, DC-tracked GHz imaging with a Josephson tip at sub-micron resolution, which the paper does not compare with.

### F-04: The channels exist in one instrument, but no correlation with

**Claim (verbatim).** "these capabilities establish a platform for correlating microwave circuit dynamics with the local structural and magnetic environment of superconducting devices" (Abstract)

**Internal evidence.** No figure relates a microwave feature to a topographic defect, vortex or screening current. The paper states that lead coupling "currently limits spatial resolution".

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** A demonstration on a device with a known local feature.

**Strongest reading.** The instrument is a first demonstration of microwave mapping alongside height and DC channels, with coarse microwave resolution.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3, 4; paper: Sec. 6
- **Would settle it:** One measured correlation, e.g. a vortex- or defect-induced change in the microwave map.
- **Summary:** The channels exist in one instrument, but no correlation with structure or magnetic features is shown and the microwave resolution is tens of µm.

### F-05: Spatial maps of the microwave response are shown, at coarse

**Claim (verbatim).** "spatial scanning establishes the capability for microwave imaging" (Sec. 6, p. 10)

**Internal evidence.** Two maps with structure that follows the resonator broadly.

**Literature.** [31] had shown such imaging with a Josephson tip [C-001].

**Alternatives.** None.

**Standard practice.** Adequate for a capability statement.

**Strongest reading.** As written; resolution is addressed under E-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b, Fig. 4a
- **Summary:** Spatial maps of the microwave response are shown, at coarse resolution.

## Group F summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
