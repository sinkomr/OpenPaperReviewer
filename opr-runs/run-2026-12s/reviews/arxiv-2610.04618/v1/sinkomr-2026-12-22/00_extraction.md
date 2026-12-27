# Phase 0: Extraction

## 1. Bibliographic header

- Title: Spatiotemporal imaging of microwave magnetic fields via magnonic coherent splitting
- Authors as printed: C.K. Wei, Z.J. Chen, J.T. Song, S.H. Ma, W.H. Liu, J.H. Wu, Z.W. Huang, Jinwei Rao, Wei Lu, Bimu Yao
- Server: arXiv:2610.04618v1 [cond-mat.mes-hall], submitted 3 October 2026. Public. 8 pages, 4 figures.
- Landing page https://arxiv.org/abs/2610.04618v1: no withdrawal, correction or retraction notice; one version; no journal reference; no ancillary files listed.

## 2. Abstract (verbatim, p.1)

"Spatiotemporal microwave magnetic-field imaging reveals current flow in high-frequency circuits and nonequilibrium spin dynamics[1–8], yet probes rarely combine calibrated spectral readout, optics-free operation and transient mapping at room temperature[9]. Here ferrimagnetic order in yttrium iron garnet supports coherent coupling from a pump-induced magnon mode[10, 11], converting target-field amplitude into a spectral splitting with all-microwave readout. Sampling the calibrated splitting over position and delay reconstructs spatiotemporal imaging of magnetic fields. Continuous-wave measurement reaches a sensitivity of 58 pT/√Hz and recovers phases across various powers. Combined with time-resolved frequency-comb spectroscopy[3], the method reconstructs transient fields with a 130-ns response time. Coplanar-waveguide imaging validates the magnetic selectivity of the mode-splitting readout, where measured maps agree with simulated magnetic-field distribution. In a microwave amplifier, our reconstruction resolves nonuniform switching dynamics and detects downstream field suppression from an open-contact fault. Magnonic coherent splitting provides a scalable route for optics-free imaging of spatiotemporal field evolution in functional devices."

The listing abstract is the same apart from citation marks.

## 3. Figures, tables and equations

- **Fig. 1 (p.2).** a: concept, 1 mm YIG sphere, PIM |p⟩ and Walker mode |m⟩. b: calibration set-up and |S21| map against B and probe frequency at ωd/2π = 3 GHz; dashed curves (ωd ± g)/2π. c: scan protocols. B axis of 1b spans about 0.05–0.65 µT and the dashed curve ends near 0.63 µT (read ± 0.01 µT). At 0.6 µT the dashed branches are at about 3.0053 and 2.9948 GHz (± 0.0002 GHz).
- **Unnumbered relation (p.2).** g(B) = 2πA√(B − B0). B0 = 115.7 nT (caption, p.2). No value of A, and no uncertainty on A or B0, is printed.
- **Fig. 2 (p.3).** a: spectra and fits at 240 and 302 nT; dips near 2.9969/3.0021 GHz and 2.9962/3.0028 GHz (± 0.0002); scattered points near 2.999 GHz. b: d|S21|/dωp. c: sensitivity against Fourier frequency, about 0.02–160 Hz; rises to about 4×10³ pT/√Hz at the lowest frequency; dashed line 58 pT/√Hz. d: measured against set phase at attenuations 1–9 dB. Read from 2d, 9 dB: set 60°, measured 49° ± 3°; set 75°, 63° ± 3°; set ±180°, offset about +5°. e: B² against reference phase for set phases 30°, 105°, 180°.
- **Fig. 3 (p.4).** a: CW scanning set-up. b: measured |B| map, colour scale up to 800 nT, x from about −54 to 0 mm, y ±10 mm, 2 mm height. c: simulated |By|. d: simulated |Ey|. e: line cuts at y = 0.5 mm, vertically offset, y ticks unlabelled. Read from 3e: measured minimum near x = −22 mm, simulated B minimum near −20.5 mm, simulated E minima near −37.5 and −4 mm (± 0.5 mm). f: time-resolved set-up (AWGs, spectrum analyser, oscilloscope). g–j: maps at 2.0, 4.6, 7.2, 9.8 µs. k: B at (−37, 0) mm and drive envelope. Read from 3k (digitised from the embedded image, ± 0.01 in amplitude, ± 0.05 µs): drive-off level measured 0.17, drive 0.09; plateau 0.96–0.99; 10–90% rise about 1.2 µs measured, 1.4 µs drive; half-height times measured 1.96 and 6.96 µs, drive 2.04 and 7.00 µs.
- **Fig. 4 (p.5).** a: amplifier photograph, P1, P2. b: maps at τ = 1, 4, 15, 20 µs, about 0–24 mm × 0–19 mm. c: control voltage (on 0–15 µs), RF output, B at P2, 0–20 µs, vertically offset. Read from 4c (digitised, ± 0.02 of the scale bar): B and RF traces are still falling at 20 µs and end at about their 0 µs values; after normalisation each to its own range they differ by at most 0.08 (rms 0.03). d: gain G(τ), −1.4 dB at 0 and 20 µs, 2.7 dB at 15 µs (± 0.1 dB). e, f: steady-state maps, normal unit and second unit with lifted capacitor; colour scale to about 650 nT; arrow near x = 19 mm.

