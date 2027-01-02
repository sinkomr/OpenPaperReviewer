# Phase 0: Extraction

## 1. Bibliographic header
- Title: Orbital Selective Dirac-like States in EuAgAs Revealed by Polarization Dependent ARPES and DFT
- Authors (as printed): Mohit Mudgal, Suman Nandi, Mohamed El Gazzah, Masashi Arita, Shin-ichiro Ideta, Nirmal J. Ghimire, Kenya Shimada, Anup Pradhan Sakhya
- Server and identifier: arXiv:2605.23836v1 [cond-mat.mes-hall], submitted 22 May 2026. Publicly available.
- Notices: none on the abstract page https://arxiv.org/abs/2605.23836v1 (no withdrawal, no ancillary files).
- Scope check for batch run-2027-01tm: the paper reports new ARPES, susceptibility and heat-capacity measurements, so it is in scope.

## 2. Abstract (verbatim)
> Magnetic topological semimetals provide a promising platform for emergent quantum phenomena driven by the interplay between magnetism and relativistic fermions, including anomalous transport effects and tunable topological phases. Here, we investigate the electronic structure and orbital character of EuAgAs, a magnetic topological Dirac semimetal candidate, using density functional theory (DFT) and polarization dependent angle resolved photoemission spectroscopy (ARPES). Fermi surface mapping and constant energy contours measured at 9 eV reveal ring like features that systematically expand with increasing binding energy, consistent with nearly linear low energy Dirac like dispersion. ARPES measurements at different photon energies hint at the presence of a van Hove singularity predicted by DFT calculations. Furthermore, this indicates that the photoemission matrix elements are highly sensitive to the excitation energy, allowing different photon energies to selectively probe distinct orbital characters. Polarization dependent ARPES measurements performed in s- and p-polarized geometries exhibit pronounced variations in spectral intensity, indicating symmetry selective orbital contributions to electronic states. These matrix element driven intensity modulations are well reproduced by DFT calculations. Furthermore, the observed Dirac like states remain nearly unchanged over the temperature range from 9 K to 30 K, suggesting that the magnetic ordering has minimal influence on the electronic structure. Our combined experimental and theoretical results provide detailed insight into the orbital selective electronic structure of EuAgAs and its implications for magnetic topological quantum states.

The arXiv listing abstract is the same.

## 3. Figures, tables, equations
No tables and no numbered equations.

- **Fig. 1 (p. 2).** (a) ↑↑↓↓ magnetic structure, moments in plane. (b) DFT bands, NM (red) and AFM unfolded (blue); dashed line = shifted E_F at −0.5 eV. Zoom of Γ–A (NM): Dirac point (DP) at E ≈ 0.00 ± 0.02 eV on the unshifted scale, i.e. about 0.5 eV above the shifted E_F. (c) BZ and calculated 3D Fermi surface: closed ellipsoid-like pockets around Γ that end before A. (d) χ(T), H = 0.1 T ∥ ab: maximum at ≈12 K, minimum at ≈10 K, ZFC/FC split below ≈9 K. (e) C(T): peak at ≈11–12 K.
- **Fig. 2 (p. 3).** Left: ARPES CECs at 0, −0.1, −0.2, −0.3 eV (9 eV, p-pol, 9 K). Right: DFT surface-projected CECs. Rings grow with binding energy.
- **Fig. 3 (p. 4).** (a) ARPES cuts and FS maps at 9, 21, 32 eV; an arrow drawn from the 32 eV block to the 9 eV block. (b) DFT bands K–Γ–M at k_z = 0, 0.08, 0.15 Å⁻¹ (band top at Γ near −0.5 eV, rising by ≈0.1 eV) and surface spectral function. (c) DFT E(k_x,k_z), E(k_y,k_z) with a saddle at Γ near −0.5 eV labelled VHS.
- **Fig. 4 (p. 5).** 9 eV, p-pol. (a,b) FS at 9 and 30 K. (c,d) K–Γ–K cuts. (e,f) MDCs at 0 and −0.1 eV: peaks at k_x ≈ ±0.095 Å⁻¹ (E_F) and ±0.10 Å⁻¹ (−0.1 eV), read ±0.005 Å⁻¹.
- **Fig. 5 (p. 6).** (a) Top: FS at 9 eV, p- and s-pol. Read from the panel at full embedded resolution: inner ring radius ≈0.10 ± 0.01 Å⁻¹, outer ≈0.20 ± 0.02 Å⁻¹. p-pol: inner ring strong at ±k_x (left/right), outer ring strong at ±k_y (top/bottom). s-pol: inner strong at ±k_y, outer at ±k_x. Bottom: DFT FS radii ≈0.057 and ≈0.177 Å⁻¹ (±0.004) coloured by As-p_x / As-p_y weight, Min–Max scale without numbers. (b) 21 eV s-pol 3D map, two Γ–M cuts at 120°. (c) DFT M–Γ–M bands with Eu-d_xy weight; no experimental data in the panel.

