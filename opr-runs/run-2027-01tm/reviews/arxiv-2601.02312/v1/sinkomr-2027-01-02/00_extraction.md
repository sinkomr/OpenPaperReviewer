# Phase 0: Extraction

## 1. Bibliographic header
- Title: Electronic correlations and topology in Kondo insulator PuB6
- Authors as printed: K. Gofryk, S. Zhou, N. Poudel, N. Dice, D. Murray, T. Pavlov, C. Marianetti
- Identifier: arXiv:2601.02312v1 [cond-mat.str-el], submitted 5 January 2026; dated 6 January 2026 in the PDF. Publicly available.
- Listing page (https://arxiv.org/abs/2601.02312v1): journal reference Phys. Rev. Research 8, L012002 (2026), doi:10.1103/hwpn-gll9. The version reviewed here is the arXiv v1; the published version was not opened. No correction, expression of concern or retraction notice was seen on the arXiv page or in the Crossref record of the DOI (no update fields).

## 2. Abstract (verbatim)
"Utilizing a combination of dynamical mean field theory and density functional theory (DMFT/DFT), it has been theoretically proposed that PuB6 is a strongly correlated topological insulator characterized by nontrivial Z2 topological invariants and metallic surface states (X. Deng et al., Phys. Rev. Lett. 111, 176404 (2013)). Here, we demonstrate through low-temperature magneto-transport measurements and first-principles calculations that PuB6 exhibits characteristics of a topological Kondo insulating state. These features include a transition in electrical resistivity from high-temperature, thermally activated behavior with a narrow gap at the Fermi level (∆ρ ∼ 20 meV) to a distinctive low-temperature plateau, as well as a surface-to-volume dependence of electrical resistivity at low temperatures. The topological nature of PuB6 is further supported by the theoretical calculations, which show that GGA+U is capable of capturing electronic, topological, and lattice properties of PuB6 with much lower computational cost than DMFT."

The listing abstract differs only in markup.

## 3. Figures, tables, equations
- Fig. 1 (p. 2): SEM micrographs of the arc-melted button (a, b); spot diffraction patterns (c, d) labelled PuB6 cubic and PuB4 tetragonal. Caption says selected area diffraction; text says EBSD and other SEM methods.
- Fig. 2a (p. 3): rho(T) of S1 (3.4 x 6.7 x 31 um3) and S2 (0.5 x 1 x 20 um3), 2 to ~300 K, log T; red dashed two-channel fits. Read from the panel rendered at 500 dpi (about +/-0.0002 ohm cm):

| T (K) | 2 | 10 | 15 | 20 | 25 | 30 | 35 | 40 | 50 | 60 |
|---|---|---|---|---|---|---|---|---|---|---|
| S1 rho (ohm cm) | 0.0162 | 0.0161 | 0.0158 | 0.0153 | 0.0144 | 0.0132 | 0.0115 | 0.0096 | 0.0060 | 0.0035 |
| S2 rho (ohm cm) | 0.0029 | 0.0028 | 0.0027 | 0.0026 | 0.0025 | 0.0024 | 0.0022 | 0.0020 | 0.0016 | 0.0013 |

- Fig. 2b (p. 3): transverse MR at 2 K, -9 to +9 T; at 9 T S1 ≈ 0.89 ± 0.02 %, S2 ≈ 1.61 ± 0.02 %; lines MR ~ H^1.3 and H^1.4.
- Unnumbered equation (p. 3): sigma_tot(T) = sigma_s + sigma_b exp(-Delta_rho / kB T). Fit values: Delta_rho = 20 and 18 meV; sigma_s = 62.1 and 405.4 "ohm m^-1"; sigma_b = 13.9e-3 and 11.9e-3 "ohm m^-1".
- Fig. 3 (p. 4): bands and DOS (total and Pu 5f): (a) GGA, no SOC, metallic; (b) GGA+SOC, U = 0; (c) GGA+U+SOC, U = 4.5 eV. Read from the vector figure in the arXiv source: indirect gap ≈ 61 meV in (b) and ≈ 97 meV in (c); in (c) occupied f-derived bands lie about 0.3 to 0.7 eV below E_F apart from the top at X (≈ -0.03 eV).
- Fig. 4 (p. 4): phonon dispersion and DOS, GGA+U+SOC, U = 4.5 eV, 2x2x2 supercell; no imaginary modes; flat branches below ~9 meV; lowest optical at Gamma ≈ 17 meV.

## 4. Methods
- Samples: arc-melted polycrystalline button, mixture of PuB6 and PuB4 (pp. 2). Lattice parameters: PuB6 a = 4.129(3) A; PuB4 a = b = 7.313(8) A, c = 4.098(9) A (p. 2).
- Transport samples: "single-crystal lamellas of PuB6, measured for crystals with different geometries" (p. 2); two, S1 and S2, with S/V = 0.9 and 6 um^-1 (p. 3). Abstract and conclusions give no sample list.
- PFIB (FEI Helios plasma FIB) extraction onto sapphire chip; photolithographic contacts; ion-assisted CVD Pt; four-point method; Quantum Design DynaCool-9; current along <100>.
- DFT: VASP, PAW, PBE, 600 eV cutoff, 14x14x14 mesh, 1e-6 eV, Dudarev DFT+U on Pu 5f, SOC, no symmetry, occupation-matrix control, non-magnetic (NM) order imposed although magnetic orderings are lower in energy and metallic; linear-response U = 3.74 eV; figures use U = 4.5 eV; tight-binding model for Z2 and (100) surface.
- Not stated: which diffraction method gave the lattice parameters and their calibration; FIB ion species, final beam energy and any damaged-layer removal or measurement; contact separations used for rho; dimension uncertainties; excitation current and frequency; field orientation relative to the crystal faces; MR symmetrisation; fit range, weighting and parameter uncertainties; number of lamellae made; time since synthesis (self-irradiation).

## 5. Supplementary material
Referred to as "[URL]" in refs [33], [51], [67]: Sections I and II (ground-state search and magnetic ordering), III to V (U dependence, tight-binding model and surface bands, linear response), VI (synthesis, characterisation, contacts). None supplied. arXiv source for v1 holds only the main text and four figure files (no ancillary files). The publisher's supplemental page (journals.aps.org) returned HTTP 403 to an automated request. The user could not be asked for it.

## 6. Data and code availability
"All data generated in this study are available from the authors upon request."

## 7. Headline claims
1. PuB6 exhibits characteristics of a topological Kondo insulating state (abstract, summary). Tier 3.
2. Transition from thermally activated behaviour to a low-temperature plateau (abstract). Tier 2.
3. Narrow gap at the Fermi level, Delta_rho ~ 20 meV (abstract, summary). Tier 2.
4. Resistivity depends on surface-to-volume ratio at low T (abstract, summary). Tier 2.
5. Plateau and geometry dependence support surface states (introduction). Tier 3.
6. Calculations further support the topological nature (abstract, summary). Tier 2.
7. GGA+U captures electronic, topological and lattice properties (abstract, summary). Tier 2.
8. PuB6 is a compelling candidate, supporting the prediction of insulating bulk with metallic surface states (introduction). Tier 2.

## 8. Open questions
- Q-1 Do the printed units and magnitude of sigma_b and sigma_s reproduce the dashed curves? (p. 3)
- Q-2 How well does the two-channel form follow the data between 2 and 70 K? (Fig. 2a)
- Q-3 Is Delta_rho, defined with exp(-Delta/kBT), a gap or half a gap? (p. 3)
- Q-4 Does sigma_s scale with S/V? (p. 3)
- Q-5 What excludes a FIB-damaged conducting skin? (p. 2)
- Q-6 Do bulk carriers contribute at 2 K, as the MR explanation needs? (pp. 3-4)
- Q-7 Where does Delta_DFT ~ 100-120 meV come from? (p. 3)
- Q-8 Are the PuB4 lattice parameters close to literature values? (p. 2)
- Q-9 Does Fig. 3c agree with the LDA+DMFT spectrum of Ref. [31]? (p. 4)
- Q-10 Is the NM DFT+U state, not the ground state, an adequate basis? (p. 2)
- Q-11 Diffraction method: selected area diffraction (caption) or EBSD (text)? (p. 2)
- Q-12 Supplementary links are placeholders "[URL]". (refs 33, 51, 67)
No text addressed to a reviewer or AI system was seen.
