# Phase 3: Group D, Context, novelty and outlook

### D-01: existing detectors are cyclic

**Claim (verbatim).** "Existing detectors operate cyclically, forcing a trade-off between efficiency and duty cycle." (Abstract)

**Internal evidence.** Headline: no, settled here. The sentence is motivation; no reported result rests on it. The introduction itself says nanobolometers, junction and quantum-dot detectors can operate continuously.

**Literature.** A continuous, time-resolved single-photon detector with 10% efficiency was posted in November 2025 [C-001]; a continuous quantum-dot photon counter was published in 2024 [C-002].

**Strongest reading.** Superconducting-qubit detectors with high efficiency have been demonstrated in cyclic operation.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. I; C-001; C-002
- **Would settle it:** Restrict to superconducting-qubit detectors with demonstrated efficiency.
- **Summary:** Continuous microwave detectors were reported earlier, some cited by the paper.

### D-02: junction and dot detectors lack single-shot readout

**Claim (verbatim).** "Josephson-junction-based detectors and semiconductor quantum dots convert photon absorption into a change in voltage or current but currently lack sufficiently fast readout to enable single-shot operation." (Sec. I, p. 1)

**Literature.** Ref. [21] detects individual photon-assisted tunneling events in real time, at very low efficiency [C-002].

**Strongest reading.** These platforms have not yet combined single-event readout with high efficiency and low dark rate.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-001
- **Would settle it:** Restate as low efficiency or high dark rate, with numbers.
- **Summary:** Ref. [21] reports real-time individual absorption events in quantum dots.

### D-03: first continuous single-photon-resolving detector

**Claim (verbatim).** "To the best of our knowledge, this work constitutes the first experimental demonstration of a continuously operated microwave photodetector that can resolve single photons." (Sec. III, p. 5)

**Internal evidence.** Headline: no, settled here. The claim is made in the Discussion, not in the title or abstract.

**Literature.** Basset et al. demonstrate continuous, time-resolved detection of single microwave photons (10% efficiency, 50 ns, about 1 µs dead time), arXiv v1 dated November 2025 [C-001]. Haldar et al. report a continuous counter [C-002]. A 2015 theory proposed this kind of qubit scheme [C-008].

**Alternatives.** The sentence is hedged by 'to the best of our knowledge', which does not change what the literature shows.

**Strongest reading.** This may be the first continuous qubit-based detector with efficiency near 0.5; the searches made here found no earlier one.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; C-002
- **Would settle it:** Narrow to the first superconducting artificial-molecule or qubit-based continuous detector and cite the earlier work.
- **Summary:** An earlier continuous single-photon detector exists.

### D-04: overcomes efficiency-duty trade-off

**Claim (verbatim).** "By overcoming the trade-off between efficiency and duty cycle" (Abstract)

**Internal evidence.** Loss to dead time at low flux is rate×15 µs, about 2% at the dark rate (calculation). A new trade-off with readout strength appears, which the paper states.

**Literature.** The cyclic detector of Ref. [28] has η = 0.43 including 0.84 duty cycle [C-003]; a later one reports 0.8 [C-007].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; C-003
- **Summary:** No scheduled blind window, and 0.47 compares with 0.43 (duty included) for an early cyclic detector.

### D-05: establishes detection for applications

**Claim (verbatim).** "this approach establishes continuous microwave photon detection for quantum sensing, quantum thermodynamics, and fundamental physics." (Abstract)

**Internal evidence.** NEP = ħω√Γdark/η = 2.9×10⁻²² W/√Hz (calculation, using 1.3 kHz and 0.47; the convention of [C-003], so the values compare). No application is demonstrated.

**Literature.** Cyclic transmon detectors report 1×10⁻²² [C-003] and 3×10⁻²³ W/√Hz with 30 s⁻¹ dark rate [C-007].

**Strongest reading.** The work demonstrates a continuous detector that could be developed for such uses.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III; C-007
- **Would settle it:** Report NEP and compare with cyclic detectors, or demonstrate one sensing measurement.
- **Summary:** A detector is demonstrated; no application, sensitivity figure or comparison is given, and the dark rate is far above cyclic detectors.

### D-06: mode-selective readout removes capture dephasing

**Claim (verbatim).** "Our theoretical model predicts that, in such a design, the photoncapture efficiency would be insensitive to dephasing of the monitored mode." (Sec. III, p. 5)

**Internal evidence.** Setting wφ = 0 in Eqs. (7) to (9) gives 0.894 independent of readout strength. This is a statement about an ideal design, built into the model's assumptions; it is not a demonstration.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eqs. (7)-(9)
- **Summary:** Within Eq. (7), removing the broadening of |s⟩ and |2−⟩ removes the dependence.

### D-07: dead time below 1 µs

**Claim (verbatim).** "This would also enable faster readout, which, coupled with a reset protocol, could reduce the dead time below 1 µs." (Sec. III, p. 5)

**Internal evidence.** Present figures are t_int = 5 µs, κr/2π = 1.8 MHz, η = 0.11.

**Strongest reading.** Faster readout and reset would shorten the dead time.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III
- **Would settle it:** A budget: readout time from κr and η for a stated SNR, plus reset time.
- **Summary:** No estimate of readout time or reset error is given.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
