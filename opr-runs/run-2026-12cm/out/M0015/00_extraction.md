# Phase 0: Extraction

Scope check: the paper reports new ARPES measurements (Fig. 2a, b, d) alongside calculations, so it is within the batch's scope.

## 1. Bibliographic header

- Title: Electrostatic magic for flat-band regeneration in rhombohedral graphene
- Authors: Hao Zhong, Shixiang Lin, Anqi He, Peihang Li, Xingzhe Wang, Shuming Yu, Dingkun Qin, Nan Xu
- Venue: arXiv preprint (cond-mat.mes-hall), arXiv:2612.40179v1, submitted 24 December 2026; 13 pages including 6 pages of Supplemental Material
- Publicly available: yes. Notices on the arXiv abstract page (opened this run): none. No ancillary files.

## 2. Abstract (verbatim; the arXiv listing matches)

"Flat electronic bands can originate from lattice geometry, moiré reconstruction or electronic interactions. Here we demonstrate a distinct route through electrostatic reconstruction in rhombohedral graphene. Combining angle-resolved photoemission spectroscopy with self-consistent full-band calculations, we find that one-sided electrostatic detuning increases the dispersion of the native surface flat band while generating a new low-dispersion band from interlayer-hybridized states. Electrostatic detuning reorganizes the orbital character and rebalances competing surface- and bulk-directed kinetic processes, suppressing the leading momentum dependence. The reconstructed band remains narrow over a finite momentum range, with enhanced band-centered spectral concentration and substantial momentum-dependent redistribution of its layer character. Increasing the graphene thickness generally extends the low-dispersion momentum range and reduces the characteristic energy excursion, reflecting the role of the extended interlayer kinetic network. Our findings establish electrostatic reconstruction as a route to flat-band engineering without modifying the underlying crystal lattice."

## 3. Figures, tables, equations

- Fig. 1 (p. 2): a–e schematics; f, g calculated spectra of pristine and magic 17-layer states, 13 directions, ±30 meV.
- Fig. 2a, b (p. 3): ARPES spectra and symmetrized curvature at six K-doping levels (first pristine). Densities of the panels are not labelled.
- Fig. 2c (p. 3): calculated spectra, six panels; densities not labelled. Valley-centre energies of the highlighted bands equal those of the open circles in 2d, in order.
- Fig. 2d (p. 3): valley-centre energies against "equivalent density" (10^13 cm^-2), read from a 600 dpi-equivalent crop; reading uncertainty ±0.05 in density, ±0.01 eV.
  - Experiment, (n; surface, d1+, d1-): (0.8; -0.25, --, -0.64), (2.1; -0.52, 0.00, -0.89), (4.45; -0.84, -0.19, -1.16), (6.0; -0.96, -0.24, -1.23), (8.1; -1.05, -0.27, -1.31)
  - Theory, (n; surface, d1+, d1-): (0.5; -0.03, 0.42, -0.37), (1.15; -0.28, 0.21, -0.57), (3.3; -0.63, 0.00, -0.84), (7.5; -0.98, -0.18, -1.13), (9.05; -1.07, -0.23, -1.22), (10.75; -1.18, -0.27, -1.31)
- Eq. (1) (p. 3): cumulative bandwidth W_global(Q). Eq. (2) (p. 7): Gauss-law potential update.
- Fig. 3 (p. 4): a W_global with two-regime fit, q_c ≈ 0.051 Å^-1, W_c ≈ 8.2 meV; b mean layer index (1.73 at q=0) and top-three-layer weight; c energy maps; d total and top-three-layer DOS.
- Fig. 4 (p. 5): a spectra N = 5, 7, 10, 16; b q_turn about 0.03 to 0.05 Å^-1; c E_turn about 22 meV (N=4) to about 1 meV; d S_term about 22 meV to below 1 meV.
- Fig. S1 (p. S5): spectra N = 4–17 at "independently selected" profiles; densities not given.
- Fig. S2 (p. S6): calculated spectra at n = 0.00, 0.74, 3.59, 4.73, 10.30, 12.83, 13.99, 14.34, 14.80 (10^13 cm^-2).
- Table S1: q_c, W_c for 611 and 1221 radial nodes (0.051317, 8.220; 0.051267, 8.094).

## 4. Methods

- Sample (p. 7): rhombohedral graphene on 4° off-axis 4H-SiC, method of Ref. [23]. Samples named anywhere: 17-layer only for ARPES; N = 4–17 in calculations.
- ARPES: He discharge lamp, 20 meV energy resolution, about 0.2° angular resolution; in situ K deposition, dose set by duration.
- Density: n_eq from matching the Fermi wavevector of the dominant surface-derived band to the self-consistent calculation.
- Model: SWMcC, γ0 = 3.000, γ1 = 0.390, γ2 = -0.020, γ3 = 0.315, γ4 = 0.044 eV, Δ' = 0.050 eV, a = 2.46 Å; Hartree self-consistency, d = 3.35 Å, ε⊥ = 2; radial cutoff 0.18 Å^-1, 26 radial and 9 angular nodes in a threefold sector, kT = 2 meV.
- Minimal model: γ0, γ1, U_l = -V α^(l-1), N = 17, V = 0.605 eV, α = 0.5.
- Unstated: photon energy of the He lamp line, temperature, spot size, how the 17-layer thickness of the measured sample was established, K_F values used, uncertainty of n_eq, how energies were extracted (EDC fits or curvature), curvature parameters, number of samples, the selection rule for the "primary magic region", the densities of the N = 4–17 states.

## 5. Supplementary material

Supplied in the same PDF (Notes 1–5, Figs. S1, S2, Table S1). Nothing referred to is missing.

## 6. Data and code availability

Data "within the article and its Supplementary Information"; raw data and code on request.

## 7. Headline claims

1. K doping increases the dispersion of the native surface flat band (abstract; p. 2), tier 2.
2. A new low-dispersion band appears near E_F (abstract; p. 2), tier 2.
3. Calculations reproduce the evolution and identify it as a reconstructed interlayer-hybridized state (p. 2–4), tier 2.
4. Cancellation of surface- and bulk-directed kinetic terms suppresses the leading dispersion (abstract; p. 2), tier 2.
5. The band is narrow over finite momentum, with enhanced band-centred DOS and layer redistribution (abstract; p. 3–4), tier 2.
6. Thickness extends the low-dispersion range (abstract; p. 4), tier 2.
7. Electrostatic reconstruction is a demonstrated, distinct route to flat bands (abstract; p. 6), tier 3.

## 8. Open questions

- Q-1: At what densities were the six calculated spectra of Fig. 2c and the open circles of Fig. 2d computed, given that Fig. S2 lists different densities for matching spectra? (p. 3, S6)
- Q-2: What are the densities of the six ARPES panels, and what K_F was read from each? (p. 3, 7)
- Q-3: Is the dispersion of the emergent feature measured anywhere? (p. 2–3)
- Q-4: Was any spectrum taken at the magic density, 4.73 × 10^13 cm^-2? (p. 3)
- Q-5: Does the 0.18 Å^-1 momentum cutoff contain all occupied states at 14 × 10^13 cm^-2? (S1, S6)
- Q-6: How was the thickness of the measured film determined? (p. 2, 7)
- Q-7: How is the "primary magic region" defined, and how narrow is it? (p. 3, S3)
- Q-8: What are the features near -0.5 eV in the highest-doping ARPES panel? (Fig. 2a, b)
