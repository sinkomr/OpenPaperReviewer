# Phase 0: Extraction

Review mode: standard (intake: stated in the request; no concerns). Page references: "p. N" is the printed page of the main text (pp. 1-10); "SM p. N" is the printed page of the Supplementary Information appended to the same PDF (SM pp. 1-7), followed by the reference list (printed as pp. 8-10 of that part).

## 1. Bibliographic header

- **Title:** Anisotropic magnetotransport and optical response of the multiband low-carrier antiferromagnet DyPtSb
- **Authors (as printed):** Snehashish Chatterjee, Abhinav Agarwal (equal contribution), Raphael Borkenhagen, Christine A. Kuntscher, Maciej J. Winiarski, Orest Pavlosiuk, Piotr Wisniewski, Dariusz Kaczorowski. (The PDF text layer drops some diacritics; names are taken from the arXiv listing.)
- **Affiliations (as printed):** 1 Institute of Low Temperature and Structure Research, Polish Academy of Sciences, ul. Okolna 2, 50-422 Wroclaw, Poland. 2 Experimentalphysik II, Institute of Physics, University of Augsburg, 86159 Augsburg, Germany.
- **Venue and identifier:** arXiv preprint arXiv:2612.07675v1 [cond-mat.str-el], submitted 4 Dec 2026. The arXiv listing's comment line reads "Published in Phys. Rev. B, 10 pages, 8 figures, 6 pages supplementary information" and gives a related DOI, 10.1103/lqnh-7d73. The Crossref record for that DOI (opened in this run) gives Physical Review B 114, 154412, published 14 Sep 2026, with 64 references.
- **Version reviewed:** arXiv v1 PDF (20 pages: main text, Supplementary Information, reference list). Publicly available: yes.
- **Notices:** I opened https://arxiv.org/abs/2612.07675v1 and the Crossref record of the related DOI. Neither carries a correction, expression of concern, withdrawal or retraction notice (the Crossref record has no `update-to` or `updated-by` entries and no relations). No ancillary files are listed on the arXiv page.

## 2. Abstract (verbatim)

We report a combined study of the magnetic, electrical transport, optical reflectivity, and electronic properties of single-crystalline DyPtSb, a half-Heusler antiferromagnet that orders at 2.2 K. The electrical resistivity exhibits semiconductor-like behavior and the Hall response becomes strongly nonlinear at low temperatures, indicating multiband transport with hole and electron type pockets. Angular magnetoresistance measurements revealed occurrence of two-fold and four-fold symmetry components, both of which change sign near magnetic field of 4 T at 2 K, suggesting a field-induced modification of the electronic structure near the crossover from the antiferromagnetic to the spin-polarized regime. The optical spectroscopy revealed a temperature-dependent plasma edge and a Drude response, consistent with the bulk electrical transport data. In contrast to the characteristic feature of three-dimensional Dirac and Weyl semimetals, the optical conductivity of DyPtSb does not exhibit clear linear-in-frequency behavior at low energy. The results of ab-initio electronic band structure calculations revealed that the compound is a narrow-gap semiconductor, showing pronounced anisotropy of valence bands and strong sensitivity to magnetic polarization. DyPtSb was characterized as a multi-band low-carrier antiferromagnet whose electrical transport properties are closely tied to the evolution of its electronic structure.

## 3. Structure

