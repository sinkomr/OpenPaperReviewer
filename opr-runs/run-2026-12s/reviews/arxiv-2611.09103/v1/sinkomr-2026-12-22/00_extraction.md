# Phase 0: Extraction

## 1. Bibliographic header

- Title: Spontaneous Formation of Lateral Defect-Density Gradient in CVD-Grown MoS2 Monolayers
- Authors as printed: Marek Kostka, Hsin-Sung Chen, Cheng-Ying Hsiao, Yan-Ru Chu, Jindřich Mach, Miroslav Bartošík, Jakub Šťastný, Tomáš Šikola, Wen Chin Lin
- Server: arXiv (cond-mat.mtrl-sci). arXiv:2611.09103v1, submitted 6 November 2026. Publicly available. 15 pages, including one supplementary page.
- Landing page (https://arxiv.org/abs/2611.09103v1) read in this run: one version; no correction, withdrawal or concern notice; no ancillary files listed.
- Scope check for this batch: the paper reports new measurements (OM, SEM, AFM, PL and Raman maps, power series), so it is in scope.

## 2. Abstract (verbatim)

"Defect engineering in two-dimensional materials is a powerful strategy for tuning electronic, optical, and catalytic properties. While pristine molybdenum disulfide (MoS2) has been thoroughly studied, defective MoS2 remains poorly understood due to the complexity and inconsistency of controlled defect creation. Here, we report a defect-density gradient that forms spontaneously in MoS2 flakes during chemical vapor deposition (CVD) growth. Photoluminescence and Raman spectroscopy mapping reveal the lateral arrangement of this gradient across a single flake. Deconvolution of the excitonic photoluminescence emission identifies electron doping as the key factor governing the spatial variation in optical response. This doping likely originates from sulfur vacancies formed during CVD growth, as further supported by the observed Raman mode shifts. We propose that this gradient arises from precursor depletion near the nucleation center during growth, resulting in a gradual variation in defect density. This lateral defect structure provides a convenient platform for systematically characterizing defective MoS2 across a continuous range of defect densities within a single sample. The sulfur-vacancy-driven surface activation identified here can also be important for future catalytic applications."

The listing abstract matches the PDF abstract.

## 3. Figures, tables, equations

Values marked "read" were taken in this run from the embedded figure images (native resolution) or 300 dpi crops. Map values were recovered by matching pixel colours to the colour bar; "top third" (called pristine) and "bottom third" (called defective) are medians over thirds of the flake's height. Reading uncertainty of a colour-map median is about ±2 % of the colour-bar range.

- **Fig. 1 (p. 4):** (a) optical image, (b) SEM, (c) AFM at an upper-right edge with line profile; step 0.8 nm.
- **Fig. 2 (p. 5):** PL maps and two fitted spectra of one flake.
  - (a) A-exciton intensity, scale 100–220 counts. Read: top third 195, bottom third 148.
  - (b) A−/A intensity ratio, scale 0.4–1.4. Read: top 0.70, bottom 0.87 (16th–84th percentile 0.69–1.13); about 30 % of bottom-third pixels exceed 1.
  - (c) A energy, scale 1.820–1.834 eV. Read: top 1.8301, bottom 1.8267 eV (bottom-left 1.825, bottom-right 1.828).
  - (d) "Pristine" spectrum, read: A ≈ 1.821 eV, 201 counts; A− ≈ 1.782 eV, 108 counts (±0.003 eV, ±5 counts).
  - (e) "Defective" spectrum, read: A ≈ 1.833 eV, 97 counts; A− ≈ 1.796 eV, 172 counts.
- **Fig. 3 (p. 6):** Raman maps, two spectra, line cuts.
  - (a) E'2g intensity, 70–350 counts; read top 101, bottom 180. White arrow points from the bottom edge to the top apex.
  - (b) A1g intensity, same scale; read top 175, bottom 287.
  - (c) Δω = ω(A1g) − ω(E2g), 19.8–21.2 cm⁻¹; read top 20.9, bottom 20.2.
  - (d) "Pristine" and "Defected" spectra: peak heights about 117/180 and 190/282 counts (E/A); peaks near 383.5 and 404–405 cm⁻¹.
  - (e, f) peak position against distance 0–15 µm along the arrow (0 = bottom). Read from the plotted red lines: E'2g 382.49 → 383.84 cm⁻¹ (slope 0.090 cm⁻¹/µm); A1g 402.71 → 405.19 cm⁻¹ (slope 0.167 cm⁻¹/µm); ±0.03 cm⁻¹.
  - Text (p. 7) states slopes (0.041 ± 0.003) and (0.075 ± 0.004) cm⁻¹/µm.
  - Caption says the maps show "decrease in both" modes.
- **Fig. 4 (p. 8):** power series 0.3–20 mW at one "pristine" (red) and one "defected" (blue) spot; positions not marked.
  - (a) A-exciton intensity, log–log; fitted here from the marker positions: exponent 1.19 ± 0.03 (red), 1.17 ± 0.03 (blue); above 1 mW 1.25 ± 0.06 (red), 0.98 ± 0.03 (blue). At 10 mW read 9.0×10³ (red), 6.9×10³ (blue).
  - (b) A energy; every y tick label reads "1.84", so no magnitude can be read.
  - (c, e) Raman intensities; blue/red at 10 mW about 1.2 and 1.1.
  - (d) E'2g: about 379.0–380.3 cm⁻¹; blue at or above red at all powers; at 10 mW blue ≈ 379.7, red ≈ 379.45.
  - (f) A1g: about 398.2–399.9 cm⁻¹; blue ≈ red below 1 mW; at 10 mW blue ≈ 398.6, red ≈ 399.2; at 20 mW 398.2 and 398.9.
- **Fig. S1 (p. 15):** low-magnification optical image with a flow arrow. No scale bar, no size measurement, position and orientation of the mapped flake not marked.
- **Relations in text:** I ~ P^x (p. 8); Δω = α·Δn with α = 2.22 cm⁻¹ per 10¹³ cm⁻², Δn = 1.13×10¹³ cm⁻² (p. 7).

## 4. Methods (pp. 10–11)

- Samples: CVD MoS2; S 240 mg (upper zone), MoO3 4 mg (lower zone), down-flow. Substrate named as SiO2 in Fig. 2 caption and p. 9.
- Optical microscope 100×; SEM Verios 360L (UHR, secondary electrons); AFM Bruker Dimension Icon, ScanAsyst; Gwyddion.
- Spectroscopy: 532 nm CW, 10 mW, 0.5 µm spot, 100×; 150 l/mm (PL), 600 l/mm (Raman); 64×64 pixels; 0.1 s (PL) and 2 s (Raman) per pixel. Power varied with a gradient ND filter.
- Samples listed: abstract "MoS2 flakes … across a single flake"; results "The MoS2 flake"; conclusion "CVD-grown MoS2 monolayer flakes". Figures show data for one flake (Figs. 1–3), two spots (Fig. 4; flake not stated) and one substrate overview (Fig. S1).
- Not stated: growth temperatures, ramp and cooling, carrier gas and flow, pressure, growth time; SiO2 thickness; NA; Raman calibration; fit line shapes, constraints and background; integration times of the power series; power measured where; map scan order and total time; number of flakes and growth runs; where the Fig. 4 and Fig. 2d/e spots are; an image showing how the mapped flake lay relative to the flow (the SI caption states that the gradient runs with the flow).

## 5. Supplementary material

Supplied: one page in the PDF (Fig. S1). No other supplementary item is referred to.

## 6. Data and code availability

"The datasets generated and analyzed during the current study are available in the Zenodo repository at https://doi.org/10.5281/zenodo.23949233." No code statement. The record could not be opened in this run (host blocked by the session's network policy).

## 7. Headline claims (ids as in the registry)

| Id | Claim | Location | Tier |
|---|---|---|---|
| B-01 | Continuous PL gradient across the flake | p. 4; abstract | 2 |
| F-01 | A defect-density gradient forms during CVD growth | abstract | 2 |
| F-02 | PL deconvolution identifies electron doping as key factor | abstract | 2 |
| F-03 | Doping likely from sulfur vacancies; Raman supports | abstract | 2 |
| F-04 | Gradient arises from precursor depletion | abstract; p. 10 | 2 |
| E-07 | Observations confirm sulfur vacancies are responsible | p. 9 | 2 |
| G-02 | Platform for defect-dependent studies | abstract | 2 |
| G-03 | Straightforward route to tunable, spatially controlled defects | conclusion | 3 |

## 8. Open questions

- Q-1 (p. 7): Do the stated Raman slopes agree with the lines plotted in Fig. 3e,f?
- Q-2 (pp. 4–5): Does the A exciton red-shift or blue-shift between the spectra of Fig. 2d and 2e?
- Q-3 (p. 4–5): Are Fig. 2d,e representative of the maps of Fig. 2a,b?
- Q-4 (pp. 6, 8): Why do absolute Raman positions differ by about 4–5 cm⁻¹ between Figs. 3 and 4?
- Q-5 (p. 8): Why do the two spots of Fig. 4 hardly differ below 1 mW if they differ in static doping?
- Q-6 (p. 7): Is strain excluded as a contributor to the E'2g shift?
- Q-7 (p. 10): Were defects measured directly (XPS, STEM, defect PL, LA(M) Raman)?
- Q-8 (p. 10): How many flakes and growth runs show the gradient?
- Q-9 (p. 7): Does the Fig. 3 caption ("decrease") agree with the maps?
- Q-10 (p. 8): What are the true energy values on the Fig. 4b axis?
- Q-11 (p. 10): How would depletion about a nucleation centre give a one-directional gradient?
- Q-12 (p. 15): How is the mapped flake oriented relative to the flow?

No text addressed to a reviewer or AI system was found.
