# Phase 0: Extraction

## 1. Bibliographic header

- Title: Picosecond photoelastic response to terahertz coherent phonons in kagome semimetal Mn3Sn
- Authors as printed: Anton K. Samusev, Andrey V. Akimov, Anneke Reinold, Tomohiro Uchimura, Siyu Duan, Tim Modrow, Leonid E. Golub, Dirk Schemionek, Steven Nicolai, Jörg Debus, Manfred Bayer, Shunsuke Fukami, Zhe Wang, Alexey V. Scherbakov
- Server and identifier: arXiv:2612.39220v1 (submitted 23 Dec 2026); publicly available; 38 pages including Supporting Information S1-S10.
- Notices: none found on the arXiv abstract page (no withdrawal, comment or ancillary files). https://arxiv.org/abs/2612.39220v1

## 2. Abstract (verbatim, from the PDF; the listing gives the same text)

Ultrafast approaches for manipulating magnonic and spintronic responses enable the control of spin dynamics on intrinsic timescales, opening routes to information processing beyond limits of conventional electronics. Kagome semimetals with topologically nontrivial band structures and unconventional antiferromagnetic phases provide a promising platform for modulating spin-related properties in the terahertz (THz) range. Here, picosecond-steep acoustic pulses are injected into 20- and 30-nm- thick Mn3Sn kagome semimetal layers by photoexcitation of an acoustic transducer, and the ultrafast photoelastic response is monitored via polarization-resolved measurements of reflected probe light. The experiments employ a “remote” THz acoustic excitation geometry, in which the acoustic transducer is separated from Mn3Sn layer by thick crystalline MgO substrate, minimizing thermal and optical side effects. Remarkably, the polarization-rotation signal exhibits sharp picosecond-scale features with a characteristic rise time of ~2 ps, whereas considerably slower ellipticity modulation follows a typical photoelastic temporal response for layers thicker than 10 nm. Transfer-matrix calculations show that these picosecond-scale features originate from the interplay between real and imaginary parts of the dielectric and photoelastic parameters of Mn3Sn. These results demonstrate ultrafast photoelastic dynamics in THz-acoustically driven kagome semimetals and provide a basis for future studies of acoustic control of their electronic and magnetic properties.

## 3. Figures and tables (read from 300 dpi renders; reading uncertainty about ±1 ps, ±2 µrad)

- Fig. 1 (p. 3): sample, setup, geometry. 1a: simulated strain before MgO (±1.5e-3) and after (±0.31e-3, edges ~1 ps, ramp ~40 ps at the highest fluence), values in MgO.
- Fig. 2 (p. 6): (a) rotation for 2.5-20 mJ/cm2; onset moves from about -15 to -35 ps. (b) rotation and ellipticity at B = -0.5, 0, +0.5 T. (c, d) rotation and ellipticity at several spots; rotation amplitude about 10 µrad, ellipticity dips about 30 µrad, plateau about +15 µrad. Lead features near -28 ps, trail near +10 ps. Inset of (c): 5 ps scale bars.
- Fig. 3 (p. 8): probe polarization dependence, 0-180 deg; amplitude = integral over [-10, 30] ps; features sit near -37 and +2 ps, about 8 ps earlier than in Fig. 2.
- Fig. 4 (p. 12): (a) mean strain, trough about -5e-4, plateau about +2.5e-4; (b) rotation vs thickness and absorption length; resolutions 1.5-5.9 ps; (c, d) simulated rotation and ellipticity for isotropic n = 0.6+3i, px = py = 0.05; (e, f) data and simulation, 30 and 20 nm, with nx = 0.6+3.7i, ny = 0.6+3.0i, px = 0.095, py = 0.1, phi_x = 0.3 pi, phi_y = 0.22 pi.
- Eq. (1) (p. 9): p13 = px exp(i phi_x), p23 = py exp(i phi_y).
- Fig. S1: AFM, rms roughness 1.6 nm. S2: stack. S3: thickness oscillations with Ta/W, 55 GHz. S4: parameter sensitivity (titles read n = 0.6+0.3i). S5: waveplate angles. S6: 5-150 K. S7: reflectivity (noise about ±0.6 mV, signal about 3 mV) against rotation (noise ±0.04 mV, signal 0.8 mV). S8: ellipticity at probe fluence 0.07-1.2 mJ/cm2. S9: spectrum of the rotation signal, at noise above about 0.3 THz. S10: n fit maps. S11: field and position.
- Table S1 (p. 35): 20 nm R(x,y) = 0.549 (±6%), 0.577 (±10%); T = 0.148 (±1%), 0.141 (±8%). 30 nm R = 0.678, 0.694 (±5%); T = 0.072, 0.068 (±2%). Extracted: nx = 0.6+3.0i, ny = 0.6+3.1i; minimum deviations quoted 0.11 and 0.83.