| Section | Location | Contents |
|---|---|---|
| Abstract | p. 1 | Summary of the findings (above). |
| I. Introduction | pp. 1-2 | Rare-earth half-Heusler (HH) compounds; Bi-based REPtBi/REPdBi magnetotransport; Sb-based HH are less studied and expected near the trivial/inverted boundary; aim: relate multiband transport, magnetic scattering and field-induced electronic-structure change in DyPtSb. |
| II.A Experimental details | pp. 2-3 | Bi-flux crystal growth; EDS composition; Laue; SQUID magnetometry; PPMS heat capacity, resistivity and Hall (rotator); infrared reflectivity (130-18000 cm^-1), Kramers-Kronig analysis, Drude-Lorentz fits. |
| II.B Computational details | p. 3 | VASP, GGA and MBJGGA, GGA+U (U_eff = 8 eV on Dy 4f), SOC, 600 eV cutoff, 16x16x16 k-mesh. |
| III.A Thermodynamic properties | pp. 3-4 | chi(T), Curie-Weiss fit, M(B), metamagnetic anomaly at 0.8 T, heat capacity with lambda anomaly and Schottky hump; T_N shifts down in field. |
| III.B Electrical transport | pp. 4-5 | rho(T); transverse and longitudinal magnetoresistance; low-field cusp attributed to weak antilocalization; negative MR discussion; Hall resistivity and semiclassical multiband analysis. |
| III.C Angular magnetoresistance | pp. 5-6 | rho(theta) at 2 K and 4 K; two-fold plus four-fold fit; sign change near 4 T. |
| III.D Optical response and carrier dynamics | pp. 5-8 | Reflectivity, loss function, sigma_1, Drude-Lorentz fit, comparison with GdPtBi, sigma_dc from optics versus transport, plasma-frequency temperature dependence, Dirac/Weyl scaling argument. |
| IV. Theoretical calculations | pp. 8-9 | MBJGGA and GGA band structures for nonmagnetic and ferromagnetic phases, 1% lattice compression, magnetisation-direction dependence, DOS; link to angular MR. |
| V. Discussion and conclusion | p. 10 | Synthesis: multiband transport plus a feature near 4 T attributed to Fermi-surface reconstruction; DyPtSb near the trivial/inverted boundary. |
| Acknowledgment | p. 10 | Funding. |
| Supplementary Information | SM pp. 1-7 | S1 structure (EDS, Laue, photo); S2 weak antilocalization (HLN); S3 Hall conductivity fits; S4 angular resistivity fits and a second geometry; S5 optical conductivity and DOS; S6 GGA band structures. |
| References | pp. 8-10 of the SM part | [1]-[64]. |

## 4. Figures, tables and numbered equations

Main text (no tables):

- **Fig. 1 (p. 3).** (a) chi(T) at 5 mT, B parallel [001], arrow at T_N = 2.2 K; (b) 1/chi vs T at 0.1 T with Curie-Weiss line; (c) M(B) at 2, 4, 6, 8 K with dM/dB inset (anomaly at 0.8 T); (d) C(T) to 200 K with 3nR line, Schottky maximum at 8 K, low-T inset in fields. Supports the AFM order, the CEF statements and the field scale of the AFM suppression (about 3 T).
- **Fig. 2 (p. 4).** (a) rho(T) at 0, 3, 8 T; (b) transverse MR 2-300 K, B parallel [001]; (c) longitudinal MR; (d) Hall resistivity 2-120 K with low-field inset. The caption describes (a)-(c) only. Supports the "semiconductor-like" resistivity, the MR upturn above about 4 T, and the nonlinear Hall response.
- **Fig. 3 (p. 6).** (a) measurement geometry; (b)-(g) polar plots of rho(theta) at 2 K for 2, 3, 4, 5, 7, 9 T; (h)-(m) the same at 4 K; (n)-(o) B-theta colour maps of AMR at 2 K and 4 K. Supports the two-fold to four-fold crossover.
- **Fig. 4 (p. 7).** (a) reflectivity versus temperature, loss-function inset; (b) sigma_1 versus temperature, inset with the 5 K Drude-Lorentz decomposition. Supports the plasma-edge, Drude and "no linear sigma_1" statements.
- **Fig. 5 (p. 7).** (a) sigma_dc from the optical Drude term and from transport; (b) plasma frequency, screened plasma frequency and (inset) scattering rate versus temperature. Supports "consistent with the bulk electrical transport data" and the argument against Dirac/Weyl scaling.
- **Fig. 6 (p. 8).** MBJGGA/MBJGGA+U band structures, nonmagnetic (a, b) and ferromagnetic (c, d), equilibrium and 1% reduced lattice parameter. Supports the narrow-gap, trivial-order statements.
- **Fig. 7 (p. 9).** FM band structures for magnetisation along [001], [111], [011]. Supports "pronounced anisotropy of valence bands".
- **Fig. 8 (p. 9).** Total and partial DOS (MBJGGA+U, FM). Supports the DOS-optics consistency statement.
- **Eq. (1) (p. 4).** MR(%) definition. **Eq. (2) (p. 5).** AMR expression Delta rho / rho_0 = C_0 + C_2 cos(2 theta + phi_2) + C_4 cos(4 theta + phi_4). **Eq. (3) (p. 7).** sigma_dc = omega_p^2 epsilon_0 / gamma. **Eq. (4) (p. 8).** omega_p = sqrt(n e^2 / (epsilon_0 m*)).

