# 05 Methods deep-dive

## Topic 1: Harmonic transport and self-heating

**What the paper does.** 37.5 Hz current on one Hall bar on 25 µm polyimide under GE varnish; 1 min averages; Peltier stage; in- and out-of-phase recorded; metal shield (pp. 6-8, Fig. 3).

**What standard practice requires.** A 3ω voltage is the classic signature of resistive self-heating, V3ω = ½βV1ωΔT2ω, used to measure thermal conductivity [C-004]; on insulating substrates it can dominate intrinsic nonlinearity [C-005]. Controls: frequency dependence, phase, substrate, width.

**Assessment.** Gap. No thermal control or estimate. Calculation in D-01: the heating signal expected for this geometry is of the order of the measured one or larger. The authors' earlier thermal estimate [C-001] is for a 0.5 mm Si substrate at 787 Hz and does not apply here. Sound: four-terminal geometry, transverse channel recorded, linear 1ω shown.

**Claims affected.** D-01, D-02, D-05, E-01.

**What would close it.** The same pattern on Si/SiO2 (already used for magnetotransport) or sapphire; frequency sweep; out-of-phase part; two widths.

## Topic 2: Instrument and contact contributions

**What the paper does.** Shows linear 1ω and a cubic fit (Fig. 3b,d).

**What standard practice requires.** Source-distortion check on a reference resistor, as the same group did for ref [15] [C-001]; lead permutation (unverified judgement).

**Assessment.** Gap. The 3ω signal is ≈2 µV at 8-15 µA, not following the cubic fit. The instrument distortion reported in [C-001] for the Tensormeter RTM2 (5 ppm) is far below the 250 ppm signal at 74 µA, so the source is an unlikely explanation there.

**Claims affected.** C-01, C-03.

**What would close it.** Noise floor and dummy-resistor data.

## Topic 3: Magnetotransport and carrier parameters

**What the paper does.** Two-band fit to 12 T Hall and magnetoresistance on Si/SiO2; single-carrier formula for the polyimide film (p. 7).

**What standard practice requires.** Fit constrained by zero-field resistivity of the same film.

**Assessment.** Gap. Parameters imply 5× the conductivity of Fig. 2(e); raw fits are in the missing supplement; Fig. 2 does not say which film panels (e-g) show.

**Claims affected.** B-03, B-04, D-03.

**What would close it.** Publish ρ_xx(B), ρ_xy(B), fits, and film identity.

## Topic 4: Thickness series and THz conductivity

**What the paper does.** Drude fits of THz transmission (20-160 nm, Al2O3); G_total extrapolation (Fig. 2h-j).

**What standard practice requires.** All points in the fit or a stated exclusion; uncertainty on intercept.

**Assessment.** Gap. The 160 nm point is excluded from the line without reason. The Drude data stop near 2.3 THz, well below the fitted peak near 13 THz; τ rests on a weak σ2 slope and σ1 falls below Drude under 0.6 THz; the paper states the limited range and artefacts (sound disclosure).

**Claims affected.** B-05, B-06, B-07.

**What would close it.** Replicates and full-range fit.

## Topic 5: Internal consistency of axes, geometry and references

**What the paper does.** Formula σ3 = σ U3/U1³ × l³/l (p. 7).

**What standard practice requires.** Units and dimensions stated.

**Assessment.** Gap. Fig. 3(c) is labelled Ω; Fig. 3(b) gives R = 157 mV / 74 µA ≈ 2.1 kΩ, so the axis is kΩ (a factor 1000). l_x and width are not stated; with l ≈ 34 µm and w ≈ 1.9 µm read from Fig. 3(a), σ3 and R are reproduced, so σ3 itself is consistent. Text cites Fig. 2(c) for SEM (it is the 2(d) inset) and 2(b) for Rashba states (2(c)); Fig. 3(b) caption writes I_y;x for U_y;x; Fig. 1 caption says σ_x;yyy where the panel says σ_y;xxx; "conductance" is used for the conductivity σ_x;xxx.

**Claims affected.** C-02, E-03.

**What would close it.** Correct the labels; state dimensions.

## Topic 6: THz harmonic measurement

**What the paper does.** Describes a 350 GHz pump and filtered detection (p. 8). No results in the main text.

**What standard practice requires.** Spectra, fluence law, substrate reference [C-001 shows such data for related films].

**Assessment.** Not assessable.

**Claims affected.** C-06, E-02.

**What would close it.** Supply the data.

## Topic 7: Statistics, uncertainty and availability

**What the paper does.** Error bars on τ and some points; no uncertainty on σ3, n, G_surf in text; one device; data on request; no code.

**What standard practice requires.** Replicates, uncertainties, deposited data (P-1, P-2, P-10).

**Assessment.** Gap.

**Claims affected.** B-06, C-05, E-01.

**What would close it.** Replicate devices and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code access | departs | Topic 7 |
| P-2 | Uncertainties and propagation | departs | Topic 7; B-06 |
| P-3 | Calibration of instruments and geometry | not enough detail to tell | Topic 5 |
| P-4 | Negative control | departs | Topic 1 |
| P-5 | Alternatives measured | departs | Topic 1; D-01 |
| P-6 | Fits and processing robust | departs | Topics 2, 4 |
| P-7 | Evidence proportional to claim | departs | D-01, E-01 |
| P-8 | Values and orders of magnitude | departs | B-03, D-04 |
| P-9 | Text, figures, numbers agree | departs | Topic 5; D-03 |
| P-10 | Replicate numbers stated | departs | Topic 7 |
| P-11 | Self-heating excluded | departs | Topic 1 |
| P-12 | Contact and source harmonics | departs | Topic 2 |
| P-13 | Geometry stated | departs | Topic 5 |
| P-14 | Two-band reproduces zero-field σ | departs | B-03 |
| P-15 | THz harmonic data shown | departs | Topic 6 |

## Effect on verdicts

No verdict changed in Phase 5. Later changes are logged in 07_verification.md.
