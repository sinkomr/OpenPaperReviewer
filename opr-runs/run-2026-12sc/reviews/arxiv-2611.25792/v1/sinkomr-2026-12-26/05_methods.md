# Phase 5: Methods deep-dive

## Topic 1: High-current transport on FIB microstructures

**What the paper does.** Six devices (Table S1), Au contacts, a-, c-axis and meander geometries; currents to 2 mA (p. 2, p. 6).

**What standard practice requires.** Dimensions with uncertainties; agreement between devices shown at matched conditions.

**Assessment.** Sound in design: micron cross-sections reach tens of kA/cm² at mA currents, several devices and two current directions were measured, and the low-current phase diagram matches expectations. Gap: no device-to-device overlay and no uncertainties; the text calls the reproduction quantitative where thresholds differ by up to about 2.

**Claims affected.** B-10, B-11, D-08.

**What would close it.** Overlay S2–S5 at matched angle and temperature.

## Topic 2: Self-heating, pulses and the cooling path

**What the paper does.** 1 ms pulses every 200 ms (p. 3, p. 7); samples immersed in liquid ³He (p. 3); a model argument against thermal runaway (Supp. Sec. II).

**What standard practice requires.** A measured or bounded device temperature, pulse-width dependence and a characterised cooling path (P-15 to P-17; review judgement, ref. 19 not opened). The vapour-film transition of a boiling coolant depends on saturation conditions [C-013].

**Assessment.** Gap. Three estimates by this review:

1. Power at threshold, S2 (L = 4.9, w = 1.9, t = 1.6 µm). P = ρJ²·L·w·t. With ρ = 50 µΩ·cm = 5.0×10⁻⁷ Ω·m and J = 26 kA/cm² = 2.6×10⁸ A/m²: ρJ² = 3.4×10¹⁰ W/m³, volume 1.49×10⁻¹⁷ m³, P = 0.50 µW. Over the bar's four long faces 2L(w+t) = 3.4×10⁻¹¹ m²: q = 1.5×10⁴ W/m² ≈ 1.5 W/cm². With ρ = 17 µΩ·cm, J = 36: P = 0.33 µW, q ≈ 1.0 W/cm². This assumes all heat leaves through those faces; substrate and leads take some, so q into the liquid is an upper figure.
2. High state: ρ = 300 µΩ·cm at J = 60 kA/cm² gives P ≈ 16 µW, q ≈ 47 W/cm².
3. Thermal time. τ ≈ L²/(π²D), D = κ/C, κ ≈ L₀T/ρ (Wiedemann–Franz) = 2.44×10⁻⁸ × 5 K / 5×10⁻⁷ Ω·m = 0.24 W/(m·K); C ≈ γT with γ ≈ 0.12 J/(mol·K²) and molar volume ≈5×10⁻⁵ m³/mol (both recalled, not verified), C ≈ 1.2×10⁴ J/(m³·K); D ≈ 2×10⁻⁵ m²/s; τ ≈ 0.1 µs. Even a hundredfold error leaves τ ≪ 1 ms, so each pulse reaches a thermal steady state. Substrate boundary resistance, not included, would have to lengthen τ by about 10⁴ to change this.

A boiling crisis is therefore a candidate: a hypothesis, resting on the assumption that a vapour film at the device surface can raise its temperature by several kelvin, and that the film threshold rises with bath temperature up to about the range where Jc turns over. The size of the critical heat flux of ³He on a micron heater was not found in any source opened here. It would be falsified if the threshold and its temperature dependence were unchanged in vacuum or under changed bath pressure at fixed temperature. The 4 K data cannot be in the same cooling regime as the sub-kelvin data if, as recalled and not verified, ³He has no liquid phase above 3.3 K.

**Claims affected.** C-01, C-02, C-04, C-06, C-07, E-05, E-06.

**What would close it.** Thermometry on the chip; pulse widths from below 1 µs to 1 ms; vacuum or pressurised bath at fixed temperature; two cross-sections on one substrate.

## Topic 3: Threshold extraction and data processing

**What the paper does.** Jc* at fixed ρth = 150 µΩ·cm, compared with 100 µΩ·cm (Supp. Sec. IV).

**What standard practice requires.** A stated criterion and its robustness.

**Assessment.** Sound: the criterion and an alternative are both shown, with the one exception stated. The main text calls it a "universal voltage threshold" while the supplement uses a resistivity threshold (wording only).

**Claims affected.** B-14, B-15, B-16.

**What would close it.** Nothing further needed.

## Topic 4: Low-level voltage and the SC3 bound

**What the paper does.** Averages noise from 40 to 45 T and quotes the mean as an upper bound (Supp. Sec. III).

**What standard practice requires.** The mean with its standard error or a confidence limit.

**Assessment.** Gap. Mean 0.14 nΩ·cm against scatter ≈0.13 µΩ·cm; standard error for N = 200 is ≈9 nΩ·cm. The meander geometry and the use of the shorter length to overestimate ρ are sound.

**Claims affected.** D-01, D-02.

**What would close it.** Raw points, N, standard error, offset check by current reversal.

## Topic 5: Replication, uncertainty and consistency between figures

**What the paper does.** No error bars anywhere. Text numbers: 17 kA/cm² for loss of zero resistance; 10⁻³ kA/cm² for SC1/SC2; 0.14 nΩ·cm.

**What standard practice requires.** Numbers that follow from the figures and cited sources.

**Assessment.** Gap: the three numbers above do not follow from the plotted or cited data.

**Claims affected.** B-04, D-01, D-06.

**What would close it.** Correct the three statements.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Deposited data for the main figures.

**Assessment.** Gap.

**Claims affected.** none.

**What would close it.** A repository with the I–V traces.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability statement | departs | Topic 6 |
| P-2 | Analysis repeatable | complies | Topic 3 |
| P-3 | Uncertainties stated | departs | Topic 5 |
| P-4 | Uncertainties carried through | departs | D-01, F-03 |
| P-5 | Calibrations described | not enough detail to tell | Topic 1 |
| P-6 | Heating control | departs | Topic 2 |
| P-7 | Alternatives tested by measurement | departs | C-04 |
| P-8 | Processing described, robust | complies | Topic 3 |
| P-9 | Evidence for tier-3 claims | departs | C-04, C-07, E-06 |
| P-10 | Conclusions match results | departs | B-18 |
| P-11 | Same samples and values | complies | Table S1; minor wording on 0.3/0.35 K |
| P-12 | Numbers follow from figures | departs | B-04, D-01 |
| P-13 | Sample numbers stated | complies | Table S1 |
| P-14 | Scatter fits measurement | complies | Supp. Fig. 3b noise is visible |
| P-15 | Device temperature | departs | Topic 2 |
| P-16 | Cooling path characterised | departs | Topic 2 |
| P-17 | Pulse width varied | departs | Topic 2 |
| P-18 | Current up/down sweeps | not enough detail to tell | E-01 |
| P-19 | Geometry and power comparison | departs | B-10, C-07 |
| P-20 | Standard error of the zero | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
