# Extraction

## 1. Bibliographic header

- Title: Niobium Titanium Nitride as a High Tensile Stress Material for Nanomechanics
- Authors (as printed): Korbinian Rubenbauer, Burak E. Bülbüloglu, Thomas Luschmann, Manuel Müller, Stephan Geprägs, Witlef Wieczorek, Eva M. Weig, Matthias Althammer, Hans Huebl
- Server: arXiv:2608.07127v2 [quant-ph], v2 of 18 Dec 2026 (PDF dated 21 December 2026); 12 pages (9 main + 3 supplement). Publicly available.
- Notices: the arXiv abstract page (https://arxiv.org/abs/2608.07127v2) shows no withdrawal, correction or retraction; no journal reference.
- Ancillary files: none on arXiv. Data archive: Zenodo https://doi.org/10.5281/zenodo.23976821 (opened; all plotted values as CSV).

## 2. Abstract (verbatim; the arXiv listing carries the same text)

"Over the past decades, high-coherence mechanical resonators have been continuously pushed to new limits, reaching mechanical quality factors far beyond intrinsic material limitations. Today, these mechanical resonators are often fabricated from silicon nitride, silicon carbide or aluminum. Recently, however, interest has grown in novel material platforms, especially those allowing for integration into superconducting circuits. Among these, superconducting nitrides stand out and are actively researched due to their high transition temperatures compared to elemental superconductors. Here, we report on the fabrication and characterization of highly stressed, doubly clamped niobium titanium nitride (NbTiN) nanostring resonators. We investigate the elastic properties and mechanical quality factor in the normal conducting state between room temperature and 13 K, and find a high, temperature-dependent tensile stress of up to 0.81 GPa at 13 K along with a temperature-independent Young's modulus of 181 GPa. Moreover, we extract the thermal expansion coefficient of NbTiN, which reaches 14×10−6 K−1 near room temperature, and determine the intrinsic mechanical quality factor reaching values up to 0.86×103. With these favorable mechanical properties, NbTiN constitutes a promising material platform for future applications in cavity electro- and nanomechanics."

## 3. Figures, tables, equations

- Fig. 1 (p. 2): SEM of a series (20–90 µm), a 30 µm string, schematic.
- Fig. 2 (p. 3): (a) spectrum, 40 µm, 293 K: f = 2.886687 MHz, Γ/2π = 154 ± 2 Hz; (b) f1 against 1/l with a straight-line fit (the line does not start at the origin: Zenodo Figure_2_b_fit.csv gives −0.423 MHz at 1/l = 0); (c) E from mode pairs against Δ, l ≥ 70 µm, average 188 GPa.
- Fig. 3 (p. 4): (a) σ(T): 0.5602, 0.7183, 0.7655, 0.7763, 0.7863, 0.8144 GPa at 293, 220, 140, 80, 40, 13 K, fit errors 0.024–0.036 (Zenodo); (b) E(T) 175–188 GPa, errors 13–34; (c) α at Tmean 26.5, 60, 110, 180, 256.5 K: 5.7±9.9, 1.0±6.8, 0.8±4.2, 4.3±2.7, 13.7±3.0 (10⁻⁶/K).
- Fig. 4 (p. 4): (a) Γ(l), (b) Q(l) at six temperatures; means over strings with standard deviations; Q from 5.7×10³ (30 µm, 220 K) to 6.1×10⁴ (90 µm, 140 K); no 90 µm point at 220 K; (c) Qintr 378, 474, 560, 857, 394, 401 at 13–293 K (length-resolved σ: 446, 555, 659, 1019, 474, 520).
- Table I (p. 5): comparison of σ, E, Qintr, h, T with eleven entries; this work 0.81 GPa, 182 GPa, 0.4×10³, 13 K.
- Eq. (1) lineshape; (2) stressed-beam frequencies; (3) E from mode pairs; (4) α from Δσ; (5) Q = Qintr/(π²λ² + 2λ), λ = (h/l)√(E/12σ).
- Fig. S1 (p. 10): XRR data and simulation; h = 141.5 ± 0.2 nm, R = 1.2 ± 0.1 nm, ρ = 7.60 ± 0.05 g/cm³; measured fringe contrast between about 1.3° and 2.3° is visibly weaker than simulated.
- Fig. S2 (p. 11): (a) f_n against n, 293 K; (b) per-length σ(l): at 293 K 0.498, 0.436, 0.405, 0.385, 0.376, 0.309 GPa for 20–90 µm; at 13 K 0.752, 0.664, 0.633, 0.617, 0.602, 0.572 GPa; dashed lines mark the main-text values, above every point at the same temperature.
- Fig. S3 (p. 12): α with and without the Si term.

## 4. Methods

- Film: reactive sputtering on high-resistivity (100) Si after wet cleaning; Ar:N2 = 34:6 sccm; Nb0.7Ti0.3 target; 5 µbar; 500 °C; h = 142 nm (p. 2).
- Patterning: 30 nm Al mask, e-beam lithography, SF6 RIE release, Al etch, critical-point drying (p. 2).
- Geometry: l = 20, 30, 40, 50, 70, 90 µm, w = 500 nm; "several" series (p. 2).
- Readout: 633 nm interferometry, piezo drive, VNA; dry cryostat 293 to ~13 K; p < 5×10⁻⁶ mbar; linear regime (p. 2).
- Samples: abstract "doubly clamped NbTiN nanostring resonators"; p. 2 "several of these series"; Fig. 2c data (Zenodo) come from eight strings of 70 and 90 µm in series Skuld1, 4, 7, 8, 9. Conclusion: "highly stressed NbTiN nanostrings".
- Analysis: Lorentzian fit with complex background; stress from f1(1/l); E from mode pairs, Δ ≥ 5 and at least 4 pairs; α from adjacent temperatures; Qintr from unweighted fit of Eq. (5).
- Unstated: number of strings per length and temperature; that the f1(1/l) fit has a free intercept; laser power and drive power; string temperature; undercut / effective length; which strings enter Fig. S2 (its 70 and 90 µm fundamental frequencies differ from Fig. 2b by 0.7 % and 5 %).

## 5. Supplementary material

S1–S4 are in the PDF. Nothing referred to is missing.

## 6. Data and code availability

Processed figure data open on Zenodo; raw data on reasonable request; no analysis code.

## 7. Headline claims

1. Room-temperature stress 0.56 GPa (B-01), tier 2.
2. Stress up to 0.81 GPa at 13 K, a 45 % rise (B-04), tier 2.
3. Temperature-independent E = 181 GPa (C-02), tier 2.
4. α = 14×10⁻⁶ K⁻¹ near room temperature (C-03), tier 2.
5. Qintr up to 0.86×10³ (D-05), tier 2.
6. NbTiN is a promising platform (E-08), tier 1.

## 8. Open questions

- Q-1: Does the f1(1/l) line have a free intercept, and what stress follows without it (p. 3)?
- Q-2: Why is the main-text stress above the stress of every individual length (Fig. S2b)?
- Q-3: Where is the "discontinuity from 50 µm to 70 µm" (p. 11)?
- Q-4: Do the data follow Eq. (5) in length at each temperature (Fig. 4b)?
- Q-5: Does the Q range really start at 10 000 (p. 5)?
- Q-6: Are the strings normal conducting at 13 K, below the quoted Tc of 16.3 K (p. 3)?
- Q-7: Is the film the same as in Ref. 51, given its stated growth parameters (p. 2)?
- Q-8: Do Refs. 85 and 86 report a nitrogen-rich insulating phase (p. 6)?
- Q-9: Under what conditions was the 130 mT field retention measured (p. 6)?
- Q-10: Would thinner films raise Q if surface loss dominates (p. 5)?
