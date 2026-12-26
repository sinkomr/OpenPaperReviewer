# Phase 3: Group B, Ge2Sb2Te5 attenuation control

### B-01: GST programmable attenuation

**Claim (verbatim).** "Ge2 Sb2 Te5 enables programmable attenuation" (Abstract; Fig. 1D-F)

**Checks.** Fig. 1D: 1.3 to 5.0 to 18.6 mV, steps of 11.7 and 11.4 dB. Fig. 1E: about 12 and 11 dB. Fig. 1F: four cycles with about 14 dB range and intermediate levels. Ordinary alternatives (pad or IDT damage, relay drift) would not reverse on recrystallization. Recrystallized floors rise from about -33 to -31 dB over four cycles, which leaves the claim intact. One device. (checklist P-11, P-18)

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Abstract; Fig. 1D-F
- **Summary:** Large, repeatable steps in time and frequency domain, of the size the mechanism predicts.

### B-02: Attenuation contrast value

**Claim (verbatim).** "The resulting attenuation contrast of ≈ 5 · 10−2 dB/𝜇m corresponds to an interaction length of only 200 µm for 10 dB attenuation." (p. 5)

**Checks.** Steps of 11 to 12 dB over switched spots about 180-200 µm across give 0.055 to 0.065 dB/µm, below the predicted peak of 0.067 dB/µm at 363 MHz. No uncertainty is quoted (P-3) and the switched length of spot 2, which overhangs the patch in the inset, is not stated. (checklist P-3, P-15)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Summary:** Recomputes from the figures within the reading accuracy.

### B-03: Transmission settling time

**Check.** Read from Fig. 1D: overshoot at 0.22 µs, steady level by about 0.3 µs (±0.05). 500 µm / 3900 m/s = 128 ns per pass. The attribution to propagation is consistent with the simulated cooling (Fig. S1).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The trace settles at about 0.3 µs, consistent with transit across a 500 µm patch and one reflection.

### B-04: Cooling time bound

**Check.** Fig. S1b shows the average GST temperature near ambient by about 100 ns and below about 400 K by 10 ns. The supplement words the tail as "hundreds of nanoseconds". Temperature-independent constants are stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The simulated film is near ambient by about 100 ns.

### B-05: Mechanism in the GST device

**Claim (verbatim).** "In its crystalline state, Ge2 Sb2 Te5 strongly attenuates the SAW because its conductivity lies near the maximum of acoustoelectric attenuation" (p. 5)

**Checks.** The measured contrast (B-02) is 80-100 % of the predicted peak. The conductivity comes from ref. 30, whose abstract [C-005] gives no values, so the placement of these films on the curve rests on the magnitude match. Elastic contrast is the ordinary alternative; with a 30 nm film it cannot give 0.06 dB/µm as dissipation without conversion, which the paper does not test. (checklist P-7, P-21)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1A, Fig. 1E; C-005
- **Summary:** Magnitude matches the acoustoelectric peak; the conductivity of these films was not measured.

### B-06: Retention of programmed levels

**Claim (verbatim).** "In all cases, the programmed transmission is retained without continuous control." (p. 5)

**Checks.** Each point of Fig. 1F is read after the pulses end. No elapsed time or drift measurement is shown (P-24), so the data establish retention only over the unstated read delay; long-term retention rests on the known behaviour of these materials. A retention measurement is a note here, not a reason to lower the verdict. (checklist P-24)

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Summary:** Levels are read with no programming stimulus applied; PCM non-volatility is established, though no retention time is given.

## Group B summary

- Verdicts: 6 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
