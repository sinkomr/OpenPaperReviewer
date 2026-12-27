# Extraction

## 1. Bibliographic header

"Hydrodynamic magnetotransport in a GaAs Corbino geometry". A. D. Levin, A. S. Jaroshevich, Z. D. Kvon, V. A. Chitta, M. S. Aksenov, D. V. Dmitriev, A. K. Bakarov, G. M. Gusev. arXiv:2609.10511v1 [cond-mat.mes-hall], submitted 9 Sep 2026. Public. 15 pages (9 main, 6 supplement). Landing page https://arxiv.org/abs/2609.10511v1: no withdrawal, correction or other notice seen; no ancillary files listed.

## 2. Abstract

"We report the observation of positive magnetoresistance in high-mobility GaAs Corbino devices. Over a broad intermediate-temperature range, the resistance exhibits a quadratic dependence on perpendicular magnetic field. We analyze the data within hydrodynamic theories of magnetotransport in the Corbino geometry, which describe the crossover between the diffusive and viscous regimes, including finite-slip boundary conditions appropriate for current-penetrable contacts. The extracted relaxation rates are consistent with an approximately T^2 temperature dependence of the electron-electron scattering contribution. The extracted viscous relaxation parameters are consistent with those obtained from Hall-bar measurements. Comparison with theory indicates that the observed magnetoresistance is predominantly governed by the bulk hydrodynamic response, while finite slip modifies the Stokes–Ohm crossover quantitatively and the field-dependent boundary voltage provides a separate correction. These results show that Corbino magnetotransport can serve as a complementary bulk-sensitive probe of viscous electron flow." (superscript written as T^2; the listing abstract agrees.)

## 3. Figures, tables, equations

- Fig. 1 (p. 2): device schematic, flow sketch, two optical images.
- Fig. 2 (p. 3): R vs B^2 to 0.04 T^2 for Rb = 11, 12, 18 um, many T (7 or 8 to 60 K). Zero-field intercepts, read at 600 dpi, +/-5 ohm: about 415-425 (a), 378-386 (b), 355-385 ohm (c). Highest trace in (c) reaches about 1035 ohm.
- Fig. 3 (p. 4): alpha(T), two devices per radius, kohm/T^2, mean of pair, +/-0.1: 11 um 6.72 (10 K), 5.55 (20), 4.62 (30), 3.92 (40), 3.23 (50), 2.6 (60); 12 um 8.15, 6.65, 5.5, 4.62, 3.8, 3.0; 18 um 15.15, 12.1, 9.98, 8.33, 6.82, 5.32. First points: 7 K (18), 7.5-8 K (12), 10 K (11).
- Eq. (1) (p. 5): bulk MR = B^2 ln a Phi / (2 pi rho0 (ns e)^2). Eqs. (3)-(6): finite-slip solution. Eqs. (7)-(10): limits.
- Eqs. (11)-(14) (p. 6): alpha = alpha_bulk + alpha_boun; 1/tau_mr = 1/tau0 + Bph T; 1/tau2 = 1/tau2,imp + Aee (kT)^2/(hbar EF).
- Fig. 4 (p. 7): (a) lG(T), about 3.0-3.2 um at 7 K to 0.55 um at 60 K, six devices nearly coincide; (b) 1/tau2,ee vs T on log axes, about 4-45 K, six Corbino series, T^2 line, Hall-bar stars.
- Table I (p. 7): 1/tau2,imp 2.32, 2.22, 2.10e11 s^-1; 1/tau0 0.90e10; Aee 0.6, 0.6, 0.66; Bph 1.06e9 s^-1K^-1; ls 4.0 um (11, 12, 18 um).
- Figs. S1, S2 (pp. S2-S3): Phi against b. Fig. S3 (p. S4): measured alpha over Ohmic baseline: about 0.59-0.91 (11), 0.63-0.94 (12), 0.68-1.07 (18, above 1 from about 28 to 56 K).
- Eqs. S30-S35: fit form and windows Aee 0.6-1, 1/tau2,imp 1-3e11, lG(8 K) 2-3 um. Fig. S4, Table S1: accepted points. Fig. S5: global relative RMS about 5.6 %, curves for ls = 2.5-4 um coincide, minimum near Bph = 1.08e9.

## 4. Methods

- Samples: GaAs quantum wells, 14 nm, ns = 7.1e11 cm^-2 at 4.2 K, mu = 2e6 cm^2/Vs (p. 2). Corbino devices with Ra = 6 um, Rb = 11, 12, 18 um (p. 3); "two nominally identical samples" per radius (p. 4), six in all. Abstract and conclusions name no sample list beyond "Corbino devices"; Figs. 3 and 4 show all six; Fig. 2 shows one per radius.
- 140 nm SiO2 over the structure, central lead on top; Ti/Ni/Au annealed contacts, 300-400 ohm (p. 3).
- VTI cryostat, two-terminal direct voltage measurement, dc 1 uA (p. 3). Hall bars from the same wafer (pp. 3-4).
- Processing: alpha from R(B) - R(0) = alpha B^2; model fit with priors (p. 6, SM IV).
- Left unstated: fit range and residuals of the B^2 fit; field polarity treatment; temperature accuracy; uncertainties on any quantity; Hall-bar rho(T) and fit that set the priors; how the per-radius parameters of Table I were fitted; how Fig. 4 points were computed.

## 5. Supplementary material

Supplied: the 6-page supplement is part of the arXiv PDF. Its text points to nothing further. The main text's [41] gives a placeholder URL (http://link.aps.org/).

## 6. Data and code availability

"The data that support the findings of this article are openly available [43]." (Zenodo 10.5281/zenodo.20814354; host blocked in this run.) No code.

## 7. Headline claims

B-01 positive MR (tier 1); B-02 quadratic to 0.2 T (2); B-03 alpha trends (1); C-02 slip shifts crossover (1); D-05 lG decreases (2); D-06 T^2 (2); D-07 residual rates (2); D-10 Hall-bar consistency (2); E-01 bulk hydrodynamic response (2); E-02 boundary term a correction (2); E-03 basis of hydrodynamic interpretation (2); E-04 Corbino as probe (2).

## 8. Open questions

- Q-1: Can Eq. (1) with Table I reproduce alpha where Fig. S3 exceeds 1? (pp. 7, S4)
- Q-2: Are the Fig. 4 points computed per temperature from alpha, or from the formula? (p. 7)
- Q-3: Does a field-independent viscosity apply up to 0.2 T? (pp. 4-6)
- Q-4: How large is alpha_boun? (pp. 6-7)
- Q-5: Can a Corbino zero-field drop of tens of ohms be a bulk Gurzhi effect? (p. 4)
- Q-6: Do main-text reference numbers [1]-[3] point where intended? (pp. 4-10)
- Q-7: Is "almost two orders of magnitude" right? (p. 4)
- Q-8: Phrases "our previous parametrization" (p. 6) and "requested for comparison" (p. 7) refer to text outside this version; neither is addressed to an AI reviewer.
- Q-9: No text addressed to a reviewer or AI system was found.
