# Group D: Temperature and energy-scale hierarchy


### D-01: Quantization lost early

**Check.** Fig. 4A and S9 show the Hall response falling from zero bias within a few nA; Fig. 4C shows Rxy ≈ 0.47 h/e² at 150 mK and falling above. No uncertainty or criterion for the 150 mK line is given; the base value is about 0.48, not 0.50.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** seen directly in the bias and temperature data


### D-02: Noise and hysteresis vanish at 800 mK

**Check.** The noise peak is near zero by about 0.8 K (≈0.1 against 3.5 µV²). The hysteresis is still ≈0.04 h/e² at 0.8 K, ≈0.035 at 0.9 K, reaching ≈0.01 only at 1.0 K, has a step near 0.4 K, and is measured at D = 75 mV/nm while noise and transport use D = 56 (P-8).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4D
- **Would settle it:** Noise and hysteresis at the same (ν, D), with a stated criterion for vanishing.
- **Summary:** noise ends near 0.8 K but hysteresis persists to about 1 K and at another D


### D-03: Charge order is the parent of the Chern insulator

**Claim (verbatim).** "The higher temperature scale for noise and hysteresis compared with the anomalous Hall quantization thus suggests that the charge-ordered state is a parental phase for the observed Chern insulators." (p. 7; Abstract)

**Internal evidence.** Fig. 4C: zero-bias Rxy, anti-symmetrized at ±50 mT, is ≈0.48 h/e² at base, ≈0.26 at 0.8 K and ≈0.19 at 1.0 K. At 0.8 K it keeps 0.26/0.48 ≈ 54 % of its low-temperature value while the noise peak has fallen to about 3 % (0.1/3.5) and hysteresis to about 15 % (0.04/0.26). The ordinary Hall part at 50 mT is B/ne ≈ 0.05/(1.8e16 × 1.6e-19) ≈ 17 Ω ≈ 7e-4 h/e², so this is anomalous Hall signal. It is measured at ±50 mT with no field loop at that temperature, so whether it is still spontaneous or field-induced is not shown; either way the onset of the Hall response is not located, and it is not shown to lie below that of charge order. The paper's own sequence (p. 7: charge order, then spontaneous polarization of the Chern bands) is therefore not observed. The comparison made instead is with the quantization temperature: loss of quantization reflects activation across a gap and lies below the temperature of the underlying order in any QAH insulator, whatever its origin. The hysteresis is also taken at another D.

**Authors' best reply.** 'Parental' means that charge order exists already where the quantized Chern insulator forms on cooling, and an unquantized Hall signal is not a Chern insulator. But coexisting, independent order with a higher energy scale predicts the same, and loss of quantization is not where the Chern band or its polarization appears.

**Literature.** An AHC requires translation and time-reversal symmetry to break together in one state [C-010]. Noise at breakdown is also seen for non-topological crystals coexisting with a Hall insulator [C-001].

**Alternatives.** Valley polarization sets in first and produces the anomalous Hall signal, with charge order (or another metastable texture) forming inside it; or charge order and Chern insulator coexist without a parent relation.

**Standard practice.** Onset temperatures of both orders from comparable criteria at one (ν, D), with a probe of charge order that does not depend on depinning (P-6, P-13).

**Strongest reading.** Noise and hysteresis persist above the temperature at which quantization is lost. This orders two breakdown scales, not two phases.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 4C, 4D, S9; p. 7
- **Would settle it:** A thermodynamic or local probe showing charge order onset above the onset of the anomalous Hall response at the same (ν, D).
- **Summary:** quantization loss is not an ordering temperature, and anomalous Hall response persists where noise has nearly vanished


### D-04: Higher onset current and insensitivity corroborate the hierarchy

**Claim (verbatim).** "This picture is further corroborated by 1) the substantially higher noise onset current than the QAH breakdown current" (p. 7)

**Internal evidence.** The numbers hold: quantization degrades within a few nA (Fig. 4A, 4C), noise sets in near 13-17 nA. But a depinning or noise threshold and a QAH breakdown current are thresholds of different processes; their order does not say which phase derives from which. The second support, insensitivity to topological transitions, is not established (C-07).

**Authors' best reply.** A threshold above breakdown shows that the noisy object is more robust than the quantized state. Greater robustness does not make it the parent.

**Literature.** Threshold noise of a crystal occurs where crystal and Hall liquid merely coexist [C-001].

**Alternatives.** Coexisting but independent orders give the same ordering of currents.

**Standard practice.** A test whose outcome differs between 'parent' and 'coexisting' (P-6).

**Strongest reading.** The noise threshold exceeds the current at which quantization is lost.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3B-C, 4A, S8; C-001
- **Would settle it:** The probe proposed under D-03.
- **Summary:** breakdown-current ordering does not establish a parent phase


## Group D summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Registry changes made in this phase: none
