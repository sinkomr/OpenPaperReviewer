# Phase 0: Extraction

## 1. Bibliographic header

- Title: High-throughput Down-selection of Fusion Candidate Materials
- Authors as printed: Elena Botica-Artalejo, Josh Randolph, Kevin B. Woller, Gregory Wallace, Michael P. Short
- Server: arXiv (cond-mat.mtrl-sci), arXiv:2610.28232v1, 20 Oct 2026. Publicly available.
- Landing page https://arxiv.org/abs/2610.28232v1: no correction, concern or withdrawal notice found; no ancillary files; no journal reference.
- 33 PDF pages. Page numbers below are PDF pages.
- Scope check: the paper reports new measurements (EDS, TGS under irradiation, four-point probe). In scope.

## 2. Abstract (verbatim)

"Developing radiation-resistant fusion reactor materials is constrained by the slow pace of conventional irradiation qualification methodologies, which usually require extensive one-at-a-time irradiation campaigns and post-irradiation characterization. At the current pace of development, we may not discover the materials necessary to deploy fusion power plants at desired rates. In this work, we present a high-throughput (HT) experimental framework for the accelerated down-selection of fusion-relevant, Cu-Cr-Ta RF antenna materials by integrating combinatorial synthesis, in situ ion irradiation, and multi-property screening within a unified workflow. A 2D compositional Cu-Cr-Ta gradient wafer was fabricated by physical vapor deposition and characterized using in situ ion irradiation transient grating spectroscopy (I3 TGS). Radiation-induced surface acoustic wave frequency fluctuations were used as a rapid proxy for primary defect accumulation, while thermal diffusivity measurements were obtained simultaneously during irradiation. Complementary HT characterization included EDS compositional mapping, four-point probe electrical resistivity measurements, and waste disposal rating calculations to evaluate long-term activation behavior. This integrated methodology enabled an acceleration with respect to conventional irradiation approaches by more than 100 times, from months to hours to analyze 78 new materials."

The listing abstract is the same in substance.

## 3. Figures and tables

- Highlights (p2): "78 Cu-Cr-Ta compositions were screened in 20 hours"; "Relying on instantaneous SAW speed drops during TGS was the key insight".
- Table 1 (p8): deposition; 150 min; Ar 5.9e-4 Torr; Cu 148 W/3 in DC, Cr 40 W RF, Ta 18 W DC, Ti 60 W.
- Fig. 1 (p9): deposition, a 4-inch wafer with fiducials, render of the stage.
- Eq. 1 (p12): Rs = rho/t. Eq. 2 (p18): sigma(w) = sigma0/(1+w^2 tau^2).
- Fig. 2 (p13), values printed in cells for 76 spots: Cu 81.1–93.4, Cr 4.1–10.2, Ta 2.1–11.6 at.%; Cr/Ta down to about 0.57 and up to 3.18. Spot 11: 93.0/4.8/2.2, Cr/Ta 2.16. Spot 12: 92.4/5.2/2.4.
- Fig. 3a (p15), pre-irradiation thermal diffusivity (m2/s), 4.55e-6 to 1.02e-5. Spot 11 9.56e-6; spot 19 9.69e-6; spot 39 1.02e-5; spot 8 9.1e-6 beside 8.69e-6 and 8.29e-6; spot 26 8.99e-6 beside 8.01e-6 and 7.63e-6.
- Fig. 3b (p15), SAW frequency drop (%): 0.35 to 2.30 (63, 64 crossed out, -2.31 and -2.78). Spot 11 0.46; 19 0.41; 29, 30 0.39; 17 0.69 and 18 0.39; 27 1.44 beside 26 0.57 and 28 0.98.
- Fig. 3c (p15), resistivity (ohm cm) 2.04e-5 to 9.97e-5. Spot 5 2.04e-5; 11 2.05e-5; 19 2.21e-5.
- Fig. 3d (p15), WDR 0.74 to 3.44; green (<1): spots 1–7, 11–13, 19–21, 29, 30, 39 (16 spots). WDR rises with Ta: spot 1 (2.1 at.% Ta) 0.74, spot 8 (3.1) 1.05, spot 72 (11.6) 3.44.
- Table 2 (p21), ten filtered spots: Cr/Ta, SAW drop %, alpha, resistivity, difference columns, cumulative. Spot 11: 2.16, 0.46, 9.56e-6, 2.05e-5; 0.16, 0.07, 0.06, 0.01; 0.30. Spot 19: 1.69, 0.41, 9.96e-6, 2.21e-5; 0.52.
- Table S1 (p31): pump 532 nm, 10 uJ, 1 kHz, 7.36 mW; probe 671 nm, 90 um, 4.6 mW; grating 3.5264 um; sample roughness Ra = 10 Å.
- Fig. S1 (p32), Cu-5.2Cr-2.4Ta (spot 12): beam on at 146 s, record ends near 270 s. SAW pre mean 581.5 MHz with point scatter from about 581.1 to 581.9 MHz; minimum 579.1 MHz about 40 s after beam on, then recovery to 580.1 MHz. Thermal diffusivity pre 9.19e-6, falling during irradiation. (Read from 400 dpi crop, about ±0.05 MHz.)
- Fig. S2 (p33): equilibrium phase fractions; FCC about 0.93 and C15 about 0.07 up to about 1084 C, trace BCC.

