# Phase 0: Extraction

Page numbers are the PDF's printed page numbers (the supplementary figures, which are bundled at the end of the same PDF, are on pp. 23-26). Values read off a plot were read from panels cropped and enlarged at 300-400 dpi; the reading uncertainty is given with each.

## 1. Bibliographic header

- **Title:** Colossal reversible conductivity switching by room-temperature oxygen-vacancy ordering in Aurivillius oxide films
- **Authors as printed:** Song Zhou, Songge Zhang, Lanting Shi, Ping Zhang, Na Li, Jiawei Huang, Bolin Meng, Chuangye Song, Shaoxiang Sheng, Yang Chai, Lede Xian, Jinxing Zheng, Guangyu Zhang, Kehui Wu
- **Venue / identifier:** arXiv:2609.02629 [cond-mat.mtrl-sci], v1, submitted 2 Sep 2026 (26-page PDF). DOI (arXiv-issued): 10.48550/arXiv.2609.02629.
- **Version reviewed:** v1 (the only version). Publicly available.
- **Landing page check (https://arxiv.org/abs/2609.02629v1, opened in this run):** no correction, expression of concern, retraction or withdrawal notice; no ancillary files are listed; no journal reference or published version is listed.

## 2. Abstract (verbatim, from the paper, p. 1)

> Oxygen vacancies are central to the functionality of oxides, yet they typically exist as randomly distributed point defects, limiting the ability to precisely manipulate their collective behavior. Here, we report the room-temperature formation of a long-range-ordered oxygen-vacancy superstructure in single-crystalline Aurivillius-phase Bi₂WO₆ thin films via a mild nitrogen-plasma treatment. This structural transformation unlocks a colossal, reversible modulation of electrical conductivity by more than nine orders of magnitude, accompanied by a striking optical transition from transparent to black. Atomic-resolution imaging and spectroscopy reveal that the vacancies selectively order within the perovskite-like [WO₄]²⁻ layers, forming a coherent "defect lattice" that is absent in the pristine film. Oxygen-plasma treatment removes the vacancy superstructure and restores the initial state, whereas subsequent nitrogen-plasma treatment reconstructs it, enabling repeatable room-temperature switching between distinct structural, electronic and optical states. The phenomenon is also observed in another Aurivillius member, Bi₂MoO₆, suggesting its generality across the Aurivillius family. These findings establish a new paradigm for atomic-scale defect engineering—using gentle plasma chemistry to construct ordered "defect lattices", opening avenues for reversible property modulation in complex oxides.

The arXiv listing abstract differs only in typography (plain-text formulas, no quotation marks around "defect lattice") and in one phrase: the listing reads "the vacancies selectively order within the perovskite-like tungsten oxide layers" where the paper reads "perovskite-like [WO₄]²⁻ layers".

## 3. Figures and tables

No tables and no numbered equations. The Methods and the text quote one relation (T0 = 13.8/[kB N(EF) ξ²], p. 12, ref. 42).

**Fig. 1 (p. 5), film thickness 150 nm in panels b, c (caption); thickness of d-g not stated.**
- 1a: crystal structures of Bi₂WO₆, Bi₂MoO₆, SrBi₂Ta₂O₉ (schematic).
- 1b: schematic of plasma treatment and photographs of the film on SrTiO₃ in the insulating (transparent) and highly conductive (black) states.
- 1c: I-V, -5 to +5 V, two-terminal (probe-station; contact geometry and electrode material not stated). Conductive state: linear through the origin, I(+5 V) = 1.4 ± 0.05 mA (read from the plot; the caption and text say "milliampere scale"), which gives R ≈ 3.6 kΩ. Pristine: inset shows 2-5 V, current between about 0 and 1.0 pA, fluctuating, mean ≈ 0.3 ± 0.1 pA, with noise as large as the signal. The arrow is labelled 10⁹. From these readings the ratio is ≥ 1.4×10⁹ (if the pristine reading is all noise) and ≈ 5×10⁹ at the mean pristine reading.
- 1d: PL, 300-750 nm. Pristine: broad band, plateau near 450-480 nm, onset near 370 nm; text says "peak centered at 467 nm (2.66 eV)". Conductive: flat, no peak. Excitation wavelength not stated anywhere.
- 1e: XRD θ-2θ, 15-80°, linear intensity axis, both states; (004), (006), (008), (0010), (0012) of BWO and substrate peaks marked *. Peak positions look the same by eye; no zoomed view or numerical c-axis values.
- 1f: reciprocal-space maps near STO (001)/BWO (004), both states; look the same by eye.
- 1g: bar chart, ten cycles, log current axis from 10⁻¹⁰ to 10⁰ mA. "After nitrogen plasma" bars all end at ≈ 1.2 mA (all ten bars identical to the pixel); "after oxygen plasma" bars all end at ≈ 7×10⁻¹⁰ mA (= 0.7 pA, ±0.1 pA read; again identical for all ten). Read-out voltage not stated; no error bars. Text (p. 4): "over dozens of cycles with negligible degradation".

**Fig. 2 (p. 7).**
- 2a-c: iDPC-STEM of the pristine film along [100], [010], [1-10] with model sketches; scale bar 0.5 nm; fields of view roughly 7 unit cells wide.
- 2d-f: same zone axes after N₂ plasma (OvS state). Text (p. 6): along [100] the "armchair" of two oxygen pairs flanking each W column is replaced by one prominent oxygen column on each side; along [010] paired columns become single columns; along [1-10] paired columns at the Bi-O/W-O interface become single. By eye the OvS images are smoother and lower in fine detail than the pristine images, and the in-plane periodicity of the image is the same in both states; no FFT, line profile, intensity quantification or image simulation is shown.
- 2g: Raman XX (parallel), 600-1000 cm⁻¹. Insulating: modes at ≈ 725, 794, 817 cm⁻¹ (text). OvS: the same three modes plus ≈ 699 cm⁻¹ (± 3 cm⁻¹ from the plot), with similar intensities.
- 2h: Raman XY (cross). Insulating: one strong peak at 699 cm⁻¹. OvS: no peak, noise only. Laser wavelength, power, the crystal axes that X and Y refer to, and normalisation are not stated.
- 2i: SHG, 1064 nm excitation, 532 nm detection. Insulating: sharp peak; OvS: flat. No counts, power dependence or polarisation dependence given.

**Fig. 3 (p. 10).** DFT (VASP, PBE + D3, Γ-centred 8×8×3). 3a-c: relaxed structural model of "Bi₂WO₅.₅" (stated only in Methods, p. 18). 3d: pristine band structure, gap ≈ 2.9 eV. 3e: OvS model, gap closed, E_F in the conduction manifold. 3f: charge density within ±0.1 eV of E_F, concentrated on the W-O layers. The supercell size and the number and position of the vacancies are not stated.

**Fig. 4 (p. 13), 500-nm film.**
- 4a: Hall resistance Rxy vs B, 0 to 3 T only (positive field only), room temperature. Linear, slope -1.01 Ω/T; Rxy(3 T) ≈ -3.03 ± 0.05 Ω; passes through zero at B = 0. No antisymmetrisation or offset removal is described. Text: n = 1.24×10¹⁹ cm⁻³, μH = 4.24 cm² V⁻¹ s⁻¹ (p. 11).
- 4b: R(T), 300 → 1.8 K, R from 7918 Ω to 39261 Ω (text, p. 12); power-law line "R ∝ T⁻⁰·³⁰". By eye the line lies above the data at 300 K and between about 50 and 300 K. Text: ρ = 9.90×10⁻⁴ Ω·m (300 K) and 4.91×10⁻³ Ω·m (1.8 K).
- 4c: ln R vs T^(-1/3), points between T^(-1/3) ≈ 0.36 and 0.82 (T ≈ 21 K to 1.8 K, ± 0.01 in the abscissa); ln R from ≈ 9.85 to 10.58 (a factor of 2.1 in R); linear fit slope ≈ 1.6 (K^(1/3)), i.e. T0 ≈ 4.1 K (text). The points curve systematically around the line (below it in the middle, above it at the two ends).
- 4d, 4e: XPS Bi 4f and W 4f of the pristine film, shown as smoothed filled components (no raw points, background or residuals).
- 4f: XPS Bi 4f of the OvS film: Bi³⁺ doublet (4f₇/₂ ≈ 159.2 eV) and a second, narrower doublet labelled Bi⁰ at 156.7 and 162.0 eV (text); by eye the Bi⁰ area is about 0.3-0.5 of the Bi³⁺ area (± 0.15).
- 4g: XPS W 4f of the OvS film: W⁶⁺ doublet plus a small W⁵⁺ doublet at lower binding energy; W⁵⁺ area by eye about 0.05-0.10 of W⁶⁺ (± 0.03).
- Text (p. 12): all core levels shift "approximately 0.6 eV toward higher binding energy" in the conductive state.

Text-stated derived values (p. 12): T0 ≈ 4.1 K; N(EF) ≈ 10.7 states eV⁻¹ per formula unit (DFT); areal density 1.4 states eV⁻¹ Å⁻² using 7.4 Å² per formula unit (a ≈ 5.44, b ≈ 5.46 Å, Z = 4); ξ ≈ 16.5 nm (≈ 30 in-plane unit-cell lengths); Hall density ≈ 0.1% of "nominal ~10²² cm⁻³".

**Fig. 5 (p. 14), Bi₂MoO₆, 100 nm.**
- 5a: photographs, transparent → black. 5b: I-V, ±10 mA axis, conductive line reaches ≈ 10 mA at +5 V (read ± 1 mA); arrow labelled 10¹⁰; pristine current not resolved on the plot. 5c: PL, pristine peak near 480 nm; after treatment a small residual hump remains (not zero). 5d: SHG, pristine sharp peak, treated flat.

**Supplementary figures (bundled, pp. 23-26).**
- S1 HAADF-STEM before/after, [100]. S2 iDPC-STEM of the OvS film near the surface, in the middle and near the interface (each a few nm wide; scale bar 1 nm; panel a shows amorphous carbon at the top). S3 iDPC-STEM across a vertical boundary between "as-grown" and "OvS" regions (scale bar 1 nm). S4 unpolarised Raman, both states: both show the 699, 725, 794 and 817 cm⁻¹ modes. S5 PFM amplitude and phase (pristine: domains; treated: no contrast); colour-bar units printed as "mm". S6 PDOS of the OvS model (at E_F: W ≈ 6-7, O ≈ 2, Bi ≈ 2 states/eV, total ≈ 11, read ± 1). S7 Arrhenius plot lnR vs 1/T (curved). S8 topography and in-plane PFM of pristine Bi₂MoO₆. S9 photographs of H₂- and NH₃-plasma-treated BWO films (black); no electrical data.

Recomputed in this review from the paper's own numbers (details in Phase 5): n from slope and thickness = 1.236×10¹⁹ cm⁻³ (matches); μ = 1/(e n ρ) = 5.1 cm² V⁻¹ s⁻¹ with ρ = 9.90×10⁻⁴ Ω·m (the paper says 4.24); ξ from T0 and N2D = 164 Å (matches 16.5 nm); ρ(1.8 K)/ρ(300 K) = 4.96 (matches R ratio 4.96).

## 4. Methods (p. 17-19)

- **Samples.** Bi₂WO₆ and Bi₂MoO₆ films by PLD (KrF, 248 nm) on (001) SrTiO₃ or (110) NdGaO₃. BWO: 740 °C, 35 Pa O₂, ≈ 1.5 J cm⁻², 2 Hz. BMO: 650 °C, 47 Pa, 1.0 J cm⁻², 2 Hz. Cooled in 2000 Pa O₂ at 5 °C/min. Thickness: Fig. 1 b, c, 150 nm; "100-1000 nm" claimed to behave alike (no data shown); "all following experiments" 500 nm (p. 4); BMO 100 nm (p. 14). Number of samples, substrate used for each measurement, sample size and electrode layout: not stated.
- **Plasma.** "Standard laboratory plasma cleaner" (make, frequency, geometry not given) for N₂ (30 W, 300 Pa) and O₂ (100 W, 200 Pa); "a dedicated vacuum system equipped with a plasma generator" for H₂ and NH₃ (power, pressure not given). 3 min per treatment, room temperature (sample temperature during treatment not stated).
- **PFM.** Oxford Cypher S, Pt/Ir tips, 800 mV, 350/650 kHz.
- **STEM.** Specimens by slicing, bonding, polishing, dimpling, ion milling (ion species and energy not stated); Spectra 300 X-FEG, 300 kV, HAADF and iDPC. Dose, convergence angle, thickness, image filtering, the number of images and regions: not stated. Whether treated and pristine lamellae come from the same piece, and the lamella orientation relative to the plasma surface, are not stated.
- **Other characterisation.** Bruker D8 Advance XRD; Horiba LabRAM HR Evolution for PL, SHG and Raman (laser lines, powers, spot size not stated except SHG at 1064 nm in Fig. 2i); XPS Thermo ESCALAB XI+, Al Kα mono, calibrated to adventitious C 1s = 284.8 eV (charge neutralisation, fit model, background not stated; analysis depth not discussed).
- **Electrical.** Janis ST-500 probe station with Agilent 4156C/B1500A; PPMS six-probe Hall bars (Hall-bar geometry and dimensions not stated; how the Hall bars were defined on the film is not stated).
- **DFT.** VASP, PAW, PBE, 500 eV, 8×8×3 Γ-centred, D3, relaxation to 0.01 eV/Å; "partial charge density of Bi₂WO₅.₅" within ±0.1 eV of E_F. No U, no spin-orbit coupling mentioned, no supercell, no formation energies, no ordering energetics.

**Left unstated that a reader would need:** the vacancy concentration actually present (no measurement of oxygen content); N, H or C incorporation (no N 1s, O 1s, or H analysis); the periodicity of the claimed "superstructure"; supercell and vacancy positions in the DFT model; sample counts and reproducibility; electrode and contact details and sample geometry for all I-V data; substrate for each measurement; read-out voltage and timing for Fig. 1g; plasma tool and sample temperature; laser wavelengths for PL and Raman; XPS fit parameters; uncertainties on any fit parameter; any blank-substrate control.

**Samples named, by section (C-CONSISTENCY 1).** Abstract and conclusion: Bi₂WO₆ and "another Aurivillius member, Bi₂MoO₆". Results: BWO 150 nm (Fig. 1c, b), 500 nm (Fig. 4 and "all following experiments"), BMO 100 nm (Fig. 5); H₂/NH₃-plasma BWO films (S9); "partially transformed" films (S3). Fig. 2/3/S1-S6 thickness not stated. Fig. 1a also lists SrBi₂Ta₂O₉, for which no data are shown. Data shown for: BWO (Figs. 1-4, S1-S7, S9), BMO (Fig. 5, S8).

## 5. Supplementary material

Supplied: Figs. S1-S9, bundled in the main PDF (pp. 23-26). All supplementary items referred to in the text (S1-S9) are present. Not available: raw data of any figure; STEM image files and acquisition metadata; DFT input and output files (structure files); XPS fit files. The arXiv listing has no ancillary files and no published version exists to consult. Nothing a headline claim depends on is missing from what the paper itself says it supplies.

## 6. Data and code availability

No data or code availability statement is given. The Methods describe DFT settings but give no structure file; no repository is cited.

## 7. Headline claims

| # | Claim (short; exact wording is quoted in Phase 2) | Location | Tier |
|---|---|---|---|
| A | A mild room-temperature N₂-plasma treatment forms a long-range-ordered oxygen-vacancy superstructure confined to the [WO₄]²⁻ layers of Bi₂WO₆ films | Abstract; p. 3, 6-7 | 3 |
| B | The treatment changes conductivity by more than nine orders of magnitude, with the film turning from transparent to black | Abstract; p. 4; Fig. 1c | 2 |
| C | The switching is reversible with O₂ plasma and repeatable over "dozens of cycles" with negligible degradation | Abstract; p. 4; Fig. 1g | 2 |
| D | The ordered vacancy superstructure is "the direct atomic-scale cause" of the switching | p. 7, 9 | 3 |
| E | The transformation is isostructural: XRD and RSM show no change | p. 4; Fig. 1e-f | 2 |
| F | Polarised Raman, SHG and PFM show a global increase in lattice symmetry, "consistent with" ordering | p. 8; Fig. 2g-i, S5 | 2 |
| G | DFT of the vacancy model closes the gap; conduction is confined to the W-O layers | p. 9; Fig. 3 | 2 |
| H | R(T) ∝ T⁻⁰·³⁰ over a wide range and 2D Mott VRH below 20 K, with ξ ≈ 16.5 nm and 99.9% of the vacancy electrons Anderson-localised | p. 12; Fig. 4 | 2 |
| I | XPS shows W⁶⁺ → W⁵⁺ and Bi reduction, and a 0.6 eV rigid shift from band filling | p. 11-12; Fig. 4d-g | 2 |
| J | The same phenomenon (OvS formation and switching) occurs in Bi₂MoO₆, "confirming" generality across the Aurivillius family | Abstract; p. 3, 14-15; Fig. 5 | 3 |
| K | H₂ and NH₃ plasmas give the same reversible switching, so the mechanism is reduction rather than dopant incorporation | p. 15; Fig. S9 | 2 |
| L | The vacancy order forms throughout a 500 nm film in 3 min at room temperature by a "cooperative defect-rearrangement process", not diffusion | p. 15-16 | 3 |
| M | The OvS state "is not a metastable artifact" and the work "establishes a new paradigm" for defect engineering | p. 16 | 2 |

## 8. Open questions

- Q-1 (p. 5, Fig. 1c): The pristine current is 0-1 pA, i.e. at the instrument noise floor; what is the real pristine resistivity, with what contacts and geometry, and is "more than nine orders" a lower bound set by the noise?
- Q-2 (p. 4-5, Fig. 1g): The text says "dozens of cycles"; the figure shows ten, with all ten bars of each colour identical to the pixel and no error bars. Are these measured values, at what voltage, and is anything else known about the cycle-to-cycle spread?
- Q-3 (p. 17): Which substrate (SrTiO₃ or NdGaO₃) was used for each measurement? Was a bare substrate, or a film-free reference, given the same plasma treatment and measured?
- Q-4 (p. 6, 15): Is the oxygen content of the treated film measured anywhere? What excludes hydrogen incorporation (as in H-tungsten bronzes), nitrogen incorporation, or carbon contamination as the cause of the colour and conductivity? The text itself says H₂ and NH₃ plasmas give the same black film.
- Q-5 (p. 6-7, Fig. 2): How many images, regions and lamellae show the OvS pattern? Are pristine and treated images taken under the same dose, thickness and processing? What is the periodicity of the "superstructure", given that the in-plane periodicity of the images looks unchanged? Is any diffraction or FFT evidence of ordering shown?
- Q-6 (p. 18): Could ion-milling or the 300 kV beam change the oxygen sublattice, and is that excluded by the pristine control?
- Q-7 (p. 8, Fig. 2g-h, S4): What do X and Y refer to (film axes? which domains?), and were the same spot and orientation used before and after? The unpolarised Raman (S4) shows the 699 cm⁻¹ mode in both states.
- Q-8 (p. 8, Fig. 2i, S5): Could absorption of the 532 nm SHG signal by the black film, or screening and leakage in the conductive film, explain the loss of SHG and PFM contrast without a change of symmetry?
- Q-9 (p. 9, 16, Fig. 3, S6): What supercell and vacancy arrangement was used, and how does Bi₂WO₅.₅ relate to the oxygen content seen in iDPC? Why is a PBE gap of 2.9 eV, above the measured 2.75 eV, described as "reasonable"? The mechanism section cites "Fig. 3/S6" for a vacancy formation energy that depends on the Fermi level; those figures show no formation energies.
- Q-10 (p. 11-12, Fig. 4a): The Hall data run from 0 to 3 T only; was the offset removed? The mobility recomputed from the paper's n and ρ is 5.1 cm² V⁻¹ s⁻¹, not 4.24; which resistivity was used? With k_F l ≈ 0.14 (recomputed), is a single-band Hall carrier density meaningful?
- Q-11 (p. 12-13, Fig. 4b-c, S7): The VRH fit spans only about one decade in temperature and a factor of 2 in R, T0/T ≤ 2.3, and the points are visibly curved around the line. Are 3D Mott, Efros-Shklovskii, weak-localisation and ln T forms ruled out? What are the uncertainties on T0 and on the exponent 0.30?
- Q-12 (p. 11-12, Fig. 4f-g): The Bi 4f spectrum shows a large component at 156.7/162.0 eV, which the figure labels Bi⁰. Is metallic bismuth present? Is the 0.6 eV shift to higher binding energy (the sign expected when the Fermi level rises toward the conduction band) separated from charging, band bending and C 1s referencing effects? Is an XPS surface measurement relevant to a 500-nm film?
- Q-13 (p. 14-15, Fig. 5): No structural data (STEM, Raman, XPS) and no reversibility test are shown for Bi₂MoO₆. The "one order of magnitude larger" modulation compares films of different thickness (100 vs 150 nm) and the pristine current is at the noise floor.
- Q-14 (p. 15, Fig. S9): "The same reversible resistivity switching" under H₂/NH₃ plasma is supported by photographs only. Are I-V and reversal data available?
- Q-15 (p. 15-16, S3): How can oxygen order throughout 500 nm in 3 min at 300 K? The S3 phase boundary is vertical (perpendicular to the layers) in a few-nm window; is it one acquisition or a composite?
- Q-16 (p. 4): "100 nm-1000 nm" thickness dependence is stated with no data.
- Q-17 (p. 18-19): No number of independent samples, no repeat statistics, no data or code availability statement.
- Q-18 (p. 17): What was the sample temperature, and the UV and ion exposure, in a "standard laboratory plasma cleaner" run at 30 W for 3 min?
- Q-19 (p. 4): Refs 32 and 33 are cited for the "among the most extreme cases of resistivity modulation" claim; do they report comparisons of that kind?
- Q-20 (p. 12): The conversion of the DFT density of states to a 2D areal density (10.7 states/eV per formula unit; 7.4 Å²) depends on the cell used for the PDOS and on how many conducting layers share it; which was used?
