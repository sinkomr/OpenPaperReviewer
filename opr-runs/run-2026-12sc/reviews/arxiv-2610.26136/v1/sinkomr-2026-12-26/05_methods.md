# Phase 5: Methods deep-dive

## Topic 1: Differential 3ω analysis

**What the paper does.** Two wires on one chip, with and without MoSi; Z = V3ω/(P0 I0 dR/dT); straight lines in ln ω; Zf from the offset (pp. 2–3).

**What standard practice requires.** A film response that adds a frequency-independent step to a parallel reference line (the form of Eq. 25 in [C-003]), with the thermal penetration depth inside the stated limits.

**Assessment.** Gap. The offset in Fig. 2b changes from 0.0167 to 0.0261 K with frequency, the two local slopes differ by up to a factor of two, the fit window is not given, and at 126 rad/s the penetration depth (≈ 630 µm for an assumed substrate diffusivity of 1×10⁻⁴ m²/s) exceeds the 525 µm wafer. The use of one reference wire on the same chip is sound, and the sign and size of the offset are clear.

**Claims affected.** C-04, D-01, D-02.

**What would close it.** Show both wires' in- and out-of-phase data, the fit window, and κ against that window.

## Topic 2: Interfaces and sensitivity

**What the paper does.** One MoSi thickness; no interface term (Eq. 3).

**What standard practice requires.** In the reviewer’s judgement, a thickness series or an independent interface value when df/κ is not large compared with contact resistances of 10⁻⁸–10⁻⁷ m²K/W (the scale [C-003] gives for the heater–film contact).

**Assessment.** Gap. df/κ is 2.2×10⁻⁸ m²K/W at 295 K and 5.7×10⁻⁹ at 90 K. Intrinsic κ = df/(R_measured − ΔR_interfaces): at 90 K a net ΔR of +3×10⁻⁹ would double κ and −6×10⁻⁹ would halve it. At the peak the value is therefore not determined to within a factor of two unless the net interface term is known to a few 10⁻⁹ m²K/W.

**Claims affected.** C-02, C-08, D-01, D-02, E-01.

**What would close it.** Three or more thicknesses.

## Topic 3: Calibration, uncertainty, sample size

**What the paper does.** One film; 36 temperatures; no error bars. Drive power, wire length used (the 830 µm span in Fig. 2c is between current pads; the voltage taps are about 0.4 of it), dR/dT calibration and wire-mismatch correction are not given.

**What standard practice requires.** In the reviewer’s judgement, an uncertainty budget on κ, including the calibration and geometry terms.

**Assessment.** Gap. Neighbouring points 5 K apart differ by up to 4.3 W/mK between 90 and 115 K, and the 219 K point sits 27 % above the fit; these show a noise level that is not discussed. The thickness measurement (±1 nm) is sound.

**Claims affected.** D-01, D-02, D-04, C-06, C-07.

**What would close it.** Error bars, repeat cooldowns, a second chip, a null (reference–reference) pair.

## Topic 4: Electrical resistivity and the WF estimate

**What the paper does.** Van der Pauw on a separate sample; κe = LT/ρ10K.

**What standard practice requires.** Geometry and thickness of the measured sample, uncertainty, and comparison with reported values [C-002].

**Assessment.** Gap for the absolute scale: ≈ 800 µΩ·cm against 125–478 µΩ·cm in [C-002] (different compositions and thinner films). Sound for the temperature dependence and Tc. κe at 295 K scales as 1/ρ: 0.9 (800), 1.8 (400), 3.6 (200 µΩ·cm), measured 4.13.

**Claims affected.** B-05, E-01, E-02.

**What would close it.** A bar-geometry measurement on the 3ω chip.

## Topic 5: Fits and physical interpretation

**What the paper does.** Two power laws over parts of the data; argument from them to phonons.

**What standard practice requires.** Free-exponent fits with ranges and uncertainties, and comparison with amorphous solids [C-008, C-009].

**Assessment.** Gap: exponent −1.47 rather than −1 at high T; T³ over a factor 1.37 in T; no amorphous benchmark; no structural data.

**Claims affected.** D-03, D-04, D-05, D-07, E-07.

**What would close it.** XRD/TEM and fits with free exponents.

## Topic 6: Availability

**What the paper does.** Data on request; supplemental information cited but not provided.

**Assessment.** Gap: PCB subtraction and wire correction cannot be checked.

**Claims affected.** C-06, C-07.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis available | departs | Topic 6 |
| P-2 | Samples and values consistent | departs | D-01 (films vs one film) |
| P-3 | Numbers and fits recomputable | departs | D-03, D-04, D-08 |
| P-4 | Figures match text | complies | C-03; exceptions under P-14 |
| P-5 | Null or control measurement | departs | C-08 |
| P-6 | Alternatives tested | departs | D-05, E-02, E-04 |
| P-7 | Evidence proportional to claim | departs | D-02, D-04 |
| P-8 | Conclusions match results | departs | D-09, E-03 |
| P-9 | Departures from established behaviour | departs | D-02, B-05 |
| P-10 | Processing described | departs | C-04, C-07 |
| P-11 | Sample number and scatter | departs | Topic 3 |
| P-12 | Uncertainties | departs | Topic 3 |
| P-13 | Calibrations described | departs | Topic 3 |
| P-14 | Parallel linear responses | departs | C-04 |
| P-15 | Interface resistances separated | departs | Topic 2 |
| P-16 | Penetration-depth limits | departs | C-04 |
| P-17 | Sensitivity to small difference | departs | D-02 |
| P-18 | Comparison with amorphous solids | departs | D-07, E-07 |
| P-19 | Resistivity compared with reports | departs | B-05 |

## Effect on verdicts

No verdict changed in Phase 5. Later changes are logged in 07_verification.md.
