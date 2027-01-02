# Phase 3: Group D

### D-01: influence out to 150 nm

**Claim (verbatim).** "Within the sensitivity of the work we report here, single charge trapping can affect quantum dots as far away from the trapping site as 150 nm can be seen in both the experimental data and from the simulation in Fig. 3(a)."

**Internal evidence.** Fig. 4a (cited as Fig. 3(a)) shows a small but non-zero ΔQ0 at |X| = 150 nm. No measurement gives the position of any trapped charge, so the experimental data cannot show the distance.

**Literature.** None.

**Alternatives.** —

**Standard practice.** P-16.

**Strongest reading.** The model predicts detectable shifts out to about 150 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** Correct the figure reference and drop 'experimental'.
- **Summary:** The simulation shows it; the experiment cannot locate trapping sites.

### D-02: jumps large enough to matter

**Claim (verbatim).** "The magnitude of the offset charge jumps is large enough that they would result in a significant shift in a qubit’s gate voltage operating point."

**Internal evidence.** With the paper's 2 mV = 0.04 e, a typical 0.06 e jump is about 3 mV; means are 0.08–0.17 e. Measured on sensor-style dots at 3.1 K, not on operated qubits.

**Literature.** [40] gives quadratic growth of error with rotation miscalibration [C-001].

**Alternatives.** —

**Standard practice.** P-12.

**Strongest reading.** Shifts of this size would require retuning.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 3
- **Summary:** Measured jumps of 0.02–0.5 e correspond to millivolt-scale gate shifts.

### D-03: 2 mV gives 5.7%

**Claim (verbatim).** "we estimate that shifting the entire calibration curve by 2 mV (0.04 e) will result in a 5.7% error in rotation angle for a single qubit."

**Internal evidence.** Eq. 6 of [40] with A = 24.24, B = 59.29, θmax = 32.96 gives dV/dθ = 2A[1/(θmax−θ) + 1/(2θ)]: at θ = 2π, 5.7 mV/rad, so 2 mV = 0.35 rad = 5.6% of 2π; at π it is 9.3 mV/rad, 6.8% of π.

**Literature.** [40] read as arXiv:1812.02693v1.

**Alternatives.** —

**Standard practice.** P-4: state the angle.

**Strongest reading.** Errors of several percent in angle.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** Reproducible from the cited curve near a 2π rotation; the angle used is not stated.

### D-04: electrons predominantly trapped

**Claim (verbatim).** "We find that there is a preference in the sign of charge trapped close to the dots for this device: electrons are predominantly trapped."

**Internal evidence.** Fig. 3: 1807 of 2136 positive. Sign convention: Sec. II and Fig. 1c. A departing hole gives the same sign, which the data cannot distinguish.

**Literature.** None.

**Alternatives.** Hole detrapping (same sign).

**Standard practice.** P-8.

**Strongest reading.** Net negative charge accumulates near the dots in this device; stated for this device.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 3
- **Summary:** About 85% of light-induced jumps have the sign of added negative charge.

### D-05: one event affects both dots

**Claim (verbatim).** "For closely spaced dots, both dots can simultaneously be affected by a single charge trapping event."

**Internal evidence.** Figs. 6 and 7 show about 20–26 coincidences above the chance level (B-01). Independent carriers from the same pulse are part of that chance level, so the excess points to a common cause within 20 ms. Fig. 4a shows that one electron can shift two nearby dots. The claim says "can", so it does not need every listed pair to be real (that is B-09).

**Literature.** [C-009] attributes correlated jumps to many charges released by one gamma event, a different source.

**Alternatives.** Chance (excluded for the excess); a common electrical disturbance, not tested but unlikely to give mostly same-sign positive steps.

**Standard practice.** P-12, P-22.

**Strongest reading.** As written: an inference from the timing excess and the electrostatics, which is adequate for a statement of possibility.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4a, 6, 7
- **Summary:** A timing excess over chance and the simulated range of one electron support the possibility stated.

### D-06: trapping within hundreds of nm, likely at interface

**Claim (verbatim).** "These results are consistent with the interpretation of charge trapping within a few hundred nanometers of the dots, likely at the semiconductor-oxide interface"

**Internal evidence.** Jump sizes of 0.03–0.25 e need a charge close to the dot (Fig. 4a). 'Consistent with' and 'likely' are hedged; other depths within a few hundred nm are not excluded and the claim does not exclude them.

**Literature.** Interface trapping: [22], [25], [39], [38].

**Alternatives.** Other nearby traps.

**Standard practice.** P-8.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** Hedged wording matches what electrostatics allows.

## Group D summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
