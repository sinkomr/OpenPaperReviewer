# Group D: Switching current

### D-01: Stepwise switching current

**Check.** Fig. 3 shows eight flat levels from 456 to 864 nA with transitions at the gate voltages of the 10 mK conductance steps. It is visible directly in the colour map. The plotted quantity is |dR/dI|, so the dark ridge is one flank of the resistance peak and several parallel ridges appear; this shifts absolute values slightly, not the steps.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** The steps are plain in the data.

### D-02: Second device

**Check.** The data are in the supplement, which is not available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** the supplementary figure.
- **Summary:** Replication is asserted and not available.

### D-03: Constant critical power of 0.5 nW

**Claim (verbatim).** "The dissipated power remains approximately constant at Pc ≈ 0.5 nW throughout the sequential opening of transport modes" (p. 4)

**Internal evidence.** The paper gives G = G_QPC + G∥ with R∥ = 5 kΩ (G∥ = 200 µS), G_QPC = N × 154.9 µS, and I_sw = √(P_c G). Calculation: P = I_sw²/G with the plateau values read from Fig. 3 (±6 nA, or about ±2 % in P).

| N | I_sw (nA) | G (µS), 5 kΩ | P (nW) | √(0.5 nW × G) (nA) | model triangle (nA) |
|---|---|---|---|---|---|
| 0 | 456 | 200 | 1.04 | 316 | 438 |
| 1 | 533 | 355 | 0.80 | 421 | 518 |
| 2 | 593 | 510 | 0.69 | 505 | 588 |
| 3 | 659 | 665 | 0.65 | 577 | 650 |
| 4 | 721 | 820 | 0.63 | 640 | 707 |
| 5 | 770 | 975 | 0.61 | 698 | 760 |
| 6 | 822 | 1129 | 0.60 | 752 | 809 |
| 7 | 864 | 1284 | 0.58 | 801 | 855 |

Example, N = 0: (456 nA)² / 200 µS = 2.08 × 10⁻¹³ A² / 2.0 × 10⁻⁴ S = 1.04 nW. With the stated resistance, P falls by a factor of 1.8 and no single P_c fits. The plotted triangles are not √(0.5 nW × G) for that G: their squares rise linearly in N with slope 0.498 nW × 4e²/h and intercept G0 = 384 µS (R = 2.6 kΩ). The inset at pinch-off reads about 0.55 nW where the stated values give 1.04 nW.

**Alternatives.** An unstated series resistance, or a different parallel resistance under current bias. A fit to the data with G0 free gives P_c = 0.50 nW and R = 2.5 kΩ, so the data are compatible with constant power for that value.

**Standard practice.** State the resistances used and plot P from them (P-21). A critical power independent of junction resistance is what heating models predict [C-005] and what was observed in Al/Ti–graphene junctions [C-004].

**Strongest reading.** I_sw² is linear in N with slope 0.5 nW × 4e²/h; constant total power follows if the gate-independent conductance is about 385–420 µS.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-02
- **Basis:** paper: p. 2 (R∥ = 5 kΩ), p. 4, Fig. 3
- **Would settle it:** the value of G at each plateau used in Fig. 3, with its origin.
- **Summary:** With the stated 5 kΩ, the power ranges from 1.0 to 0.58 nW.

### D-04: Consistent with a dissipation-driven transition

**Claim (verbatim).** "exhibiting discrete levels consistent with a heat dissipation-driven transition." (Abstract)

**Internal evidence.** The linearity of I_sw² in N is real evidence for a threshold in I²/G. The consistency depends on a gate-independent conductance that differs from the stated one (D-03). Both P_c and that offset then act as fitted constants.

**Literature.** Heating-driven collapse with a gate-independent critical power is documented [C-004, C-005]; related nanowire work separates critical current, voltage and power regimes [C-006, C-010].

**Alternatives.** A critical current cannot explain a factor of 1.9 variation. A critical voltage I_sw/G is not constant for either offset (with G0 = 385 µS it falls from about 1.18 mV to 0.59 mV). A critical power in the QPC alone would need the current division, which was not analysed.

**Standard practice.** Temperature dependence of P_c, and power computed from stated resistances (P-21).

**Strongest reading.** The levels are consistent with a constant total dissipated power provided the parallel path is near 2.5 kΩ.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: Fig. 3; C-005
- **Would settle it:** the resistances behind Fig. 3 and P_c against bath temperature.
- **Summary:** The I² scaling holds only with a parallel conductance about twice the stated one.

### D-05: 1/√R scaling in the bulk regime

**Check.** Supplementary only.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** the supplementary data.
- **Summary:** The data are not available.

## Group D summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03, D-04
- Registry changes made in this phase: none
