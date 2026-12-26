# Extraction

## 1. Bibliographic header

- Title: Magnonic Electron Micro-Optics for Ultrafast Transmission Electron Microscopy
- Authors (as printed): J. Schultz, M. Herzog, A. Lubk, A. Alfonsov, N. Gauquelin, J. Verbeeck, I. Soldatov
- Server: arXiv (cond-mat.mtrl-sci); identifier arXiv:2612.18152v1, dated 11 Dec 2026; publicly available
- Landing page https://arxiv.org/abs/2612.18152v1: no correction, withdrawal or retraction notice

## 2. Abstract (verbatim; the listing's text matches)

Ultrafast transmission electron microscopy (UTEM) combines sub-nanometer spatial resolution with femtosecond temporal resolution and has emerged as a powerful dynamic imaging technique for studying ultrafast transient processes on atomic length scales. Here, we present an approach to achieve sub-nanosecond time resolution in UTEM using a µm-sized magnetic deflector. The electron-beam chopper can be tuned into magnetic-resonance operation, enabling beam deflection at frequencies of several GHz. The capabilities of the approach are demonstrated by probing the current-driven gyration of a vortex core in a µm-sized soft-magnetic island.

## 3. Figures, tables, equations

- Fig. 1 (p. 2): (a) schematic; (b) SEM of a dipole deflector, scale bar 250 um, outlined Py pieces about 200 x 140 um (+/-10%); (c) LTEM image of the Py sample, 2 um bar.
- Fig. 2(a) (p. 3): MOKE loop M_y vs B_y. At 0 mT, M about +0.5 (decreasing) and -0.45 (increasing), +/-0.05. Inset: yoked pole piece, scale bar 300 um, outer width about 0.8 mm, central bar about 0.2 mm.
- Fig. 2(b): deflection vs frequency, 80 keV, nominal 125 mA: 300 urad (10 MHz), 319 (75), 247 (250), 259 (750), 77 (1.0 GHz), 155 (1.5), 107 (1.75), 230 (2.75), 161 (3.0), 236 (3.25), 12 (6 GHz), reading +/-5 urad. Dashed "band limit" curve with no stated origin.
- Fig. 2(c): FMR map, h = 800 nm, in plane, -30 to 30 mT, 0-8 GHz.
- Fig. 3 (p. 4): orbit diameter vs drive frequency; experiment 248 +/- 50 nm at 50 MHz, 440 +/- 50 nm at 52 MHz; simulation about 42 and 113 nm.
- Fig. 4 (p. 4): six experimental and six simulated frames, 0-22.5 ns; bars 800 nm and 200 nm.
- Fig. 5 (p. 5): (a) time average, 1 um bar; (b) speed-coloured markers, scale 28-47 m/s; marker loop about 340 x 430 nm (+/-20 nm, from the source figure).
- Extended Data Figs. 1-3 (p. 10): FMR geometry; FMR maps at h = 300, 500, 800 nm; cross-section TEM (33.44 nm).
- Figs. S1, S2 (p. 11): 1 MHz time-resolved deflection; proposed three-condenser chopping setup.
- No numbered equations; one unnumbered fit function in Appendix S1.

## 4. Methods

- Devices: Cr backside mask, 200 um Si, 30 um apertures, 200 nm Cu, 10 nm Pt, 800 nm Py, Bosch etch; 50 ohm series resistor, wire bonds, coax (p. 2, 5-6).
- MOKE: home-built Kerr microscope, +/-25 mT, image subtraction. Deflection: Siglent SSG5000X, nominal 125 mA, 1 MHz-5 GHz log steps, 80 keV, 18 m camera length (Fig. 2(b) has a point at 6 GHz).
- FMR: PNA-X, coplanar waveguide in cryostat; h = 300, 500, 800 nm.
- Sample: Py 5 um x 5 um x 33 nm on SiN, Au contacts.
- Simulation: mumax3 v3.11.1, Zhang-Li torques, 3.25 nm in-plane cells, one cell in z, Msat 800 kA/m, A 11 pJ/m, alpha 0.005, 44-56 MHz, 700 ns; LTEM simulated at 2 um defocus.
- UTEM: deflector in C2 aperture plane, 300 kV, Lorentz mode, defocus -13.73 mm; 50 MHz, about 6 ns windows, 2.2 ns delay steps, 1.5 s exposure.
- Velocity: time average, polar transform, brightest pixel.
- Samples named: dipole deflectors (yoked and open), pole heights 800 nm (also 300, 500 for FMR), one Py film. The paper says different samples of the same geometry were used for deflection and FMR.
- Not stated: which deflector geometry was used for the UTEM experiment; strip current at frequency; number of devices measured; current density during the UTEM run; polar fit radius; uncertainties of speed and angle; origin of the dashed band limit; spot size.

## 5. Supplementary material

Appendices S1, S2 and Extended Data are in the PDF. Supplementary Videos 1 and 2 are in the arXiv source package (opened in this run; frames viewed). No ancillary files are listed on the abstract page.

## 6. Data and code availability

Both to be deposited in OPARA upon publication; available on request until then.

## 7. Headline claims

1. Deflection of 300 urad at 80 keV (Sec. III), tier 2.
2. Comparable deflection at GHz frequencies (Sec. II B; Abstract), tier 2.
3. FMR and deflection resonances coincide (Sec. II B), tier 2.
4. Ferromagnetic resonance is responsible for the enhancement (Sec. II B; title), tier 3.
5. The resonances are tunable by material or geometry (Sec. III), tier 2.
6. Switchable on sub-ns timescales (Sec. III), tier 2.
7. About 6 ns windows at 50 MHz (Sec. II C), tier 2.
8. A material defect deforms the orbit (Sec. II C), tier 2.
9. Vortex gyration imaged time-resolved (Sec. III; Abstract), tier 2.
10. Approach to sub-ns resolution (Abstract), tier 2.
11. Picosecond range reachable (Sec. III), tier 2.

## 8. Open questions

- Q-1: Do the device dimensions in Figs. 1(b) and 2(a) match the stated 10-100 um? (p. 2-3)
- Q-2: How is "hysteresis-free" reconciled with the loop in Fig. 2(a)? (p. 3, 5)
- Q-3: What current flows in the strip at each frequency? (p. 2)
- Q-4: What is the dashed band-limit curve? (p. 3)
- Q-5: Which FMR frequencies are compared with which deflection peaks? (p. 3)
- Q-6: Does Fig. 5 support 38 m/s at 50 MHz? (p. 5)
- Q-7: Why is the experimental defocus -13.73 mm and the simulated one 2 um? (p. 6)
- Q-8: Is the 130 urad at 300 keV and the 3 GHz value consistent with Fig. 2(b)? (p. 11)
- Q-9: Why does Fig. 4 reach 22.5 ns when a period is 20 ns? (p. 4)
- Q-10: Where is the defect or grain boundary? (p. 5)

No text addressed to a reviewer or an AI system was noticed.
