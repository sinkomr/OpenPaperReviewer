# Extraction

## 1. Bibliographic header

- Title: Porosification of the dielectric layer in alternating-current electroluminescence devices enables high-resolution tactile imaging
- Authors: Mingwei Gu, Licheng Li, Zeyuan Zhou, Ying Yang, Zixiang Nie, Xingyu Ma, Junshuai Chen, Lin Zheng, Jinhui Gu, Jia-Sen Xie, Ziling Wei, Mengxing Huang, Jin Ge
- Venue: arXiv preprint (cond-mat.mtrl-sci; physics.optics). arXiv:2611.19384v1, 14 Nov 2026. Publicly available.
- Landing page https://arxiv.org/abs/2611.19384v1: no correction, withdrawal or retraction notice; no ancillary files listed.
- 19 pages, 4 figures, 40 references, no supplementary material.

## 2. Abstract (verbatim, p. 1)

"Vision-based tactile sensing enables high-resolution contact perception, yet bulky optical architectures consume valuable space and constrain the functional design of dexterous robotic hands. Here we introduce a self-emissive tactile imaging strategy based on alternating-current electroluminescence (ACEL) devices, in which a compressible porous dielectric encodes contact pressure into spatial emission patterns without external illumination or discrete sensing pixels. We identify a nonlinear capacitance-dependent emission window that provides a basis for tunable pressure-to-light conversion. Pore-size engineering further suppresses local emission deficiencies, reducing spatial intensity variation by nearly ninefold and enabling faithful imaging of contact features down to 100 μm. The continuous electroluminescent interface also reproduces complex contact patterns without computational reconstruction of electrical fields. Direct lamination of the ACEL device onto a complementary metal–oxide–semiconductor (CMOS) image sensor is expected to enable compact contact imaging in an assembly less than 5 mm thick, substantially thinner than conventional vision-based tactile sensors. This approach could reduce the space required for high-resolution tactile imaging, offering greater design freedom for dexterous robotic hands."

The listing abstract is the same apart from typography.

## 3. Figures, tables, equations

- **Fig. 1 (p. 5).** A, B architectures (A marks d ≥ 14 mm for passive sensors); C series-capacitor setup; D images 60 pF to 5 µF; E intensity vs capacitance at 300/240/150 V, 400 Hz; F at 400/250/100 Hz, 300 V; G–J schematics, circuit, I ∝ exp(−b/√E_EL). Read from E/F at 300 V 400 Hz: about 450 a.u. at 200 pF, 1400 at 400 pF, 3550 at 1 nF, 6000 at the high-capacitance limit (10 µF); ±100 a.u. The shaded window of the identical 300 V 400 Hz curve ends near 90 nF in E and near 180 nF in F.
- **Fig. 2 (p. 8).** A photo (1 cm bar; disc about 3 cm), SEM, EDS. B capacitance vs pressure: 2:1:3 ≈ 20→235 pF; PDMS/CA ≈ 11→56 pF. D images 56 kPa–1.70 MPa. E spectra, strain 0–95 %, peak ≈ 500 nm, height ≈ 670 a.u. at 95 %. F net grey value, 2:1:3 ≈ 2.2E7 at 1.70 MPa. G simulation 10–95 % strain, "BTO/PDMS (2:1)". H simulated field (left axis 2E5–1E6 V/m) and measured EL (right axis 0–600) vs strain to 95 %. I base:curing 5:1…20:1: ≈ 1.7E7, 2.15E7, 2.8E7, 3.3E7 at 1.70 MPa. J thickness: ≈ 2.8E7 (575 µm), 2.3E7 (662), 1.8E7 (715), 1.3E7 (1000), 0.47E7 (1447); at 566 kPa 715 µm (≈ 5.7E6) lies below 1000 µm (≈ 6.1E6). K cycling to ≈ 9600 s, period ≈ 7.5 s. Read uncertainty ±0.05E7.
- **Fig. 3 (p. 10).** A large-pore model (colour scale 2–4 ×10⁵ V/m; strains 20, 50, 80, 95 %). B small-pore model (scale 2.5–5 ×10⁵; 0, 30, 60, 90 %). C, D photos and grey-scale micrographs with unlabelled scale bars. E, F images and non-emissive maps at 565, 1131, 1697 kPa. G, H non-emissive fraction. I CV (log): at 1697 kPa large ≈ 0.072, small ≈ 0.008; at 282 kPa both ≈ 0.45 (±10 %). J square-array indenter; maps of EL intensity carry colour bars labelled "height (µm)".
- **Fig. 4 (p. 12).** B schematic/simulation; D 100 µm stripes, 10/20/50 N; E 200 µm; F 500 µm with "height" profile; G dragon, bamboo, panda, Braille; H characters; I profile of three peaks labelled 61, 162, 176 µm, flat tops at 0.25 mm, full widths at half maximum about 0.35–0.5 mm (±0.05 mm); J QR code.
- **Eqs. (1)–(3)** (p. 4) series voltage division; **(4)** C = ε0 ε_eff A/d; **(5)** V_EL(P).