Supplementary Information:

- **Fig. S1 (SM p. 2).** Crystal-structure model, Laue pattern along [001], EDS spectrum with SEM inset, photograph of crystals on 1 mm grid (caption: "upper face is the (100) plane"). Supports sample identity and orientation.
- **Eq. S1 and Fig. S2 (SM p. 3).** HLN formula; Delta sigma_xx^L at 2, 4, 8, 15 K up to 0.4 T with HLN fits and L_phi(T) inset. Supports the "weak antilocalization" attribution.
- **Eq. S2 and Fig. S3 (SM p. 4).** Semiclassical Hall-conductivity formula; fits of sigma_xy at 2, 4, 8, 30, 50 K; (f) n and mu versus T for 4-50 K. Supports the multiband and "Fermi-surface reconstruction" statements; the 2 K three-band parameters are given in the text.
- **Figs. S4, S5 (SM pp. 5-6).** Cartesian plots of rho(theta) with fits and C_2, C_4 versus field at 2 K and 4 K (S4); a second geometry (S5, not cited in the main text).
- **Fig. S6 (SM p. 6).** sigma_1 at 5 K to 25000 cm^-1 with a band at about 2.4 eV, labelled an "estimate for the energy gap"; nonmagnetic DOS inset.
- **Fig. S7 (SM p. 7).** GGA/GGA+U band structures, nonmagnetic and FM, equilibrium and 1% compressed.

## 5. Methods summary

- **Samples.** Single crystals grown from Bi flux: arc-melted polycrystalline precursor with 10% extra Sb, Dy:Pt:Sb:Bi = 1:1:1:15, 1100 C for 48 h, cooled to 700 C at 2 C/h, centrifuged (p. 2). Crystals are about 1 mm (Fig. S1(d)). EDS composition Dy:Pt:Sb = 31.3:35:33.7 ("close to the nominal stoichiometry"; no uncertainty, number of points or crystals given). Laue pattern along [001] (Fig. S1(b)). **Not stated:** lattice parameter, powder X-ray diffraction or phase-purity check, number of crystals measured by each technique, crystal dimensions, contact geometry, Bi-flux inclusion check.
- **Magnetometry.** Quantum Design MPMS XL, 1.8-300 K, up to 7 T, B parallel [001]; chi(T) at 5 mT and 0.1 T; Curie-Weiss fit over 100-300 K gives mu_eff = 10.41 mu_B and theta_P = -14 K (no uncertainties). Magnetisation about 6 mu_B at 7 T and 2 K.
- **Heat capacity.** Relaxation method, PPMS with He3 option, 0.5-300 K; fields B parallel [001] in the low-T inset; no lattice (non-magnetic reference) subtraction is described.
- **Electrical transport.** Four-probe AC, PPMS with rotator, up to 9 T, 2-300 K; (001) surface, silver epoxy and 50-micron silver wires; MR symmetrised and Hall antisymmetrised. Fig. 2 states I perpendicular to B parallel [001] for rho(T), TMR and Hall, and I parallel B parallel [001] for LMR. **Not stated:** current, frequency, contact separation, geometric-factor uncertainty, sample dimensions, number of samples.
- **Hall analysis.** sigma_xy = rho_xy/(rho_xx^2 + rho_xy^2) fitted with the semiclassical sum over pockets (Eq. S2); 2-band fits for 4-50 K, 3-band at 2 K (n_h1 = 1.3e18, n_h2 = 1.16e18, n_e = 9.18e17 cm^-3; mu_h1 = 691, mu_h2 = 3873, mu_e = 4571 cm^2/Vs). No parameter uncertainties, no fit of sigma_xx.
- **WAL fits.** HLN form fitted to Delta sigma_xx^L below 0.5 T at several temperatures; "alpha of the order of 10^6"; L_phi from about 100 nm at 2 K to about 50 nm at 15 K (read from the SM inset).
- **Angular MR.** Current along [010] in Fig. 3(a), B rotated in a plane that the text calls the (010) plane and the Fig. 3 caption calls the (001) plane; 2 K and 4 K, fields 2, 3, 4, 5, 7, 9 T (as plotted); fitted with Eq. (2). Fig. S4's SM index says I parallel [100], B rotating in the (100) plane; Fig. S5 says I parallel [100], B in (010).
- **Optics.** Bruker Vertex 80v with Hyperion microscope, 130-18000 cm^-1; polished ab surface partly gold-coated as the reflectivity reference (about 100 nm); Lake Shore cryostat; sigma_1 and loss function by Kramers-Kronig analysis with Tanner's routines [36]; Drude-Lorentz fits with RefFIT [37]: one Drude term, two phonons, Lorentz oscillators L1-L3 plus L4*. **Not stated:** low- and high-frequency extrapolations, fit parameter table, epsilon_infinity (implied value about 27 from the ratio omega_p/omega_p^scr in Fig. 5(b)), fit uncertainties.
- **Calculations.** VASP (PAW), GGA (PBE) and MBJGGA, U_eff = 8 eV on Dy 4f, SOC, lattice parameter from GGA geometry optimisation (value not given), cutoff 600 eV, 16x16x16 k-mesh; nonmagnetic and ferromagnetic phases; the antiferromagnetic ground state is not calculated. How the Dy 4f shell is treated in the nonmagnetic calculation, and the 4f orbital occupations, are not stated.

