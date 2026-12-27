# Extraction

## 1. Bibliographic header

- Title: Spatially resolved quantum magnetometry and stray-field reconstruction of permalloy microdisks using boron-vacancy centers in hexagonal boron nitride
- Authors as printed: Peiting Wen, Shuyu Wen, Jiang Qu, Zeling Xiong, Katrin Schultheiss, Slawomir Prucnal, Artur Erbe, Kenji Watanabe, Takashi Taniguchi, Jürgen Lindner, Jürgen Fassbender, Manfred Helm, Shengqiang Zhou, Ruslan Salikhov, Helmut Schultheiss, Yonder Berencén
- Server: arXiv (cond-mat.mes-hall), arXiv:2609.21630v1, submitted 18 Sep 2026. Publicly available.
- Notices: none on https://arxiv.org/abs/2609.21630v1. No journal version found by one web search.

## 2. Abstract

Transferable hexagonal boron nitride (hBN) hosting negatively charged boron-vacancy (VB⁻) spin defects offers a versatile platform for integrated quantum magnetometry, yet quantitative imaging of magnetic microstructures remains challenging. Here, we integrate a transferred hBN flake with a 4 μm-diameter permalloy (Py = Ni81Fe19) microdisk and perform spatially resolved optically detected magnetic resonance measurements at room temperature. An applied in-plane magnetic field distorts the vortex-state magnetization, generating edge-localized magnetic surface charges and pronounced stray-field signatures at opposite disk edges. By referencing each pixel to its local zero-field splitting and correcting for a residual out-of-plane bias field, we quantitatively reconstruct the out-of-plane stray-field distribution, revealing peak fields of approximately 11.2 mT. An edge-charge model reproduces the spatial distribution and amplitude of the reconstructed field, linking the ODMR response to the field-driven evolution of the vortex state. These results establish transferred hBN VB⁻ sensors for quantitative magnetometry of magnetic microstructures.

The arXiv listing abstract has the same text.

## 3. Figures, tables, equations

- Fig. 1 (p. 5): schematic, PL spectrum (band 700-900 nm), ODMR at 0 and 10 mT out of plane. Read: zero-field dips near 3410 and 3535 MHz (±10); 10 mT dips near 3230 and 3755 MHz (±10).
- Fig. 2 (p. 7): optical image, PL map (8.8 x 10 um frame), one pixel spectrum at (1, 6.6) um with double-Lorentzian fit; marked lines 3420 and 3540 MHz; condition (field) not stated.
- Fig. 3a,b (p. 8): AFM (height scale 382.8 nm) and zero-field MFM phase (0-5.7 deg). With the 2.0 um scale bar the outer outline of the disk including the raised rim is about 5.0 um across; the inner plateau about 4.4 um (±0.2).
- Fig. 3c (p. 8): zero-field E map, frame about 6.5 x 5.3 um; values 50-77 MHz, median about 61 MHz (colour reading, ±8 MHz).
- Fig. 3d (p. 8): E map at 10 mT along y, frame 9.0 x 6.7 um; far field about 64 MHz; maxima about 320 MHz (lower edge) and 300 MHz (upper edge), ±10 MHz; side edges 150-200 MHz.
- Fig. 4a,b (p. 12): |b_z stray| and signed maps, pixel pitch 0.20 um; colour bar labels 11.2; +11.2 / -10.2 mT. Visible cells: upper edge up to about 9.6, lower edge about 10.1 mT (±0.3); pixels under the dashed circle not readable.
- Fig. 4c (p. 12): 24 angular points; maxima 11.4 (-112 deg) and 10.7 (+37 deg), minima 4.5 (-8 deg) and 4.25 (+158 deg) mT, ±0.2. Model C curve: maxima 12.3 and 11.1, minima 2.15 mT. Model B reaches 0; model A lies between 1.6 and 3.1 mT. Quoted RMS: A 6.46, B 3.28, C 1.67 mT.
- Fig. 4d (p. 12): calculated maps at bias 0, 0.9, 4, 13 mT; scale ±11.4 mT.
- Eq. 1: double Lorentzian. No Eq. 2 appears. Eq. 3: sigma = M.n. Eq. 4, 5: E_eff = sqrt(E0^2 + (gamma Bz)^2). Eq. 6: Bz = bias + stray. Eq. 7: inversion. Eq. 8: sigma(theta) = Meff cos(theta - phi). Eq. 9: R_c = sqrt([c + b0 cos(theta-phi)]^2 + (E0/gamma)^2).
- Text values: D about 3.48 GHz (p. 4); sensitivity about 100 uT/sqrt(Hz) (p. 6); disk 50 nm thick, diameter 4.2 um by AFM (p. 7); core 16 nm (p. 8); zero-field variation 50-75 MHz (p. 9); step and optical resolution about 200 nm (p. 9); bias 0.9 mT (p. 11); peak 11.2 mT, circle centre (6.07, 2.96) um, radius 1.94 um (p. 11); b0 11.4 mT, phi 76 deg (p. 13; caption p. 13 says 11.5); mu0 Meff about 0.51 T (p. 14).

