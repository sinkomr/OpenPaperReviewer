# Phase 0: Extraction

## 1. Bibliographic header
- Title: Hidden topological signatures in a van der Waals ferromagnet revealed by spin-resolved circular-dichroic photoemission
- Authors: Jay R. Paudel, Federico Mazzola, Lidia A. Lapinski, Barun Ghosh, Valeria Rosa Rocha, Abigail M. Derrico, Nikola Maksimovic, Iulia Cojocariu, Daniel Baranowski, Christoph Klewe, Vitaliy Feyer, Ivana Vobornik, Claus M. Schneider, Giancarlo Panaccione, Arun Bansil, James G. Analytis, Alexander X. Gray
- Venue: arXiv:2611.24468v1 [cond-mat.str-el], submitted 17 Nov 2026; publicly available.
- Notices: none on the arXiv abstract page (https://arxiv.org/abs/2611.24468v1), read in this run. No ancillary files listed.
- 19 PDF pages: main text pp. 1-15, Supporting Information pp. 16-19 (PDF page numbers are used below; the printed main-text numbers agree).

## 2. Abstract (verbatim)
"Layered ferromagnets with strongly correlated electrons provide a platform for exploring the interplay among magnetism, spin-orbit coupling, and nontrivial band topology. Ni1/4TaSe2 is a correlated van der Waals ferromagnet with a transition temperature of 58 K that lies close in composition to a superconducting phase that emerges upon Ni depletion. Here, we combine spin- and angle-resolved photoemission spectroscopy, circular-dichroism measurements, and density functional theory calculations to investigate its spin-resolved electronic structure. We observe spin-polarized states crossing the Fermi level and signatures of broken time-reversal symmetry in the ferromagnetic state. Spin-resolved circular-dichroism measurements further reveal a helicity-dependent spin response consistent with a finite spin Berry curvature and suggestive of local topological character. Together, these results establish an experimental connection between ferromagnetism, spin-polarized electronic states, and topological signatures in Ni1/4TaSe2, providing a foundation for investigating how these properties may relate to the emergence of superconductivity upon Ni depletion."
The listing abstract matches apart from LaTeX markup.

## 3. Figures and tables
- Fig. 1 (p. 5): crystal and magnetic structure; Ni L2,3 XAS and XMCD (T = 15 K, ±0.5 T), XMCD minimum about -1.4 % at L3; SARPES geometry; Brillouin zone. Vertical axis of 1a,b side views is labelled "a".
- Fig. 2 (p. 7): a,b Fermi surfaces at 95 K and 15 K with a drawn Brillouin zone: vertical edges at kx = ±0.60 Å⁻¹, K̄ at |k| = 0.67-0.69 Å⁻¹, M̄ at 0.58-0.60 Å⁻¹ (read at 300 dpi, ±0.01). c, dispersion along K̄'-Γ̄-K̄ at 15 K, labels "flat band" and "Δ". d,e DFT, nonmagnetic and ferromagnetic.
- Fig. 3 (p. 8): a,b spin-resolved DFT. c spin map (↑−↓, no scale bar) for k = -0.8 to 0 Å⁻¹ and spin-integrated image for k > 0. d σz EDCs at points 1-3 (k ≈ -0.72, -0.66, -0.58 Å⁻¹) and Γ̄ (4), linear horizontal polarization. e σz EDCs at M̄, M̄-0.07 Å⁻¹, M̄-0.14 Å⁻¹. No error bars.
  - Γ̄ EDC: (Iσ+ − Iσ−)/(sum) ≈ +0.05 (-1.7 to -1.45 eV) and +0.07 (-1.45 to -1.15 eV), about 0.00 in the tail (-2.3 to -2.0 eV) and at -0.6 to -0.3 eV (digitized from the embedded image; zero taken above EF; ±0.01-0.02).
- Fig. 4 (p. 11): a ARPES with box -2.0 to -0.5 eV. b spin-polarization maps, C+ and C−, colour bar ±70 %, positive = blue; 7 momentum columns. c σz EDCs at Γ̄ for C+ and C−. d,e Berry curvature projected on bands (no units).
  - Fig. 4b, Γ̄ column near -1.2 eV: +53 % (C+), -65 % (C−) (colour read against the bar, about ±5 points); near -1.8 eV about 0.
  - Fig. 4c at -1.2 eV: (Iσ+ − Iσ−)/(sum) = +0.07 (C+), -0.065 (C−); near -1.8 eV about ∓0.01 (digitized; zero taken above EF; ±0.015).
- Fig. S1, S2 (p. 17): DFT along M'-Γ-M; calculated Fermi surfaces at kz = 0, 0.25, 0.5.
- Fig. S3 (p. 18): a photon-energy scan about 55-95 eV; b momentum-microscopy Fermi surface, 95 K, labelled 62 eV.
- Fig. S4 (p. 18): b four grey-scale σz- and helicity-resolved maps; no grey-scale bar; momentum ends both labelled "K̄".
- Fig. S5 (p. 19): Berry curvature near EF; Wannier model, Kubo formula, in-house code.

## 4. Methods
- Samples: "Single crystals of Ni1/4TaSe2" (methods, p. 5); synthesis as ref. [14]. No composition analysis, no number of samples or cleaves. Abstract and conclusion name the same compound only.
- SARPES: APE-LE, Elettra; VLEED with DA30; "energy and momentum resolutions of approximately 12 meV and 0.018 Å⁻¹"; 62 eV; 15 K. NanoESCA momentum microscopy at 95 K. Light in Γ̄-M̄ mirror plane; linear horizontal and C+/C−; σz.
- XAS/XMCD: ALS 4.0.2, total electron yield, 15 K, normal incidence, ±0.5 T.
- DFT: VASP, PAW, SCAN, SOC; 500 eV cutoff, 10×10×6 mesh; Wannier tight binding (Ni d, Ta s,d, Se p).
- Unstated: magnetization history of the SARPES samples (field, field cooling, remanence, domain state); spot size; cleaving; Sherman function and whether applied; how instrumental asymmetry was removed; counting times and counts; uncertainties; SARPES energy and momentum resolution distinct from spin-integrated values; light incidence angle; degree of circular polarization; lattice constant used for the drawn zone; DFT structure, moments, unfolding.

## 5. Supplementary material
Supplied in the same PDF (Figs. S1-S5). Nothing referred to is missing.

## 6. Data and code availability
None stated.

## 7. Headline claims (tier)
1. Spin-polarized states cross the Fermi level (abstract, p. 4) (2).
2. Signatures of broken time-reversal symmetry, from σz polarization at Γ̄ and M̄ (abstract, pp. 9-10) (2).
3. A helicity-dependent spin response (abstract, p. 12) (2).
4. It is consistent with a finite spin Berry curvature (abstract, pp. 4, 12) (3).
5. It is suggestive of local topological character (abstract) (3).
6. The results establish an experimental connection between ferromagnetism, spin-polarized states and topological signatures (abstract) (3).
7. Title: topological signatures are revealed by spin-resolved circular-dichroic photoemission (3).

## 8. Open questions
- Q-1 (p. 5): Were the crystals magnetized or field-cooled before SARPES, and what was the domain state under the beam?
- Q-2 (p. 9): Was polarization measured above TC or with reversed magnetization?
- Q-3 (pp. 8-11): What Sherman function was used, and are Figs. 4b and 4c on the same footing?
- Q-4 (p. 11): Why do Fig. 4b and Fig. 4c differ in magnitude?
- Q-5 (p. 18): Do the Fig. S4b panels share a grey scale?
- Q-6 (p. 7): Why is the drawn Brillouin zone larger than that of the a ≈ 6.88 Å cell of ref. [14]?
- Q-7 (p. 5): What is the XMCD asymmetry normalized to?
- Q-8 (p. 9): Which magnetization direction defines "majority" for σz = +1?
- Q-9 (p. 7): What are "Δ" and "flat band" in Fig. 2c? Neither is discussed.
- Q-10 (p. 8): Is Ta 4d the intended label for the Ta valence d states (5d)?
- Q-11 (p. 7): Are the 0.5 tick labels in Fig. 2d,e and S1 missing a minus sign?
