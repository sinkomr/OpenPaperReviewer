# Extraction

## 1. Bibliographic header

- Title: Fast On-Chip Thermometry with TiN Kinetic Inductance Resonators in 22 nm Process Technology
- Authors as printed: Johann Drayne, George Ridgard, Lorenzo Peri, Frederic Schlattner, Fabio Olivieri, Mathieu de Kruijf, Isaac Harris, Grayson Noah, James Kirkman, Alberto Gomez-Saiz, M. Fernando Gonzalez-Zalba, Thomas Swift
- Identifier: arXiv:2608.27057v2 [quant-ph], 28 Aug 2026. Preprint; publicly available.
- Notices: the abstract page (https://arxiv.org/abs/2608.27057v2) lists v1 and v2 and shows no withdrawal or correction notice. No ancillary files.

## 2. Abstract (verbatim; the listing matches)

"Understanding the temporal and spatial dependence of temperature is critical in high-performance cryogenic devices. Typical thermometry techniques struggle to simultaneously combine high bandwidth, sensitivity and on-chip integration, limiting their ability to measure fast intra-device thermal fluctuations. Here, we demonstrate a time-resolved thermometry platform based on TiN kinetic inductance resonators integrated in a 22 nm FDSOI chip. By tracking temperature-dependent shifts in the resonant frequency, we achieve sub-millikelvin temperature sensitivity down to temperatures of 100 mK. Time-resolved on-chip pulsed heating experiments as a function of distance reveal an onset delay, consistent with a quasi-ballistic heat propagation velocity of 3.9±0.1 mm µs−1. We also show that elevated temperatures increase net thermal conductance, shortening thermal relaxation times across all spatial separations. This behaviour manifests in two distinct regimes: a substrate-limited regime at 100 mK, where cooling rates vary with heater distance, and a Kapitza boundary-limited regime at 400 mK, where thermal relaxation becomes more spatially uniform. These measurements demonstrate kinetic inductance thermometry's ability to rapidly probe non-equilibrium temperature dynamics in cryogenic devices such as quantum processors."

## 3. Figures, tables, equations

Values marked (v) were read from the PDF's vector drawing commands, so their reading uncertainty is below the marker size.

- Fig. 1 (p. 2): chip floorplan; circuit; S11 versus TMXC (dips about 692 to 617 MHz); Lk(TMXC) with fr inset. (v) Plotted low-temperature Lk = 123.2 nH, 25 mK steps from 25 to 950 mK; Lk(950 mK)/Lk(low) = 4.75; inset fr = 697 to 699 MHz below 175 mK.
- Eq. 1 (p. 2): Mattis-Bardeen Lk(T). Eq. 2: Lk from fr. Text: Lk(0) = 131 nH, Ctotal = 407 fF (d = 0.2 mm); 131 and 149 nH "polyresistor variants"; Tc = 1.1 K.
- Eq. 3 (p. 3): bandwidth-normalised sensitivity.
- Fig. 2 (p. 3): sigma_fr, dTMXC/dfr (caption says dfr/dTMXC) and deltaT versus TMXC. (v) At 100 mK: sigma_fr = 3.0e5 Hz, dT/df = 1.0e-7 K/Hz, deltaT = 1.8e-4 K/sqrt(Hz). sigma_fr ranges from 4.6e4 to 7.5e5 Hz between 100 and 900 mK. BW about 30 kHz (33 points x 1 us), 250 repeats.
- Fig. 3 (p. 4): (a) fr(t) at 32 uW, dip to about 500 MHz; (b-d) DeltaT(t) at 0.2, 1.6, 2.5 mm, 0.5 to 32 uW, peaks about 545, 318, 278 +/- 5 mK. TMXC not stated. Fit curves begin at DeltaT about 210, 210, 205 mK at 32 uW.
- Eq. 4 (p. 4): single exponential. Eq. 5: tau = sum C / sum G. Eq. 6: d tau/dT.
- Fig. 4 (p. 5): (a) tau versus TMXC: 100 mK: 106 to 121 us (0.2 mm), 122 to 137 us (1.6 mm), 143 to 148 us (2.5 mm); 400 mK: 67 to 83 us. (b) tau versus Tmax: at 100 mK Tmax spans 290 to 765 mK (0.2 mm), 228 to 530 mK (1.6 mm), 240 to 505 mK (2.5 mm); at 400 mK highest-power Tmax about 800, 600, 575 mK. Reading uncertainty +/- 5 mK, +/- 2 us.
- Fig. 5 (p. 5): (a) normalised rise in the first 2.1 us, 40 ns points; dashed onsets (v) 0.330, 0.682, 0.880 us. (b) (v) markers at (0.220, 0.330), (1.580, 0.682), (2.510, 0.880) (mm, us), RF-power control at (0, 0.284); drawn line: intercept 0.2745 us, slope 0.2547 us/mm. Text: 3.9 +/- 0.1 mm/us, 274 +/- 4 ns; loopback 180 ns; ring-up 15 ns; residual about 80 ns.

## 4. Methods

- Sample: one 3 mm x 3 mm GlobalFoundries 22FDX chip; three TiN resonator thermometers at 0.2, 1.6, 2.5 mm from one transistor heater. Calibration data (Figs. 1, 2) are shown for the 0.2 mm thermometer only; Figs. 3 to 5 show all three.
- Calibration: TMXC in 25 mK steps, 15 min each, VNA, RuOx thermometer.
- Time-resolved: Qblox QRC; fixed RF frequency stepped across the band; 50 averages; 10 ms between pulses; 300 us pulses; 40 ns integration for Fig. 5.
- Heater: power from DC source current at gate 0.98 V; pulsed gate from 0.2 V to 0.98 V.
- Fits: single exponential from 26 us after pulse end over 280 us, global constrained fit, Tbase anchored to the pre-pulse baseline. Onsets from a linear-plus-exponential fit.
- Not stated: TMXC of Fig. 3 and of Fig. 5; chip thickness; die attach and epoxy thickness; calibration of the 1.6 and 2.5 mm thermometers and which of them is 149 nH; uncertainties on tau, Tc, deltaT; fitted c_n, g_n; the onset-fit window.

## 5. Supplementary material

None referred to and none supplied.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Time-resolved KI thermometry platform in 22 nm FDSOI (abstract; tier 2)
2. Sub-millikelvin sensitivity down to 100 mK (abstract; tier 2)
3. Onset delay consistent with quasi-ballistic propagation (abstract; tier 2)
4. Velocity 3.9 +/- 0.1 mm/us (abstract, Fig. 5; tier 2)
5. Higher temperature increases net conductance (abstract; tier 1)
6. Relaxation times shorten at all separations (abstract, Fig. 4a; tier 1)
7. Cooling rates vary with distance at 100 mK (abstract; tier 2)
8. Uniform relaxation at 400 mK (abstract; tier 2)
9. Substrate-limited and Kapitza-limited regimes (abstract; tier 2)
10. Ability to rapidly probe non-equilibrium dynamics (abstract; tier 2)

## 8. Open questions

- Q-1 (p. 3): does "sub-millikelvin sensitivity" mean a noise density or a resolvable temperature change at the stated bandwidth?
- Q-2 (p. 3): is sigma_fr "essentially flat" as stated, given Fig. 2a?
- Q-3 (p. 2): why does Fig. 1d plot Lk about 123 nH when the text gives 131 nH?
- Q-4 (p. 2): does Eq. 1 with Tc = 1.1 K reproduce Fig. 1d?
- Q-5 (pp. 4-5): at what TMXC was Fig. 3 taken, and is it compatible with Tmax in Fig. 4b?
- Q-6 (p. 4): how much of the decay happens before the fit window?
- Q-7 (p. 4): are the conductances in series (text) or in parallel (Eq. 5)?
- Q-8 (p. 4): can T^3 conductance alone give d tau/dT < 0?
- Q-9 (p. 5): how can a ratio of two T^3 conductances change the bottleneck with temperature?
- Q-10 (p. 5): do the cited TiN lifetimes lie below the measured times?
- Q-11 (p. 5): how sensitive is the velocity to the onset definition?
- Q-12 (p. 6): does the loopback include the heater drive line?
- Q-13 (p. 2): calibrations of the other two thermometers?
