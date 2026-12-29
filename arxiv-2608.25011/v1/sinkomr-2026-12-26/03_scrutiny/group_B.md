# Group B: Noise measurements and aliasing

### B-01: NET excess and scatter

**Claim (verbatim).** "detector noise equivalent temperatures (NETs) higher than expected, together with substantial detector-to-detector and module-to-module scatter (abstract)"

**Internal evidence.** No NET value, expectation, distribution or module comparison appears anywhere. Figs. 2-3 show current noise, not NET.

**Literature.** Ref. [4] [C-001] shows normalised NET only; the companion preprint [C-004] restates that NETs are higher than expected, without numbers.

**Alternatives.** Not applicable to an operating experience.

**Standard practice.** A motivating observation normally comes with measured and predicted NET (P-7).

**Strongest reading.** The collaboration reports the excess; the paper does not let a reader see its size.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: abstract, §1
- **Would settle it:** A table of measured and predicted NET per module, with spread.
- **Summary:** Motivating NET excess is not quantified.

### B-02: High-frequency excess and bias dependence

**Claim (verbatim).** "A pronounced excess of high-frequency detector noise is observed, with the largest contribution occurring at lower in-transition bias points (§3, p. 5)"

**Internal evidence.** Fig. 2a: at 10 kHz the ASD rises in order 0.84, 0.58, 0.36, 0.26 Rn, with a peak of about 950 pA/√Hz near 15 kHz at 0.26 Rn. The 0-0.18 Rn traces coincide with the 0 Rn traces, so those biases are probably not in transition.

**Literature.** Keck Ti TESs show excess noise larger at low bias [C-005].

**Alternatives.** SQUID noise is excluded by the low floor of the other traces; electrothermal peaking is part of the observation.

**Standard practice.** One detector shown; how it was chosen and how typical it is are not stated (P-7).

**Strongest reading.** Holds for the detector shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** Visible in Fig. 2a for the one detector shown.

### B-03: Transition steepest at low bias

**Claim (verbatim).** "lower in-transition bias points, where the TES transition is steepest (§3, p. 5)"

**Internal evidence.** No α or R(T) data at any bias.

**Literature.** None cited.

**Alternatives.** The noise could rise at low bias because electrical power and current sensitivity change, without α peaking there.

**Standard practice.** Needs α against R/Rn (P-10).

**Strongest reading.** Low-bias points are noisier; their steepness is assumed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §3, §4
- **Would settle it:** α against R/Rn for the detector of Fig. 2a.
- **Summary:** Steepness against bias is never shown.

### B-04: Aliasing prediction against multiplexed data

**Claim (verbatim).** "the predicted aliased spectrum closely reproduces the measured multiplexing-on spectrum within the science band (§3, p. 6)"

**Internal evidence.** Fig. 2b, read with about 15% uncertainty: prediction 310 against data 330-420 pA/√Hz at 3-20 Hz, and close up to about 500 Hz. At 1 kHz the data are about 270 against 420, and at 5-7 kHz about 60-90 against 400. The frequency axis starts near 2 Hz. Folding the multiplexing-off curve at 13.7 kHz by hand (this review) gives about 334 pA/√Hz at low frequency, so the prediction is internally consistent.

**Literature.** The signal band for this scan strategy is about 0.1-1 Hz [C-005], 0.05-1 Hz for BICEP2 [C-008]; it lies below the plotted range.

**Alternatives.** The high-frequency roll-off of the multiplexed trace may be a readout filter; the paper does not say.

**Standard practice.** Describe the folding and any filter, and plot the comparison over the signal band (P-4, P-8).

**Strongest reading.** For one detector at 0.58 Rn the prediction matches the data to within about 35% from a few hertz to a few hundred hertz. Since aliased white noise is flat, extension to the signal band is reasonable but not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b; C-005
- **Would settle it:** The same overlay from 0.1 Hz, with the processing stated and the high-frequency mismatch explained.
- **Summary:** Agreement shown only from about 2 to 500 Hz for one detector.

