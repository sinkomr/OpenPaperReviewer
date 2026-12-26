# Phase 0: Extraction

## 1. Bibliographic header

- Title: Low-Temperature Stabilization of δ-NbN Superconducting Thin Films through Energy-Selective Ion Beam Sputtering
- Authors as printed: Yifan Liu, Junwoo Lee, Mingyu Xu, Weiwei Xie, Robert J. Cava, Qi Hua Fan
- Server: arXiv (cond-mat.supr-con), arXiv:2609.35091v1, submitted 28 Sep 2026; 19 pages; public.
- Notices: the arXiv abstract page (https://arxiv.org/abs/2609.35091v1, opened in this run) shows no withdrawal, correction or retraction notice. No ancillary files are listed.

## 2. Abstract (verbatim; the arXiv listing has the same text)

"Achieving high-quality superconducting thin films at low temperatures is a central challenge for scalable quantum device integration and Complementary Metal-Oxide-Semiconductor (CMOS)-compatible fabrication. Here, we demonstrate a room-temperature magnetron sputtering approach for synthesizing niobium nitride (NbN) thin films using a novel energy-selective ion source that enables independent control of ion energy and ion flux. This capability provides a powerful route to precisely tailor surface kinetics and crystallization pathways, overcoming longstanding limitations in stabilizing high-quality NbN at reduced temperatures. The resulting films were characterized by superconducting transport measurements, X-ray diffraction, X-ray photoelectron spectroscopy, and transmission electron microscopy. Compared with conventional reactive sputtering, ion beam-assisted growth yields a substantial narrowing of the transition width at the superconducting temperature, indicating improved phase purity and electronic homogeneity. Furthermore, this work introduces energy-selective ion control as a general, non-equilibrium route to stabilize metastable superconducting phases at low temperatures, offering a new design paradigm for thin-film quantum materials."

## 3. Figures, tables and equation

- Fig. 1a (p. 10): ion energy distributions, "both operated at identical nominal ion energies" (text p. 3: 120 eV). FWHM printed 135.4 eV (conventional) and 5.8 eV (energy-selective, "4%"); selective peak read at about 129 ± 3 eV.
- Fig. 1b (p. 10): XRD 30–45°, five traces (5% IS, 8% no IS, 8% IS, 17% no IS, 17% IS). Peaks: labelled "Nb(110)" at about 35.65 ± 0.15° (5% IS, 8% no IS); "NbN(111)" at about 35.35 ± 0.1° (8% IS, 17% no IS); "NbN(220)" at about 41.0 ± 0.1°; broad hump near 34.8° (17% IS); "Si (002)" at 33.0°. No 10% film.
- Fig. 2a,b (p. 11): R/R(300 K) for five films, "250 nm thick" (vector graphics; values extracted from the path data). Normal-state level at 17 K, panel a: 17% no IS 1.76; 5% IS 1.16; 8% IS 1.06; 10% IS 1.51; 17% IS 1.10. Panel b at 17 K: 1.73; 1.08; 1.06; 1.51; 1.12. Vertex spacing through the transitions in panel a: 0.10–0.16 K. 10–90% widths by linear interpolation: 0.14, 0.19, 0.13, 0.16, 0.45 K (same order); 50% points 12.43, 8.46, 14.84, 14.77, 8.22 K.
- Fig. 3a (p. 12): "10%" IS film, 0–9 T. Normal-state level 1.04–1.05. 50% points 14.84, 14.54, 14.29, 14.04, 13.76, 13.46, 13.14, 12.81, 12.46, 12.10 K (0–9 T). 0 T width 10–90%: 0.17 K; 25–75%: 0.09 K.
- Fig. 3b (p. 12): Hc2(T) points with "GL" fits; data up to 9 T only. The 8% series coincides with the Fig. 3a midpoints. Fit curves reach about 51, 47, 45, 15 and 12 T at T = 0.
- Equation (p. 4): Hc2(T) = Hc2(0)(1−t²)/(1+t²).
- Table 1 (p. 13): S1 no IS, 17%, Tc 12.44 K, Hc2(0) ~51 T, ΔT 0.092 K; S2 IS 17%, 8.22 K, ~12 T, 0.418 K; S3 IS 10%, 14.79 K, ~47 T, 0.065 K; S4 IS 8%, 14.84 K, ~45 T, 0.091 K; S5 IS 5%, 8.44 K, ~15 T, 0.133 K. All IS films: 20 W RF, 60 V DC, 200 mA.
- Fig. 4 (p. 14): Nb 3d and N 1s XPS, with and without IS; N2 percentages not given. Printed shifts 0.35 eV (Nb) and 0.175 eV (N).
- Fig. 5 (p. 15): cross-section images (scale bar 50 nm), normalized variance and "vertical column sharpness" against distance, with and without IS; N2 percentages not given. Variance beyond about 30 nm: IS above no-IS. Sharpness reads about 13–14.7 (a.u.) in the Si substrate and 8–14 in the film.
- Fig. S1 (p. 18): FFT filtering workflow. Fig. S2 (p. 19): XRD 95–125°, 8% IS and 17% no IS: NbN(420) 101.4°, "Si (531)" 115.0°, NbN(422) 116.65°; second component at 117.1° in the no-IS film.

## 4. Methods (p. 6)

- PVD75 (K. J. Lesker), 76.2 mm Nb target (99.99%), ion source SPR-100 (Scion Plasma) 100 mm from substrate; glass and Si substrates 25.4 mm square; base pressure < 6e-5 Pa; "Ar (9 sccm) and N₂ (3 sccm)", 0.25 Pa; pulsed DC 80 W, 100 kHz, 1 µs; room temperature; rotation 15 rpm.
- Ion source: 13.56 MHz RF (5–200 W) plus DC bias (0–250 V); ion analyzer Semion 2500.
- Thickness: stylus profilometer; "approximately 400 nm or 1 μm".
- XRD Rigaku Miniflex, Cu Kα; TEM Spectra 300, FIB specimens; XPS PHI 5000, pass energy 23.5 eV, 500 V Ar+ cleaning 1 min, C 1s at 284.8 eV; PPMS four-probe; OpenCV/NumPy image analysis.

Sample lists: p. 4 "Five NbN films with comparable thickness"; Table 1 lists S1–S5 (above). Fig. 1b uses 8% without IS, which is not in Table 1, and omits 10% IS. XPS, TEM: "with" and "without" IS only.

Left unstated: N2 percentage definition and flows for each film; which substrate was measured; thickness of each film; Tc and ΔT criteria; sample geometry and field orientation beyond the axis label "Perpendicular"; ion flux at substrate; ion energy at the 60 V setting; deposition time and rate; substrate temperature; definition of "vertical column sharpness"; XPS and TEM sample identities; number of films or images per condition; resistivity values.

## 5. Supplementary material

Supplied within the PDF (Supporting text, Figs. S1, S2). The main text refers to Fig. S1. No further items referred to.

## 6. Data and code availability

No data or code availability statement; "custom Python scripts" are mentioned but not provided.

## 7. Headline claims

| # | Claim (location) | Tier |
|---|---|---|
| H1 | Room-temperature synthesis of superconducting NbN with ion assistance (abstract, conclusion) | 2 |
| H2 | A novel energy-selective ion source is introduced (abstract, p. 2) | 2 |
| H3 | Precise ion-energy control shifts phase boundaries (conclusion) | 2 |
| H4 | Narrow energy distribution gives more efficient energy transfer than broad-energy methods (p. 3) | 2 |
| H5 | Lower nitrogen threshold for δ-NbN (p. 3, conclusion) | 2 |
| H6 | Tc up to about 14.8 K (p. 2) | 2 |
| H7 | 14.8 K exceeds the conventional film's 12.4 K (p. 4) | 2 |
| H8 | High upper critical field, about 47 T (p. 4) | 2 |
| H9 | Narrower transition than conventional sputtering (abstract) | 2 |
| H10 | Simultaneous optimization of Tc, Hc2 and ΔT (p. 5) | 2 |
| H11 | Improved nitridation and bonding (p. 2–3, conclusion) | 2 |
| H12 | Enhanced microstructural ordering enables superior superconductivity (p. 6) | 2 |
| H13 | General route to stabilize metastable superconducting phases (abstract) | 3 |

## 8. Open questions

- Q-1 (p. 6 vs 11): which N2 percentage does 9 sccm Ar with 3 sccm N2 correspond to among 5, 8, 10, 17%?
- Q-2 (p. 6 vs 10, 11): are the films 250 nm, 400 nm or 1 µm thick?
- Q-3 (p. 10): is a peak at 35.65° compatible with Nb(110)?
- Q-4 (p. 10): is the 41° reflection (220) or (200)?
- Q-5 (p. 12 vs 11): why does the normal-state level of the "10%" field sweep differ from the 10% curve in Fig. 2?
- Q-6 (p. 13): how is ΔT defined, and can the data resolve 0.065 K?
- Q-7 (p. 11): why does the 5% curve differ between Fig. 2a and 2b?
- Q-8 (p. 10): at what ion-source settings were the energy distributions in Fig. 1a measured?
- Q-9 (p. 14, 15): which films were used for XPS and TEM?
- Q-10 (p. 19): is the extra reflection beside (422) the Cu Kα2 component? Can a Si(531) reflection appear?
- Q-11 (p. 7, 9): are references 1 and 34 the same work?
- No text addressed to a reviewer or AI system was found.