## 6. Supplementary material

- **Supplied:** the Supplementary Information (SM pp. 1-7) is appended to the arXiv PDF and was read. It holds Figs. S1-S7 and Eqs. S1-S2.
- **Referred to by the main text and supplied:** Fig. S1(b), S1(d); Fig. S2; Sec. S3 and Fig. S3; Figs. S4(a)-(d); Fig. S7(a)-(d).
- **Supplied but not cited in the main text:** Fig. S5 (a second angular geometry), Fig. S6.
- **Referred to and not supplied:** the supplement's contents list names "Sec. S6 Fermi surfaces", but the SM contains no Fermi-surface plots (Sec. S6 holds GGA band structures); ref. [35] says the supplement also contains "Ref. [6, 29]" (cited works, not data). No raw data, fit-parameter tables, uncertainties or phase parameters (phi_2, phi_4) are supplied. The statement "URL will be inserted by publisher" in ref. [35] is a placeholder.

## 7. Data and code availability

The paper makes no data- or code-availability statement. Reference [35] reads "Supplemental Material at [URL will be inserted by publisher]". The calculation settings are listed (p. 3); no input files, structures or scripts are mentioned.

## 8. Headline claims

Verbatim quotes (ligatures normalised). Tier: rubric tier.

| Id | Claim | Location | Tier |
|---|---|---|---|
| H-1 | "The electrical resistivity exhibits semiconductor-like behavior and the Hall response becomes strongly nonlinear at low temperatures, indicating multiband transport with hole and electron type pockets." | Abstract; Sec. III.B, Fig. 2, Fig. S3 | 2 |
| H-2 | "Angular magnetoresistance measurements revealed occurrence of two-fold and four-fold symmetry components, both of which change sign near magnetic field of 4 T at 2 K" | Abstract; Sec. III.C; Fig. 3, Fig. S4(c) | 2 |
| H-3 | "suggesting a field-induced modification of the electronic structure near the crossover from the antiferromagnetic to the spin-polarized regime." | Abstract; Sec. III.B-C; Sec. V | 2 |
| H-4 | "The optical spectroscopy revealed a temperature-dependent plasma edge and a Drude response, consistent with the bulk electrical transport data." | Abstract; Sec. III.D; Figs. 4, 5 | 2 |
| H-5 | "the optical conductivity of DyPtSb does not exhibit clear linear-in-frequency behavior at low energy." (in contrast to 3D Dirac and Weyl semimetals) | Abstract; Sec. III.D | 2 |
| H-6 | "The results of ab-initio electronic band structure calculations revealed that the compound is a narrow-gap semiconductor, showing pronounced anisotropy of valence bands and strong sensitivity to magnetic polarization." | Abstract; Sec. IV; Figs. 6-8, S7 | 2 |
| H-7 | "DyPtSb was characterized as a multi-band low-carrier antiferromagnet whose electrical transport properties are closely tied to the evolution of its electronic structure." | Abstract; Sec. V | 2 |
| H-8 | "these observations show that the transport properties of DyPtSb are governed by the combined influence of multiband conduction and magnetic-field-induced evolution of the electronic states." | Sec. V (summary) | 2 |
| H-9 | "DyPtSb appears to lie in a somewhat different regime." ... "it lies close to the boundary between trivial and inverted electronic structures" | Sec. V | 2 |
| H-10 | "DyPtSb orders antiferromagnetically below T_N approx 2.2 K" | Abstract; Sec. III.A; Fig. 1 | 1 |

