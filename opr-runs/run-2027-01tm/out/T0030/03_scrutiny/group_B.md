# Phase 3: Group B, Magnetism and longitudinal transport

### B-01: Curie temperatures

**Check.** Fig. 2a shows four ferromagnetic-like upturns between about 15 and 18 K, consistent with the quoted values. The criterion for TC is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Transitions in Fig. 2a agree with the quoted range.

### B-02: Saturation moments

**Claim (verbatim).** "The saturation magnetization MS decreases from 3.0 μB/f.u. for A1 to 2.6 μB/f.u. for A4 as Si content increases" (§3, p. 8, Fig. 2b)

**Internal evidence.** Fig. 2b reads 3.0, 3.0, 2.83 and 2.58-2.60 µB/f.u. (±0.05). Converting with each EDS formula mass (1 µB/f.u. = 5585/M emu/g) gives about 87.7, 87.4, 83.0 and 75.6 emu/g. Fig. 4(e-g) agree for A1-A3 (89, 88.4, 83.3), but Fig. 4h gives A4 only 70.7 emu/g at 2 K, or 2.43 µB/f.u., 7 % below Fig. 2b.

**Literature.** The free-ion Pr3+ value is 3.2 µB (textbook value, not checked against a source here); A4 sits well below it.

**Alternatives.** A different crystal, mass or field for the Fig. 4h magnetization.

**Standard practice.** One MS value per sample, or a statement of the crystals used (P-9).

**Strongest reading.** MS falls from about 3.0 to about 2.4-2.6 µB/f.u. across the series.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b p. 28; Fig. 4h p. 30
- **Would settle it:** The A4 M(H) data behind Fig. 4h.
- **Summary:** Trend holds; the A4 value differs between Fig. 2b and Fig. 4h.

### B-03: Resistivity and RRR

**Check.** Fig. 2c reads ρ(2 K) ≈ 30, 22, 77, 175 µΩ cm and ρ(300 K) ≈ 95, 81, 130, 235; the ratios (3.2, 3.7, 1.69, 1.34) agree with the quoted RRR within reading error. Geometric-factor uncertainty is not stated (P-2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Values recompute from Fig. 2c.

### B-04: Same recipe as ref. 34

**Claim (verbatim).** "consistent with previously reported results in PrAlSi prepared from the same nominal ratio and identical growth process [34]" (§3, p. 9)

**Internal evidence.** The paper's recipe is 1050 °C for 12 h, then 2 °C/h to 750 °C (p. 5).

**Literature.** Lyu et al. [C-005] used 1:1:10, 1150 °C for 2 h, cooling to 750 °C in 100 h and a 2-day dwell: not an identical process. Their crystal from that nominal ratio was PrAl1.13Si0.87, refined in I41/amd, with RRR ≈ 3.8. The resistivity ratio does agree; the composition (Al/Si ≈ 1.30 against 0.96 for A2) does not.

**Alternatives.** Not applicable.

**Standard practice.** State the differences in growth and composition.

**Strongest reading.** The same 1:1:10 nominal ratio in an earlier flux growth gave a similar RRR but a markedly different composition.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §2, p. 5; C-005
- **Would settle it:** The sentence corrected, with the earlier composition stated.
- **Summary:** The cited growth schedule and resulting composition differ.

### B-05: A2 magnetoresistance

**Check.** Fig. 2d shows about 110 % at ±5 T, symmetric and close to linear above 0.5 T, against 7 % or less for the other three. Linear MR in PrAlSi is also reported by Lyu et al. [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown directly in Fig. 2d.

### B-06: Departure from A2 adds disorder

**Claim (verbatim).** "deviating from the Al/Si ratio of A2 (~0.96) introduces additional chemical disorder" (§3, p. 9)

**Internal evidence.** A3 and A4 have much higher ρ0 and lower RRR than A2. A1 deviates too, yet has ρ0 30 against 22 µΩ cm, and the paper says on p. 9 that A1 and A2 show no substantial extra disorder. Disorder is not measured, and ρ0 also depends on carrier density and effective mass, which differ by large factors. Al+Si deficiency (A-01) is no smaller in A2 than in A1 or A3.

**Literature.** No source is cited.

**Alternatives.** Band-structure changes of n and m* at fixed scattering time; one crystal per batch with its own defects.

**Standard practice.** Quantum-oscillation Dingle temperatures or structural defect measurements.

**Strongest reading.** The two Si-richer crystals, A3 and A4, have more resistive, lower-RRR transport.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3, p. 9, Fig. 2c
- **Would settle it:** A defect or scattering-time measurement on all four compositions.
- **Summary:** Holds for A3 and A4 as inferred from ρ0; not for departure in either direction.

### B-07: MR loss not a scattering effect

**Claim (verbatim).** "MR suppression in this system cannot be attributed simply to changes in scattering rate" (§3, p. 10)

**Internal evidence.** The argument is that A1 and A2 have similar ρ0 but very different MR. But 1/τ = n e² ρ/m, and the paper's own n for A1 (1.5×10^21 cm^-3) is about 4.5 times A2's (3.4×10^20). At equal effective mass, A1's scattering rate is then about 6 times A2's, matching its mobility of 137 against 843 cm²/Vs. Similar ρ0 does not mean similar scattering.

**Literature.** Textbook Drude relation; no source is cited by the paper.

**Alternatives.** A1's small MR follows from µB ≈ 0.07 at 5 T (µ = 137 cm²/Vs), against about 0.4 for A2.

**Standard practice.** Compare mobilities, not resistivities (P-10).

**Strongest reading.** A1's MR is much smaller than A2's; its lower mobility is a sufficient first explanation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c,d; Fig. 3c,d; p. 11
- **Would settle it:** τ from quantum oscillations for A1 and A2.
- **Summary:** The paper's own n and µ imply a much higher scattering rate in A1.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
