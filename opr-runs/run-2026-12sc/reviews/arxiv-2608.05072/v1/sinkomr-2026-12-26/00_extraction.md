# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** CCAT: Characterization of the first science-grade MKID array for the Prime-Cam 850 GHz module
- **Authors as printed:** Anthony I. Huber, Jordan Wheeler, James Burgoyne, Scott Chapman, Jason Austermann, James Beall, Steve K. Choi, Doug Henke, Johannes Hubmayr, Ben Keller, Matthew Koc, Jeff van Lanen, Tilak Patel, Adrian Sinclair, Anna Vaskuri, Eve M. Vavagiakis, Michael Vissers, Ruixuan (Matt) Xie
- **Server:** arXiv:2608.05072v1 [astro-ph.IM], 5 Aug 2026; 12 pages, 8 figures. Publicly available.
- **Notices:** none on the arXiv abstract page (checked 2026-12-26). No ancillary files listed.

## 2. Abstract (verbatim; the listing and the PDF agree)

"The Fred Young Submillimeter Telescope (FYST) is a 6-meter crossed-Dragone telescope developed by the CCAT collaboration. Sited at 5600 m on Cerro Chajnantor in the Atacama Plateau of Chile, FYST aims to provide superior atmospheric transmission and a wide field of view for submillimeter observations. Prime-Cam is a first-generation instrument for FYST designed to house up to seven separate instrument modules. Among these, the 850 GHz module represents the highest-frequency band and is optimized for ultra-sensitive broadband polarimetry and imaging. This module is designed to deploy ∼38,000 polarization-sensitive lumped-element titanium-nitride (TiN) microwave kinetic inductance detectors (MKIDs) across three arrays. Thus the 850 GHz module will have the most submillimeter MKIDs in a single instrument module to date. These detectors have adopted a novel two-octave design to maximize the multiplexing achieved using a RFSoC readout system. We review the design parameters and fabrication process for the first 850 GHz science-grade array. The preliminary measurements of the array show a fabrication yield of 99%, highlighting the successful application of the design and fabrication process. We further present the cryogenic characterization of the first full MKID array developed for the Prime-Cam 850 GHz module. Multiple tests were performed on the devices including resonator frequency mapping, quality factor measurements, optical load sweeps and noise performance. From these measurements, we discuss the measured optical efficiency, sensitivity, and uniformity across the array and the expected on-sky performance of the module. The 850 GHz module will be deployed for observing in 2027."

## 3. Figures and tables (no tables, no numbered equations)

- **Fig. 1 (p. 2):** telescope and Prime-Cam renderings.
- **Fig. 2 (p. 4):** rendering of one two-polarization pixel (from Ref. 13).
- **Fig. 3 (p. 6):** photograph of the array.
- **Fig. 4 (p. 6):** photograph of blackbody and test array; three sample regions can be tested.
- **Fig. 5 (p. 7):** |S21| of 12 networks. No frequency tick values, no dB tick values. The ninth panel is empty. A gap separates non-shorted (left) and shorted (right) resonators. Caption: "greater than 90% fabrication yield".
- **Fig. 6 (p. 8):** |S21| of four representative resonators under load (top: non-shorted; bottom: shorted). Frequencies about 0.2897, 0.3808, 0.5676, 0.7527 GHz. Read from the panels (±0.3 dB): dip depth at zero load 5.2, 10, 11, 6.7 dB; near 47.5 pW about 2.0, 3.5, 1.3, 0.8 dB. Maximum loads: 66.9, 66.9, 86.8, 47.5 pW. Fractional frequency shift from 0 to 47.5 pW: about 1.1e-3, 1.1e-3, 1.0e-3, 1.1e-3 (±0.1e-3).
- **Fig. 7 left (p. 9):** NEP spectra, 1 Hz to 100 kHz, shorted (top) and non-shorted (bottom), 0 to 66.9 pW. White level at 66.9 pW about 4e-16 W/√Hz (±15%); at 1 Hz about 1e-15 W/√Hz.
- **Fig. 7 right (p. 9):** white NEP against power, Res 1–4, with model curves η = 1, 0.75, 0.1. Digitised from the embedded image (±3%), W/√Hz:

