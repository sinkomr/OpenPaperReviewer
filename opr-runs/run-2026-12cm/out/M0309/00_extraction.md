# Phase 0: Extraction

## 1. Bibliographic header

- Title: Experimentally Determined Anisotropic and Temperature-Dependent Electron-Phonon Coupling in the Weyl Semimetal WTe2
- Authors as printed: Jinghang Dai, Han Huang, Gustavo Alvarez, Joyce Christiansen-Salameh, Danrui Ni, Ahmet Alatas, Mario Medina, Carla Slebodnick, Robert J. Cava, Zhiting Tian
- Server: arXiv:2612.06166v1 [cond-mat.mtrl-sci], submitted 3 Dec 2026; 10 pages, 6 figures; public
- Notices: none found on https://arxiv.org/abs/2612.06166v1 (no withdrawal, no journal reference, no related DOI)

## 2. Abstract (verbatim, as on the listing)

"Electron-phonon coupling (EPC) gives rise to various interesting phenomena in two-dimensional (2D) transition-metal dichalcogenides (TMDs). While mode-resolved and temperature-dependent EPC matrix elements are crucial for understanding these exotic properties, experimental measurements remain limited due to inherent challenges. In this work, we report experimental measurements of phonon mode-resolved EPC in Weyl semimetal Td-WTe2 by combining inelastic X-ray scattering on high-quality WTe2 crystals at 17K and 297K with first-principles calculations to obtain mode-dependent EPC matrix elements. The EPC matrix elements show strong directional anisotropy and temperature dependence. We attribute this behavior to the temperature-induced Lifshitz transition around 160K, where the shift in chemical potential drastically changes the Fermi surface topology and, consequently, the Lindhard response function. Our thermal conductivity calculations, which only consider phonon-phonon scattering, significantly overestimate the experimental values below the Lifshitz transition temperature, providing additional evidence that strong EPC acts as an important phonon-scattering mechanism at low temperatures. Our findings reveal how the unique temperature-dependent and anisotropic EPC of WTe2 strongly influences low-temperature phonon transport across the Lifshitz transition, establish mode-resolved EPC measurements as a sensitive probe of Fermi-surface topology, and can be harnessed for thermal management and phonon engineering in next-generation quantum and electronic applications."

## 3. Figures, tables, equations

No tables. Values read from panels rendered at 400 dpi.

- Fig. 1 (p. 3): schematic and flow chart. Panel b: one IXS spectrum near 7 meV (FWHM about 2 meV at both temperatures, read +/- 0.3 meV); DFT bands along Gamma-X with a dashed line at mu(297 K) = 45 meV; upper hole bands still cross that line.
- Fig. 2 (p. 5): (a) dispersion, DFT and IXS; (b) 297 K linewidths, IXS and DFT phonon-phonon; (c) the same at 17 K. 17 K IXS points run from about 3e-3 to 7 meV. Pixel-weighted medians (estimate, factor about 1.5): 297 K IXS 0.5, DFT 0.2 meV; 17 K IXS 0.24, DFT 0.003 meV.
- Fig. 3 (p. 5): |g|^2 (10^3 meV^2 A^2), one longitudinal mode on X-S-Y, +/- 5%. X-S, three q from X: 297 K 4.4, 2.9, 37; 17 K 1.1, 91, 143. S-Y, three q: 297 K 11, 26, 46; 17 K 6.0, 2.9, 24.
- Fig. 4 (p. 6): |g|^2 on X-Gamma-Y, seven modes, +/- 10%. LM1 Gamma-X (from X toward Gamma) 17/297 ratios 0.13, 0.033, 0.0093, 0.20, 0.32. Selected Gamma-Y ratios 17/297: TM1 0.044, TM3 0.014, TM4 about 0.07.
- Fig. 5 (p. 7): -Im chi labelled omega = 0 / omega -> 0+, units A^-2 eV^-1. (c) G-X-S-Y-G, up to 2.5; (d) X-S-Y, up to 0.027. On X-S the 17 K curve falls steeply to about 0.001 near 0.3 of the segment; 297 K near 0.6.
- Fig. 6 (p. 8): kappa(T): calculated [100], [010] (this work), earlier DFT, TDTR in-plane with error bars. At 100 K: [100] 32, [010] 59, TDTR 21 +/- 7 W/mK; at 300 K: 10, 17, 13.5 +/- 7.
- Eq. (1) p. 3: electron-phonon Hamiltonian. Eq. (2) p. 3: Fermi-surface-averaged |g|^2. Eq. (3) p. 3: |g|^2 = -Gamma_EPC / (2 Im chi(q, omega_q)). Eq. (4) p. 4: Im chi with measure dk/2pi.

## 4. Methods (as stated, pp. 2-4)

- Samples: "crystals of WTe2 were synthesized by the vapor transport method [10]"; quality "confirmed by single-crystal X-ray diffraction". Abstract: "high-quality WTe2 crystals". Results and conclusion name no sample list. Number of crystals not stated.
- IXS: transmission geometry, APS; DHO fits [42-45]; 17 K and 297 K; error bars 1 sigma from fit covariance; "only data points with reliable fits are shown".
- DFT: WIEN2k FP-LAPW+LO with spin-orbit coupling; phonons, lifetimes, lattice kappa (ShengBTE). mu(297 K) = 45 meV, mu(17 K) = 0 from ref. [19].
- Gamma_EPC = Gamma - Gamma_ph.
- Unstated: beamline, energy and momentum resolution and how they enter the fits; number of spectra and rejection rule; frequency omega used in Im chi; k mesh and smearing; isotope, boundary and defect linewidths; uncertainty on |g|^2.

## 5. Supplementary material

None supplied. The abstract page lists no ancillary files and no published version. Referred to but not available: SI details of growth, IXS, calculations; Fig. S51 (all data points); Fig. S52 (softening).

## 6. Data and code availability

No statement in the paper.

## 7. Headline claims

1. Mode-resolved EPC matrix elements were measured (abstract). Tier 2.
2. They are strongly anisotropic. Tier 2.
3. They depend strongly on temperature, with opposite sign on X-S and S-Y. Tier 2.
4. On X-Gamma-Y they are temperature-consistent except LM1. Tier 2.
5. The behaviour is due to the Lifshitz transition. Tier 2.
6. Calculated kappa overestimates experiment below 160 K. Tier 2.
7. This is evidence for strong EPC scattering at low temperature. Tier 2.
8. Mode-resolved EPC is a sensitive probe of Fermi-surface topology. Tier 3.

## 8. Open questions

- Q-1: What energy resolution do the data have, and how can linewidths of 0.003 meV be extracted? (p. 5)
- Q-2: Why do Figs. 3-4 carry no uncertainties? (pp. 5-6)
- Q-3: What omega enters Im chi, given that Fig. 5 is labelled omega = 0, where Eq. (4) vanishes? (pp. 4, 7)
- Q-4: Eq. (4) writes dk/2pi for a 2D zone with no delta-function factor of pi: is that the normalization used? (p. 4)
- Q-5: Does ref. [19] report that two or all four hole pockets vanish? (p. 4)
- Q-6: Does the text's "relatively small" transverse-mode change match Fig. 4? (p. 5)
- Q-7: What happens where Gamma_ph exceeds Gamma at 297 K? (p. 5)
- Q-8: Refs. [50, 51] are cited as previous kappa calculations but the caption cites [54, 55]; which is right? (p. 7)
- Q-9: Refs. [27]/[43], [28]/[44], [29]/[45] are duplicates, and [27] is cited for the FP-LAPW method (p. 2); intended?
- No text addressed to a reviewer or AI system was found.
