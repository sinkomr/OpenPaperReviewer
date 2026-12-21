# Reference [47]: Harris et al., Phys. Rev. Materials 2, 041801 (2018)

**Why it is on the reading list.** High priority in Phase 1; named in the paper as a source of the AL and MT magnetoconductance expressions (Eqs. 10, 14-16); claims C-04, C-07, F-05, D-06 and B-04 lean on those expressions.

## 1. Record

Record check: matches. D. T. Harris, N. Campbell, R. Uecker, M. Brützam, D. G. Schlom, A. Levchenko, M. S. Rzchowski, C.-B. Eom, "Superconductivity-localization interplay and fluctuation magnetoresistance in epitaxial BaPb1-xBixO3 thin films", Phys. Rev. Materials 2 (4), 041801, published 16 April 2018, doi:10.1103/PhysRevMaterials.2.041801 (Crossref record re-read in this run; title, first author, volume, article number and year agree with the paper's reference [47]).
Notices on the source: none found (the Crossref record carries no update-to entry; the arXiv listing was not searched for notices beyond that).

## 2. Access

Level reached: full text (of the arXiv preprint, arXiv:1801.03864v2, 23 March 2018, 21 pages: main text plus the supplementary information, which holds the fluctuation equations). The published journal version was not opened, so any difference between v2 and the journal text is not checked. Read at: https://arxiv.org/pdf/1801.03864 (opened 2026-12-18; equations read from the rendered pages 14-16 as well as from the extracted text).

## 3. What the source reports

- System, material or population: epitaxial BaPb0.75Bi0.25O3 (BPBO) films on SrTiO3 and LaLuO3 substrates, thickness about 4 to 300 nm, bulk Tc about 11 K. A conventional, isotropic, non-magnetic bismuthate, not a cuprate.
- Method: four-probe (van der Pauw) magnetotransport to 1.8 T. For about 8 nm films (Tc = 3 K and 4.2 K) the positive magnetoresistance at 10 to 20 K is fitted with the sum of AL, MT, DOS and WL terms (SI Eqs. 4-5, Fig. 8). The fit parameters are the two scattering times (tau_i for MT, tau_WL for WL) and the spin-orbit constant, which fits to alpha_SO = 1; D is not fitted but "calculated from the slope of the upper critical field", and Tc is taken at 50% of the normal-state resistance.
- Conditions or regime: the formulas are stated to hold "away from Tc and at relatively weak fields". The 8 nm fits are at T/Tc of about 2.4 to 7 (10 to 20 K for Tc = 3 K, Fig. 5b). The authors say the 2D formulas are used although the films are "likely in the 3D regime" far from Tc.
- Main results: a positive magnetoresistance above Tc up to a temperature T* (about 27 K in the thickest films) that correlates with Tc; a superconductor-insulator transition near 5 to 5.5 nm. In the fits of Fig. 8 the MT term (up to about +1%) and the WL term (down to about -0.7%) are of comparable size and opposite sign at 10 and 12 K, the AL and DOS terms are small, and at 15 and 20 K the total is the (negative) WL term. Fitted tau_i falls from 3.4e-12 s (10 K) to 1.0e-15 s (20 K); tau_WL is 1.6e-12 to 5.5e-13 s.
- Limitations its authors state: "Separation of the various terms that contribute to MR is difficult"; "the theory of fluctuations for 3D systems is incomplete"; "Although we are beyond the strict limits of 2D fluctuation theory" the fits are taken as suggestive; "Further demonstration of the presence of fluctuations is beyond the scope of the present study".

Supporting quotation: "For thin disordered superconductors the fluctuation magnetoresistance contributions away from Tc and at relatively weak fields are as follows" (SI, p. 14, before Eqs. 4-5).

Formulas in the source (hbar = kB = 1, as printed): AL: dR_AL/R^2 = -(pi G_Q/ln(T/Tc)) [ (H_T/H)^2 [psi(1/2 + H_T/H) - psi(1 + H_T/H) + H/(2 H_T)] - 1/8 ], G_Q = e^2/(2 pi), H_T = (2T/(pi e D)) ln(T/Tc). MT, DOS and WL: dR/R^2 = G_Q A_a [ ln(H/H_a) + psi(1/2 + H_a/H) ], with H_MT,WL = (4 e D tau_phi)^-1, A_MT = beta(T/Tc)/pi, A_WL = -alpha_SO/pi, A_DOS = -28 zeta(3)/pi^3, and beta = pi^2/(4 ln(T/Tc)) for ln(T/Tc) << 1 (the printed text gives pi^2/(6 ln^2) for the other limit). D = -(4/(pi e)) (dHc2/dT)^-1 at Tc.

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 5, "The SF contribution, DG_SF, consists of two main components: the AL and MT contributions [1, 2, 47, 5, 6]" and Eq. 10 | the form of the 2D AL magnetoconductance, with B_SF, tau_GL and D (Eqs. 10-13) | C-04, C-07, F-05, D-06 |
| p. 6, Eq. 14-16, "delta is the pair-breaking parameter determined by the dephasing time tau_phi [2, 47]" | the MT magnetoconductance, beta_LdS(T/Tc, delta) and delta | C-04, C-07, F-05, D-06, B-04 |
| p. 6, "C is an additional fitting coefficient introduced ... [5]" (cited to [5], not [47]) | not applicable to [47] | C-04 |

## 5. Alignment

Comparison of the paper's Eqs. 10-16 with the source, factor by factor.

- AL term (Eq. 10 against SI Eq. 4): the same. The paper's prefactor G00 pi^2/(8 ln(T/Tc)) with the brace {8 (B_SF/B)^2 [...] - 1} equals the source's (pi G_Q/ln(T/Tc)) {(H_T/H)^2 [...] - 1/8}: with G00 = e^2/(2 pi^2 hbar), G00 pi^2 = e^2/(2 hbar) = pi G_Q (source units hbar = 1), and 8 times the bracket minus 1 is 8 times (bracket minus 1/8). Sign convention also agrees (the source gives a positive resistance change, the paper a negative conductance change). The function vanishes at B -> 0 in both. No factor differs.
- B_SF (Eq. 11-12): the paper's B_SF = hbar/(4 e D tau_GL), tau_GL = pi hbar/(8 kB T ln(T/Tc)) reduces to 2 kB T ln(T/Tc)/(pi e D), which is the source's H_T. The same.
- D (Eq. 13): different route. The paper uses D = (pi/(2 gamma)) kB Tc/(e Bc2(0)), gamma = 1.78, with Bc2(0) taken from literature values for BSCCO. The source uses D = (4/(pi e)) / |dHc2/dT| at Tc, from the measured slope. The two coincide if Bc2(0) is the dirty-limit value 0.69 Tc |dBc2/dT| (my check: 0.8825/0.69 = 1.279 = 4/pi), so the paper's expression is not in conflict, but it is not the source's expression, and the source does not contain Eq. 13.
- MT term (Eq. 14 against SI Eq. 5): the paper's bracket is [psi(1/2 + B_phi/B) - psi(1/2 + B_SF/B) + ln(B_SF/B_phi)] = g(B_phi) - g(B_SF), with g(x) = ln(B/x) + psi(1/2 + x/B). The source has only the single function g(H_MT) = ln(H/H_MT) + psi(1/2 + H_MT/H). The subtracted B_SF term in the paper's Eq. 14 is not in [47]. The prefactor otherwise agrees: -(e^2/(2 pi^2 hbar)) beta = -G00 beta, equal to the source's G_Q A_MT with A_MT = beta/pi and the sign flipped for conductance.
- B_phi: the paper never defines B_phi in the text. The source defines H_MT,WL = (4 e D tau_phi)^-1, so B_phi = hbar/(4 e D tau_phi) is what is meant.
- beta_LdS and delta (Eqs. 15-16): the source has beta(T/Tc) only, with the limit pi^2/(4 ln(T/Tc)) for ln(T/Tc) << 1. The paper's pi^2/(4 (epsilon - delta)), with the pair-breaking cutoff delta = pi hbar/(8 kB T tau_phi), reduces to the source's limit as delta -> 0, but the source contains no delta, no cutoff and no pair-breaking parameter. The paper's "delta ... determined by the dephasing time tau_phi [2, 47]" is therefore not found in [47].
- The coefficient C: absent from the source; the source's MT amplitude is fixed by beta and is not fitted.
- Fit structure: the source fits tau_phi (MT and WL separately) and alpha_SO and fixes D and Tc from the data. The paper fits Tc, C, tau_phi and D (D bounded) and omits the WL term in the 68-80 K fit (Eq. 17).

Same system, material or population? No. A conventional bismuthate with Tc = 3 to 4.2 K (films), not a cuprate; no cuprate is analysed.
Same regime (temperature, scale, geometry, dose, population)? Partly. 2D formulas are applied well above Tc (T/Tc 2.4 to 7) to films the authors call likely 3D; the paper applies them at T/Tc = 1.02 to 1.2 to a 35 nm cuprate film. The source gives no quantitative validity range (no T/Tc limit, no ratio of the fluctuation conductance to the normal-state conductance, no thickness criterion beyond "2D" versus "3D").
Same quantity? Yes for the AL term (same function). For the MT term the paper's function has an extra subtracted term and a delta cutoff not in the source.
Experiment or theory, and does the paper treat it as the right one? The source is an experimental paper that quotes theory from textbooks and earlier papers ([36], [43-50] in its list; its own [47] is Glatz, Varlamov and Vinokur 2011). It is a secondary source for the formulas; the paper cites it alongside [1, 2, 5, 6].
Does the source report the opposite, or a null result? No. It reports a good fit of AL+MT+DOS+WL, with WL and MT of comparable magnitude and opposite sign, and states that separating the terms is difficult. That is a caution for a fit that leaves out WL and frees an extra MT coefficient; it is not a null result.

Scale comparison (question e). The source gives no numerical D, Bc2 or phase-coherence length. Its fitted times are tau_phi(MT) 1e-15 to 3.4e-12 s and tau_WL 5.5e-13 to 1.6e-12 s at 10 to 20 K, roughly 1.5 to 5.5 orders of magnitude below the paper's tau_phi of 4e-11 to 4e-10 s, in a different material at different T/Tc. No l_phi is reported. For the paper's D range, my own calculation from Eq. 13 with Tc = 66.5 K gives D = 3.4e-5 to 1.0e-4 m^2/s for Bc2(0) = 150 to 50 T; the lower part of the paper's allowed range (1e-6 to 3e-5 m^2/s) would need Bc2(0) above about 150 T, which is outside the range the paper itself cites.

Relevance to a cuprate near its resistive transition (question f). The source bears on this only indirectly. It shows that Gaussian 2D formulas can be fitted to data far outside their strict range and still look good, and its authors do not treat the good fit as sufficient ("Separation of the various terms ... is difficult"); they add arguments from the correlation of T* with Tc and from the temperature dependence of the MR. It offers no support for applying the formulas to a layered cuprate.

## 6. Citation verdict

Supports in part. The source contains the paper's AL expression (Eq. 10-12) in full agreement, and a related single-term MT form. It does not contain the paper's MT expression as written (the subtracted B_SF term, the delta cutoff, beta_LdS with delta), the coefficient C, or the paper's expression for D, and it is a different material in a different regime, with a WL term fitted alongside.

## 7. Consequence

Not applied to the Phase 3 files, because those were outside the files this step may read. Proposed for the Phase 3 entries: (a) C-04 and C-07: the cited sources give the AL form and a single-term MT form, but the paper's MT form (Eq. 14) with delta and C is not shown to follow from [47]; the review should record that the fit function was not checked against the original theory ([2] and the 1980s literature) and that the equation-level support is the same as [5]. (b) C-07, F-05, D-06: [47] fits WL and MT together because their amplitudes are comparable and opposite in sign, and says separating them is difficult; the paper's 68-80 K fit omits WL and frees C, so a good SF-only fit does not by itself show that SF "dominate" (inference from the two sources; C and a WL amplitude are not independent in the data). (c) B-04 is not affected by [47] (it concerns amplitudes of the R(T) fit). No verdict changes on the basis of [47] alone; severity is unchanged.

Citation id in the citations table: C-010
