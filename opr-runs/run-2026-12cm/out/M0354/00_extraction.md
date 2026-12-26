# Phase 0: Extraction

## 1. Bibliographic header

- Title: Non-volatile control of surface acoustic waves
- Authors (as printed): Joel Billermann, Sebastian Walfort, Matthias Weiß, Niklas Vollmar, Hubert J. Krenner, Martin Salinga
- Server: arXiv, arXiv:2612.01668v1, cond-mat.mtrl-sci, submitted 1 December 2026. Publicly available.
- Landing page https://arxiv.org/abs/2612.01668v1 : no withdrawal, correction or replacement notice; only v1; no ancillary files listed.

## 2. Abstract (verbatim, from the PDF)

"Surface acoustic waves facilitate compact radio-frequency signal processing, but reconfiguring acoustic devices generally requires sustained external control. In contrast, non-volatile electronic and photonic memories retain programmed states without continuous power. Here, we demonstrate non-volatile control of surface acoustic waves using thin films of phase change materials. Switching between amorphous and crystalline states changes their electrical conductivity and thereby their acoustoelectric interaction with propagating waves. Ge2 Sb2 Te5 enables programmable attenuation, whereas GeTe provides low-loss phase modulation. We exploit the latter to realize switchable reflectors for freely propagating waves and Mach–Zehnder interferometers for guided waves. Writing the acoustic response directly into a persistent material state enables reconfigurable control of wave propagation in radio-frequency circuits."

## 3. Figures, tables and equations (PDF page numbers)

- Eqs. (1)-(3), p. 3, 5: acoustoelectric attenuation, velocity shift, characteristic sheet conductivity. K²eff = 0.053.
- Fig. 1, p. 4: A, attenuation and phase shift vs sheet conductivity at 363 MHz (peak ≈ 0.066 dB/µm; full phase shift ≈ -4.9e-3 π/µm); GeTe amorphous band read at about 8e-9 to 5e-8 S, crystalline about 8e-4 to 5e-3 S (±0.1 decade). B, switching schematic. C, device. D, time-resolved amplitude: 1.3 → 5.0 → 18.6 mV (±0.3), settled about 0.3 µs after each pulse (±0.05). E, S21 spectra, crystalline ≈ -40, one spot ≈ -28, two spots ≈ -17 dB (±2). F, four cycles, -18.7 dB after amorphizing, -31 to -33 dB after recrystallizing.
- Fig. 2, p. 7: A, device and 2D FE potential. B, four-point device and stack. C, six cycles: reflectivity 0.72-0.96; R4P about 45 Ω to 5e6 Ω; phase -0.3 to 1.45 rad; theory lines -0.3 and 1.55 rad; S21 at 305 MHz -21.2 dB (amorphous plateau) and -23.0 dB (crystalline plateau), ±0.1 dB. D, acoustoelectric current linear in U² at four temperatures, 6.5 to 21.6 nA at 64 V². E, sheet conductivities of amorphous GeTe at those temperatures, about 1.4e-8 to 8e-8 S.
- Fig. 3, p. 9: phononic crystal. A, S11/S21: crystalline dip about -32.5 dB at 307 MHz, amorphous about -22 dB. B, FE bands. C, unit cell. D, reflectance and surface-tilt map at 306.88 MHz over 700 µm.
- Fig. 4, p. 10: A, cutout waveguide, d/w 36-54 %. B, FE fields. C, d/w = 41 %, 660 µm GeTe: S21 overlaps for the two states; caption states 1.2π at 305 MHz (the traces, re-read in Phase 7, give amorphous minus crystalline = 0.82π modulo 2π); group delay difference ≈ 1.7 ns (caption).
- Fig. 5, p. 12: Mach-Zehnder. D left: high and low states, d/w 41 % and 52 %. D right (f = "301 - 309 MHz"): 52 % first minimum at 0.65 mm switched length (±0.03); 41 % stays between -23 and -24.3 dB to 1.0 mm and reaches its minimum at 2.1-2.3 mm (±0.05). C, E: surface-tilt maps.
- Fig. S1, p. 27: cooling simulation; GST below Tg within 10 ns.
- Fig. S2, p. 28: about 40 cycles of the four-point device; phase unchanged; resistance points lost.
- Fig. S3, p. 29: S11 resonances, FSR 511 kHz, cavity 3.89 mm.
- Fig. S4, p. 30: simulated insertion loss and phase shift vs d/w: about 0.93e-3 π/µm at 41 %, 1.2e-3 at 52 % (±0.05e-3).
- Fig. S5, p. 32: average group velocity (m/s) at 2.66, 3.47, 4.27 mm: tungsten 3172, 3296, 3303; 36 % cutout crystalline 3210, 3335, 3399; part. amorphous 3287, 3406, 3498 (±5). Transmission: crystalline -14.0, -14.25, -13.9 dB; part. amorphous -14.35, -16.35, -16.5 dB.
- Fig. S6, p. 33: MZI switching by stitched spots; row 1 up to 1 mm in the cutout, row 2 beside it.
- Table S1, p. 26: thermal and optical constants. Table S2, p. 34: elastic constants (Ge used for GeTe).

