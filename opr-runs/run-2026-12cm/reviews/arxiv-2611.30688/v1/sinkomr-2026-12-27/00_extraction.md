# Phase 0: Extraction

## 1. Bibliographic header

- Title: The effect of isotopically-enriched 70Ge on the Raman scattering in Cr2Ge2Te6
- Authors as printed: Grzegorz Krasucki, Katarzyna Olkowska-Pucko, Tomasz Woźniak, Mihai I. Sturza, Holger Kohlmann, Adam Babiński, Maciej R. Molas
- Server: arXiv (cond-mat.mtrl-sci), arXiv:2611.30688v1, submitted 23 November 2026; 5 pages, 3 figures, 1 table. Public.
- Notices: none found on the arXiv abstract page (https://arxiv.org/abs/2611.30688v1), opened in this run. No published version is listed.

## 2. Abstract (verbatim; the arXiv listing has the same text)

"The highest-energy A5g Raman-active vibrational mode in chromium germanium telluride (Cr2Ge2Te6, CGT) exhibits a unique lineshape comprising a series of remarkably narrow peaks. While this multiplet was attributed to the natural isotope distribution of germanium affecting Ge-Ge pseudo-molecular vibrations, direct evidence has been lacking. Here, we present a Raman spectroscopy study of CGT isotopically enriched with 70Ge to validate this hypothesis. Upon isotopic enrichment, both the E5g and A5g modes exhibit a pronounced blue-shift. At room temperature, the A5g peak undergoes significant narrowing, while low-temperature measurements reveal a single, well-defined line instead of the previously observed multiplet. These observations align precisely with density functional theory calculations, confirming that the multi-line profile originates from Ge isotope distribution. Our findings demonstrate that similar isotope-induced Raman splitting may occur in other structurally analogous layered tellurides containing Ge or Si."

## 3. Figures and tables

Peak parameters marked "fit" below are Lorentzian fits made in this review to the vector paths of the figures (PDF converted with pdftocairo -svg; axes calibrated on gridlines or ticks). Reading uncertainty about ±0.2 cm^-1 for positions; arbitrary baselines.

- **Fig. 1 (p. 1):** 300 K, 633 nm, natural and enriched, two wavenumber windows. Fit: natural A5g 294.3, width 7.1; enriched A5g 299.5 (apex 299.7), width 3.15; natural Eg5 233.9; enriched Eg5 237.35; A1g+E1g single peak 78.35 in both.
- **Fig. 2 (p. 2):** 10 K, 785 nm. Natural A5g: several narrow lines, fit 292.8, 294.9, 296.8, 299.0. Enriched: one line at 300.6, width 0.8.
- **Fig. 3 (p. 3):** 10 K details. (a) A3g: natural 136.45, enriched 136.63. (b) Eg5: natural 233.5, width 1.9; enriched 237.3, width 1.25. (c) A5g: natural 292.72, 294.74, 296.75, 298.65; enriched 300.54, width 0.82. (d-f) DFT pair frequencies weighted by natural-abundance probability.
- **Table I (p. 3):** DFT frequencies of A3g, Eg5, A5g for 15 Ge pairs. A5g: 70-70 281.268, 70-72 279.363, 72-72 277.38, 70-74 277.556, 72-74 275.611, 74-74 273.765. Printed "Weighted mean": 131.306, 225.153, 275.789.
- **Text values:** RT (p. 2): Eg5 233 → 237.4; A5g 294.4 → 300.1; A5g width 7 → 3.4; A1g 78.3, E1g 79.1, Eg2 84.5, A2g+Eg3 110.9 and 112.6, A3g 136.4, A4g+E4g 213. 10 K (p. 2): A1g 75.9, E1g 78.5, Eg2 86.6, A2g+Eg3 111.0 and 111.4, A3g 136.6, E4g 217, A4g 219.7; Eg5 233.7 → 237.3.

## 4. Methods (pp. 3-4)

- Samples, as each section lists them: abstract "CGT isotopically enriched with 70Ge"; methods "(a) the sample grown with naturally occurring Ge (for more details see Ref.[14]) ... and (b) the sample grown with isotopically enriched 70Ge"; results and conclusions "70Ge-enriched and natural CGT". One sample of each; both appear in Figs. 1-3.
- Growth: self-flux, Ge-Te rich flux, procedure of [25].
- Thickness "a few hundreds microns", on Si.
- RT: LabRAM HR Evolution, 633 nm, 100x objective. Low T (10 K): cold-finger flow cryostat, 785 nm, 50x NA 0.55, ~1 µm spot, back-scattering, LN2 CCD; power ≤ ~1 mW.
- DFT: VASP 6.4.2, PAW (Cr_pv, Ge_d, Te), PBE-GGA, D3, 400 eV, 6×6×6 k-mesh, Phonopy direct method, 2×2×2 supercell.
- Unstated: isotopic purity of the Ge source and of the crystals; spectrometer grating, spectral resolution and wavenumber calibration; polarization configuration; number of spots or crystals; fitting procedure and uncertainties; magnetic order or U used in DFT; how isotope masses were assigned in the DFT cell.

## 5. Supplementary material

None supplied; the text refers to none; the arXiv page lists no ancillary files.

## 6. Data and code availability

"The data that support the findings of this study are openly available in [repository name] at ..., reference number [reference number]." (unfilled placeholder, p. 4). No code statement.

## 7. Headline claims

1. Enrichment blue-shifts Eg5 and A5g (abstract; tier 1).
2. A5g narrows at room temperature (abstract; tier 2).
3. At low temperature one line replaces the multiplet (abstract, conclusions; tier 2).
4. The observations align with DFT (abstract; tier 2).
5. The multiplet originates from the Ge isotope distribution (abstract, conclusions; tier 2).
6. Similar isotope splitting may occur in analogous Ge or Si tellurides (abstract; tier 2).

## 8. Open questions

- Q-1: What is the isotopic purity of the enriched crystal? (p. 3)
- Q-2: What is the spectral resolution of each setup? (p. 4)
- Q-3: Do the room-temperature positions in the text match Fig. 1? (p. 2)
- Q-4: Does the weighted mean in Table I follow from the table's own entries? (p. 3)
- Q-5: Is a natural-crystal component visible at the enriched-line position in Figs. 2 and 3c? (pp. 2-3)
- Q-6: Do refs. [13] and [21] attribute their fine structure to isotopes? (p. 3)
- Q-7: Why does the paper not discuss other explanations of the multiplet? (pp. 1-2)
- Q-8: Which calculations support "no effect" for modes other than A3g? (p. 3)
- Q-9: Is the E4g/A4g pair really absent from the natural spectrum? (p. 2)
- Q-10: The data-availability statement is a placeholder. (p. 4)

No text addressed to a reviewer or AI system was found.
