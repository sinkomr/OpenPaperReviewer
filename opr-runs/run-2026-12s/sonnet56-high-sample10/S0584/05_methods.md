# Phase 5: Methods deep-dive

## Topic 1: Film growth and structural characterization

**What the paper does.** Sputtered IrMn3 on MgO at 570 °C; XRD with Cu Kα; XRR thickness calibration on a ~20 nm film (Fig. 1b,c, pp. 3–4).

**What standard practice requires.** Orientation, thickness, and, for claims that depend on the triangular order, evidence of L1_2 chemical order; the ordered and disordered alloys have different spin structures [C-004].

**Assessment.** Sound for orientation and thickness: only (200)-family peaks appear in the plotted window and an XRR fit is shown. Gap: chemical order is not shown (the {100} superlattice reflection is outside the scan), and nothing is shown for the Py and Pt stacks, their interfaces or their number.

**Claims affected.** A-02, A-04, G-05.

**What would close it.** A scan including the (100) superlattice peak, an in-plane φ scan, and interface roughness of both stacks.

## Topic 2: Magnetometry and exchange bias

**What the paper does.** SQUID loops after ±70 kOe field cooling; H_EB and H_C from the two crossing fields; H_EB(T) to 390 K (Figs. 1d,e, 2a–c, pp. 3–7).

**What standard practice requires.** For shifts of a few Oe, the trapped field of the superconducting magnet is measured and corrected, typically to 1–2 Oe [C-029]. Uncertainties are given and both cooling-field signs compared.

**Assessment.** Sound: the sign of the 10 K shift reverses with the cooling field, which establishes exchange bias at 10 K. Gap: no field calibration and no uncertainties. The two 10 K loops give |H_EB| ≈ 62 and 33 Oe. Writing H = H_rev + H_fixed, with the reversing part H_rev = (62 + 33)/2 ≈ 48 Oe and the non-reversing part H_fixed = (62 − 33)/2 ≈ 14 Oe (read, ±5 Oe), the non-reversing part exceeds every H_EB plotted above about 50 K. So the value of T_B and any shift near 300 K are not resolved. The text also quotes H_C = −125 Oe where Fig. 2(a) gives about 168 Oe.

**Claims affected.** B-01, B-05, B-06, C-07, C-10.

**What would close it.** Trapped-field measurement with a paramagnetic standard, both cooling signs at several temperatures, loop repeats to show training, and error bars.

## Topic 3: Model fits to the temperature dependence

**What the paper does.** Defines 1−m(T) = [M(10 K) − M(T)]/M(10 K) and overlays a power law with fixed β and T_N, an exponential in E/k_BT and T^n (Fig. 2d, pp. 5–7).

**What standard practice requires.** State what M is and at what field; fit over a stated range with parameters, uncertainties and residuals. For scale: single-crystal permalloy loses magnetization as C T^(3/2) with C = 7.6×10⁻⁶ K^(−3/2) [C-014], that is 7.6×10⁻⁶ × 1000 = 0.8 % at 100 K, and the 3D Heisenberg order-parameter exponent is 0.369 [C-027].

**Assessment.** Gap, and it is the weakest quantitative part. The plotted quantity reaches 0.87, which a Py moment cannot. The printed power-law formula gives 3.0 at 100 K (data 0.81); the energy E is printed with an exponent and unit that would make the exponential zero; the energy density does not follow from the printed inputs; the T^n exponent is 0.06.

**Claims affected.** C-01 to C-06, C-09, C-10.

**What would close it.** Define m(T), publish the loops at each temperature, and refit with one stated model and range.

## Topic 4: Magnetoresistance, backgrounds and current

**What the paper does.** Field sweeps to ±70–85 kOe and angle scans at 10, 75 and 300 K, at 0.1 mA (Figs. 3, 6) or 0.05 mA (Fig. 4) (pp. 8–14).

**What standard practice requires.** Device geometry and current density; contact configuration; separation of known backgrounds. A linear, non-saturating negative high-field magnetoresistance from magnon scattering is reported for 3d ferromagnetic films [C-028]; magnon scattering is expected to grow with temperature.

**Assessment.** Sound: the angular AMR of the Py stack is smooth and of ordinary size (about 6.5 Ω, 1.7 %). Gap: no width, length or contact spacing, hence no current density. For the 16 nm metal stack at I = 0.1 mA, J = I/(w t): a 10 µm wide strip gives 10⁻⁴ A / (10⁻³ cm × 1.6×10⁻⁶ cm) = 6×10⁴ A/cm²; reaching 10⁷ A/cm² needs w ≲ 62 nm. The field slope in Fig. 4(e) (about −0.05 Ω/kOe) accounts for the "shifts" read as a new regime in Fig. 4(f): −0.05 × 55 = −2.8 Ω between 30 and 85 kOe.

**Claims affected.** D-03, D-05, D-09 to D-11, E-04 to E-06.

**What would close it.** State the geometry; subtract the magnon background; show a Py film without IrMn3.

## Topic 5: Detection of the oscillations

**What the paper does.** Plots R against swept field at 300 K and 0.1 mA for three field directions in each stack, with an offset copy of part of each trace (Fig. 6, pp. 13–14). Calls the ripple a spontaneous variation under DC bias.

**What standard practice requires.** Current-driven self-oscillation is shown by a microwave spectrum or a time-resolved signal with a threshold current [C-032], which increases with field in simulations [C-030]; slower current-driven rotation has been shown through a current-driven fluctuation with size and thickness dependence [C-031].

