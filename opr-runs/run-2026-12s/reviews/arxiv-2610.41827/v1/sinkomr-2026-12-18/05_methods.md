# Phase 5: Methods deep-dive

## Topic 1: Sample preparation and characterization

**What the paper does.** Films of Bi-2212 on LaAlO3 by pulsed laser deposition, post-annealed in oxygen, patterned into Hall bars and four bridges per chip by photolithography and wet etching, annealed again; thicknesses "approximately 42 nm (chip A) and 49 nm (chip B)"; XRD and TEM stated in words, with details deferred to [3, 65] (Sec. IV.A, pp. 6-7).

**What standard practice requires.** For transport on a patterned film, the film's Tc, the R(T) and doping state of the bridges actually measured, and the thickness to a stated uncertainty, since ρ and Jc scale with it (P-3, P-16). The authors' own earlier paper [3] (C-003) shows XRD, TEM and ρ(T) for same-recipe films on LaAlO3.

**Assessment.** Gap, moderate. The growth and the geometry are described and the earlier paper characterizes the recipe well. For chips A and B no R(T), Tc, doping measure or thickness uncertainty is shown, the patterning anneal and the irradiation can change the oxygen state, and four of the eight bridges are not accounted for (Q-1, Q-2, Q-3). The Jc recomputed from Ic and the stated geometry agrees with the plotted value to 8% (E-01).

**Claims affected.** A-01, A-02, A-05.

**What would close it.** R(T) for an unirradiated bridge on each chip with the Tc criterion, a thickness with its uncertainty, and a statement of what the other four bridges are.

## Topic 2: He-FIB irradiation and the dose

**What the paper does.** 30 keV He+ in a Zeiss Orion NanoFab, "175 µm field-of-view, 20 µm aperture, spot control 4.5 and 5.6 pA (3.2 pA) beam current for chip A (chip B)", "estimated FWHM of about 21 nm", a square lattice with a = 100 nm written into "three nonoverlapping areas of 120 µm width and 150 µm length" per bridge, ions per spot 5 and 10 ki (chip A) and 20 and 40 ki (chip B) (Sec. IV.B, pp. 7-8).

**What standard practice requires.** Dose reported with the beam width, since ions per spot is a fluence only through the beam area ([40], C-001, which states its beam width and shows doses on one substrate at "otherwise identical conditions"); the same beam for compared bridges (P-24, P-26).

**Assessment.** Gap. The beam width is a single estimate with no stated method, the beam current differs between the chips (5.6 and 3.2 pA), the wording of the settings line is ambiguous, and the fluence series is split over two chips of different thickness (B-02). The comparison with YBCO takes ions per spot at face value (B-04). The three 150 µm areas (450 µm) are shorter than the 497 and 501 µm between the voltage probes, so a part of the bridge between the probes may be unirradiated, or the layout differs from what the text says (Q-6); the ρ conversion uses the full probe distance (about 11% effect on ρ, none on R or Ic).

**Claims affected.** B-02, B-04, B-05, A-03.

**What would close it.** A measured beam profile for each session, the four fluences on one chip, and the irradiated length in relation to the voltage probes.

## Topic 3: SRIM/TRIM modelling of the damage

**What the paper does.** SRIM/TRIM for a 21 nm Gaussian beam on a 50 nm film, substrate neglected, orthogonal incidence (Fig. 2); the dpa for full suppression (0.3) taken from YBCO [52] (Sec. II.A, p. 3).

**What standard practice requires.** The conditions of a borrowed threshold, and the effects the binary-collision code omits (channeling along c, dynamic annealing) (P-25). [52] (C-002) itself reports a suppression rate 0.3 times the NIEL-predicted one and attributes it to channeling, and cautions on comparisons.

**Assessment.** Gap, minor. The simulation is a reasonable motivation and is hedged ("might"); the threshold's conditions and channeling are not discussed for Bi-2212, and the simulated film is 50 nm instead of the 42 and 49 nm measured. No image of the patterned film is shown.

**Claims affected.** A-03, A-04, A-09, B-05.

**What would close it.** A cross-section TEM image of a 40 ki/spot site, or a broad-beam dose series for Bi-2212 giving its own Tc against dpa.

## Topic 4: Magnetotransport measurement (R and Ic)

**What the paper does.** Four-probe measurement in a pulse-tube cryostat with a Keithley 6221 and 2182, both current polarities, an electromagnet rotating B in a plane perpendicular to the current, and Ic from I-V curves at 10 µV/cm, interpolated (Sec. IV.C, p. 8).

**What standard practice requires.** The excitation current of the resistance measurement, the field and angle calibration and zero, the temperature stability, and the electric-field criterion (P-5, P-9).