## 4. Methods
- Magnetometry: MPMS3 VSM, 1.8–400 K (p. 2). Heat capacity: PPMS (p. 2).
- ARPES: HiSOR BL-9A, linear s and p polarization, 9–32 eV, cleaved in situ below 4×10⁻⁹ Pa, 9–30 K, ASTRAIOS 190, resolution better than 8 meV and 0.3° (p. 2–3).
- DFT: VASP, PAW, PBE, SOC; 350 eV cutoff, 13×13×9 for NM with 4f in core; Wannier90 basis Eu-d, Ag-d, As-p; WannierTools surface Green's function; AFM with DFT+U (U = 8 eV), 1×1×2 cell, 500 eV, 13×13×5, unfolded (p. 3). Chemical potential shifted down by ≈0.5 eV (p. 3).
- Samples: "Single crystals of EuAgAs" (p. 2); the abstract, results and conclusion name only "EuAgAs". Number of crystals not stated.
- Not stated: crystal growth and characterization, number of cleaves/samples, work function and inner potential (k_z values), incidence angle, acquisition order of temperatures, MDC fitting (none reported), lattice constants used.

## 5. Supplementary material
Cited as [38] "URL will be inserted by publisher": polarization geometry, more temperature-dependent FS, band dispersions, DFT FS at different k_z, orbital contributions by element, higher-order vHS discussion. **Not supplied**: none in the arXiv listing or source. Run is automated, so it could not be requested.

## 6. Data and code availability
No statement.

## 7. Headline claims (tier)
1. Nearly linear Dirac-like states near E_F (title, abstract, Sec. III.B) — tier 2.
2. Orbital-selective intensity under s/p polarization (abstract, III.E) — tier 2.
3. DFT reproduces the matrix-element modulations (abstract) — tier 2.
4. As-p_x / As-p_y assignment (III.E) — tier 2.
5. vHS hinted by photon-energy dependence (abstract) — tier 2.
6. Higher-order vHS (III.C, conclusion) — tier 3.
7. Photon energy selects orbital character (abstract) — tier 2.
8. States unchanged 9–30 K (abstract, III.D) — tier 2.
9. Magnetic order has minimal influence on electronic structure (abstract, conclusion) — tier 2.
10. EuAgAs as a platform / insight (abstract, conclusion) — tier 1.

## 8. Open questions
- Q-1 (p. 2–3): Where does the DP sit relative to the measured E_F after the 0.5 eV shift?
- Q-2 (p. 6): Does the text's description of which ring segments are strong under p and s match Fig. 5a?
- Q-3 (p. 6): Do the DFT Fermi-surface radii match the measured ones?
- Q-4 (p. 3): Is the DP protected in an AFM state with in-plane moments, which breaks C3?
- Q-5 (p. 4–5): Which k_z does each photon energy sample, and what inner potential is assumed?
- Q-6 (p. 4–5): The 21 eV data are s-pol and the 9 and 32 eV data p-pol; can a dispersion shift be read across them?
- Q-7 (p. 5): What makes the vHS "higher order"? Where is the quantitative test?
- Q-8 (p. 5): Is "relatively small k_z dependence" consistent with the closed 3D pockets of Fig. 1c?
- Q-9 (p. 6–7): As-p (III.D, III.E), Eu-d_yz (21 eV) and Eu-d_xy (Fig. 5c): how are these consistent?
- Q-10 (p. 2): Fig. 1d shows a second feature near 9–10 K; what is the magnetic state at 9 K?
- Q-11 (p. 1, 7): Ref. [42] is summarised as a magnetic-structure paper; does it also report ARPES on EuAgAs?
- Q-12 (refs): Do titles of refs [19], [20] match the records (EuCd2P2)?
- Q-13 (p. 5): Does ref. [39] predict anything about EuAgAs?
- Q-14 (p. 2): No crystal growth or characterization is described.

No text addressed to a reviewer or AI system was found.
