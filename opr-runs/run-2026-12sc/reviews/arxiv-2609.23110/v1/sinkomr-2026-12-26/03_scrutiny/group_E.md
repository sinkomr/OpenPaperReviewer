# Phase 3: Group E, Calibration and operation

### E-01: Recoil-phonon efficiency 0.2 within 1 mm

**Claim (verbatim).** "We find εR ≈ 0.2 for events occurring within 1 mm of the TES" (App. D, p. 12; Fig. 6)

**Internal evidence.** Events are sorted by amplitude and assigned equal-volume elements, so the decrease with distance is assumed, not measured. The early step edges of Fig. 6, measured on the embedded image (about ±0.005 mm), are 0.88, 1.11, 1.27, 1.39, 1.50, 1.68, 1.76, 1.83 mm: (r/0.88)^3 = 1, 2.0, 3.0, 4.0, 5.0, 7.0, 8.0, 9.0 (7 has a doubled step with a small kink). This is the spacing of one element per step. Only the first two steps (0.175 and 0.115) reach inside 1 mm, so the value rests on the one or two largest-amplitude events. The implied element volume (1.4 mm3 for a hemisphere) would give about 5,000 elements, not the stated 10^4; if each step were two events, the number within 1 mm would still be only a few (10^4 x 2.1 mm3 / 7.1 cm3 is about 3).

**Literature.** Not applicable.

**Alternatives.** Such an event could be pile-up, a direct hit on the sensor or a cosmic-ray track.

**Standard practice.** Quote a percentile over many events, with uncertainty, or simulate phonon transport. (P-18, P-19, P-20)

**Strongest reading.** The few largest K-line events deposit about 0.1 to 0.18 of their recoil energy in the TES, and most events deposit far less.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; App. D
- **Would settle it:** Plot the amplitude distribution with event counts and give eps_R for a stated number of top events, or a phonon-transport simulation.
- **Summary:** The value within 1 mm rests on a handful of events at most, under an assumed amplitude-distance ordering.

### E-02: NTL efficiency and 5 sigma threshold

**Claim (verbatim).** "These values enable the TES to reach a 5σ single e-h threshold for Ge biases above approximately 20 V." (App. D, p. 12)

**Internal evidence.** At 20 V one pair is about 0.094 x 20 = 1.9 eV; 5 x 0.325 eV = 1.6 eV. The Fig. 5(d) pulse integral agrees with eps_NTL near 0.087. Eq. (1) is stated for biases of 50 V and above, and resolution degrades below 30 V (Sec. III); no 20 V spectrum or trigger efficiency is shown.

**Literature.** Not applicable.

**Alternatives.** Space charge at low bias raises the threshold.

**Standard practice.** Trigger-efficiency curve. (P-4, P-16)

**Strongest reading.** As an estimate from noise and efficiency.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: App. D; Eq. (1); Fig. 5(d)
- **Summary:** Consistent arithmetic from the stated efficiency and noise.

### E-03: Efficiency decrease from charge under SU-8

**Claim (verbatim).** "The observed decrease of εNTL with bias is attributed to charge accumulation beneath the SU-8 sub-layer of the field-shaping electrode" (App. D, p. 12)

**Internal evidence.** No ramp-history comparison, field simulation with charge, or second device is shown.

**Literature.** Not applicable.

**Alternatives.** Bias-dependent phonon losses or different high-field phonon spectrum.

**Standard practice.** Compare after different ramp histories or thermal cycles. (P-8)

**Strongest reading.** eps_NTL falls by about 15% from 15 to 90 V.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. D
- **Would settle it:** Measure eps_NTL after regeneration with and without a high-voltage ramp.
- **Summary:** Mechanism is proposed without a test.

### E-04: Recoil contribution negligible for ionizing events

**Claim (verbatim).** "the recoil-energy contribution to the TES signal is significantly smaller than the NTL component for ionizing events and can generally be neglected." (App. D, p. 12)

**Internal evidence.** E_R/E_NTL = 3/60 = 1/20. Weighted by efficiency it is below 1% for typical positions (eps_R below 0.01 beyond about 3.5 mm) and about 12% only next to the TES.

**Literature.** Not applicable.

**Alternatives.** None for gamma events away from the TES.

**Standard practice.** Adequate. (P-16)

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (D2); Fig. 6
- **Summary:** Ratio arithmetic is correct and the position caveat is small.

### E-05: Space charge leaves peak positions fixed

**Claim (verbatim).** "Despite the progressive degradation of the 71 Ge X-ray emission lines, the positions of the single e-h laser peaks remain stable throughout the run." (App. E, p. 13; Fig. 7)

**Internal evidence.** Fig. 7(b) peaks of first and last hour coincide. Mean occupancy computed from the read heights and Eq. (2) widths is 1.75 and 1.35, matching the stated 1.72 and 1.36. Only two hours are compared.

**Literature.** Not applicable.

**Alternatives.** Laser drift changes occupancy only, as the paper notes.

**Standard practice.** Adequate. (P-17)

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7(b)
- **Summary:** Fig. 7(b) shows unchanged positions; occupancies recompute.

## Group E summary

- Verdicts: 3 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