**Assessment.** Mostly sound, with gaps. The instruments, the polarity reversal and the Ic criterion (10 µV/cm over about 0.5 mm is 0.5 µV, well within the 2182's range) are stated; the quantities recompute (ρ and Jc, E-01, C-03). Missing: the current used for R(B) and R(α) (the depth of matching minima depends on it), the field calibration, the temperature stability, and the angle zero, which Fig. 4 shows is offset by about 0.8° (C-06, D-03).

**Claims affected.** B-01, C-01, C-06, D-02, D-03, E-01.

**What would close it.** The excitation current, the calibration of the field and angle scales, and the angle offset with its uncertainty.

## Topic 5: Angular scaling analysis

**What the paper does.** Scaling of R(B) and Ic(B) with B* = B sqrt(γ^-2 sin²α + cos²α), γ = 12 "as a fit parameter" (Eq. 1, Fig. 5, p. 4).

**What standard practice requires.** The fit procedure, the uncertainty of γ and its comparison with the limiting cases (P-11, P-28), here B cos α (γ → ∞) and the intrinsic value of about 180 [3] (C-003); [63] (C-004) states the limit.

**Assessment.** Gap, with the consequence in D-03. The collapse is shown and is tight. The value of γ is not fixed by the data: at 75° the effect of γ = 12 on the dip position is 4.5%, smaller than the 6.5% per degree an angle offset of the size seen in Fig. 4 (about 0.8°) would cause; a least-squares comparison of seven readings from Figs. 5a and 5c fits γ of 15 or more with that offset as well as γ = 12 (Phase 7).

**Claims affected.** D-02, D-03, D-05, D-04.

**What would close it.** γ with its interval from a stated fit, with the angle zero fixed independently.

## Topic 6: Replication, controls and statistics

**What the paper does.** One bridge per fluence, one bridge for the Ic and angular data, no error bars, one temperature for R(α) and one for Ic(α).

**What standard practice requires.** The number of independent devices behind each result and the unit of replication (P-20), and a reference without the effect (P-6).

**Assessment.** Gap, minor in effect. The central observations (matching at the predicted field in both signs, at 2Bm, shifting with cos α) are strong enough in themselves that a single device is acceptable for the existence of the effect (B-01, A-06). It is a limit on generality, on the dose trend (B-02) and on the enhancement claim (E-03), because no unirradiated bridge is shown and four of the eight bridges are not described.

**Claims affected.** B-02, C-05, E-03, D-04.

**What would close it.** A second bridge for the 40 ki/spot condition, and Jc(B) and R(B) of an unirradiated bridge from the same chip.

## Topic 7: Consistency between the quantities

**What the paper does.** The same bridge is shown in R(B) (Figs. 3, 5), R(α) (Fig. 4a), Ic(α) and Ic(B) (Figs. 4b, 5c) and Jc(B) (Fig. 6).

**What standard practice requires.** Agreement of the quantities obtained in different ways (P-17).

**Assessment.** Sound. Bm = Φ0/a² = 0.2068 T agrees with all the matching positions (± 0.01 T); the angles of the high-field dips (78.1°, 101.9°, 65.6°) agree with Fig. 4 apart from the offset of about 0.8°; ρ from R (958 nΩ cm per Ω) reproduces the plateau of Fig. 5a from Fig. 4a (0.22 Ω to about 210 nΩ cm); Jc = Ic/(wd) reproduces Fig. 6a to 8%; R(α) at Bm follows R(B∥c) at Bm cos α within about 15% for 30° to 55° (C-03). The matching-peak positions in R and Ic agree in field.

**Claims affected.** A-06, B-01, C-04, C-06, E-01, E-05.

**What would close it.** Nothing needed.

## Topic 8: Availability of data

**What the paper does.** "available from the corresponding author upon reasonable request" (p. 8); no code.

**What standard practice requires.** Data in a repository or a stated reason (P-1, P-2).

**Assessment.** Gap. The analysis (Tc criterion, scaling, γ) is described only in outline.

**Claims affected.** none directly.

**What would close it.** Deposition of the R(B, T, α) and Ic data and the scaling script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | Topics 5, 8; D-03 |
| P-3 | Uncertainties stated | departs | Topics 1, 5; A-05, D-03 |
| P-4 | Uncertainty carried through | departs | Topic 4; E-01 |
| P-5 | Calibration described | departs | Topic 4 |
| P-6 | Control without the effect | departs | Topic 6; E-03, C-05 |
| P-8 | Alternatives tested | departs | C-03, D-03, D-05 |
| P-9 | Processing steps described | departs | Topics 1, 4; A-05 |
| P-10 | Unprocessed data shown | departs | A-05 (Tc not shown) |
| P-11 | Robustness to γ and angle zero | departs | Topic 5; D-03 |
| P-12 | Tier-3 evidence | complies | D-04 |
| P-13 | Independent lines of evidence | complies | D-04, E-05 |
| P-14 | Conclusions match results | departs | B-04, D-03, F-03 |
| P-15 | Values beyond limits | complies | A-07, B-03 |
| P-16 | Same samples and values everywhere | departs | A-02; Q-3, Q-13 |
| P-17 | Numbers recomputable | complies | Topic 7 |
| P-18 | Figures show what the text says | complies | C-01, C-06 |
| P-19 | Separate measurements, separate data | complies | E-05 |
| P-20 | Number of independent samples | departs | Topic 6; B-02 |
| P-21 | Effect sizes with uncertainties | departs | D-03 |
| P-22 | Analysis choices disclosed | departs | Topic 6 |
| P-23 | Scatter fits the measurement | complies | Figs. 3, 6 |
| P-24 | Dose compared on a common basis | departs | Topic 2; B-04 |
| P-25 | Borrowed dpa threshold and SRIM limits | departs | Topic 3; A-03 |
| P-26 | Fluence series under one beam condition | departs | Topic 2; B-02 |
| P-27 | Matching at Φ0/a², both signs, depth against a reference | complies | A-06, B-01 (reference not shown) |
| P-28 | Scaling separates γ from B cos α and from the intrinsic value | departs | Topic 5; D-03 |

## Effect on verdicts

No verdict changed.
