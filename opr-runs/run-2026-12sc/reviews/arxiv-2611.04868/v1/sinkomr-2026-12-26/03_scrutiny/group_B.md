# Group B: spectroscopy and excited-state relaxation

### B-01: avoided crossings

**Check.** Fig. 2a and Fig. S12a show both crossings with the fitted model overlaid; a spurious line near −203 MHz is identified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in the raw map.

### B-02: n̄ and resonance positions from spectroscopy

**Claim (verbatim).** "Both the resonance markers and photon-number contours are determined independently from spectroscopy" (Fig. 3a)

**Internal evidence.** A two-parameter fit (g21, drive calibration) with stated dip-selection rules (S3); n̄ error from K; drive calibration follows a simulated transmission curve over a factor of five (Fig. S4). At the Fig. 3 bias, L/5K = 216/(5×1.97) = 21.9 (readout) and (L + 110)/(5K) = 33.1 (filter), against 22.4 and 33.8 quoted: consistent.

**Alternatives.** n̄ is model-derived; an error in K moves it proportionally, which the paper states.

**Standard practice.** An independent photon-number calibration (for example Rabi frequency against drive, Fig. S8) is partly available. One inconsistency: Fig. S12 parameters give δb + 2Δ = 93.5 + 129.4 = 222.9 MHz and S6 gives 224.1 MHz, against L = 216 MHz in Table S1 at the same nominal bias; S3B assigns ±0.2 MHz to ωa. This does not change the claim of independence from the lifetime data.

**Strongest reading.** The values come from spectroscopy and a model, not from lifetime data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: S3, Figs. S4, S10
- **Summary:** Calibration is independent of the lifetimes; a few-MHz detuning mismatch between sections is noted.

### B-03: relaxation time reaches 2/κb

**Claim (verbatim).** "On resonance, the relaxation time drops to (κb /2)−1 , the strong-coupling limit set by the readout linewidth" (p.4)

**Internal evidence.** 2/κb = 2/(2π×0.645 MHz) = 0.49 µs. Fig. 2d filled points reach about 0.6 ± 0.1 µs (read). The difference is within what a finite number of drive settings and fit errors allow.

**Alternatives.** Open symbols near 1/κb reflect ramping through the crossing, which converts the excitation into a readout photon; they are not on-target T1 values, and the caption marks them.

**Strongest reading.** T1 reaches about 2/κb to within some 25 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Summary:** Read values agree with the limit to about 25 %.

### B-04: relaxation shows cooling

**Claim (verbatim).** "This directly demonstrates that the readout resonator cools the first excited manifold." (p.4)

**Internal evidence.** Fig. 2d shows faster relaxation. Cooling in the sense of a lower steady-state excited population requires nth,b < n̄th (S8C, Eq. S22). The population was measured only off resonance (p1 = 12.6–13.9 %, S6), and nth,b is not measured.

**Alternatives.** A readout mode as hot as the oscillator bath would speed relaxation and heating together; its higher frequency makes this unlikely.

**Standard practice.** Population measured on and off resonance (P-11).

**Strongest reading.** The readout resonator opens a fast relaxation channel; a population reduction is expected, not measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d; S6; S8C
- **Would settle it:** p1 measured at the resonance.
- **Summary:** Faster relaxation is shown; reduced population is not measured.

### B-05: cooling of higher levels

**Claim (verbatim).** "Cooling is not limited to the first excited manifold." (p.4)

**Internal evidence.** Multilevel anticrossings (Fig. S12) and a simulation of time to first readout-photon loss that omits the oscillator's own decay (Fig. S13c). No higher-rung relaxation or population measurement.

**Alternatives.** Hybridisation without net cooling if nth,b were large; unlikely.

**Strongest reading.** Higher rungs hybridise with the readout mode, and a model says they drain fast.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. S12, S13
- **Would settle it:** relaxation of the second excited manifold at the resonance.
- **Summary:** Higher-level cooling rests on spectroscopy and simulation.

### B-06: filter anticrossings

**Check.** Fig. S14 shows the −δp and −2δp crossings with a fitted g21(p)/2π = 0.446 MHz. The wording "supporting" matches this evidence; no relaxation measurement was made through the filter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Spectroscopy shows the hybridisation with the filter.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
