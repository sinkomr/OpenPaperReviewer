# Phase 3: Group B: Noise filtration and multiplexing

### B-01: Simulated attenuation to 300 GHz

**Check.** The green curve stays below about -63 dB; it is a design with bulk shunts that was not the one tested.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** The green curve stays below about -63 dB; it is a design with bulk shunts that was not the one tested.

### B-02: Attenuation at transmon frequencies

**Check.** Both 10-spoke curves are near -90 to -100 dB at 5-12 GHz in simulation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** Both 10-spoke curves are near -90 to -100 dB at 5-12 GHz in simulation.

### B-03: Shunts damp plasma resonances

**Check.** The green curve lacks the resonance peaks of the blue one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** The green curve lacks the resonance peaks of the blue one.

### B-04: DAC filters control noise

**Claim (verbatim).** "We observed no measurable degradation of T ∗2 until the control noise amplitude, Inoise, exceeded the soliton injection threshold, Icrit." (Sec. III; abstract "filters control noise"; conclusion)

**Internal evidence.** Fig. 3 gives T2* ≈ 6.7 µs with 1 V noise and 1.4 µs with 4 V. No noise-off trace is shown, although the caption calls 6.7 µs the noise-free value and no noise-free number is quoted elsewhere. Only two noise levels appear, so 'until' the threshold (about 2.35 V in Fig. 5a, if the two voltage scales are the same) is an interpolation between 0.4 and 1.7 of it. The below-threshold trace is drawn only from about 1.1 µs, while its envelope starts near 0. The fall from 6.7 to 1.4 µs is called 'slightly attenuated' in the caption; it is a factor of 4.8. The noise is 9 MHz wide, so filtering at GHz frequencies rests on simulation (Fig. 2).

**Literature.** No outside source bears on it beyond those cited; none cited.

**Alternatives.** The unprotected (red) trace is on a different qubit (an ancilla) reached through a different path, with no noise-off trace for it either; a poorly calibrated or short-lived ancilla would also give a flat trace. The stated 0.14 ratio of direct to DAC-path noise power favours the DAC claim, but its derivation is not given. A DAC-coupled line that simply delivers little flux noise below threshold is the claimed effect.

**Standard practice.** P-4: a same-qubit, noise-off and noise-on comparison is the control this claim needs. P-10: number of averages not stated.

**Strongest reading.** With 1 V of 9 MHz noise on the shared DAC line, one DAC-coupled transmon shows long-lived Ramsey fringes (fitted 6.7 µs), and 4 V noise shortens them strongly.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3 and caption
- **Would settle it:** Ramsey T2* on the same DAC-coupled transmon at zero noise and at several noise amplitudes up to and past threshold, plotted over the full delay range.
- **Summary:** Protection is shown at one below-threshold noise level and 9 MHz bandwidth, without a noise-off trace; the onset is not located.

### B-05: Signal-to-noise requirement

**Claim (verbatim).** "any noisy drive with a reasonable signal-to-noise ratio that’s greater than ∼ 10 would be capable of driving the DAC without degrading transmon T ∗2 ." (Sec. III)

**Internal evidence.** The test injects noise alone, not noise on top of a gate pulse. Noise on the pulse also jitters the threshold-crossing time (Fig. 4), which changes the hold time and so the phase.

**Literature.** No outside source bears on it beyond those cited; none cited.

**Alternatives.** None that changes the verdict beyond what is said above.

**Standard practice.** See checklist items P-7.

**Strongest reading.** Noise well below threshold does not by itself launch solitons.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Fig. 3
- **Would settle it:** Benchmark gates with noise added to the drive pulse at several ratios.
- **Summary:** No noisy pulse driving a gate was tested and the figure of about 10 has no derivation.

### B-06: Unprotected qubit dephases at small noise

**Claim (verbatim).** "we see complete T ∗2 degradation (when the qubit is not protected by the DAC) for even small Inoise ≪ Icrit" (Sec. III)

**Internal evidence.** Only 1 V was applied. Against a threshold near 2.35 V this is 0.43 Icrit, not '≪ Icrit', if the voltage scales match.

**Literature.** No outside source bears on it beyond those cited; none cited.

**Alternatives.** A qubit-specific fault in the ancilla is not excluded without its noise-off trace.

**Standard practice.** See checklist items P-4, P-5.

**Strongest reading.** At 1 V the unprotected ancilla shows no fringes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 and caption
- **Would settle it:** Show the ancilla Ramsey with noise off and at several amplitudes.
- **Summary:** One level, 1 V, on an ancilla; that is about 0.4 of threshold rather than much less, and no noise-off trace is shown.

### B-07: No loss of coherence from the shared line

**Claim (verbatim).** "demonstrated that a single noisy control line can be used to drive many DACs on a single chip without degradation in the passive T1 and T ∗2 times of the qubits they control" (Sec. I)

**Internal evidence.** The only T1 value is 8 ± 0.3 µs (Sec. IV), with no comparison condition. Fig. 3 shows one DAC-coupled transmon.

**Literature.** No outside source bears on it beyond those cited; none cited.

**Alternatives.** None that changes the verdict beyond what is said above.

**Standard practice.** P-4, P-10: the statement is about many qubits; the data are one.

**Strongest reading.** One DAC-coupled transmon keeps fringes under 1 V noise on the shared line.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. I, Fig. 3
- **Would settle it:** Table of T1 and T2* for several DAC-coupled qubits with the drive line quiet and noisy.
- **Summary:** No T1 data with and without noise or DAC are shown, and T2* is shown for one qubit.

### B-08: Below-threshold pulses are rejected

**Check.** Below about 2.35 V P(1) stays at its baseline for all N; "relaxation" here means excitation from |0⟩.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a
- **Summary:** Below about 2.35 V P(1) stays at its baseline for all N; "relaxation" here means excitation from |0⟩.

### B-09: Native multiplexing

**Claim (verbatim).** "We introduce a superconducting digital-to-analog converter (DAC) that filters control noise, provides native multiplexing" (Abstract)

**Internal evidence.** All 30 DACs share one drive line and fire together (Sec. IV). Sec. IV says rejection 'confirms the capability of the DAC to multiplex the input, for example, in a crossbar arrangement'. A crossbar also needs the threshold spread across DACs to be small compared with the margin between half-select and full-select drive; no spread is reported.

**Literature.** Bunyk et al. [C-006] describe addressed flux DACs driven by SFQ pulses, a different device; it does not show addressing of this one.

**Alternatives.** Sec. III ties 'native multiplexing' to 'a below threshold pulse attenuation factor of order 103'. In that narrow sense the property is shown (Figs. 4, 5a). The abstract's wording says the DAC provides multiplexing, which needs one DAC selected and others not; that was not done.

**Standard practice.** See checklist items P-7.

**Strongest reading.** The DAC has a sharp threshold with no measurable effect below it, which is the property a multiplexing scheme would use.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III-IV, Fig. 5a
- **Would settle it:** Drive two or more DACs in a coincidence (crossbar) scheme and measure selected and half-selected qubits.
- **Summary:** Below-threshold rejection is shown; selective addressing of one DAC among several was not done.

## Group B summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-09
- Registry changes made in this phase: none
