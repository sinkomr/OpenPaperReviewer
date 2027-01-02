# Phase 0: Extraction

## 1. Bibliographic header
- Title: Signatures of symmetry-stabilized Dirac fermions in correlated oxide CaNbO3 thin films
- Authors: Yunkyu Park, Seoung-Hun Kang, Jeongkeun Song, Minsik Kong, Seohee Kim, Shan Lin, Eun Sang Choi, Km Rubi, Hua Zhou, Sangmoon Yoon, Hu Miao, Satoshi Okamoto, Jong Mok Ok, Ho Nyung Lee
- Server: arXiv:2610.19276v1 [cond-mat.str-el], 13 Oct 2026. The listing links a published version, doi:10.1016/j.mtphys.2026.102259 (Materials Today Physics 68, 102259). Publicly available: yes.
- Version reviewed: v1 (29 pages).
- Notices: none found on the arXiv abstract page or the Crossref record (no `update-to`/`updated-by`). The publisher's article page could not be opened (HTTP 403), so it was not inspected.

## 2. Abstract (verbatim)
"Symmetry-protected electronic states in correlated oxides offer a route to combining topology, lattice tunability, and many-body interactions, but creating such topological electronic states in complex oxides remains challenging. Here, we show that oxygen octahedral rotations provide a symmetry-control parameter for stabilizing Dirac-related electronic states in epitaxial CaNbO3 films. By comparing compressively strained tetragonal films and relaxed orthorhombic films, we demonstrate that distinct octahedral rotation patterns preserve nonsymmorphic symmetry and lead to distinct transport signatures consistent with Dirac-like electronic states. The films exhibit metallic transport with high mobility up to μ ≈ 138,000 cm2·V-1·s-1, multichannel conduction, and Shubnikov–de Haas oscillations from small high-mobility Fermi pockets. Landau-fan diagram analysis indicates finite Berry-phase contributions, while first-principles calculations reveal a strain-driven evolution from nodal-line band crossings in the orthorhombic phase to Dirac-electron band features in the tetragonal phase. These results establish oxygen octahedral symmetry as a design knob for engineering topological electronic states in correlated perovskite oxides."

## 3. Figures, tables, equations
- Fig. 1 (p. 25-26): schematics of nonsymmorphic symmetry; rotation patterns; red boxes only on a0a0c- and a+b-b- (1c), while the caption also names a0b+b- as preserving it.
- Fig. 2a-b (p. 27): RHEED, HAADF-STEM; XRD 2θ = 18-28°, 001 film peaks near 22.4° (40 nm) and about 21.8° (4 nm).
- Fig. 2c (p. 27): ρ(T). At 2.2 K, ST 0.019 ± 0.002 and RO 0.0127 ± 0.001 µΩ·cm; at 45 K, ST ≈ 1.05, RO ≈ 0.22; at 300 K, ST ≈ 150, RO ≈ 33 (log axis, ±10-15%). Inset: power law n = 2.08; inset curve is ≈ 0.4 µΩ·cm at 45 K.
- Fig. 2d (p. 27): two-carrier fits. At 2 K (±15%): ST electrons n ≈ 1.75e21 cm-3, µ ≈ 1.4e5; ST holes n ≈ 3.6e20, µ ≈ 1.2e4; RO channel 1 n ≈ 4.6e21, µ ≈ 2.3e4; RO channel 2 n ≈ 3.0e21, µ ≈ 4.3e4 cm2/Vs. Text (p. 6): ST n ≈ 2.6e21, µ 138,000; RO n ≈ 4.2e21, µ ≈ 22,800.
- Fig. 3a-b (p. 28): ρxx(B) to 30 T at 400 mK, θ measured from the in-plane a axis (3a inset sketch), θ = 0, 15, 30, 60, 90°. Zero-field values: ST ≈ 0.016-0.02, RO ≈ 0.05 µΩ·cm.
- Fig. 3c-d (p. 28), labelled B ∥ c: Δρxx with LK fits; -d2ρ/dB2. Minima of -d2ρ/dB2 (digitized, ±0.005 T-1): ST 1/B = 0.229, 0.476, 0.676 (N = 2, 3, 4); no minimum at the N = 5 label (trace ends at 0.95 still falling). RO 1/B = 0.109, 0.195, 0.278, 0.366 (N = 2-5).
- Fig. 4a-b (p. 29): PBE+SOC bands. 4c-d: Fermi surfaces and kz = 0 cuts at the nominal Fermi level.
- Eq. (1), (2) (p. 14): two-carrier ρxy and zero-field ρxx.
- Frequencies (p. 7): ST 4.41 T, SF ≈ 4.21e-4 Å-2, n ≈ 5.29e16; RO 11.53 T, 1.10e-3 Å-2, n ≈ 2.20e17 cm-3. No uncertainties.
- Masses and Dingle temperatures (p. 8): ST m* ≈ 0.70 m0, TD ≈ 3.0 ± 0.3 K, µq ≈ 1.0e3; RO 0.76 m0, 1.95 ± 0.15 K, 1.4e3 cm2/Vs (printed as "τq" in K).
- Fan intercepts (p. 8): 0.28 (ST), 0.57 (RO).
- DFT (p. 9): ST pocket 4.37 T after a +220 meV shift; RO smallest orbit 10.2 T.