## 4. Methods

- Samples: PVD Cu-Cr-Ta on Ti adhesion layer; "deposited onto 1-inch p-type (B-doped) semi-prime silicon wafers" (p8) versus "4-inch diameter surface of the wafer" (p11) and Fig. 1 "4-inch wafer" (p9).
- Sample counts as stated: abstract "78 new materials"; highlights "78 Cu-Cr-Ta compositions"; results (p14) spots 63, 64 excluded; discussion (p19) "76 distinct alloy compositions"; conclusion (p23) "76 unique Cu-Cr-Ta compositions in approximately 20 h". Figures show 76 positions, 74 after exclusion.
- EDS: Zeiss Gemini 450, 25 kV, WD 8.5 mm, mean of three area measurements.
- TGS: pump 532 nm; probe "577 nm" (p10); 2000 traces per 10 s; custom MATLAB processing; SAW drop from pre-beam mean and automatic minimum (p31).
- Irradiation: 6.6 MeV Cu3+, 9.4e15 ions/m2/s, 45 degrees, 2 mm aperture, 4.44 mm2 spot; SRIM, Ed 30/40/90 eV, depth about 2 um.
- Resistivity: four-point probe (ASTM F84 stated), 1 cm steps; thickness 5.3 um centre, 3.8 um edge from previous depositions, linearly interpolated.
- CALPHAD: Thermo-Calc 2024b, TCHEA7 and TCHEA8 (p12); 2025b, TCHEA8 (p17, p31).
- WDR: limits of Fetter et al., upper bound (p16).

Left unstated: irradiation temperature; dose (dpa) or irradiation time per spot; number of repeat spots; uncertainties on any mapped quantity; grain size, phase, texture; film thickness on this wafer; activation code, neutron spectrum, exposure and nuclide limits used for WDR; time budget behind "20 h" and behind the conventional "months".

## 5. Supplementary material

Appended to the PDF: Table S1, Figs. S1, S2, sections S1–S3. Nothing else is referred to as supplementary. A data repository is cited [30]; it was not accessed (adding it was not permitted in this session).

## 6. Data and code availability

"openly available in the following repository: https://github.com/elenabotica/HighThroughput-Materials-Downselection.git" (p23).

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | A gradient wafer was made and measured by in situ irradiation TGS | Abstract | 1 |
| H2 | SAW frequency changes serve as a rapid proxy for primary defect accumulation | Abstract | 2 |
| H3 | A spatially resolved map of primary radiation damage resistance is obtained | p7 | 2 |
| H4 | Spot 11 is the most promising candidate | p20, p23 | 2 |
| H5 | It has an optimal balance of radiation resistance, transport and phase criteria | p20 | 2 |
| H6 | Acceleration by more than 100 times | Abstract, p23 | 2 |

## 8. Open questions

- Q-1: Why 78 materials in the abstract and 76 elsewhere, with 74 analysed? (p3, p14, p19)
- Q-2: 1-inch or 4-inch wafer? (p8, p11)
- Q-3: Probe 577 nm or 671 nm? (p10, p31)
- Q-4: What dose and temperature did each spot see? (p11)
- Q-5: What is the repeatability of the SAW drop, compared with 0.39–0.46% among candidates? (p15, p21, p32)
- Q-6: In what units are the Table 2 differences summed? (p21)
- Q-7: Is spot 19's diffusivity 9.69e-6 (Fig. 3a) or 9.96e-6 (Table 2)? (p15, p21)
- Q-8: How was WDR computed? (p16)
- Q-9: Were grain size or phases measured? (p19)
- Q-10: Was film thickness measured on this wafer? (p16)