## 4. Methods

- hBN exfoliated, 2.5 keV He+, 3e14 cm^-2; Ti/Au coplanar waveguide; Cr/Py/Cr disks by e-beam lithography; PVA dry transfer (pp. 3, 15).
- Confocal ODMR, 520 nm, galvo scan, gated APD, microwaves through the waveguide; MFM double-pass with low-moment tips (p. 15).
- Analysis: double-Lorentzian fit per pixel; E0 from zero-field map; E_eff^2 - E0^2 "adaptively filtered"; bias 0.9 mT from far field; sign from edge-charge model (pp. 6, 10-11).
- Samples: abstract, methods and conclusion name one 4 um Py disk and one hBN flake; all figures show that disk (methods speak of "selected hBN flakes" and "microdisks").
- Not stated: hBN thickness and which face touches the disk; sensor standoff; Cr and Py thicknesses in the Methods; laser and microwave power; integration time; filter definition; registration of zero-field and field maps; whether MFM was taken with the flake on; magnet calibration; uncertainties.

## 5. Supplementary material

Not supplied; no arXiv ancillary files. The text refers to Sections S1-S10 and Figure S7(b): fabrication, setup, mapping, zero-field D and E, sensitivity, core size, bias-field calculation, models A-C, Meff estimate, reconstruction.

## 6. Data and code availability

"The data supporting the findings of this study are available from the corresponding authors upon reasonable request." No code statement.

## 7. Headline claims

1. Pixel-wise zero-field referencing and bias correction (abstract; tier 2).
2. Stray-field signatures at opposite edges under in-plane field (abstract; tier 1).
3. Peak field about 11.2 mT (abstract, conclusion; tier 2).
4. Surface charges from the distorted vortex (abstract; tier 1).
5. Edge-charge model reproduces distribution and amplitude (abstract; tier 2).
6. Agreement validates the inversion (p. 14, conclusion; tier 2).
7. Transferred hBN VB- sensors established for quantitative magnetometry (abstract; tier 2).

## 8. Open questions

- Q-1 Do Figs. 3c and 3d share a coordinate frame, and how is E0(x,y) assigned to field-on pixels? (p. 8)
- Q-2 Why do the Fig. 4c data stay above 4 mT where the model charge vanishes? (p. 12)
- Q-3 Do the data in Fig. 4c include E0 and the bias, given that model C contains both? (pp. 11-13)
- Q-4 Which edge is stronger: the signed extrema or the maps? (pp. 11-12)
- Q-5 11.4 or 11.5 mT for the fitted amplitude? (p. 13)
- Q-6 What is the effect of the in-plane field on f+ - f-? (p. 10)
- Q-7 What standoff enters Meff? (p. 14)
- Q-8 Where is Eq. 2? Reference 24 is listed but not cited in the text. (pp. 6-7, 19)
- No text addressed to a reviewer or AI system was found.