## 4. Methods

Stated:
- Sensor: one YIG sphere, 1 mm diameter (p.2), about 10^19 spins, damping 10^-5 (p.1); DC bias (permanent magnet along z in scanning, Fig. 3 caption).
- Calibration: sphere on CPW driven at 3 GHz, B varied, spectra fitted to a coupled-mode model (Supplementary Note 1).
- Sensitivity: operating point 240 nT, readout at fixed frequency at the maximum of d|S21|/dωp; Allan deviation over 3.1–431.3 ms; noise ASD divided by |d|S21|/dB| (p.2–3; Supplementary Note 2).
- Phase: coherent reference field added; phase from sinusoidal fit of B² (p.3).
- CPW imaging: open-ended CPW, near 3 GHz, 2 mm height; drive frequency adjusted at each position to track the Walker mode, total variation below 0.2% (p.3).
- Time-resolved: trFCS, delay steps 200 ns, response time 130 ns attributed to magnon damping (p.4).
- Amplifier: commercial RF amplifier, CW input, pulsed control voltage, 0–20 µs window (p.6).
- Samples: one YIG sphere (p.2); one CPW; one normal amplifier and a second amplifier with a lifted output DC-blocking capacitor (p.6). The abstract and conclusions say "a microwave amplifier"/"a commercial RF amplifier".

Not stated: value of A; method of converting source power to B (only mentioned in Author Contributions); probe power; input powers to CPW and amplifier; amplifier part number and frequency; probe-pulse width and repetition period in trFCS; comb tooth spacing; scan step; averaging and acquisition time per pixel; spatial resolution; simulation tool and parameters; number of repeats; any uncertainty on any field value.

## 5. Supplementary material

None supplied; no ancillary files on arXiv; no published version found. Referred to and missing: Supplementary Notes 1–5; supplementary videos 1 and 2.

## 6. Data and code availability

"The data that support the findings of this study are available from corresponding authors upon reasonable request." (p.7). Nothing on code.

## 7. Headline claims

1. YIG PIM–Walker coupling converts target-field amplitude into a splitting read by microwaves (abstract; tier 2).
2. The calibrated splitting gives B quantitatively at each position and delay (abstract, conclusion; tier 2).
3. CW sensitivity 58 pT/√Hz (abstract, conclusion; tier 2).
4. Phases recovered across powers (abstract; tier 2).
5. Transient fields reconstructed with trFCS (abstract; tier 2).
6. 130-ns response time (abstract, conclusion; tier 2).
7. Measured field follows the independently recorded drive envelope (conclusion; tier 1).
8. CPW maps agree with simulated magnetic field (abstract; tier 1).
9. Readout is selective for magnetic over electric field (abstract, conclusion; tier 2).
10. Nonuniform switching dynamics resolved in an amplifier (abstract, conclusion; tier 2).
11. Downstream suppression from an open-contact fault detected (abstract, conclusion; tier 1).
12. Scalable route to optics-free spatiotemporal imaging of functional devices (abstract, conclusion; tier 2).

## 8. Open questions

- Q-1: How is B in nT established on the calibration CPW, and with what uncertainty? (p.2)
- Q-2: What does a map pixel report when the field is below B0 = 115.7 nT? (p.2, p.4)
- Q-3: Fig. 3b reaches about 800 nT while the calibration curve ends near 0.63 µT; is g(B) valid there? (p.2, p.4)
- Q-4: What measurement gives the 130 ns, and why is it set by linewidth? (p.4)
- Q-5: Why does the measured trace in Fig. 3k not lag the drive, and why is its off level higher? (p.4)
- Q-6: Is the output field off before the next control pulse in Fig. 4c? What defines the 3.5 µs fall time? (p.5)
- Q-7: Is G(τ) a power gain? (p.6)
- Q-8: Do the normal-unit maps in Fig. 4b(iii) and 4e agree? (p.5)
- Q-9: What is the spatial resolution and the acquisition time of a map? (whole paper)
- Q-10: Over what frequency range can the sensor be tuned? (p.2)
- Q-11: Do references [9], [49] and [50] support the sentences they are attached to? (p.1, p.4, p.6)

No text addressed to a reviewer or an AI system was found.
