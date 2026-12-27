# Phase 5: Methods deep-dive

## Transfer-function calibration (P-8)

Noise is referred to flux by dividing the output spectrum by (∂It/∂Φ). Calculation: S_Φ^1/2 = S_I^1/2 / |∂It/∂Φ(f)|. If a static value T0 is used where the true response is T(f), the quoted noise is low by T(f)/T0. Fig. 4f shows T(f)/T0 of about 0.5–0.8 at 2–5 kHz on the three working points tested, and about 0.7–0.9 at the 1.5 kHz at which Fig. 2 values are extracted. The effect applies to Fig. 2 only if those bias points roll off similarly and a static calibration was used; the paper states neither. Affects B-01, B-02, B-03, B-04.

## Low-frequency noise separation (P-9)

The current-state spectrum checks readout noise. It does not separate flux from critical-current noise, which needs bias reversal or an analysis of noise against transfer function. Affects C-05 and the meaning of C-01 (values are upper limits on flux noise).

## Thermal time scales (P-11)

Calculation from Fig. 4c (reading): excess over steady state falls by 1/e in about 2–6 µs after the peak. A single-pole response has f_3dB = 1/(2πτ) = 27–80 kHz. Fig. 4f shows 1–5 kHz, which would need τ = 30–160 µs. The two measurements differ in gas pressure (0.5–2 mbar against below 1e-5 mbar) and in excitation, so this is a gap to be measured, not an inconsistency. Affects D-07.

## Statistics and availability (P-1, P-7)

47 sensors are plotted but no yield, selection rule or uncertainty is given; low-frequency data come from two sensors. No data or code statement.
