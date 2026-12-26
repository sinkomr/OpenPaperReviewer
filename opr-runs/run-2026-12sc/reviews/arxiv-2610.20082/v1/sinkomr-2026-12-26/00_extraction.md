# Phase 0: Extraction

## 1. Bibliographic header
- Title: Exploring the proximity effect of thin tungsten-aluminum films for phonon-mediated kinetic inductance detectors
- Authors as printed: G. Del Castello, M. Mancuso, A. Langenkämper, A. Bento, C. Bonomo, M. Cappelli, F. Casadei, E. Cipelli, A. Cruciani, D. Delicato, F. Dominsky, M. Folcarelli, D. Hauff, B. Mauri, C. Moore, L. Pesce, F. Petricca, F. Pröbst, D. Quaranta, M. Vignati, M. Zanirato
- arXiv:2610.20082v1 [physics.ins-det], submitted 14 Oct 2026; public; 6 pages.
- Notices: none on https://arxiv.org/abs/2610.20082v1 (only v1 listed).

## 2. Abstract (verbatim)
"Lowering the energy threshold of phonon-mediated kinetic inductance detectors is a key step toward next-generation cryogenic calorimeter arrays with large target mass and high sensitivity. In this work, we demonstrate the feasibility of integrating thin tungsten films, so far used for transition-edge sensors, into the fabrication of Kinetic Inductance Detectors (KIDs). Here we present the results from the characterization of a single KID prototype composed of a tungsten-aluminum bilayer of respectively 15 nm and 35 nm thicknesses. The detector was successfully calibrated, and the superconducting film characteristics were measured by operating the device at different temperatures. We show that, by exploiting the proximity effect of superconductors, the device combines the relatively high critical temperature of aluminum with the large kinetic inductance contribution of tungsten. The main feature is a high kinetic inductance, which accounts for 36% of the total inductance, combined with a superconducting critical temperature of around 630 mK."

The listing abstract matches.

## 3. Figures, tables, equations
- Fig. 1 (p. 2): SONNET layout and photograph; 5.1 mm x 2.3 mm device.
- Table I (p. 3): Calder17 vs W-Al: active area 4.0 / 4.8 mm2; V_KID 240 / 240 (1e-6 mm3); V_Metal 580 / 1290; f ~2600 / 715 MHz; Q 147 / 8 k; Qc 156 / 11 k; Qi >2e3 / 31 k; alpha 0.0254 / 0.3568; dphi/dE 5.8 / 5.9 mrad/keV; noise RMS 0.61 / 1.02 mrad.
- Table II (p. 3): SONNET: Lk=0: 891.8 ± 6.8 MHz, Qc 7.4 ± 1.0 k; Lk=4.33 ± 0.15 pH/sq: 715 MHz, Qc 11.2 ± 1.9 k. Systematics from ±1% size.
- Table III (p. 3): W/Al thickness: KID 15/35 nm; feedline 15/150 nm.
- Eq. 1-5 (pp. 1-2): S21; responsivity; alpha; Lk ∝ R/Tc; dphi/dE ∝ R/Tc^3.
- p. 3: f(30 mK) = 715.185 ± 0.010 MHz; Q = 8000; Qc = 10700; Qi = 31700.
- Eq. 6 (p. 3): alpha = 0.3569 ± 0.0096 (syst).
- Fig. 2 (p. 4): Δf/f vs T, 30-250 mK; fit with alpha fixed 0.3569: Δ0 = 95.3 ± 1.1 µeV, χ²ν = 0.734. Read from a 400 dpi crop (±0.03e-3): y(150 mK)=-0.52e-3, y(170)=-0.97e-3, y(190)=-1.70e-3, y(210)=-2.73e-3, y(230)=-4.00e-3, y(250)=-6.00e-3 (error bar ±0.55e-3).
- Fig. 3 (p. 4): one pulse; 37 keV; rise 6 µs; decay 50 µs; peak ≈ 220 ± 3 mrad (read).
- p. 4: SNR optimum 110 mK, -66 dBm; dphi/dE = 5.90 ± 0.21 mrad/keV; σ0 = 172.2 ± 6.4 eV. No calibration plot.
- Eq. 7 (p. 4): measured ratio 5.9/5.8 ~ 1. Eq. 8 (p. 5): expected ~1.6; N0 = 1.72e10 (Calder17), 1.46e10 (W-Al) eV^-1 µm^-3; S2 = 3.02, 3.20; η ratio 0.45. With Si-W transmission 1.9x lower: 0.8.

## 4. Methods
- Samples: a single KID (W 15 nm / Al 35 nm bilayer) in abstract ("a single KID prototype"), methods, results and conclusion; no other sample measured. Comparison device Calder17 is taken from Ref. 8.
- Fabrication (p. 2-3): sputtered W then Al without breaking vacuum; positive lithography and etch; second Al deposition by lift-off on feedline and ground plane; profilometer thicknesses.
- Setup (p. 3): 3He/4He cryostat, ~30 mK; Cryophy and MuMetal shields; copper holder, Teflon supports; 46 dB input attenuation; HEMT at 4 K; Ettus X300 readout; 400 nm LED pulses by fibre to the back of the substrate.
- Procedures: transmission scans; temperature scan with heater at -81 dBm; SNR optimisation; LED photon-statistics calibration (Refs. 33, 34); matched filter (Refs. 37, 38).
- Left unstated: substrate material (silicon implied on p. 5), dimensions and thickness; support geometry and contact area; fibre spot size; normal-state sheet resistance, RRR; W crystal phase; Tc measured directly; readout power used for the quoted Q values; Q and f at the operating point; number of LED amplitudes and events; the calibration fit; scan span; fit form of the MB model; pulse averaging.

## 5. Supplementary material
None supplied; none referred to. No ancillary files on the arXiv listing.

## 6. Data and code availability
No statement.

## 7. Headline claims
1. First W-Al phonon-mediated KID (p. 1, conclusion), tier 2.
2. Integration of thin W films into KID fabrication is feasible (abstract), tier 2.
3. Detector successfully calibrated; dphi/dE = 5.9 mrad/keV (abstract, conclusion), tier 1.
4. Combines Al's relatively high Tc with W's large Lk contribution (abstract), tier 2.
5. alpha = 36% (abstract), tier 2.
6. Tc ≈ 630 mK (abstract, conclusion), tier 2.
7. alpha about 10x typical Al values (conclusion), tier 2.
8. Calder17-like Q would raise responsivity up to 20x (conclusion), tier 2.
9. Approach has strong potential for highly responsive KIDs (conclusion), tier 2.

## 8. Open questions
- Q-1: Is there an independent measurement of Tc or Δ0? (p. 4)
- Q-2: How much does Δ0 depend on fixing alpha? (Fig. 2)
- Q-3: What is the normal-state sheet resistance? (p. 4)
- Q-4: Is there an Al-only control from the same process? (p. 2)
- Q-5: Where are the calibration data? (p. 4)
- Q-6: What substrate and supports does the device use, and are they those of Calder17? (p. 5)
- Q-7: How is N0 = 1.46e10 obtained? (p. 5)
- Q-8: Does a factor common to all metal change η = V_KID/V_Metal? (p. 5)
- Q-9: Does the ring time at Q = 147k and 715 MHz exceed the pulse decay time? (Fig. 3)
- Q-10: Refs. 3 and 7 look identical (p. 6).
- Q-11: "Cooper-pair binding energy Δ0": is 2Δ0 meant? (p. 4)
- Q-12: Qi = 31700 appears as 31k in Table I (p. 3).
No text addressed to a reviewer or AI system was found.