**Assessment.** Gap. The Py ripple is visible and regular, which is a real feature of the plotted data. Nothing ties it to the sample or the current: one sweep per panel, one current, one temperature, no sweep-rate or fixed-field time test, no reference resistor or IrMn3-free film, no temperature log, and no statement of point spacing or averaging. Scales (digitized here; resistance-to-temperature conversion uses mean slopes, from the 75 and 300 K data for Py and the 10 and 300 K resistances for Pt):

| Quantity | Py stack | Pt stack |
|---|---|---|
| Ripple, peak to peak | 0.13–0.17 Ω | 0.006–0.011 Ω |
| Relative to R | ≈ 3×10⁻⁴ | ≈ 1.5×10⁻⁵ |
| Relative to AMR amplitude | ≈ 2 % (6.5 Ω) | 150–280 % (0.004 Ω, measured at 10 K) |
| Temperature wander that would mimic it | 0.15 Ω / 0.60 Ω/K ≈ 0.25 K | 0.008 Ω / 0.63 Ω/K ≈ 13 mK |

The temperature figures show that thermal regulation is a candidate that has to be excluded, not that it is the cause. At 70 kOe (7 T) a ferromagnetic resonance lies near 2×10² GHz (about 29 GHz/T), so a DC resistance averages over precession and cannot trace it against field. The sweeps of Figs. 3(c),(e) and 4(c),(e) are smooth, and reading the embedded images shows they would have revealed ripples of the Fig. 6 size. They differ from Fig. 6 in temperature or current, and Fig. 4 perhaps in device, so they are comparisons, not matched controls.

**Claims affected.** F-01 to F-07, G-01 to G-06, H-01, H-02, D-04.

**What would close it.** In order: (1) repeat and reverse the sweep, change the sweep rate, and hold the field fixed while logging R and temperature against time; (2) swap in a metal resistor of the same value; (3) vary current over a decade, both polarities; (4) measure IrMn3-free and spacer stacks; (5) look for a spectral signature.

## Topic 6: Attribution to spin Hall effects and torques

**What the paper does.** Assigns the Py ripple to the MSHE and the Pt ripple to the NMSHE and describes torques that sustain magnetization oscillations (Fig. 5, pp. 8–15).

**What standard practice requires.** Contributions are separated by symmetry, for example reversal of the magnetic order changes the sign of the magnetic spin Hall part [C-005], or by thickness series and spacers.

**Assessment.** Gap. No such operation is performed; no spin Hall angle, spin-mixing or torque estimate is given. Fig. 5 is a schematic.

**Claims affected.** D-11, G-01, G-03, G-04, H-03.

**What would close it.** Order-reversal and current-reversal tests, thickness series, Cu spacer, and a torque estimate with device dimensions.

## Topic 7: Replication, uncertainty and consistency between techniques

**What the paper does.** Shows one curve per condition from "typical" or "representative" samples; gives no sample count and no uncertainty on any value.

**What standard practice requires.** Number of devices and sweeps, and an uncertainty on each extracted value.

**Assessment.** Gap. The Py stack reads about 567–576 Ω at 300 K in Fig. 4 and 506–515 Ω in Fig. 6, so different devices or states were measured without saying so. Transport and SQUID exchange bias are stated to agree (E-02) but no transport value is extracted at 75 or 300 K. The paper does say that a current-dependent study is still needed (p. 14); its conclusion then asserts the scaling.

**Claims affected.** E-02, F-03, F-07, G-02.

**What would close it.** A device table (geometry, resistance, which figure) and repeat measurements.

## Topic 8: Reporting and availability

**What the paper does.** Data "available on reasonable request" (p. 15); no code; no supplementary material.

**What standard practice requires.** The numerical traces behind a new periodic signal, or at least the acquisition settings, so that others can analyse it.

**Assessment.** Gap. Several reporting errors affect reading of the results: AMR amplitudes assigned to the wrong stacks (D-07), Figs. 4(a),(b) described as temperature dependences (E-01), a wrong figure reference (D-05), and reference titles that do not match their records.

**Claims affected.** D-05, D-07, E-01.

**What would close it.** Deposit the sweeps with time stamps and temperature log; correct text and reference list.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data or code usable | departs | Topic 8 |
| P-2 | Uncertainties on quantities | departs | Topics 2, 7 |
| P-3 | Instrument calibrations described | departs | Topic 2 |
| P-4 | Null control at equal sensitivity | departs | Topic 5; D-04 |
| P-5 | Ordinary alternatives tested | departs | Topics 4, 5 |
| P-6 | Processing steps described | departs | Topic 3; C-04 |
| P-7 | Evidence proportionate to tier-3 claims | departs | Topic 5; F-05 |
| P-8 | Abstract and conclusion rest on results | departs | F-07, G-01, G-04 |
| P-9 | Values beyond established limits | departs | Topic 3; C-02, C-04 |
| P-10 | Values consistent and recomputable | departs | C-06, B-06, D-07 |
| P-11 | Figures show what text says | departs | E-01, D-05; Fig. 6 panels are separate traces |
| P-12 | Sample and sweep numbers, replication | departs | Topic 7 |
| P-13 | Scatter consistent with measurement | not enough detail to tell | Topic 5 |
| P-14 | Residual field handled | departs | Topic 2 |
| P-15 | Magnon MR background separated | departs | Topic 4; E-06 |
| P-16 | Current density and geometry | departs | Topic 4 |
| P-17 | Time or frequency signal, threshold | departs | Topic 5 |
| P-18 | MSHE and SHE separated | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
