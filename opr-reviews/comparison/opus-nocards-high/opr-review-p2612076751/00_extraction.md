# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Anisotropic magnetotransport and optical response of the multiband low-carrier antiferromagnet DyPtSb
- **Authors (as printed):** Snehashish Chatterjee, Abhinav Agarwal, Raphael Borkenhagen, Christine A. Kuntscher, Maciej J. Winiarski, Orest Pavlosiuk, Piotr Wiśniewski, Dariusz Kaczorowski (first two marked as equal contribution)
- **Affiliations (as printed):** (1) Institute of Low Temperature and Structure Research, Polish Academy of Sciences, Wrocław, Poland; (2) Experimentalphysik II, Institute of Physics, University of Augsburg, Germany
- **Venue:** arXiv preprint, cond-mat.str-el. The arXiv comments field says "Published in Phys. Rev. B, 10 pages, 8 figures, 6 pages supplementary information"; the related DOI is 10.1103/lqnh-7d73 (Crossref record: Physical Review B 114, 154412, issued 2026-09-14).
- **Identifier:** arXiv:2612.07675
- **Version reviewed:** v1, submitted 4 Dec 2026 (the PDF supplied, 20 pages: 10 pages main text, 7 pages Supplementary Information, 2 pages of references)
- **Publicly available:** yes (arXiv)
- **Notices:** The arXiv landing page (https://arxiv.org/abs/2612.07675v1, opened 2026-12-15) shows one version and no withdrawal or comment of correction. The Crossref record of the published DOI shows no update (correction or retraction) relation. None found.

## 2. Abstract (verbatim)

"We report a combined study of the magnetic, electrical transport, optical reflectivity, and electronic properties of single-crystalline DyPtSb, a half-Heusler antiferromagnet that orders at 2.2 K. The electrical resistivity exhibits semiconductor-like behavior and the Hall response becomes strongly nonlinear at low temperatures, indicating multiband transport with hole and electron type pockets. Angular magnetoresistance measurements revealed occurrence of two-fold and four-fold symmetry components, both of which change sign near magnetic field of 4 T at 2 K, suggesting a field-induced modification of the electronic structure near the crossover from the antiferromagnetic to the spin-polarized regime. The optical spectroscopy revealed a temperature-dependent plasma edge and a Drude response, consistent with the bulk electrical transport data. In contrast to the characteristic feature of three-dimensional Dirac and Weyl semimetals, the optical conductivity of DyPtSb does not exhibit clear linear-in-frequency behavior at low energy. The results of ab-initio electronic band structure calculations revealed that the compound is a narrow-gap semiconductor, showing pronounced anisotropy of valence bands and strong sensitivity to magnetic polarization. DyPtSb was characterized as a multi-band low-carrier antiferromagnet whose electrical transport properties are closely tied to the evolution of its electronic structure."

## 3. Structure

| Section | Location | Content |
|---|---|---|
| I. Introduction | pp. 1-2 | Rare-earth half-Heuslers, Bi vs Sb compounds, motivation: roles of multiband transport, magnetic scattering and field-induced electronic changes |
| II.A Experimental details | p. 2 | Bi-flux growth, EDS, Laue, SQUID, heat capacity, transport (PPMS, rotator), infrared reflectivity and KK analysis |
| II.B Computational details | p. 2 | VASP, GGA and MBJGGA, GGA+U (Ueff = 8 eV) on Dy 4f, SOC, optimized lattice parameter, 600 eV cutoff, 16x16x16 mesh |
| III.A Thermodynamic properties | pp. 2-3, Fig. 1 | TN = 2.2 K, Curie-Weiss fit, metamagnetic anomaly at 0.8 T, heat capacity, Schottky hump, field suppression of TN |
| III.B Electrical transport | pp. 3-5, Fig. 2 | rho(T) in 0, 3, 8 T; TMR and LMR; WAL; origin of negative MR; Hall resistivity and multiband fits |
| III.C Angular magnetoresistance | pp. 5-6, Fig. 3, Figs. S4-S5 | AMR polar plots at 2 and 4 K, harmonic fit (Eq. 2), C2 and C4 versus field, contour maps |
| III.D Optical response | pp. 5-8, Figs. 4-5 | reflectivity, loss function, sigma1, Drude-Lorentz fit, sigma_dc, plasma frequencies, scattering rate, comparison with Dirac/Weyl scaling |
| IV. Theoretical calculations | pp. 8-9, Figs. 6-8, Fig. S7 | NM and FM band structures with MBJGGA and GGA, lattice compression, magnetization-direction dependence, DOS |
| V. Discussion and conclusion | p. 10 | Synthesis: multiband transport plus field-induced change near 4 T, proximity to band inversion |
| Supplementary Information | SI pp. 1-7 | S1 structure/EDS/Laue; S2 WAL (HLN); S3 Hall conductivity fits; S4 AMR fits; S5 sigma1 and DOS; S6 GGA bands |
| References | pp. 8-10 of the SI pagination | 64 entries; [35] is the Supplemental Material placeholder |

## 4. Figures, tables and numbered equations

- **Fig. 1(a)** chi(T) at 5 mT, B || [001], 2-4 K: peak near 2.2-2.3 K. Basis of TN (headline H1).
- **Fig. 1(b)** chi^-1(T) at 0.1 T, 0-300 K, with Curie-Weiss line. Basis of mu_eff = 10.41 muB, theta_P = -14 K.
- **Fig. 1(c)** M(B) at 2, 4, 6, 8 K to 7 T; inset dM/dB at 2 K with maximum at Bc = 0.8 T. Basis of the metamagnetic transition and of "approximately 6 muB in 7 T".
- **Fig. 1(d)** C(T) 2-200 K with 3nR line; inset C(T) 0.5-6 K in 0, 1, 2, 3, 5 T. Basis of bulk AFM, Schottky hump near 8 K, field suppression of TN.
- **Fig. 2(a)** rho(T) at 0, 3, 8 T (I perpendicular to B || [001]), 2-300 K; maximum near 30-40 K (T0). Basis of "semiconductor-like" resistivity (H2).
- **Fig. 2(b)** TMR(B) at 2, 4, 8, 20, 30, 50, 100, 300 K; **Fig. 2(c)** LMR(B) at 2, 2.5, 3, 4, 8, 15, 35, 50 K. Basis of the MR minimum/upturn near "4 T" (H11).
- **Fig. 2(d)** rho_xy(B) 0-9 T at 2-120 K, inset low-field. Basis of nonlinear Hall (H3).
- **Fig. 3(a)** AMR geometry schematic; **(b)-(m)** polar plots of rho(theta) at 2 K and 4 K, 2-9 T; **(n)-(o)** B-theta contour maps. Basis of AMR claims (H4).
- **Fig. 4(a)** reflectivity 5-295 K with loss-function inset; **Fig. 4(b)** sigma1(omega) with 5 K Drude-Lorentz decomposition inset. Basis of plasma edge, Drude response, absence of linear sigma1 (H6, H7).
- **Fig. 5(a)** sigma_dc from optics (Eq. 3) and from transport versus T; **Fig. 5(b)** omega_p and omega_p^scr versus T, inset gamma(T). Basis of "consistent with transport" (H6) and of the Dirac-scaling argument.
- **Fig. 6** MBJGGA(+U) bands, NM and FM, equilibrium and 1% reduced lattice. Basis of narrow-gap claim (H8).
- **Fig. 7** MBJGGA+U FM bands along L-Gamma-X for magnetization along [001], [011], [111]. Basis of band anisotropy (H9).
- **Fig. 8** MBJGGA+U total and partial DOS, FM phase.
- **Fig. S1** crystal model, Laue pattern along [001], EDS spectrum with SEM inset, optical image of crystals (upper face said to be (100)).
- **Fig. S2** Delta sigma_xx^L at 2, 4, 8, 15 K below 0.4 T with HLN fits; inset L_phi(T).
- **Fig. S3(a)-(e)** sigma_xy(B) at 2, 4, 8, 30, 50 K with fits; **(f)** n_h, n_e, mu_h, mu_e at 4-50 K.
- **Fig. S4(a),(b)** rho(theta) at 2 K and 4 K with Eq. 2 fits; **(c),(d)** C2 and C4 versus field. Basis of the sign-change statement (H4).
- **Fig. S5** rho(theta) with I || [100], B rotating in (010) plane at 2 K and 4 K (not discussed in the main text).
- **Fig. S6** sigma1 at 5 K to 25000 cm^-1 with DOS inset; caption gives "Egap approximately 2.5 eV" (not referred to in the main text).
- **Fig. S7** GGA(+U) bands, NM and FM, equilibrium and 1% compressed.
- **Eq. (1)** MR definition. **Eq. (2)** AMR harmonic expansion with C0, C2, C4 and phases. **Eq. (3)** sigma_dc = omega_p^2 eps0 / gamma. **Eq. (4)** omega_p = sqrt(n e^2 / eps0 m*). **SI Eq. 1** HLN formula. **SI Eq. 2** multiband sigma_xy.

## 5. Methods summary

- **Samples.** Single crystals grown from Bi flux (Dy:Pt:Sb:Bi = 1:1:1:15, 10% extra Sb in the precursor, 1100 C for 48 h, cooled 2 C/h to 700 C, centrifuged). Composition by EDS Dy:Pt:Sb = 31.3:35:33.7 (no uncertainty, no statement on residual Bi). Orientation by Laue. Crystal dimensions: about 1 mm from the photo (Fig. S1(d)); the dimensions and geometry of the transport bars are not stated. No powder XRD and no lattice parameter are reported. How many crystals were measured, and whether the same crystal was used for MR, Hall, AMR and optics, is not stated.
- **Magnetization.** MPMS XL SQUID, 1.8-300 K, up to 7 T, B || [001]. Demagnetization correction not mentioned. Curie-Weiss fit range 100-300 K; fit form (with or without a temperature-independent term) not stated; no uncertainties.
- **Heat capacity.** PPMS relaxation method with He3 option, 0.5-300 K. No phonon reference or Schottky fit.
- **Transport.** Four-probe AC in PPMS with rotator, 2-300 K, up to 9 T; silver epoxy, 50 um silver wires; crystals with (001) surface. MR symmetrized, Hall antisymmetrized. Current direction for Fig. 2 given only as "I perpendicular to B || [001]". Field-sweep rates, temperature stability and excitation current not stated.
- **AMR.** I || [010], B rotated in the (010) plane according to the text (Fig. 3 caption says (001) plane; Fig. S4 caption says I || [100], B in (100) plane), at 2 K and 4 K, 2-9 T. Fitted with Eq. 2; whether the phases were free or fixed is not stated; C2 and C4 plotted in mOhm cm though Eq. 2 is written for Delta rho / rho0. No uncertainties on fit parameters.
- **Hall analysis.** sigma_xy = rho_xy/(rho_xx^2 + rho_xy^2); fitted with a two-band model (4-50 K) and a three-band model (2 K). Whether rho_xx(B) or rho_xx(0) was used, whether sigma_xx was fitted simultaneously, and whether an anomalous Hall term was considered, are not stated. No uncertainties.
- **WAL.** HLN formula fitted to Delta sigma_xx^L below 0.4 T at 2-15 K (four non-zero field points per curve in Fig. S2).
- **Optics.** Bruker Vertex 80v FTIR with Hyperion microscope, 130-18000 cm^-1 (0.02-2.23 eV), gold-coated reference on polished ab-surface, Lake Shore cryostat. KK analysis with Tanner's routines [36]; low- and high-frequency extrapolations not described. Drude-Lorentz fit with RefFIT [37]: one Drude, two phonons, L1-L3 plus a high-energy L4*. Fit parameters other than omega_p, omega_p^scr and gamma are not tabulated. Error bars appear only on omega_p^scr in Fig. 5(b).
- **Calculations.** VASP [38-40], PBE-GGA [41] and MBJ [42], GGA+U with Ueff = 8 eV on Dy 4f, SOC included, lattice parameter from geometry optimization (value and functional for the optimization not stated), 600 eV cutoff, 16x16x16 k-mesh. How the "nonmagnetic" phase treats the partly filled Dy 4f shell (open core or otherwise) is not stated. FM configuration used for the magnetic calculations; no AFM calculation. No Fermi-surface or transport calculation.
- **Statistics.** No sample counts, no repeat measurements, no uncertainties on any fitted transport or AMR parameter.

## 6. Supplementary material

The Supplementary Information (Secs. S1-S6, Figs. S1-S7) is included in the supplied PDF. The arXiv landing page lists no ancillary files. Items referred to in the text that are not present: the SI contents list announces "Sec. S6 Fermi surfaces", but S6 contains GGA band structures and no Fermi surfaces; the reference [35] says the SI also contains "Ref. [6, 29]". Nothing a headline claim depends on appears to be missing.

## 7. Data and code availability

No data-availability or code-availability statement appears in the paper.

## 8. Headline claims

| # | Claim (short) | Location | Tier |
|---|---|---|---|
| H1 | DyPtSb is an antiferromagnet that orders at 2.2 K | Abstract; Sec. III.A, Fig. 1 | 1 |
| H2 | The resistivity is semiconductor-like | Abstract; Fig. 2(a) | 1 |
| H3 | Strongly nonlinear Hall at low T indicates multiband transport with hole and electron pockets | Abstract; Sec. III.B; Fig. 2(d), Fig. S3 | 2 |
| H4 | AMR has two-fold and four-fold components, both of which change sign near 4 T at 2 K | Abstract; Sec. III.C; Fig. 3, Fig. S4 | 2 |
| H5 | This suggests a field-induced modification of the electronic structure near the AFM to spin-polarized crossover | Abstract; Secs. III.C, IV, V | 2 |
| H6 | Optics shows a T-dependent plasma edge and Drude response consistent with transport | Abstract; Sec. III.D; Figs. 4, 5 | 1 |
| H7 | sigma1 shows no clear linear-in-frequency behavior at low energy | Abstract; Sec. III.D; Fig. 4(b) | 2 |
| H8 | Calculations show the compound is a narrow-gap semiconductor | Abstract; Sec. IV; Fig. 6 | 2 |
| H9 | Calculations show pronounced valence-band anisotropy and strong sensitivity to magnetic polarization | Abstract; Sec. IV; Figs. 6, 7 | 2 |
| H10 | MR and AMR identify a common characteristic field near 4 T | Abstract; Secs. III.B-C, V | 2 |
| H11 | DyPtSb is a multiband low-carrier AFM whose transport is closely tied to the evolution of its electronic structure | Abstract; Sec. V | 2 |
| H12 | DyPtSb lies close to the boundary between trivial and inverted electronic structures | Secs. IV, V | 2 |

## 9. Open questions

- Q-1. The abstract and Sec. III.C say both C2 and C4 change sign near 4 T at 2 K. Does Fig. S4(c), where C2 is plotted on an axis running from -0.08 to -0.15 mOhm cm, show a sign change of C2?
- Q-2. Which plane does the field rotate in for Fig. 3? The text says (010) with B always perpendicular to I || [010]; the Fig. 3 caption says (001); Fig. S4 says I || [100] with B in (100).
- Q-3. With I || [010] and B rotating in the (010) plane of a cubic (F-43m) crystal, B || [001] and B || [100] are equivalent by symmetry in the paramagnetic phase. Where does a large two-fold component at 4 K (above TN = 2.2 K) come from: sample shape and demagnetization, misalignment, or something else? Sample dimensions are not given.
- Q-4. Is mu_eff = 10.41 muB consistent with the slope of the Curie-Weiss line in Fig. 1(b)? Why is the Dy3+ free-ion value given as 10.48 muB, and why is the 7 T magnetization compared with mu_eff and not with gJ*J?
- Q-5. Are the rho(T) curves at 3 T and 8 T in Fig. 2(a) consistent with the isothermal TMR in Fig. 2(b), for example at 100 K?
- Q-6. Do the three-band carrier densities and mobilities at 2 K reproduce the measured zero-field resistivity?
- Q-7. Are the sigma_xy magnitudes at 30 K and 50 K in Fig. S3 consistent with rho_xy and rho_xx in Fig. 2?
- Q-8. No fitted parameter (carrier densities, mobilities, C2, C4, alpha, L_phi, most Drude-Lorentz parameters) has an uncertainty. How well determined are they?
- Q-9. Was an anomalous Hall contribution proportional to M considered at 2-8 K, where M(B) is strongly nonlinear?
- Q-10. Fig. S6 gives "Egap approximately 2.5 eV" from a band peaking near 2.4 eV, above the measured upper limit of 2.23 eV, while Sec. IV gives a 27 meV gap. Which is meant?
- Q-11. What is the experimental lattice parameter, and what was the optimized one? The calculated gap changes from 27 meV to 0.25 eV for a 1% change.
- Q-12. How is the partly filled Dy 4f shell treated in the "nonmagnetic" calculation?
- Q-13. Is the HLN (two-dimensional) formula with alpha of order 10^6, fitted to four field points, a meaningful test of weak antilocalization in a bulk antiferromagnet with a metamagnetic transition at 0.8 T?
- Q-14. How many crystals were measured, and were MR, Hall, AMR and optics on the same crystal?
- Q-15. Was residual or incorporated Bi from the flux checked?
- Q-16. The SI contents list "Sec. S6 Fermi surfaces"; the section contains band structures only. Is a Fermi-surface section missing?
- Q-17. The temperature above which the Hall response is single-carrier or "hole-dominated" is given as 50 K, 100 K and 120 K in different places. Which is meant?
- Q-18. At 2 K the LMR minimum is near 2.5-3 T and the TMR minimum near 4-5 T (Fig. 2(b),(c)). Is "4 T" a common field for both?
- Q-19. No data or code availability statement.
- Q-20. Fig. S5 caption refers to panels (c) and (d) that are labelled (b) and (c); Fig. S5 is never discussed.
- Q-21. The sign of C2 and C4 in Eq. 2 is only defined if the phases phi2, phi4 are fixed; were they? Why are C2 and C4 in mOhm cm when Eq. 2 is dimensionless?
- No text addressed to a reviewer or an AI system was found in the paper.

## 10. Summary

The paper reports single crystals of the half-Heusler compound DyPtSb grown from bismuth flux. Magnetization and heat capacity show antiferromagnetic order at 2.2 K, suppressed by fields of a few tesla. The resistivity rises on cooling to a maximum near 35 K and then falls; the Hall signal is nonlinear at low temperature, which the authors fit with two or three carrier pockets of order 10^18 cm^-3. Magnetoresistance at 2 K turns upward again at high field, and the angular dependence of resistance at 2 and 4 K contains two-fold and four-fold parts whose balance changes near 4 T. Infrared spectra show a small Drude response whose implied dc conductivity follows the transport trend, and no linear-in-frequency conductivity of the kind seen in GdPtBi. Band-structure calculations give a narrow gap (or a band inversion, depending on functional and magnetic state) and bands that depend on the magnetization direction. The authors conclude that transport is governed by multiband conduction plus field-induced changes of the electronic structure.
