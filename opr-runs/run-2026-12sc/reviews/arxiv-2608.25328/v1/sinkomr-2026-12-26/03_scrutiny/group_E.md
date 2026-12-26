# Phase 3: Group E, Comparisons, attribution and outlook

### E-01: Priority

**Check.** The design paper [C-002] reports operation without magnetic shielding but no field sweep. A search did not surface an earlier study; this is not proof of absence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** C-002
- **Summary:** No earlier field study was seen in the design paper opened; the search was not exhaustive.

### E-02: Comparison with the earlier field study

**Claim (verbatim).** "Our results show higher gain over a band extending to higher frequencies, above 9 GHz, and while maintaining gain at higher magnetic field strengths when oriented parallel to the device plane." (p. 2)

**Internal evidence.** This paper reports pump on/off gain; no insertion loss against in-plane field and no noise.

**Literature.** [C-001] reports true gain, which includes insertion loss, averaged over its bandwidth, with pump settings optimised for SNR improvement in 4–8 GHz: about 15 dB at zero field, about 3–8 dB at 0.5 T depending on sweep direction (read from its Fig. 3b, ±2 dB), and useful SNR improvement to 0.35 T. Its insertion loss is about 3 dB at zero and larger in field. The two designs also target different bands.

**Alternatives.** Part of the apparent advantage is the difference in gain definition and optimisation target.

**Standard practice.** Compare the same quantity, or convert (P-11).

**Strongest reading.** This device shows on/off gain above 10 dB at fields (to 1.25 T) beyond those where the earlier device's true gain is small; the size of any advantage is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; paper: p. 4, on/off measurement
- **Would settle it:** True gain and SNR improvement of this chip against in-plane field.
- **Summary:** The comparison sets on/off gain against the earlier work's true gain at settings optimised for signal-to-noise.

### E-03: Width and out-of-plane field

**Claim (verbatim).** "The out-of-plane behavior may be attributed to our larger feature sizes" (p. 4)

**Internal evidence.** Width 1 µm here against 340 nm in the comparison device.

**Literature.** With the formula in [C-001], entry fields are 6.7 mT (1 µm, ξ 3.8 nm) and 43 mT (340 nm, ξ 4.9 nm), matching the order of the observed thresholds.

**Alternatives.** The ground planes also differ (200 vs 350 nm Nb), as do field histories.

**Standard practice.** A width series would test it.

**Strongest reading.** As written ("may be").

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; paper: p. 2
- **Summary:** The strip-width estimate of the entry field reproduces the order of the difference.

### E-04: Thickness and in-plane field

**Claim (verbatim).** "The in-plane behavior may be attributed to these amplifiers having thinner films (10nm vs 35nm40 ), which naturally enhances the upper critical field41 ." (p. 4)

**Internal evidence.** No in-plane loss data and no alignment measurement (p. 2 says no orientation sensors).

**Literature.** [C-001] attributes its in-plane loss to vortices in the Nb ground plane, partly from misalignment (estimated below 2°, possibly more), or to pair breaking by screening currents, not to the strip's upper critical field.

**Alternatives.** Misalignment: a tilt of 0.5° at 1.5 T gives 13 mT perpendicular, comparable to the perpendicular field that removes gain here. Also the thinner ground plane, and on/off against true gain.

**Standard practice.** Quantify alignment (P-14).

**Strongest reading.** The thinner film is one candidate among several.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: p. 2
- **Would settle it:** Rotate the parallel chip through the field plane, or use the x and y coils to null the perpendicular component.
- **Summary:** Alignment, ground plane and gain definition differ too and are not separated.

### E-05: Dissipation model

**Claim (verbatim).** "a plausible model is that the magnetic field creates additional microwave dissipation consistent with GR vortex depinning dynamics. This counteracts the amplification along the transmission line, reducing the peak gain but roughly preserving the overall shape" (p. 5, conclusion)

**Internal evidence.** Fig. 2 shows field-induced loss for ⊥, with depinning-like frequency dependence and stated departures. No unpumped transmission is shown for ∥, whose gain is the headline, and no calculation links the measured loss to the gain reduction.

**Literature.** [C-001] also finds vortex-related loss in a similar stack.

The conclusion offers this only as "a plausible model" (p. 5), so a statement that loss was measured out of plane only is enough.

**Alternatives.** Pair breaking by in-plane field, change in I*, trapped flux.

**Standard practice.** Loss in the same orientation and a gain model that includes it (P-5).

**Strongest reading.** Out of plane, vortex dissipation is a plausible cause of gain loss; in plane it is untested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; Fig. 4
- **Would settle it:** In-plane unpumped |S21| against field and frequency.
- **Summary:** Loss was measured only out of plane; the in-plane gain reduction has no loss data.

### E-06: Outlook

**Claim (verbatim).** "It is our expectation that KTWPAs will expand the accessibility of quantum-limited RF measurements in the presence of Tesla-scale fields." (Abstract)

**Internal evidence.** No noise or SNR measurement. The conclusion says a follow-up will measure gain and noise.

**Literature.** [C-001] finds SNR improvement falling in field while gain holds, so gain alone does not show noise performance.

**Alternatives.** Not applicable.

**Standard practice.** Noise or SNR improvement in field (P-12).

**Strongest reading.** Gain survives in in-plane fields, which motivates a noise measurement.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5
- **Would settle it:** System noise against in-plane field.
- **Summary:** Stated as an expectation; noise was not measured and the paper says a follow-up will.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