## 4. Methods (pp. 21-25, 33-36)

- Substrate 128° YX LiNbO3. GST stack 10 nm Al2O3 / 30 nm GST / 5 + 12.5 nm Al2O3; GeTe stack 15 nm ALD Al2O3 / (200 nm W) / 30 nm GeTe / 1.35 nm + 50 nm Al2O3; Au/Cr IDTs (GST), Al IDTs (GeTe).
- Switching: 60 fs, 800 nm laser, 10x objective, stitched spots; one pulse to amorphize, several thousand to crystallize (Fig. 1F caption: about 1000 per step). Fluences not stated.
- Electrical: R&S ZNL6 VNA; Agilent 81160A and Tektronix oscilloscope with wavelet envelope; Keithley 2450.
- Surface tilt: pulsed beam deflection, averaging, drift alignment, masking, 1D wavelet bandpass, Gaussian smoothing.
- Simulation: COMSOL. GeTe conductivity from four-point measurement on SiO2: amorphous (as-deposited) 6.58e-2 S/m, hot-plate crystallized 1.11e5 S/m.
- Devices with data: one GST delay line; one GeTe four-point device; one phononic crystal; waveguides (41 % in Fig. 4; 36 % at three lengths in Fig. S5); two MZIs (41 %, 52 %). The number of devices fabricated is not stated.
- Left unstated: laser fluences and spot sizes per device; temperature control and the source of the Fig. 2E conductivities; S21 calibration and gating for Figs. 1-5; uncertainties; time between programming and reading; RF drive power.

## 5. Supplementary material

Supplied within the arXiv PDF (Materials and Methods, Supplementary Text, Figs. S1-S6, Tables S1-S2, refs. 50-56). No referenced item is missing.

## 6. Data and code availability

"The data will be made publicly available in a suitable repository upon publication." No code.

## 7. Headline claims

1. Non-volatile control of SAWs with PCM thin films (abstract, p. 1). Tier 2.
2. GST enables programmable attenuation (abstract). Tier 2.
3. GeTe provides low-loss phase modulation (abstract). Tier 2.
4. GeTe phase contrast ≈ 0.55π in agreement with theory (p. 6). Tier 2.
5. Programmed response retained without continuous control (pp. 5, 13). Tier 1.
6. Switchable reflector (abstract, pp. 8-9). Tier 2.
7. Pure phase modulation of guided SAWs (p. 11). Tier 2.
8. Continuously programmable Mach-Zehnder transmission (pp. 11, 13). Tier 2.
9. Reconfigurable wave control in RF circuits (abstract). Tier 2.

## 8. Open questions

- Q-1: Do the amorphous GeTe bands in Fig. 1A follow from the stated 6.58e-2 S/m? (pp. 4, 36)
- Q-2: Is the amorphous-crystalline transmission difference "about 1 dB" (p. 6) when Fig. 2C shows about 1.8 dB?
- Q-3: Can an impedance mismatch of this film give that difference? (p. 6)
- Q-4: Is the acoustoelectric current checked by reversing the SAW direction? (pp. 6-8)
- Q-5: How were the Fig. 2E sheet conductivities obtained? (p. 7)
- Q-6: Why does amorphous GeTe transmit 2 dB less in Fig. 3A but more in Fig. 2C? (pp. 7-9)
- Q-7: Does Fig. 5D (41 %) agree with 1.8e-3 π/µm from Fig. 4C? (pp. 10-12)
- Q-8: Does Fig. 4C agree with the simulation in Fig. S4? (pp. 10, 30)
- Q-9: Are the Fig. S5 group-velocity differences compatible with the 1.7 ns of Fig. 4C? (pp. 10, 32)
- Q-10: How long after programming were states read? (no retention data)
- Q-11: Do cited works carry notices that matter to their use (refs. 28, 37)?
- Q-12: Do the measured quantities carry uncertainties? (throughout)