## 4. Methods

- Samples: Mn3.05Sn0.95, 20 and 30 nm, sputtered on MgO(110) with W(2 nm)/Ta(3 nm) underlayer and MgO(1.3 nm)/Ru(0.5 nm) cap; 400 C deposition, 500 C anneal; XRD (p. 14). The abstract, results and methods name the same two thicknesses. 20 nm data appear only in Fig. 4f.
- Pump 780 nm, 100 fs, spot 2.25 µm, up to 20 mJ/cm2 on a 50 nm Ti film; 170 µm MgO; probe 525 nm, spot 2 µm, 1.2 mJ/cm2; ASOPS, 80 MHz; T = 5 K; B = 0.5 T (p. 14-15).
- Balanced detection; rotation = -V1/(2 V_DC), ellipticity = -V2/(2 V_DC) (p. 15; S4).
- Simulation: KdV-Burgers in MgO, elastic equation in the film, transfer matrix with 0.8 nm slices; s_MgO = 9.96 km/s, s_Mn3Sn = 4.7 km/s, rho = 7900 kg/m3, n_MgO = 1.74 (p. 15-16).
- Not stated: number of scans and averaging time; which sample and spot Figs. 2a, 3 and S6-S9 use (S5, S8 say 30 nm); time resolution; simulation code; optical constants of Ta, W, Ru; how the Fig. 4e,f parameters were chosen; sample temperature under laser load.

## 5. Supplementary material

S1-S10 are in the same PDF. Nothing referred to is missing.

## 6. Data and code availability

"Available from the corresponding author upon reasonable request"; no code.

## 7. Headline claims

1. Picosecond-steep acoustic pulses are injected into the Mn3Sn layers (abstract). Tier 2.
2. The work probes the response to terahertz coherent phonons (title). Tier 2.
3. Rotation shows picosecond features with about 2 ps rise time (abstract). Tier 2.
4. Ellipticity is slower and conventional (abstract). Tier 1.
5. Transfer-matrix calculations show the features originate from the interplay of real and imaginary parts of the parameters (abstract, conclusion). Tier 2.
6. The results demonstrate ultrafast photoelastic dynamics in THz-driven kagome semimetals (abstract). Tier 2.

## 8. Open questions

- Q-1: What is the highest acoustic frequency actually detected, given S9 ends near 0.3 THz while the title says terahertz? (p. 34)
- Q-2: Which sign convention relates ellipticity to rotation in the data and in the simulation? (p. 14, 27-28)
- Q-3: Is nx = 0.6+3.7i compatible with Table S1? (p. 12, 35)
- Q-4: Why is tau_d given as 7.5 ps when d/s = 6.4 ps with s = 4.7 km/s? (p. 10, 16)
- Q-5: Why does S8 test ellipticity, not rotation, for probe-fluence effects? (p. 33-34)
- Q-6: Are the Fig. S4 labels 0.6+0.3i typos for 0.6+3i? (p. 25)
- Q-7: D_y minimum 0.83 in S9 against Table S1? (p. 35-36)
- Q-8: Why do Fig. 3 features sit about 8 ps earlier than Fig. 2 features? (p. 6, 8)
- Q-9: Acoustic diffraction from a 2.25 µm source over 170 µm in a 1D model? (p. 15)
- Q-10: Reference 53 DOI, "Refs. 58, 67, and 67", uncited entries? (p. 14, 21)
