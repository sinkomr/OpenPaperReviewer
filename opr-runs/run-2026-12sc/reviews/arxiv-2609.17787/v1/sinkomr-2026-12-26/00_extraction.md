# Extraction

## 1. Bibliographic header

- Title: Superconducting levitation and control of a high-reflectivity micromirror
- Authors as printed: Philipp Koller, Jannek J. Hansen, David Walcher, Tomáš Plichta, Remi Claessen, Martin Žemlička, Philip Schmidt, Rhys G. Povey, Stefan Minniberger, Stefan Putz, Markus Aspelmeyer, Michael Trupke
- Venue: arXiv preprint (quant-ph); identifier arXiv:2609.17787; version reviewed v1, submitted 15 September 2026 (19 pages); publicly available.
- Notices: the listing at https://arxiv.org/abs/2609.17787v1 showed no withdrawal, comment, ancillary file or journal reference on 2026-12-26.

## 2. Abstract (verbatim)

"We introduce a method to suspend an optical micromirror, with a total mass of 30 µg, using superconducting magnetic levitation. The micromirror is formed on a silicon membrane, coated with a high-reflectivity dielectric stack and attached to superconducting microspheres. The object is stably levitated inside a magnetic quadrupole field at cryogenic temperatures. Magnetic feedback on the transverse motion is used to stabilize the position of the levitator within the trapping field, allowing to measure the axial displacement of the levitator using optical interferometry. The system reaches a sensitivity of order 100 pm/√Hz near the axial trap frequency of 167 Hz. This approach enables free-standing mirrors with minimal dissipation and tunable oscillation frequencies, offering a platform for precision sensing and quantum cavity optomechanics in the microgram regime."

The listing's abstract has the same text (with LaTeX unit macros).

## 3. Figures, tables, equations

- Fig. 1 (p. 4): (a) SEM of unreleased levitator, 0.1 mm bar; (b) process sketch; (c) levitator with four PbSn spheres; (d) mirror patch (radius 50 µm) with central dimple (radius ≈10 µm); (e) reflection of the room-temperature microcavity with 1 GHz sidebands. Central-dip FWHM read from (e) ≈ 0.33 ± 0.05 GHz. No linewidth, length or finesse value beyond "≥10^4" is printed.
- Fig. 2 (p. 6): (a) setup; (b) levitation time against trap current, no light; (c) levitation time against probe power at 3 A, with sphere data from [15], inset log-log.
  - (b), from the PDF vector coordinates: (2.0 A, 175 s), (2.5, 148), (3.0, 129), (3.5, 110), (4.0, 93), (4.5, 71), (5.0, 54); uncertainty of reading ≈ 1 s.
  - (c) levitator, same method (P in nW, t in s, ±0.5 nW, ±1 s): (42, 96), (50, 80), (60, 58), (73, 46), (87, 34), (104, 24), (125, 14), (149, 14), (179, 10). A tenth point, (214, 8), is in the drawing but beyond the 200 nW end of the axis.
  - (c) inset: x ticks labelled 10^-2 and 10^2 are 49.9 pt apart; the levitator points step by 0.78 pt where the main panel's powers step by a factor 1.195, i.e. 10.0 pt per decade, so the two ticks span 4.98 decades. The inset has 12 levitator points: the nine visible in the main panel and (214, 8), (255, 6), (306, 4).
- Fig. 3 (p. 10): radial position before (a), after camera cooling (b), after intensity cooling (c); (d) camera frames. Printed: x, y = 47.42(70), 6.02(27) µm; 10.04(21), 1.77(18) µm; 0.05(28), 0.70(26) µm. Plotted sinusoid half peak-to-peak (vector coordinates): 67.05, 8.51; 14.19, 2.49; 0.04, 0.99 µm.
- Fig. 4 (p. 11): (a) displacement spectral density at 3.55 A, cryocooler on and off; dashed line 16 pm/√Hz; axial peak 167 Hz; radial peaks ≈ 51 and 59 Hz; floor near 150–180 Hz about 1×10^-10 (off) and 2–4×10^-10 m/√Hz (on), read ± factor 1.5. (b) axial frequency against levitation time 35–59 s, fit −42.3 ± 1.8 mHz/s.
- Eq. (1), (2) (p. 13): f_z ≈ sqrt(3(4V_s)/(8π²µ0 m_tot)) |b_z| f_geom; f_x,y ≈ sqrt(3(4V_s)/(8π²µ0 m_tot)) |b_x,y|.
- Eq. (3) (p. 13): H_c(T) ≈ H_c(0)(1 − (T/T_c)²), cited to [30].
- Eq. (4) (p. 15): F = c/(2LΔν).

## 4. Methods

