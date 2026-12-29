# Phase 3: Group B

### B-01: Multiplexed four-qubit protocol

**Check.** Sec. III and Supp. C describe the firmware change and the conditional reset; Fig. 2 shows simultaneous triggers. Only Q1 and Q2 are analysed, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Described and illustrated; reset details are deferred to an unpublished reference.

### B-02: Previous efficiency below 10%

**Check.** The published [13] reports (8.0±0.7)% for γ rays from Th sources, against Geant4 rates [C-001]. It also reports about 10% from background rates at 74 µs sampling and 19% at 40 µs, so "below 10%" holds for the γ-source figure, not for every efficiency in that work. The "approximately 100 keV" average deposit was not found stated in the text of [13]; this part was not verified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** The earlier work reports 8% for Th γ rays (19% for background at faster sampling); the 100 keV average was not found stated.

### B-03: More than 40% gain on earlier data

**Claim (verbatim).** "this selection technique was tested on data published in Refs. [13], yielding an efficiency improvement larger than 40% compared to that work." (Sec. IV)

**Internal evidence.** Fig. S6: present/previous rate ratios, read from the panel, are about 1.41, 1.48, 1.61, 1.61, 1.61 and 1.88 (40–74 µs). The number of selected events does rise by more than 40%.

**Literature.** Blue points agree with the rates in [C-001] (9.1×10⁻³ s⁻¹ at 40 µs).

**Alternatives.** More selected events is not the same as higher efficiency: added events may be noise. No noise-only or shielded dataset is re-analysed with the new selection (P-5).

**Standard practice.** Report the background acceptance of both selections on the same data.

**Strongest reading.** The new selection keeps at least 40% more events from the earlier data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S6; C-001
- **Would settle it:** Apply both selections to the shielded LNGS run of the earlier work.
- **Summary:** The event yield rises by over 40%, but the extra events are not shown to be radiation.

### B-04: Missed events not lost to noise

**Claim (verbatim).** "These missing events are unlikely to be lost because of random noise fluctuations, since the selected event population is efficiently separated from the background" (Sec. V)

**Internal evidence.** Fig. S5 shows selection efficiency near 0.96 and background acceptance near 10⁻⁵ for events that already triggered, under a fitted Gaussian signal model. It says nothing about interactions that never give four consecutive zeros, give no coincidence, or fall outside accepted traces. The paper's own constant term C is 0.033–0.077 s⁻¹, 6–15 times the 5.3×10⁻³ s⁻¹ lab rate, so non-source events survive selection at a rate comparable to the signal late in the run.

**Literature.** [C-001] found noise-induced triggers to be the dominant difficulty with this protocol.

**Alternatives.** Missed events may produce 0–3 consecutive zeros because of readout errors, weak response or spatial dependence; nothing separates these. The paper's own combination of two qubits, introduced to recover weak signals immersed in noise (Supp. G) and reporting 51% against 34–39%, itself implies that a single qubit loses some events to noise.

**Standard practice.** Measure trigger efficiency versus energy or injected signal (P-13).

**Strongest reading.** Among triggered events, the P_S cut removes few of those matching the fitted signal population.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S5, Fig. 3, Sec. II
- **Would settle it:** NTD–qubit time matching: show the qubit zero-count distribution for every NTD event.
- **Summary:** The separation shown applies only to triggered events; losses at the trigger are not addressed, and a large constant background survives selection.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