## 4. Methods
- Samples: PLD CaNbO3 on TiO2-terminated SrTiO3(001), BHF etched, annealed ~1100 °C; 650 °C, P(O2) 4e-6 Torr, 0.5 J/cm2, 5 Hz, cooled at 30 °C/min (p. 13). Two films carry all data: 4 nm ("ST") and 40 nm ("RO"). Abstract, conclusion: "strained tetragonal" and "relaxed orthorhombic films"; p. 13: "reproducible results were obtained across multiple samples" (not shown).
- Transport: 9 T PPMS; 30 T Bitter magnet with He-3; van der Pauw, 5×5 mm2, In corner contacts (p. 13-14).
- Analysis: two-carrier model; LK fits; fan diagram from minima of -d2ρ/dB2; Onsager relation.
- DFT: VASP PAW-PBE, SOC, 500 eV, 22×22×26 k mesh, Fermi smearing 0.1 eV (p. 14-15).
- Not stated: substrate thickness; any substrate-only or post-anneal control; cooling atmosphere; background-subtraction procedure; fit ranges; how uncertainties were obtained; which film the ρ(T) power law is fitted to; which angle the Fig. 3c-d data come from; lattice parameters and the origin of the DFT structures; whether the shifted chemical potential was applied to the RO case.

## 5. Supplementary material
Referred to: Figs. S1 (structure), S2 (Hall), S3 (mobility comparison), S4 (mass fits), S5 (fan diagrams), and "Fig.S*" (placeholder, p. 7). None supplied. The arXiv listing offers no ancillary files; the publisher page returned HTTP 403, so its supplement was not obtained.

## 6. Data and code availability
"available from the corresponding authors upon reasonable request" (printed twice, p. 16-17).

## 7. Headline claims
1. Octahedral rotations stabilize Dirac-related states in CaNbO3 films (abstract; tier 3).
2. Distinct rotation patterns preserve nonsymmorphic symmetry and give transport signatures consistent with Dirac-like states (abstract; tier 3).
3. Mobility up to 138,000 cm2/Vs in the films (abstract; tier 3).
4. SdH oscillations from small high-mobility pockets of the films (abstract; tier 2).
5. Fan analysis indicates finite Berry phase (abstract; tier 2).
6. DFT: strain-driven change from nodal-line to Dirac features (abstract; tier 2).
7. The low-frequency oscillations arise from symmetry-derived pockets (Results, p. 10; tier 3).
8. Octahedral symmetry is a design knob for topological states (abstract; tier 3).

## 8. Open questions
- Q-1 (p. 5-7): Is conduction in the SrTiO3 substrate excluded for growth at 4e-6 Torr?
- Q-2 (p. 8, Fig. 3c-d): Do the plotted minima give the intercepts 0.28 and 0.57?
- Q-3 (Fig. 3c): How can N = 4 and 5 structure appear near 1.5 T with TD = 3 K and m* = 0.70 m0?
- Q-4 (p. 8): How is m* = 0.70 m0 obtained for ST without temperature dependence?
- Q-5 (Figs. 2c, 3b): Why is the RO zero-field resistivity about 0.013 µΩ·cm in one figure and 0.05 in the other?
- Q-6 (Fig. 2c-d, p. 6): Do the fitted n and µ reproduce the measured resistivity and the quoted densities?
- Q-7 (p. 7): Can a pocket with kF ≈ 0.012 Å-1 exist and orbit in a 4 nm film?
- Q-8 (p. 9): What does a 220 meV chemical-potential shift mean physically?
- Q-9 (p. 14): Eq. (1) has no overall factor of B.
- Q-10 (p. 7): "Fig.S*" is a placeholder.
- Q-11 (p. 6): Which film and what value is the inset power law?
- Q-12 (p. 8): Do refs. [39-47] concern effective masses of correlated oxides?
No text addressed to a reviewer or AI system was found.
