# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Observation of a structurally driven, reversible topological phase transition in a distorted square net material
- **Authors as printed:** Xian P. Yang, Chia-Hsiu Hsu, Gokul Acharya, Junyi Zhang, Md Shafayat Hossain, Tyler A. Cochran, Bimal Neupane, Zi-Jia Cheng, Santosh Karki Chhetri, Byunghoon Kim, Shiyuan Gao, Yu-Xiao Jiang, Maksim Litskevich, Jian Wang, Yuanxi Wang, Jin Hu, M. Zahid Hasan
- **Server and identifier:** arXiv:2602.03937
- **Version reviewed:** v2 (19 Feb 2026); v1 3 Feb 2026. 20 pages, main text plus supplementary material in one PDF.
- **Publicly available:** yes.
- **Notices:** none found on the arXiv abstract page (https://arxiv.org/abs/2602.03937v2). The page's comment field reads "Accepted by PRL"; no published version was opened. No ancillary files are listed.

## 2. Abstract (verbatim)

"Topological materials hold immense promise for exhibiting exotic quantum phenomena, yet achieving controllable topological phase transitions remains challenging. Here, we demonstrate a structurally driven, reversible topological phase transition in the distorted square net material GdPS, induced via in situ potassium dosing. Using angle-resolved photoemission spectroscopy and first principles calculations, we demonstrate a cascade of topological phases in the sub-surface P layer: from a large, topologically trivial band gap to a gapless Dirac cone state with a 2 eV dispersion, and finally to a two-dimensional topological insulator as inferred from theory. This evolution is driven by subtle structural distortions in the first P layer caused by potassium adsorption, which in turn contribute to the band gap closure and topological phase transition. Furthermore, the ability to manipulate the topology of a sub-surface layer in GdPS offers a unique route for exploring and controlling topological states in bulk materials."

The arXiv listing's abstract is the same.

## 3. Figures and tables

- **Fig. 1 (p. 9):** crystal structure, square net versus distorted P chains, cartoons of gapless/gapped cones, Brillouin zones.
- **Fig. 2 (p. 9):** pristine ARPES. (a-c) constant-energy maps; (d) Γ-Y-Γ map; (e) EDC at Y with peaks at E_F−E = −0.25 ± 0.03 and −1.00 ± 0.03 eV (caption: gap 0.74 eV); (f-h) DFT contours.
- **Fig. 3 (p. 10):** (a-g) Γ-Y-Γ maps, pristine and after six 60 s K dosing cycles; (h) K 3p spectra, a second peak visible in f and g; (i) photon-energy dependence with two vertical guide lines at k_y ≈ 0.47 and 0.80 Å⁻¹. The binding energy of the cut in (i) is not stated.
- **Fig. 4 (p. 10):** (a,b) critical dosing map and MDC peak positions with linear fits, points from E_F−E ≈ −0.17 to −1.75 eV; (c,d) LV and LH maps beyond critical dosing; (e) fitted peaks, electron-branch apex ≈ −1.12 eV, hole-branch apex ≈ −0.68 eV (± 0.05), points from 0 to ≈ −1.87 eV. No k_y tick labels on (a-e). (f) slab with K on both faces; (g,h) DFT before and after K; (i) monolayer DFT; (j) edge spectral function between −0.94 and −0.98 eV; (k-m) schematics.
- **Fig. S1 (p. 15):** photon-energy dependence along Γ-M, 66-120 eV.
- **Fig. S2 (p. 15):** layer-projected DFT, SGd termination, pristine.
- **Fig. S3 (p. 16):** monolayer DFT and Wannier charge centres, without and with K.
- **Fig. S4 (p. 16):** ARPES geometry sketch; M100 eigenvalues (±1) for slab and monolayer. In S4(b) the inverted region spans −0.90 to −1.11 eV (± 0.01).
- **Fig. S5 (p. 17):** (a) K added without relaxation: first-P-layer bands at Y at ≈ −0.56, −1.01, −1.29 eV (± 0.02); (b) relaxed then K removed.
- **Fig. S6 (p. 17):** DFT structures. First P layer before: bonds 2.279, 2.282, 2.256, 2.256 Å, angle 100.5°; after: 2.433, 2.292, 2.377, 2.377 Å, angle 98.0°. Second P layer: 100.6° to 100.5°. Top SGd layer bonds 2.80-2.88 Å to 2.91-2.96 Å. The drawn cells have the same size before and after.
- **Fig. S7 (p. 18):** MDCs before and at critical dosing; no momentum scale. Y-Y marker spacing after/before ≈ 0.955 ± 0.01, read from the dotted lines.
- **Fig. S8 (pp. 18-19):** same comparison at −1.55 eV with features near Γ as reference.
- **Fig. S9 (p. 19):** pristine, critical dosing, after annealing (different momentum window).
- **Fig. S10 (p. 19):** Fermi surface at critical dosing.
- **Fig. S11 (p. 20):** DFT for the other two terminations.
- There are no tables and no numbered equations.

## 4. Methods

As stated (pp. 13-15):
- Crystals: chemical vapour transport, TeCl4 agent, 1075 to 975 °C, three weeks. Structure by single-crystal XRD.
- ARPES: SIS ULTRA (SLS), ALS 10.0.1, Diamond I05; cleaved below 5 × 10⁻¹¹ torr; resolution better than 30 meV and 0.2°; mostly 81 eV; 20 K (SLS, Diamond) or 90 K (ALS); E_F from Au.
- K dosing: SAES dispenser, 60 s per cycle at 6.1 A. Removal: about 100 °C for 30 min.
- DFT: VASP, PAW, PBE, 300 eV cutoff; force thresholds 10⁻³ (bulk) and 10⁻² (slab) eV/Å; k grids 12×12×4 and 6×6×1; ~20 Å vacuum; Wannier90/WannierTools for Z2 and edge states; Irvsp for mirror eigenvalues.
- Sample lists: no sample identifiers or counts. The main text says the dosing was repeated "across many samples" and that one with a suppressed flat band was selected for Fig. 4.

Left unstated: whether spin-orbit coupling was included; treatment of Gd 4f states; any van der Waals or dipole correction; which beamline, sample and temperature gave each panel; the k_z inner potential; how MDC peaks were extracted and their uncertainties; whether maps were symmetrized; K coverage in the model versus experiment; chamber conditions during annealing; number of samples dosed.

## 5. Supplementary material

Supplied in the same PDF (methods text and Figs. S1-S11). Reference [34] promises "experimental details, GdPS structure based on single crystal X-ray diffraction, and detailed slab calculations"; no X-ray refinement table or structure file is in the PDF. Its "[link]" is a placeholder. No ancillary files on arXiv.

## 6. Data and code availability

No data or code availability statement.

## 7. Headline claims

1. A structurally driven, reversible topological phase transition is induced in GdPS by in situ K dosing (title, abstract). Tier 3.
2. The transition takes place in the sub-surface (first) P layer (abstract, p. 2). Tier 2.
3. Pristine GdPS has a large gap at Y (0.74 eV) (abstract, p. 3). Tier 1.
4. K dosing closes the gap into a gapless Dirac crossing with ~2 eV dispersion (abstract, p. 4). Tier 2.
5. Beyond critical dosing the bands are inverted (p. 5). Tier 2.
6. The inverted phase is a 2D topological insulator, from theory (abstract). Tier 3.
7. The structural distortion, not electron doping, drives the transition (abstract, p. 6, conclusion). Tier 3.

## 8. Open questions

- Q-1 (p. 17): Is spin-orbit coupling included in the calculations that give Z2, the ~meV gap and edge states (p. 14)?
- Q-2 (p. 16): Are mirror eigenvalues of ±1 compatible with a spin-orbit calculation?
- Q-3 (p. 10): Where in Fig. 4(j) is a gap between the bulk valence and conduction continua?
- Q-4 (pp. 6, 18): Can a change of in-plane periodicity of one buried layer be consistent with a DFT cell that keeps the same period (Fig. S6)?
- Q-5 (pp. 18-19): Is the Fig. S8 control sensitive enough to detect a momentum-scale change of the size seen at Y?
- Q-6 (pp. 4, 10): Were the maps in Fig. 3 mirror-symmetrized?
- Q-7 (pp. 1, 7): Which data show a dispersion of 2 eV or more than 2 eV?
- Q-8 (pp. 3, 7): Why is the pristine gap "0.74 eV", "~0.7 eV", "~1 eV" and "~ eV"?
- Q-9 (p. 10): Does the absence of photon-energy dispersion separate surface states from quasi-2D bulk states?
- Q-10 (p. 14): Is the LH polarization within the mirror plane as drawn in Fig. S4(a)?
- Q-11 (p. 20): Fig. S11 panel labels say "GdS termination" while the caption says "SGd termination"; which is shown?
- Q-12 (p. 17): Why is the unrelaxed P-P angle 100.8° in Fig. S5(a) and 100.5° in Fig. S6?
- Q-13 (p. 3): What data show a tetragonal to orthorhombic transition?
- Q-14 (p. 6): Was reversibility tested beyond the critical dosing, and more than once?

No text addressed to a reviewer or AI system was found.