- SOI wafer, 20 µm device layer; dimple etched (depth ≈4 µm, diameter ≈20 µm), leaving "15 µm Si device layer"; two oxidation/strip polishing cycles; ROC_x = 120(1), ROC_y = 122(1) µm by white-light interferometry (p. 3).
- DBR: 34 quarter-wave layers Ta2O5/SiO2, 100 µm diameter, lift-off; T ≈ 10 ppm (on Si), ≈20 ppm on sapphire, simulated/specified (p. 3, 14).
- Release 40–60 h in buffered oxide etch; 36 devices per chip.
- Four 90Pb10Sn spheres, 100 µm, press-fitted; T_c ≤ 7.3 K. Mass: 4 × 5.6 µg, membrane ≈10 µg, coating ≤0.5 µg, total ≈30 µg (p. 5, 12).
- Trap: NbTi anti-Helmholtz coils, ~200 turns each, ~4 mm apart; b_z = 24, b_x,y = 12 T A^-1 m^-1 (estimated); Montana cryostat 3.2 K; 2 mm pinhole and 3 mm Spectrosil window at 30 K.
- Optics: 637 nm Toptica DL Pro, 10×/0.28 objective, Mach–Zehnder homodyne with AOMs in both arms (phase lock), camera DMK 37BUX287 triggered at 500 Hz; ≈10 pW of back-reflected light reaches the detector.
- Lifetime: ramp to current, time to drop by camera; warm above 12 K between runs.
- Feedback: camera-based pulsed cooling, then intensity-based proportional cooling (radial). An axial loop is drawn in Fig. 2(a).
- Calibration: "from the interferometer response and optical wavelength" (p. 14).
- Samples: the paper never says how many levitators were measured, which one gave which figure, or whether Figs. 2, 3 and 4 come from the same device. Fig. 1(c) and (d) show "the same levitator"; Fig. 1(e) uses an unreleased structure without spheres.
- Left unstated: number of devices and repeats; uncertainty of lifetimes and powers; how incident power was calibrated; spectral estimator, record length and resolution of Fig. 4; phase-lock bandwidth and its effect on calibration; how Q ≥ 1500 was obtained; cavity length and linewidth for the finesse; pinhole-diameter data; whether axial feedback was on.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

"The data that support the findings of this article will be openly available." (p. 16); no identifier; no code statement.

## 7. Headline claims

| Claim | Location | Tier |
|---|---|---|
| Method to suspend a 30 µg micromirror by superconducting levitation | Abstract 1 | 2 |
| Stable levitation in a quadrupole field | Abstract 3 | 2 |
| Transverse feedback stabilizes position so that axial displacement can be measured | Abstract 4 | 2 |
| Sensitivity of order 100 pm/√Hz near 167 Hz | Abstract 5 | 2 |
| Minimal dissipation | Abstract 6 | 3 |
| Platform for precision sensing and quantum optomechanics | Abstract 6 | 2 |
| Control of the three translational degrees of freedom | Sec. V | 2 |
| Mirror finesse exceeding 10^4 | Sec. II, Fig. 1 | 2 |
| Extended levitation under illumination and better sensitivity than [15] | Sec. V | 2 |

## 8. Open questions

- Q-1: Does the depth (≈4 µm) and diameter (≈20 µm) of the dimple agree with ROC ≈ 120 µm? (p. 3)
- Q-2: What cavity length and linewidth give F > 10^4? (p. 5, 15)
- Q-3: Is the probe power "several nanowatts" or ~100 nW, given 3×10^11 photons/s and Fig. 2(c)? (p. 8)
- Q-4: Does levitation time scale inversely with power as stated? (p. 7)
- Q-5: Does the Fig. 2(c) inset axis agree with the main panel? (p. 6)
- Q-6: Are the Fig. 3 "amplitudes" peak amplitudes? (p. 9, 10)
- Q-7: Where is the 600 s maximum levitation time shown? (p. 7)
- Q-8: Should levitation time scale linearly, or inversely, with pinhole area, and where are the data? (p. 7)
- Q-9: Is 2.5 pm/√Hz the shot-noise limit for 10 pW? (p. 9)
- Q-10: How was Q ≥ 1500 obtained with a frequency drifting 42 mHz/s? (p. 10)
- Q-11: Is any axial feedback result shown? (p. 8–11)
- Q-12: How does the work differ from the levitated mirror of [10]? (p. 1)
- Q-13: Is "extended levitation" compared with [15] consistent with "shorter levitation times" than [15]? (p. 7, 12)
- Q-14: Were the released, press-fitted, levitating mirrors optically characterized? (p. 5)
- Q-15: How many devices and runs stand behind each figure? (all)

No text addressed to a reviewer or an AI system was found.
