# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Magnetic Imaging with High Spatial Resolution Using a Single Niobium-Nitride-Based Three-Dimensional Nanobridge Junction
- **Authors (as printed):** Yinping Pan, Yue Wang, Xinxin Fan, Xu Liu, Shirui Liu, Xiaoyu Liu, Ling Wu, Lu Zhang, Wei Peng, Jie Ren, Jiamin Xiong, Hao Li, Lixing You, Zhen Wang, Lei Chen
- **Venue:** arXiv:2610.36856v1 (cond-mat.mes-hall; cond-mat.supr-con), submitted 27 October 2026. The listing gives the journal reference ACS Nano 19, 33789 (2025), DOI 10.1021/acsnano.5c06397.
- **Version reviewed:** arXiv v1, 19 pages. The published version was not opened (its abstract was read through Europe PMC [C-017]; it matches apart from wording of "ultra-high").
- **Public:** yes.
- **Notices:** none on the arXiv page (https://arxiv.org/abs/2610.36856v1); the Crossref record of the DOI lists no update, correction or retraction.

## 2. Abstract (verbatim, from the PDF)

"The nanobridge junctions (NBJs) allow the miniaturization of the Superconducting Quantum Interference Device (SQUID) and improve the spatial resolution of scanning SQUID microscopy. However, the SQUID loop diameter imposed a fundamental limit on the resolution. In this work, we proposed a single niobium-nitride-based three-dimensional nanobridge junction (NbN-3D-NBJ) alternative to the nanoSQUID for high-resolution magnetic imaging. The critical current of an NbN-3D-NBJ showed an nearly monotonic dependence on the external magnetic field, enabling nanoscale mapping of the magnetic field distribution by measuring the junction’s critical current with an intrinsic noise level of 100 nT/√Hz. Using a NbN-3D-NBJ probe, we successfully imaged an Abrikosov vortex in a niobium film with a minimal full width at half maxima (FWHM) of 0.53 µm, constrained by the distance from the junction to the probe tip edge. Furthermore, we resolved 80 nm spacings between the superconducting nanowires utilizing a second probe with an optimized junction-to-tip distance. Thus, the single 3D NbN NBJ probe has been demonstrated as an effective approach for magnetic imaging with ultra-high spatial resolution."

The arXiv listing's abstract writes "530 nm" for "0.53 µm".

## 3. Figures and tables

No tables or numbered equations. One formula is given in the text (p. 4): Ic(Bz) − I0 = (Ic-max − I0)·|sin(πBz/B0)/(πBz/B0)|, Ic-max = 35.5 µA, B0 = 0.32 T; I0 is not given.

- **Fig. 1 (p. 10).** (a) SEM of probe 1, r = 950 nm. (b) cross-section of an NBJ. (c) schematic, 15° tilt. (d) V(Ib, Bz) over ±0.8 T with dashed Fraunhofer-like curves; central Ic maximum ≈ 35.5 µA, side lobes sit on an offset of ≈ 23 µA. (e) noise spectra: 100 nT/√Hz (shielded room, white floor above ≈ 300 Hz, rising to ≈ 0.8 µT/√Hz at 1 Hz) and 2.4 µT/√Hz (scanning system). Inset: V(Bz) at Ib = 35 µA over ±0.2 T: minimum ≈ 0.2 mV at Bz ≈ −0.019 ± 0.005 T, ≈ 0.3 mV at Bz = 0, slope ≈ 11–19 mV/T there and ≈ 26 mV/T at most, flat at ≈ 1.45 mV beyond |Bz| ≈ 0.07–0.1 T.
- **Fig. 2 (p. 11).** (a) one vortex at ht = 151, 103, 84, 48, 39 nm; colour-scale maxima 3.3–6.4 mT. (b) x and y line cuts with Gaussian fits. (c) FWHM: x 0.678, 0.715, 0.805, 0.838, 0.925 µm and y 0.533, 0.559, 0.661, 0.704, 0.805 µm at ht = 39, 48, 84, 103, 151 nm (±0.005 µm reading); ΔBz from ≈ 5.3 mT (39 nm) to ≈ 1.85 mT (151 nm).
- **Fig. 3 (p. 12).** (a) 5 × 5 µm² images at 0, 1, 2, 3, 5, 7 mT, ht = 150 nm; colour ranges 0.0–2.5, 0.8–2.8, 1.1–2.8, 1.2–2.9, 1.9–4.0, 3.7–5.4 mT. (b) line cuts with Gaussians of FWHM 0.82 µm; at 5 mT two Gaussians 0.57 µm apart, at 7 mT 0.49 µm apart; data dips between the maxima ≈ 0.15–0.2 mT.
- **Fig. 4 (p. 13).** (a) schematic. (b) SEM of probe 2, r = 320 nm. (c) SEM of NbN wires, 200 nm wide, 80 nm gaps. (d) image at applied Bz = −10 mT, colour scale −30.0 to −17.5 mT, stripes; 80 nm marker.
  - Reviewer's measurement from the embedded image (colour mapped back through the colour bar; panel taken as 1.1 µm tall): mean −23.1 mT; column-averaged profile from −26.2 to −20.1 mT; stripe period 276 nm (±10 nm, set by the assumed panel height); fundamental amplitude 2.3 mT; pixel scatter about the row mean 1.5 mT rms.
- **Fig. 5 (p. 14).** Fabrication steps, microscope schematic, readout diagram.

## 4. Methods

- Fabrication (p. 8): 150 nm NbN on Si/SiO₂ (300 nm), 25 nm SiO₂ barrier, second 150 nm NbN, lift-off, NBJ layer patterned by e-beam lithography, deep Si etch. "Same procedure as" refs 28–29.
- Probe 1 (p. 3): r = 950 nm, w = 121 nm, t = 18 nm, l = 17.5 nm, banks 150 and 100 nm; hJ = r·sin15° + ht ≈ 246 nm + ht. Probe 2 (p. 5–6): r = 320 nm, hJ = 83 nm + ht.
- Scanning (p. 8–9): tuning-fork height sensing, resonance off during imaging; 2 K; 20 kΩ series bias resistor; preamplifier gain 100, input noise 2 nV/√Hz; position from optical interferometer (Attocube ASC 500).
- Samples, as named: abstract: "a niobium film", "superconducting nanowires"; results: 150 nm Nb film; NbN nanowire pattern of an SNSPD, 200 nm wide, 80 nm apart; conclusion: "Abrikosov vortices", "superconducting nanowires". Probes: two (Fig. 1 and Fig. 4b); Figs. 2–3 use probe 1 (inferred from hJ for Fig. 2), Fig. 4 probe 2.
- Image settings: Fig. 2, 2 × 2 µm², 22 min; Fig. 3, 5 × 5 µm², 10 min; Fig. 4, 1 × 1.1 µm², 18 min.

Not stated: how measured voltage is converted to the plotted Bz (calibration curve, operating field branch, offset); bias current used for each image; ht for Fig. 4; NbN wire thickness; V(Bz) and noise of probe 2; pixel dwell time and bandwidth; any line subtraction or filtering; uncertainties on r, ht, the 15° tilt and the noise levels; I0; number of probes and vortices measured.

## 5. Supplementary material

None supplied, none referred to in the main text, no arXiv ancillary files. Whether the published version has supporting information was not established.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. A single NbN 3D NBJ is an alternative to the nanoSQUID for high-resolution magnetic imaging (title, abstract; tier 2).
2. Ic depends nearly monotonically on field, enabling field mapping (abstract, p. 2–3; tier 1).
3. Intrinsic noise 100 nT/√Hz (abstract, p. 4, p. 8; tier 1).
4. Vortex imaged with minimal FWHM 0.53 µm (abstract, p. 5, p. 8; tier 2).
5. That width is limited by the junction-to-tip distance (abstract, p. 5, p. 8; tier 2).
6. 80 nm spacings between nanowires resolved (abstract, p. 6, p. 8; tier 3).
7. Spatial resolution better than 80 nm (p. 6, p. 7; tier 3).
8. Direct measurement of absolute magnetic field from the voltage (p. 6, p. 8; tier 2). The registry (A-09) does not mark this one headline.

## 8. Open questions

- Q-1 (p. 13): Fig. 4d shows fields of −30 to −17.5 mT (mean ≈ −23 mT) with −10 mT applied. How can the average over a periodic diamagnetic pattern differ from the applied field, and how can the modulation be this large?
- Q-2 (p. 10, 13): The V(Bz) curve of probe 1 has its extremum near −19 mT. How is V inverted to B around that field?
- Q-3 (p. 6): Does resolving a 280 nm period pattern show a resolution of 80 nm?
- Q-4 (p. 12): Why do the background fields in Fig. 3a not equal the applied field?
- Q-5 (p. 5, 12): Can two Gaussians of FWHM 0.82 µm separated by 0.57 or 0.49 µm produce a dip when added?
- Q-6 (p. 5): x minus y FWHM from Fig. 2c is 0.12–0.155 µm; the text says 160 nm.
- Q-7 (p. 3, 5, 8): The minimal FWHM is 0.53 µm in abstract and results, 520 nm in introduction and conclusion.
- Q-8 (p. 2, 8): "nearly monotonic" against "Fraunhofer diffraction pattern".
- Q-9 (p. 6): Fields "exceeding 1 T" stated; data shown to ±0.8 T.
- Q-10 (p. 6–7): "below 9 K" has no temperature data.
- Q-11 (p. 6): The paragraph states the 80 nm result twice, verbatim.
- Q-12 (p. 4): What is I0 in the fitted formula?
- Q-13 (p. 10, 11): How does the stated 2.4 µT/√Hz compare with the scatter in the images?
- Text addressed to a reviewer or AI system: none found.
