# Phase 0: Extraction

## 1. Bibliographic header
- Title: Unveiling Symmetry Breaking and Orbital Degeneracy Lifting for Graphene Nanoelectronics (SI title differs: "Site-Specific Orbital Symmetry Breaking in Epitaxial Graphene on Silicon Carbide")
- Authors as printed: Vinod K. Paidi, Yves Joly, Alex Taekyung Lee, Guillaume Radtke, Vlado K. Lazarov, Demie Kepaptsoglou, Quentin M. Ramasse, Matthieu Bugnet
- arXiv:2610.04760, v2 (13 Dec 2026; v1 3 Oct 2026). Public: yes.
- Notices: the arXiv abstract page (https://arxiv.org/abs/2610.04760v2) shows no correction or withdrawal; no ancillary files.

## 2. Abstract
"The epitaxial graphene grown on SiC interface has been the subject of tremendous research efforts to control its electronic transport properties in the quest for graphene electronic applications. The electronic structure of the epitaxial graphene buffer layer on SiC(0001) is investigated at the atomic scale using monochromated electron energy-loss spectroscopy (EELS) in an aberration-corrected scanning transmission electron microscope (STEM). The C K-edge reveals spectral fine structures distinctly different from free-standing graphene layer, providing direct experimental evidence of a modified bonding environment. Ab initio calculations providing a site-resolved probe of orbital character to elucidate the origin of these spectral features: covalent bonding between one-quarter of the buffer-layer carbon atoms and the substrate silicon atoms induces partial sp3 hybridization, quenching the out-of-plane π states and disrupting π-conjugation across the interfacial layer. Substrate-imposed symmetry breaking further lifts the in-plane orbital degeneracy. This orbital-engineering framework, rooted in π-state quenching and site-specific symmetry breaking, establishes a quantitative basis for tailoring graphene–substrate interfaces toward next-generation low-energy transistor applications."

## 3. Figures, tables, equations
- Fig. 1 (p. 20): (a) HAADF cross-section, Bi2Se3 / graphene / SiC; (b) C-K spectral map vs depth; (c) 6√3 model overlaid; (d) GL and BL spectra. Read from 1d (±0.2 eV, ±0.05): π* max GL 287.6 eV (1.54), BL 287.65 eV (1.21); σ* max GL 294.1 (1.57), BL 294.2 (1.30); BL exceeds GL over about 290.8-293.7 eV; near 288-289 eV BL is at or below GL.
- Fig. 2 (p. 21): (a,e) experimental GL, BL; (b) GL simulation with qip and qoop; qoop has a sharp peak at 295 eV about 0.7 of its π* peak; (c) GL pDOS: pz normalised 1.0 at 288.6 eV, about 0.2 at 295 eV; (d) structure; (f,g) CNB and CB simulations.
- Fig. 3 (p. 22): (a) GL/BL experiment; (b) simulated GL, BL, CB, CNB: π* GL 288.5, BL 288.6; σ* max GL 295.0, BL 294.4 (±0.2); (c) CB bonds 1.492, 1.496, 1.499 Å, angles 113.1, 115.5, 115.8°; CNB bonds 1.396, 1.401, 1.492 Å, angles 118.5, 118.5, 121.9°; (d) CB px/py offset about 0.1-0.2 eV; (e) CNB px/py offset about 0.3-0.5 eV (edges and peak read at 450 dpi).
- Eqs. 1-7 (SI pp. 4-5): orientation weights a ≈ 2.78, c ≈ 0.80, woop 0.44, wip 0.56.
- Fig. S1 (SI p. 7): second, noisier GL/BL pair. Fig. S2: geometry. Fig. S3: 70 sites, multiplicities 6, 3, 1. Fig. S4: all site spectra. Fig. S5-S8: √3 model. Fig. S9: CB in √3 model, bonds 1.621 Å ×3, angles 117.3°. Fig. S10: CNB in √3 model, bonds 1.487, 1.621, 1.479 Å (caption "1.62, 1.47, and 1.49"); px/py offset about 1.1 eV (292.3 vs 293.4). Fig. S11: 6√3 CB, CNB spectra and s, px, py, pz pDOS (with core hole).

## 4. Methods (SI pp. 2-6)
- Sample: SiC thermal decomposition, 1300 °C, UHV; Bi2Se3 MBE cap 275-325 °C; FIB lamella, about 25 nm thick. One specimen. Main text p. 4: "five free-standing graphene layers and an epitaxial buffer layer".
- STEM-EELS: Nion HERMES, monochromated, 60 kV, α 30 mrad, β 66 mrad, Enfinium; about 100 meV stated in the main text. Power-law background, linear post-edge normalisation to unity. Details deferred to the authors' earlier PRL.
- FDMNES, dipole only, core hole, Ecut 2.5 eV, Lorentzian 0.16 eV, cluster radius 9 Å (6√3) and 7 Å (√3). VASP PAW PBEsol, D3, 400 eV, 2×2×1 k, two SiC bilayers, 1216 atoms.
- Sample list: abstract: the buffer layer on SiC(0001); methods: one epitaxial graphene/SiC specimen; results: one specimen, GL and BL; conclusion: BL and quasi-free-standing graphene. Data shown: GL and BL from that specimen.
- Unstated: number of spectrum images/regions, electron dose, beam current, pixel size, dispersion, measured zero-loss width, energy-axis calibration, spatial integration windows, dose/damage check, which CNB and CB site Fig. 3c-e shows.

## 5. Supplementary material
Included in the arXiv PDF (pp. 24-42 of the file). Nothing referenced is missing.

## 6. Data and code availability
None stated.

## 7. Headline claims
B-01 (measured BL/GL difference; tier 1), D-12 (25/75 decomposition reproduces the changes; tier 2), F-05 (partial sp3, quenched π; tier 1), F-06 (in-plane degeneracy lifted; tier 2), F-07 (basis for tailoring interfaces for transistors; tier 3).

## 8. Open questions
- Q-1: Is the energy axis calibrated, given π* at 287.5 eV? (p. 4)
- Q-2: Was the 25:75 ratio ever varied? (pp. 8-9)
- Q-3: How can qoop carry a sharp σ*-energy peak for a flat layer? (Fig. 2b)
- Q-4: Does the experiment show the 0.5 eV σ* shift the text discusses? (Fig. 3a)
- Q-5: Could SiC signal or disorder give the 291-293 eV excess? (Fig. 1d)
- Q-6: Do 70 sites with multiplicities 6, 3, 1 give 338? (SI Fig. S3)
- Q-7: Which single sites are shown in Fig. 3d,e, and what is the spread? (p. 9)
- Q-8: Is the Lorentzian-weighting argument correct? (SI p. 3)
No text addressed to a reviewer or an AI system was found.
