# Phase 3: Group C, GeTe phase control and acoustoelectric current

### C-01: Resistance contrast

**Check.** log10(5e6/45) = 5.0 (four-point); two-point gives about 4.5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Four-point data run from about 45 Ω to 5e6 Ω.

### C-02: Reflectivity contrast

**Check.** (0.96 - 0.72)/0.72 = 33 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Plateaus at 0.72 and 0.96 differ by about a third of the lower value.

### C-03: Phase contrast and theory

**Claim (verbatim).** "This resistance contrast translates into a SAW phase contrast of approximately 0.55 𝜋 (3.7 · 10−3 𝜋/𝜇m), in good agreement with the theoretical value for the insulating and conducting limits" (p. 6, Fig. 2C)

**Checks.** Read from Fig. 2C: -0.30 to 1.45 rad = 0.56 π; /150 µm = 3.7e-3 π/µm. Prediction: 2π × 305e6 × 150e-6 / 3979 × 0.0265 = 1.91 rad = 0.61 π, so measured is about 92 % of the limit. Fig. S2 repeats it. Thermal or mechanical alternatives would not reach the short-circuit limit this closely. (checklist P-13, P-15, P-21)

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 6, Fig. 2C
- **Summary:** Measured 1.75-1.8 rad against 1.85-1.9 rad predicted, reproduced over about 40 cycles.

### C-04: Low-loss phase modulation

**Claim (verbatim).** "GeTe provides low-loss phase modulation." (Abstract)

**Checks.** Fig. 2C: 0.56 π with 1.8 dB between the end states; Fig. 4C: overlapping S21. Partly switched states reach -25 dB (about 4 dB below the best state), which the paper discusses. "Low-loss" refers to state-dependent loss; absolute insertion loss is -11 to -23 dB, set mainly by the transducers. (checklist P-11)

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Abstract
- **Summary:** State-dependent loss is under 2 dB in the delay line and not visible in the 660 µm waveguide.

### C-05: Transmission difference between end states

**Claim (verbatim).** "with a difference in transmission of only about 1 dB between the fully amorphous and crystalline states." (p. 6)

**Checks.** Enlarged Fig. 2C: amorphous plateau -21.2 dB, crystalline plateau -23.0 dB (±0.1) in every cycle shown: 1.8 dB, or 20 % more amplitude, not 1 dB (about 12 %). (checklist P-14, P-16)

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** Quote the end-state difference from the plotted data.
- **Summary:** Fig. 2C shows about 1.8 dB.

### C-06: Impedance mismatch explanation

**Claim (verbatim).** "a slightly lower transmission in the crystalline state may arise from an acoustic impedance mismatch at the interfaces between the bare substrate and the conducting film." (p. 6)

**Checks.** The velocity step is Δv/v = K²/2 = 0.027, so the amplitude reflection per interface is r ≈ Δv/2v = 0.013. Two interfaces adding in phase give |r_tot| ≈ 0.027 and a transmission change of -10 log10(1 - 0.027²) = 0.003 dB. The paper hedges with "may" and runs no test. Alternatives not examined: electrode or W-pad geometry of the probe device, beam steering or diffraction, IDT-probe multiple reflections. (checklist P-7)

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6 and the estimate in this block
- **Would settle it:** A frequency sweep with time gating, or an FE model of the probe device in both states.
- **Summary:** A first-order estimate gives a mismatch loss hundreds of times below the 1.8 dB seen.

### C-07: Current scaling

**Claim (verbatim).** "the measured acoustoelectric current scales with the squared SAW excitation voltage and increases monotonically with conductivity" (pp. 6-8, Fig. 2D, E)

**Checks.** Fig. 2D is linear in U² at four temperatures (6.5 to 21.6 nA at 64 V²). The "conductivity" values of Fig. 2E at those temperatures have no stated source (no method, no data). What is shown is a monotonic rise with temperature. From 298 to about 335 K current rises 3.3 times while the plotted sheet conductivity rises about 5.7 times. (checklist P-2, P-16)

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 6-8, Fig. 2D, E
- **Would settle it:** Show the measured σ(T) of the amorphous film with the current data.
- **Summary:** U² scaling and rise with temperature are shown; the conductivity behind "with conductivity" has no described measurement.

### C-08: Current verifies the mechanism

**Claim (verbatim).** "supporting the proposed modulation mechanism." (pp. 6-8)

**Checks.** The paper cites a relation tying a drag current to attenuation and intensity [C-011]; only its abstract was read, so the relation itself is unverified here. But RF pickup rectified at contacts and SAW- or RF-heating thermovoltage are also proportional to U² and can grow with temperature. No reversal of the SAW direction, off-passband drive or blocked-path control is reported (P-22). The phase result C-03 supports the mechanism independently, so this finding does not touch it. (checklist P-6, P-22)

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2D; C-011
- **Would settle it:** Drive from the opposite IDT (current must change sign) and off the IDT passband at equal voltage (current must vanish).
- **Summary:** Consistent with an acoustoelectric current, but rectification or heating also scale as U² and are not excluded.

### C-09: Phase unaffected by extended cycling

**Check.** End values stay near -0.3 and 1.45 rad across about 40 cycles on one device.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. S2 shows stable phase end values through the sequence.

### C-10: Film electrical properties intact

**Claim (verbatim).** "the electrical properties themselves were still intact and capable of modulating the SAW phase throughout the full sequence of experiments without any sign of degradation." (p. 27)

**Checks.** The phase saturates once σ is far above or below σ_M ≈ 2e-6 S, so it is blind to large conductivity changes in either limit. Resistance readings were lost or rose. Established: the SAW-relevant part of the film still crosses σ_M. (checklist P-7)

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 27
- **Would settle it:** Electrical measurement of the cycled film with fresh contacts.
- **Summary:** The phase shows the film still switches between screening and non-screening, not that its conductivity is unchanged.

## Group C summary

- Verdicts: 5 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
