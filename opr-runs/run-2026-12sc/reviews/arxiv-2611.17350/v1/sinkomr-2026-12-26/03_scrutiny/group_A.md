# Phase 3: Group A

### A-01: Cut-out design

**Check.** Fig. 1a shows openings in the membrane beside the device; Sec. II describes them. The stated purpose (preventing lateral phonon escape) is a design intent; whether it works is judged in C-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1
- **Summary:** Design is shown in Fig. 1.

### A-02: Noise model matches measured noise

**Claim (verbatim).** "We see from Fig. 2 that the theoretical noise (Model Total, black curve) expressed as the sum of the thermal fluctuation noise, the Johnson noise and the readout noise … is in good agreement with the experimentally measured noise" (Sec. III A, p. 3; Fig. 2)

**Internal evidence.** Fig. 2, read at 300 dpi: thermal-fluctuation, Johnson and readout curves add in quadrature to the plotted total (at 1.3 kHz sqrt(4.0² + 1.5²) = 4.3 pA/√Hz; at 100 kHz sqrt(1.1² + 2.15² + 1.07²) = 2.6 pA/√Hz) and the total follows the measured trace over 1-200 kHz. The low-frequency level is consistent with the responsivity implied by G, Tc and n: |s_I(0)| ≈ 4.0 pA/√Hz / NEP_TFN (7.5e-19 W/√Hz) = 5.3e6 A/W.

**Literature.** The single-block model is standard; Hattori et al. needed an excess-noise term and a two-block model for their best Au/Ti device [C-001], so agreement without one is a device-specific result.

**Alternatives.** Parameters come from impedance fits to the same device, not from the noise, so the agreement is not a fit to Fig. 2.

**Standard practice.** P-10 complies for TES MC. Only one device and one bias point are shown.

**Strongest reading.** For TES MC at 13% Rn the stated model accounts for the measured noise spectrum.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** Model and measured spectrum agree for the one device shown.

### A-03: Computed time constants

**Claim (verbatim).** "The calculated time constants using Equation A6 are comparable with the measured time constant (deviation of 4%, 4%, and 11% for the TES MC, TES M, and TES S devices respectively) as shown in TABLE I." (Supplement A1, p. 11; Sec. IV, p. 7)

**Internal evidence.** Eq. A6 with Table I values, τ = (C/G)(1+β)/(1+β+L): MC (0.183/1.58) ms = 115.8 µs × 2.43/56.63 = 4.97 µs; M 92.7 µs × 2.73/50.03 = 5.06 µs; S 113.5 µs × 2.18/43.58 = 5.68 µs. Table I prints τ_calc = 5.56, 6.76, 8.55 µs. Against τ_meas (5.32, 6.47, 7.58 µs) the recomputed values differ by 7%, 22% and 25%, not 4%, 4%, 11%. The loop gains are not the cause: L = α(1-(Tb/Tc)^n)/n with Tb = 50 mK gives 55.1, 47.4, 41.5, matching Table I.

**Literature.** Eq. A6 is the form the paper takes from Irwin and Hilton (chapter not opened).

**Alternatives.** A bias-circuit correction: 4.5 mΩ shunt against R0 ≈ 0.6-1.2 Ω changes τ by under 1%. Table I labels the values τ⁻, which could include the input inductance (not given); but in the two-pole expression inductance shortens τ⁻ (tried 50 nH to 1 µH), so it does not raise the values to the printed ones. A different C, G or β than printed would also explain it.

**Standard practice.** P-9 departs: the printed inputs do not give the printed outputs.

**Strongest reading.** Calculated and measured time constants agree to about 7% for TES MC; for M and S the printed parameters give 22-25%.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I, Eq. A6
- **Would settle it:** The formula and inputs actually used for τ_calc.
- **Summary:** Printed parameters and Eq. A6 do not reproduce the τ_calc row.

### A-04: Thermal bottleneck from n

**Claim (verbatim).** "The values of n attained for the three device designs demonstrate that, as we increasingly isolate the device from the substrate, we move from an electron-phonon decoupling dominated system, to a Kapitza resistance dominated system." (Sec. III A, p. 3)

**Internal evidence.** Table I: n = 4.8 (S), 4.04 (M), 4.16 (MC), no uncertainties, one device each. G is 1.93, 2.2, 1.58 pW/K, so conductance does not fall monotonically with isolation, although the proposed series bottleneck would be added by isolating the film.

**Literature.** n ≈ 5 is the electron-phonon form; Hattori et al. report n ≈ 5 for Au/Ti devices [C-001]. No source was opened for n of this geometry.

**Alternatives.** Correlation among n, Tc and k in the power-law fit over a limited bath-temperature range; device-to-device scatter; geometry effects of the membrane.

**Standard practice.** P-2 and P-7 depart: no fit uncertainty, no repeat devices, no P(Tbath) curves shown.

**Strongest reading.** The fitted exponent is lower for the two membrane devices than for the substrate device.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I
- **Would settle it:** P(Tbath) data with fit uncertainties on several devices per design.
- **Summary:** Trend in n is reported; the change of bottleneck is not demonstrated.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