## 9. Open questions

- **Q-1.** In the angular-MR measurement, which plane does the field rotate in, and relative to which current direction? The text says I along [010] and B rotated in the (010) plane, "magnetic field remains perpendicular to the direction of current" (p. 5); the Fig. 3 caption says B rotates in the (001) plane; the SM contents say I parallel [100] and B in the (100) plane for Fig. S4; Fig. S5 says I parallel [100] and B in the (010) plane. Eq. (2) uses theta, the text uses phi.
- **Q-2.** Does the two-fold component change sign near 4 T at 2 K, as the abstract and p. 5 state? In Fig. S4(c) the C_2 points all lie between about -0.085 and -0.145 m-ohm cm, whereas C_4 crosses zero near 4 T; the discussion on p. 9 mentions only "the sign reversal of the four-fold contribution".
- **Q-3.** Do the 2 K three-band parameters reproduce the measured zero-field conductivity? Their sum e*sum(n_i mu_i) is about 1.5e3 S/cm, against about 2.3e2 S/cm from rho(2 K) of about 4.3 m-ohm cm in Fig. 2(a). The sigma_xx(B) data are not fitted.
- **Q-4.** Does the nonlinear Hall response contain an anomalous (magnetisation-driven) contribution? The paper does not discuss it for a compound with large Dy moments, a metamagnetic anomaly at 0.8 T and an AFM order, although it cites anomalous-Hall work on Dy and other RE half-Heuslers [21, 25, 26].
- **Q-5.** What is the evidence that 4 T marks the "crossover from the antiferromagnetic to the spin-polarized regime"? The heat-capacity text puts the suppression of AFM at about 3 T, M(B) has no anomaly near 4 T and reaches about 6 mu_B at 7 T, below the 10 mu_B saturation moment of Dy3+ (the paper compares with 10.48 mu_B, the effective paramagnetic moment).
- **Q-6.** Why is the AFM-specific reading of the high-field MR upturn preferred over ordinary orbital MR growing at mu*B of about 1-4 (the paper's own mobilities are 7e2-4.6e3 cm^2/Vs, i.e. mu*B of 0.6-4 at 9 T)? And why does the 4 K data, above T_N, show the same two-fold to four-fold crossover at about 4 T (Fig. 3(o), Fig. S4(d))?
- **Q-7.** Is the stated 2.2 K ordering the AFM state calculated? Only nonmagnetic and ferromagnetic phases are computed; the AFM structure of DyPtSb is not given or tested.
- **Q-8.** What is the lattice parameter (experimental and calculated), and is the sample phase pure? None is given. The calculated gap and band order change between 27 meV (MBJGGA, trivial), a zero-gap inverted structure (GGA) and 0.25 eV (MBJGGA, 1% compression).
- **Q-9.** What is the gap seen experimentally? The abstract and Sec. IV say narrow-gap semiconductor (27 meV, MBJGGA); Fig. S6 labels a band at about 2.4 eV "an estimate for the energy gap E_gap" and the DOS arrow "~2.5 eV"; no activation gap is extracted from rho(T).
- **Q-10.** The HLN prefactor "alpha comes in the order of 10^6" (SM p. 3) is presented as a "number of active conduction channels"; the Delta sigma data are in units of Ohm^-1 m^-1, four points per temperature are shown, and the fit range (below 0.5 T) approaches the 0.8 T metamagnetic anomaly. Is the HLN attribution distinguishable from magnetic-scattering and orbital contributions?
- **Q-11.** How good are the C_2/C_4 fits at 2 K, 7-9 T (Fig. S4(a))? The fitted curves visibly miss additional structure at 7 and 9 T, and no uncertainties, phases phi_2 and phi_4, or C_0 are given; C_2 and C_4 are plotted in m-ohm cm although Eq. (2) is written for Delta rho / rho_0.
- **Q-12.** Do the optical Drude parameters constrain the low-frequency response well, given a measurement limit of 130 cm^-1 close to the plasma edge (230-278 cm^-1), Drude width gamma of about 150-260 cm^-1, and two phonons at 130-150 cm^-1? No fit table, epsilon_infinity or extrapolation is given, and the optical sigma_dc is nearly flat (about 0.13-0.16e3 S/cm) while the transport sigma_dc varies from about 0.12 to 0.22e3 S/cm.
- **Q-13.** Is the T^2 Drude-weight scaling a fair test, given the Hall densities of about 1e18 cm^-3 (degenerate carriers)? The paper itself notes that multiband transport and a shifting chemical potential can mask Dirac contributions.
- **Q-14.** Are the cited sources for the optical and phonon statements appropriate? [45] and [47] concern MNiSn and NiTiSn and are cited for phonons "characteristic for members of the half-Heusler family, such as GdPtBi"; [53] (MCoSb) and [54] (LiSnAl, LiSiIn) are cited as "theoretical optical results" for "narrow-gap half-Heusler compounds"; [6] (HoPdBi) is cited for a combined omega_p and gamma evolution; [16] (2010) is cited for "recent findings for LuPtSb".
- **Q-15.** How many crystals were measured, and are the Hall, MR, AMR and optical data from the same crystal? The EDS composition (Dy 31.3, Pt 35, Sb 33.7 at.%) departs from 1:1:1 by about 2 at.% in Dy and Pt; at carrier densities near 1e18 cm^-3 off-stoichiometry can matter.
- **Q-16.** The statement that negative MR appears "in both transverse and longitudinal configurations with comparable magnitude" (p. 4-5): at 2 K the TMR stays negative to 9 T while the LMR reaches +30% (p. 5, Fig. 2(b), (c)); at which temperatures is the comparison made?
- **Q-17.** Fig. 3(n),(o) maps are built from six field values (2-9 T); how were they interpolated, and how precisely is "about 4 T" located?
- **Q-18.** Typographical and consistency points: "temperatures ranging from 450 K" (p. 5, presumably 4-50 K); Fig. 2(d) is not described in the caption; "Fermi surfaces" listed in the SM contents but not present; the Hall nonlinearity is "nearly linear above 120 K" (p. 5) and "below about 100 K" (p. 10); ref. [32] is "J. Phys. Commun." while the record is Communications Physics; ref. [11] is given as "Phys. B: Condens. Matter" while the record is Z. Phys. B.

No text addressed to a reviewer or to an AI system was found in the paper or in the supplementary pages.

## 10. Summary

The authors grew DyPtSb crystals from Bi flux and report an antiferromagnetic transition at 2.2 K, semiconductor-like resistivity with a maximum near 30 K, a nonlinear Hall effect interpreted as two or three carrier pockets, and a magnetoresistance that turns upward above about 4 T at 2 K. Angular magnetoresistance shows two-fold and four-fold components whose evolution is tied to the same field and read as a field-induced change of the Fermi surface. Infrared reflectivity shows a Drude response and a plasma edge but no linear-in-frequency conductivity, which they take as evidence against Dirac-like carriers. Band-structure calculations place the compound near a trivial/inverted boundary, sensitive to functional, lattice parameter and magnetisation direction.
