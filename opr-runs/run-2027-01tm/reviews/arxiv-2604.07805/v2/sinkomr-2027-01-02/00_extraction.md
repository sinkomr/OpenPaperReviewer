# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Type-I and Type-II Saddle Points and a Topological Flat Band in a Bi-Pyrochlore Superconductor CsBi2
- **Authors (as printed):** Yusei Morita, Yongkai Li, Yu-Hao Wei, Kosuke Nakayama, Zhiwei Wang, Hua-Yu Li, Takemi Kato, Seigo Souma, Kiyohisa Tanaka, Kenichi Ozawa, Jia-Xin Yin, Takashi Takahashi, Min-Quan Kuang, Yugui Yao, Takafumi Sato
- **Server / identifier:** arXiv:2604.07805v2 [cond-mat.mes-hall], 14 April 2026 (v1: 9 April 2026). Publicly available. PDF dated "April 15, 2026".
- **Landing page:** https://arxiv.org/abs/2604.07805v2. Checked 2027-01-02: no withdrawal, correction or retraction notice; no journal reference shown; licence CC BY 4.0. A web search found no published version.
- The listing abstract matches the PDF abstract.
- The paper reports new ARPES measurements, so it is in scope for this batch.

## 2. Abstract (verbatim)

"The divergence of the electron density of states (DOS) plays an important role in enhancing many-body interactions and inducing various quantum phases in low-dimensional systems. However, such unique electronic structures remain experimentally elusive in three-dimensional (3D) systems, particularly those with strong spin-orbit coupling (SOC). Using angle-resolved photoemission spectroscopy and first-principles calculations for a Laves-phase superconductor CsBi2, which features a Bi-pyrochlore 3D network with strong SOC, we identify two characteristic electronic structures with a large DOS. One is a dispersionless topological flat band with p-orbital character, locally formed around the U-K line, which enhances DOS near the Fermi level. The other involves type-I and type-II saddle points connected by a flat band, which cooperatively produce an enhancement in the DOS. Our findings suggest a novel mechanism for achieving a DOS enhancement and lay a foundation for exploring exotic phenomena driven by the interplay of multiple singularities with a large DOS, nontrivial topology, and strong SOC in 3D pyrochlores."

## 3. Figures and tables

Page numbers are PDF pages.

- **Fig. 1 (p. 15).** (a) structure; (b) BZ; (c),(d) s-orbital tight-binding bands and DOS without and with SOC (from ref. [62]); (e) DFT bands with SOC; (f) orbital-resolved DOS; (g) DFT bands along Γ-W-U.
  - (c),(d): filled dots at L and W, open dots at U and K; the caption does not define open dots.
  - (e), read from the 600 dpi render of the source figure (about ±0.03 eV): along U-K eight occupied Kramers-doubled bands near E_B = 0.12 (band 16), 0.42-0.65, 1.05-1.25, 1.6, 1.75-1.95, 2.3-2.5, 2.95 and 3.35 eV. Band 4 at L 3.01, at W 3.02 eV. Contacts drawn at Γ (orange, E_B 3.32: two curves to L are bands 4 and 6; E_B 2.05: bands 10 and 12) and at X (red, E_B 3.40, 1.68, 1.05, 0.51, 0.17).
  - (f): Bi-p is the largest projected channel; small hump in total DOS 0.1-0.2 eV below E_F.
- **Table I (p. 16).** Parities at Γ, 3X, L, 3F for bands 2-16; "Product of parity"; Z2 (ν0; ν1ν2ν3). Rows: 2 (0;111), 4 (1;000), 6 (1;111), 8 (0;000), 10 (0;111), 12 (1;000), 14 (1;111), 16 (1;000). The product columns equal the running product of the parity columns over all bands up to that row.
- **Fig. 2 (p. 17).** (a),(b) ARPES maps at E_F and 0.3 eV, 21 eV photons, k_z ~ π/3; (c) cut 1 with DFT; (d) calculated Fermi surface; (e) BZ schematic; (f) cut 2 (U-K, k_z = π/6, 120 eV) with EDC peak positions; (g) DFT along U-K with peak positions; (h) integrated EDC of (f).
  - (f): five rows of orange circles at E_B ≈ 0.38, 0.92, 1.45, 1.83, 2.47 eV (±0.03). No circles above 0.3 eV.
  - (g): six rows: ≈ 0.07, 0.38, 0.91, 1.45, 1.85, 2.45 eV.
  - (h): Fermi edge, a knee near 0.07 eV, nearly level to ≈0.2 eV, broad maximum at 0.43 ± 0.05 eV. No local maximum between E_F and that one.