| P (pW) | Res 1 | Res 2 | Res 3 | Res 4 |
|---|---|---|---|---|
| 1.41 | 6.8e-17 | 5.1e-17 | 4.6e-17 | 4.2e-17 |
| 5.83 | 1.27e-16 | 1.10e-16 | 1.01e-16 | 9.0e-17 |
| 12.4 | 1.76e-16 | 1.62e-16 | 1.46e-16 | 1.31e-16 |
| 47.5 | 3.34e-16 | hidden | 3.58e-16 | 3.12e-16 |
| 66.9 | 4.21e-16 | 3.78e-16 | 3.45e-16 | no point |

- **Fig. 8 (p. 9):** Qi against power, Res 1–4 (±5%); shaded "Expected Loading" about 71–110 pW. At 0 pW: 6.2e4, 5.7e4, 1.75e5, 6.4e4. At 47.5 pW: 1.48e4, 1.27e4, 1.06e4, 7.4e3. At 66.9 pW: 1.22e4, 9.6e3, 8.0e3, none. Only Res 3 has a point inside the shaded band (86.8 pW, 6.6e3). The resonators are not identified by design.

## 4. Methods

**Samples.**
- Intro (p. 3): "The array presented in this work consists of dual-polarization titanium nitride LEKIDs fabricated at the National Institute of Standards and Technology (NIST) using a seven-layer process".
- Sec. 3 (p. 5): one 6-in wafer, "seven layer TiN/Ti/TiN multilayer deposition process"; "A small series of regions were sampled".
- Sec. 4.1: all 12 networks swept; more than 1,000 detectors (per network).
- Sec. 4.2: "four representative resonators" (Figs. 6, 7 right, 8); two MKIDs (Fig. 7 left).
- Conclusions: "a science-grade detector array"; "more than 10,000 submillimeter MKIDs".

**Settings and procedures stated:** cryostat at NIST; blackbody with filters; S21 sweeps; LED mapping (Refs. 25, 26); loading up to the expected 70 pW; comparison with a modelled efficiency of 75%.

**Not stated:** bath temperature; film Tc; readout tone power; blackbody temperatures; filter passband; how incident power was computed and its uncertainty; how NEP was obtained (responsivity fit, white-noise band, readout noise removal); the NEP model equation; how Qi was fitted; number of resonators measured optically; how the four were chosen; designed resonator count; resonator count found; any uncertainty on any measured value.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

No statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | Module will have the most submillimeter MKIDs in one module | Abstract | 2 |
| 2 | Array fabrication yield 99% | Abstract | 2 |
| 3 | More than 10,000 MKIDs on one wafer, the most to date | Conclusions | 2 |
| 4 | Inductor (two-octave) architecture decoupled from detector response | Sec. 5, Conclusions | 2 |
| 5 | Expected optical efficiency (75%) confirmed | Secs. 4.2, 5, Conclusions | 2 |
| 6 | Photon-noise-limited performance | Secs. 5, 6 | 2 |

## 8. Open questions

- Q-1: Why does the abstract give 99% yield and Fig. 5 and the text "greater than 90%"? (pp. 1, 7)
- Q-2: What is the denominator of the yield? (p. 7)
- Q-3: Does Fig. 5, without tick values, show two octaves? (p. 7)
- Q-4: Which of Res 1–4 is which design? (p. 9)
- Q-5: Are resonance depths comparable across the Fig. 6 panels? (p. 8)
- Q-6: Do the NEP points determine η = 0.75? Why is one point below the η = 1 curve? (p. 9)
- Q-7: Do the Qi curves "converge" when one resonator has data in the expected-loading band? (p. 9)
- Q-8: Where is the basis for the >90% deployment-band efficiency? (p. 10)
- Q-9: Where are the uniformity statistics and on-sky performance the abstract announces? (p. 1)
- Q-10: What causes the low-frequency rise in loaded NEP? (p. 9)
- Q-11: Does Ref. 8 give the 70 pW loading? (p. 8)
- Q-12: Why do Refs. 18, 20 and 26 share one SPIE paper number? (p. 11)

No text addressed to a reviewer or AI system was found.