### B-05: Excess comes from aliasing

**Claim (verbatim).** "this excess originates from elevated high-frequency detector noise that aliases into the science band during time-division multiplexing (abstract)"

**Internal evidence.** Fig. 2b supports aliasing as the main source for one detector. But the multiplexing-off trace at 3-10 Hz (about 155) is already about twice the photon-plus-phonon line (about 73). In power, aliasing accounts for (310² − 155²)/(310² − 73²) = 0.79 of the excess over that line, range about 0.6-0.9 for 15% reading errors. No 270 GHz data are identified.

**Literature.** Aliasing of TES excess noise in TDM is established [C-005]; ref. [4] [C-001] reports about 9% NET gain at 150 GHz from faster multiplexing, which supports aliasing mattering on sky.

**Alternatives.** An excess already in band (excess Johnson or internal thermal noise) accounts for the rest; nothing excludes it. The photon-plus-phonon line is not documented.

**Standard practice.** A population result with a stated number of detectors per receiver and a noise budget (P-7, P-8).

**Strongest reading.** Aliasing is the largest part of the excess current noise in the detector shown; part of the excess is in band before multiplexing.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 3; C-001
- **Would settle it:** A noise budget (photon, phonon, in-band excess, aliased) for many detectors in each receiver and band.
- **Summary:** Main part shown for one detector; not all of the excess.

### B-06: NETs dominated by aliased noise

**Claim (verbatim).** "demonstrated that the elevated detector noise-equivalent temperatures (NETs) are dominated by aliased high-frequency detector noise (§6, p. 8)"

**Internal evidence.** No NET decomposition. Fig. 2b is current noise of one detector; Fig. 4 changes receiver NET by 7-11% through bath temperature, which also changes other things.

**Literature.** Ref. [4] [C-001]: about 9% NET gain from shorter rows at 150 GHz.

**Alternatives.** In-band excess, photon noise and detector selection also set receiver NET.

**Standard practice.** Predicted against measured NET with and without the aliased term, per receiver (P-5).

**Strongest reading.** Aliased noise dominates low-frequency current noise in the detector shown and is a measurable part of 150 GHz NET; receiver-level dominance, especially at 220/270 GHz where photon noise is said to be larger, is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §6, Figs. 2b, 4; C-001
- **Would settle it:** Receiver NET budget from the measured aliased spectra of the whole array.
- **Summary:** No receiver-level noise budget.

### B-07: Peak bias differs between detectors

**Claim (verbatim).** "the aliased noise reaches its maximum at different points within the superconducting transition for different detectors (§3, p. 6)"

**Internal evidence.** Fig. 3 shows maxima at 0.11, 0.26, 0.36 and 0.58 on a nine-point bias grid. The number of detectors and their receiver are not stated; the x axis says %Rn for fractions.

**Literature.** None needed.

**Alternatives.** Coarse bias sampling limits where each peak is, not that they differ.

**Standard practice.** State n and the selection (P-7).

**Strongest reading.** Holds for the detectors plotted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Visible in Fig. 3.

### B-08: Intrinsic TES origin

**Claim (verbatim).** "This detector-to-detector variation suggests that the excess high-frequency noise is governed by intrinsic TES properties rather than the readout system alone (§3, p. 6)"

**Internal evidence.** The strong dependence on TES bias (Figs. 2a, 3) and the low normal-state noise point to the TES and its bias circuit.

**Literature.** Detector-to-detector differences in excess noise were seen in Keck [C-005].

**Alternatives.** Per-channel wiring inductance or load resistance could move peaks; not excluded.

**Standard practice.** Hedged wording; a control with another readout channel would be optional.

**Strongest reading.** The noise depends on the state of the TES circuit, so the readout alone does not set it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 3; C-005
- **Summary:** Bias dependence supports the hedged inference.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-04, B-05
- Registry changes made in this phase: none