- **Fig. 3 (p. 18).** (a),(b) schematic; (c)-(g) ARPES, DFT and fitted EDCs for ~Γ-L, L-K/U, ~Γ-W, W-U, L-W; (h) integrated EDC of (g1); (i) total DOS.
  - EDC peak positions (±0.02 eV reading): c3 3.37 (~Γ) to 3.22 (L); d3 3.13 (K) to 3.22 (L); e3 3.36 (~Γ) to 3.17 (W); f3 3.10 (U) to 3.17 (W); g3 3.24 (L) to 3.20 (W). Fitted peaks have full widths of very roughly 0.5 eV (read from the fit curves).
  - Calculated band 4 in (c2)-(g2): L ≈ 3.22, W ≈ 3.18 eV, about 0.2 eV deeper than in Fig. 1(e).
  - (h): maxima near 0.5, 0.85, 1.5 and 3.2 eV; (i): the same DOS curve as Fig. 1(f), spike near 3.0 eV.

Numbered equations: none.

## 4. Methods

Stated in the main text:
- Material: CsBi2, C15 Laves phase, Fd-3m (No. 227); Tc ~ 4 K (p. 4). No sample identifiers or number of crystals.
- Tight binding: s orbitals on 16c sites, MagneticTB package (p. 4).
- DFT with SOC (details in SM §1).
- ARPES: 21 eV (Fig. 2a-c), 120 eV (Fig. 2f); k_z assignment from normal-emission data (SM §7). Acknowledgments name UVSOR and KEK Photon Factory.
- Sample lists: abstract, results and conclusion name one compound, CsBi2, with no list of crystals.

Left unstated in the main text: cleavage surface and temperature; energy and momentum resolution; photon energies and polarization for Fig. 3; how the L-point k_z was reached; DFT functional, k-mesh, and any energy shift applied to calculated bands; EDC fitting model and uncertainties; how Fig. 2(f) was processed (the colour panel is not labelled as raw, normalized or differentiated); number of cleaves.

## 5. Supplementary material

None supplied. The arXiv source holds only the main .tex and three figure files; no ancillary files; no published version found. Missing items referred to: SM §1 (methods), §2 (3D saddle points), §3 (band topology), §4 (saddle points), §5 (topological flat bands), §6 (SOC comparison), §7 (k_z), §8 (X Dirac point), §9 (peak fitting), §10 (1.0 eV flattening), §11 (superconductivity), §13 (near-E_F view), §14 (U point). Headline claims depend in part on §2, §4, §5, §9. The run cannot ask, so the review continues.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. A DFT band flat along U-K near E_F enhances the DOS near E_F (abstract; p. 6). Tier 2.
2. Type-I (L) and type-II (W) saddle points coexist in the bands of CsBi2 (abstract; p. 5). Tier 2.
3. The flattened bands are topological flat bands (title; abstract; p. 5; conclusion). Tier 2.
4. ARPES identifies the near-E_F flat band (p. 6; conclusion (i)). Tier 2.
5. The flat bands have p-orbital character (abstract; p. 7). Tier 1.
6. ARPES confirms a type-I saddle point at L (p. 7). Tier 2.
7. ARPES supports a type-II saddle point at W (p. 7). Tier 2.
8. The two saddle points are connected by a quasi-flat band (abstract; p. 7). Tier 2.
9. Saddle points and flat band cooperatively enhance the DOS (abstract; p. 7). Tier 2.
10. This is a novel mechanism of DOS enhancement (abstract; p. 7). Tier 2.

## 8. Open questions

- Q-1: Why do the peak markers near 0.07 eV appear in Fig. 2(g) but not in Fig. 2(f)? (p. 17)
- Q-2: Where is the near-E_F peak of Fig. 2(h)? (p. 6, 17)
- Q-3: Are the Table I invariants those of single bands or of all bands up to that index, and does a gap exist above each? (p. 16)
- Q-4: Are U and K stationary points? (p. 4-5)
- Q-5: Can a three-dimensional critical point give a logarithmic DOS spike? (p. 5)
- Q-6: Why do the calculated bands of Fig. 3 differ by about 0.2 eV from Fig. 1(e)? (p. 15, 18)
- Q-7: What are the energy resolution and the uncertainties on the 0.07-0.2 eV dispersions of Fig. 3? (p. 7)
- Q-8: Fig. 2(c) is cited for p-orbital character; where is the orbital information? (p. 7)
- Q-9: Is reference [29] a duplicate of [28]? (p. 11)
- Q-10: Do the angle-integrated features invoked for 1.0 eV also explain the other flat features? (p. 6)
- No text addressed to a reviewer or AI system was found.
