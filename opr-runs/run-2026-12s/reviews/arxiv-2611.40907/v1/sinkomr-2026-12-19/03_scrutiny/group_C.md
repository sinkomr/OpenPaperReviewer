# Group C: Characterisation at 50 mK

### C-01: punchout shift of 1.8 MHz

**Check.** Fig. 3a: dressed 5.7717 GHz, decoupled 5.7735 GHz; the difference is 1.8 MHz (Table 2 agrees). The coupling g/2π = 73.3 MHz of Table 3 reproduces it: g²/Δ = 73.3² MHz² / 2.982 GHz = 1.80 MHz, and the multilevel diagonalisation I ran with Table 3's parameters puts the |0⟩-dressed resonator at 5.77170 GHz. For a transmon this punchout shift is the state-averaged resonator pull, ω_r0 = ω_r − g²/(Δ − E_C) [C-006, App. B, Eq. B18a], not the state-dependent shift χ = g² E_C/(Δ(Δ − E_C)) ≈ 0.08 MHz (Eq. B18c); the paper calls it a "dispersive punchout shift", which is correct as a name for the value.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** read correctly and consistent with g and Δ; it is the state-averaged pull, not the state-dependent χ

### C-02: anharmonicity of −130 MHz

**Check.** Fig. 3b peaks at 8.755, 8.690 and 8.625 GHz give α = 8.625 − 8.755 = −130 MHz from the 1→2 and 0→1 transitions, and the two-photon 0→2 peak at f_q + α/2 = 8.690 GHz is where it should be; Table 3 gives E_C/h = 130 MHz. The paper does not state the design value that "design expectations" refers to.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the value follows from the three peaks; the design value is not stated

### C-03: T1 = 1.5-2.5 µs and T2* = 2.0-3.0 µs at 50 mK

**Claim (verbatim).** "At 50 mK, a device with an 8.755 GHz qubit transition exhibits energy-relaxation times of 1.5-2.5 µs and Ramsey dephasing times of 2.0-3.0 µs." (Abstract; Sec. 4, p. 11)

**Internal evidence.** Fig. 3c,d show one run each, T1 = 2.13 µs and T2* = 2.79 µs, both inside the ranges; Table 2 gives the ranges "across five measurement runs"; the Fig. 4 means at 50 mK, read from the 300 dpi crop, are T1 = 1.94 ± 0.12 µs and T2* = 2.13 ± 0.30 µs (s.d.), also inside the ranges. The run-by-run values behind the ranges are not shown. The T2* mean of 2.13 µs is at the edge of what a range of 2.0-3.0 µs allows if both extremes occurred among the same five runs (the mean would then be ≥ 2.2 µs); this is within my reading uncertainty and the runs may differ, so it is a question (Q-5), not a finding. T2* ≤ 2T1 holds (2.79 ≤ 4.26 µs).

**Literature.** Values of this size are low compared with Ref. [22] (up to 62 µs) and with the Al reference of this paper (T1 = 14.8 µs, T2* = 6.3 µs, Fig. S4); the paper says the devices "were not specifically optimised for coherence" (p. 11).

**Alternatives.** Not applicable; this is a reported measurement.

**Standard practice.** Mean ± s.d. over repeated runs is normal; stating the number of cooldowns and the run-by-run values would be better (P-20).

**Strongest reading.** At 50 mK the device shows T1 of about 2 µs and T2* of about 2-3 µs, over five runs.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c,d, Fig. 4, Table 2
- **Summary:** the ranges are consistent with the examples and the Fig. 4 means, though the individual runs are not shown

### C-04: later fabrication iterations improved coherence

**Check.** The second half of the sentence has no data, figure, table or reference; nothing in the paper shows any later device.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 11, no evidence given
- **Would settle it:** coherence data of the later devices, or a citation
- **Summary:** asserted without any evidence in the paper; no conclusion depends on it

### C-05: the central novelty

**Check.** The "experimental demonstration and quantitative characterisation of a temperature-dependent dispersive response ... up to 2 K" is quantitative (circle fits, Fig. 6b) for the dressed resonance up to ≈ 1.2 K and for the decoupled resonance up to ≈ 1.6 K; at 1.6 K and 2 K the dressed response is shown only as maps (Fig. 5; E-01, E-02). Novelty against earlier work was not searched beyond Refs. [5], [22], [23], which report coherent operation to 0.87 K and no resonator-only measurements to 2 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Fig. 6b
- **Would settle it:** circle-fit results for the dressed resonance at 1.4-2 K
- **Summary:** the characterisation is quantitative to ≈ 1.2 K and qualitative from there to 2 K

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (g, Δ in group F)
- Registry changes made in this phase: none