## 4. Methods (pp. 14–17)

- Dielectric: BaTiO3 3.0 g, PDMS base 1.5 g, citric acid 4.5 g (2:1:3), curing agent 0.15 g; glass plates with 1 mm spacing; 80 °C 2 h; ethanol/water ultrasonic washing. Samples: PDMS/CA (1:3); BTO/PDMS/CA 0.5:1:3, 1:1:3, 2:1:3 (Fig. 2B, D, F); base:curing 5:1–20:1 (Fig. 2I); thickness 575–1447 µm (Fig. 2J); "large" (~600 µm) and "small" (~100 µm) pores (Fig. 3; model sizes).
- EL layer: ZnS:Cu/PDMS 3:1, 200 µm wet, 80 °C 2 h, on ITO/PET.
- Electrode: screen-printed Ag on ~50 µm PDMS.
- Loading: universal tester, 50 kg cell, 15 mm flat indenter, 5 mm/min, to 300 N (≈1.70 MPa). Spectra: 15 pressures, 3 repeats. Imaging: "CMOS image sensor (HBV-1917HD V33, 1920 × 1080 pixels, 30 fps) integrated underneath".
- Simulation: COMSOL; effective medium fitted from measured capacitance and thickness; explicit pore models.

Not stated: drive voltage and frequency for every pressure experiment; electrode area for capacitance; capacitance meter and frequency; citric-acid particle sizes and how the two pore sizes were made; porosity; number of devices; how strain was measured; definition of net grey value, CV and non-emissive threshold; camera exposure, gain, lens and working distance; conversion from grey level to "height"; cycling load; mold feature spacing and height in text; material constants in the simulation.

## 5. Supplementary material

None supplied; none referred to.

## 6. Data and code

"available from the corresponding author upon reasonable request"; no code statement.

## 7. Headline claims

1. Self-emissive porous-dielectric ACEL tactile imaging without illumination or pixels (abstract). Tier 2.
2. Nonlinear capacitance-dependent emission window (abstract, §2.1). Tier 1.
3. Pore-size engineering suppresses emission deficiencies (abstract). Tier 2.
4. Ninefold reduction of intensity variation (abstract, §2.4). Tier 2.
5. Imaging of contact features down to 100 µm (abstract, conclusion). Tier 2.
6. Complex patterns without computational reconstruction (abstract). Tier 1.
7. Lamination onto CMOS expected to give a < 5 mm assembly (abstract). Tier 2.
8. Porosification enables high-resolution tactile imaging (title, conclusion). Tier 2.

## 8. Open questions

- Q-1 Is a CV of 0.009 compatible with the images in Fig. 3F (p. 10)?
- Q-2 How wide are the imaged lines compared with the nominal 100, 200 µm (p. 12)?
- Q-3 Can a layer with the stated recipe reach 95 % strain (pp. 8, 14)?
- Q-4 Why do nominally identical devices give 2.2E7, 2.15E7 and 1.3E7 in Fig. 2F, I, J?
- Q-5 What is "height (µm)" on maps of light intensity (Figs. 3J, 4)?
- Q-6 Do the 61/162/176 µm labels in Fig. 4I match the profile?
- Q-7 Was any device laminated on a bare sensor (pp. 13–15)?
- Q-8 Is there a non-porous control (Figs. 2, 3)?
- Q-9 Does the simulation–experiment overlay in Fig. 2H test anything?
- Q-10 Are Figs. 3C, D SEM images, and what are their scale bars?
- Q-11 Where is the comparison of grey values with spectral intensity (p. 7)?
