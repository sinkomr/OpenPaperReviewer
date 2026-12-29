# Scrutiny, group B: Pulsed operation and the qubit

### B-01: Readout settings unchanged

**Check.** No readout frequency, power or length scans are shown for the two modes, so the statement cannot be checked. A short table of optimized settings per mode would establish it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Would settle it:** Readout optimization scans in both modes.
- **Summary:** No optimization data are shown for either mode.

### B-02: Readout fidelity values

**Check.** App. B defines the number as one minus the overlap of the fitted Gaussians, which leaves out preparation and decay errors. Fig. 6 shows one |+> histogram although App. B says the preparation was done in both modes, so only one of the two values can be related to a plotted curve. No uncertainty is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: App. B; Fig. 6
- **Summary:** Reported as fitted Gaussian overlap, without uncertainties.

### B-03: Readout error said to be unchanged

**Claim (verbatim).** "we also verify that the statistical readout error is unchanged between using the switch in either operating mode, and that no new readout calibration is required" (p. 3; Abstract)

**Internal evidence.** The quoted fidelities imply errors of 0.93% static and 0.18% pulsed, a ratio of about 5. The paper calls this unchanged without an uncertainty or a repeat. Separately, Fig. 5 shows a maximum Rabi signal of about 0.96 in static and about 0.82 in pulsed operation (±0.03), a difference the text does not mention.

**Literature.** No source bears on this.

**Alternatives.** Run-to-run drift of the readout fit could produce the fidelity difference. The lower pulsed Rabi contrast could come from the separately calibrated pi pulse in the reflecting configuration, or from normalization; the paper does not say.

**Standard practice.** P-3: an equivalence needs uncertainties on both values. P-5: repeated, interleaved static and pulsed runs would supply them.

**Reply from the paper.** The two ground-state histograms of Fig. 6 nearly overlap, both fidelities exceed 99%, and p. 3 and the conclusion bound the result as no degradation within the method's sensitivity. This supports the narrower statement, not equality: the abstract and p. 3 sentences carry no error on the fidelity.

**Strongest reading.** With the single values given, pulsed operation shows no sign of a larger Gaussian-overlap error than static operation. That readout is identical in the two modes is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3; App. B; Fig. 5
- **Would settle it:** Interleaved repeats of assignment fidelity in both modes, with uncertainties, and an explanation of the Fig. 5 contrast difference.
- **Summary:** The quoted errors differ fivefold (0.93% vs 0.18%) with no uncertainty; only 'pulsing does not worsen it' is shown.

### B-04: Separate pi-pulse calibration

**Check.** Fig. 5 shows first maxima near 0.26 µs (static) and 0.15 µs (pulsed), consistent with a drive that reflects from the isolating switch.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** Fig. 5 shows the Rabi period differing between modes.

### B-05: Excited population, single shot

**Check.** The temperatures follow from the populations at 3.393 GHz (35 and 31 mK). The uncertainties are as large as or larger than the values, so the method is a weak cross-check, as the paper's own appendix says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: App. B
- **Summary:** Values with uncertainties; they constrain pe only loosely.

### B-06: Excited population, e-f Rabi

**Claim (verbatim).** "Using the e– f amplitude oscillation method, we find that in static (pulsed) operation, pe is 0.18 ± 0.11% (0.25±0.08%)." (p. 3; App. C)

**Internal evidence.** Eq. (C3) follows algebraically from (C1) and (C2). Read from Fig. 7, amplitude ratios of about 0.09/51 and 0.13/54 give 0.18% and 0.24%, matching. The thermal-signal points scatter by about ±0.3 around fits of amplitude about 0.1, with frequency and phase fixed, so each value is a weak detection (static about 1.6 standard errors).

**Literature.** The paper adapts the protocol from its refs. 25 and 32: Jin et al. [C-005] and Geerlings et al. [C-008], who compare two Rabi amplitudes to obtain the population.

**Alternatives.** A fixed-phase fit on noise would give a value consistent with zero, within the stated error.

**Standard practice.** The method is standard. The way F = 94.4% was measured, and in which mode, is not stated.

**Strongest reading.** Both populations are below about 0.4% and the two modes agree within error.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; App. C; C-008
- **Summary:** Eq. (C3) follows from C1-C2 and the ratios read from Fig. 7 agree.

### B-07: Coherence times

**Check.** The values are stated with uncertainties of 15 to 30%. The paper does not say how many runs they average or whether the errors are standard deviations over time. Fig. 2b shows one pulsed example.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Summary:** Stated with spreads; the number of repeats and their meaning are not given.

### B-08: No added qubit heating

**Claim (verbatim).** "Both methods indicate that pulsing the switch does not increase the qubit temperature." (p. 3; Abstract)

**Internal evidence.** e-f: 25.9 ± 2.4 mK static and 27.3 ± 1.5 mK pulsed. Single shot: 35 ± 21 and 30 ± 10 mK. The differences are within the errors.

**Literature.** Rosenthal et al. [C-001] attribute 0.05 ± 0.01 effective photons of excess backaction to actuating their TIBs. That is a per-operation dephasing figure in another circuit, not comparable with this population bound; it shows only that the test was worth making.

**Alternatives.** Heating common to both modes would be invisible to this comparison; the claim is only about pulsing.

**Standard practice.** P-5: static operation is the right reference. The bound is about 0.15 percentage points in pe.

**Strongest reading.** Pulsing adds no excited population above roughly 0.3% (about two standard errors of the difference), which is what the sentence says at the stated sensitivity.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3; App. C
- **Summary:** Static and pulsed populations agree within errors by both methods.

### B-09: No improvement expected

**Check.** At 7.17 GHz, 2.9 K gives 7.9 photons and 60 dB of isolation gives 8e-6, as stated. It assumes nominal circulator isolation and takes the 2.9 K stage temperature for the amplifier noise. Order of magnitude holds below the measured floor.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: App. A
- **Summary:** The Bose-Einstein estimate recomputes (7.9 photons at 2.9 K, 60 dB).

### B-10: Coherence unaffected by pulsing

**Claim (verbatim).** "The qubit coherences are likewise unchanged" (p. 3; Abstract)

**Internal evidence.** T1 139 and 138 µs; T2E 288 ± 88 and 263 ± 40 µs. The differences are well inside the errors.

**Literature.** None needed.

**Alternatives.** A change smaller than about 30% in T2E would not be seen.

**Standard practice.** P-5: static operation is the reference. The paper states in the following paragraph that the statement is within method sensitivity.

**Strongest reading.** No change in T1 or T2E is resolved, at a sensitivity of roughly 30% in T2E; that is the claim as the paper bounds it.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Summary:** T1 and T2E agree within their spreads.

### B-11: No added resonator photons

**Check.** The pure-dephasing rates from the quoted values are zero within about 1.4e-3 per µs (my propagation), or about 2e-3 photons with angular rates, so 'measurable' is justified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Summary:** T2E is consistent with 2T1 in both modes.

### B-12: Residual population agrees with others

**Check.** Jin et al. [C-005] report saturation near 0.1% at an effective 35 mK. Ref. 27 (Wang et al. [C-002]) concerns resonator photons rather than qubit population, so it supports the comparison only loosely.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005
- **Summary:** Jin et al. report an effective qubit temperature of 35 mK.

## Group B summary

- Verdicts: 10 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
