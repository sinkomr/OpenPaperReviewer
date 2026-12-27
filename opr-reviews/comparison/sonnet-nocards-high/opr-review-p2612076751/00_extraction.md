# Phase 0: Extraction

## 1. Bibliographic header

- Title: Anisotropic magnetotransport and optical response of the multiband low-carrier antiferromagnet DyPtSb
- Authors as printed: Snehashish Chatterjee, Abhinav Agarwal (equal contribution), Raphael Borkenhagen, Christine A. Kuntscher, Maciej J. Winiarski, Orest Pavlosiuk, Piotr Wisniewski, Dariusz Kaczorowski.
- Affiliations as printed: Institute of Low Temperature and Structure Research, Polish Academy of Sciences, Wroclaw, Poland; Experimentalphysik II, Institute of Physics, University of Augsburg, Germany.
- Venue: arXiv preprint, cond-mat.str-el, submitted 4 Dec 2026. The arXiv comment says "Published in Phys. Rev. B, 10 pages, 8 figures, 6 pages supplementary information". The arXiv record lists DOI 10.1103/lqnh-7d73; Crossref lists it as Physical Review B 114 (Sept 2026).
- Identifier: arXiv:2612.07675v1. Version reviewed: v1 (the 20-page PDF, which contains the main text and the supplementary material).
- Publicly available: yes.
- Notices on the landing page: the arXiv abstract page (https://arxiv.org/abs/2612.07675v1) shows no correction, expression of concern or retraction. The Crossref record for the DOI has no update-to or relation entries. No notice found.

## 2. Abstract (verbatim)

We report a combined study of the magnetic, electrical transport, optical reflectivity, and electronic properties of single-crystalline DyPtSb, a half-Heusler antiferromagnet that orders at 2.2 K. The electrical resistivity exhibits semiconductor-like behavior and the Hall response becomes strongly nonlinear at low temperatures, indicating multiband transport with hole and electron type pockets. Angular magnetoresistance measurements revealed occurrence of two-fold and four-fold symmetry components, both of which change sign near magnetic field of 4 T at 2 K, suggesting a field-induced modification of the electronic structure near the crossover from the antiferromagnetic to the spin-polarized regime. The optical spectroscopy revealed a temperature-dependent plasma edge and a Drude response, consistent with the bulk electrical transport data. In contrast to the characteristic feature of three-dimensional Dirac and Weyl semimetals, the optical conductivity of DyPtSb does not exhibit clear linear-in-frequency behavior at low energy. The results of ab-initio electronic band structure calculations revealed that the compound is a narrow-gap semiconductor, showing pronounced anisotropy of valence bands and strong sensitivity to magnetic polarization. DyPtSb was characterized as a multi-band low-carrier antiferromagnet whose electrical transport properties are closely tied to the evolution of its electronic structure.

## 3. Structure

| Section | Location | Content |
|---|---|---|
| I. Introduction | p. 1-2 | Rare-earth half-Heusler (HH) compounds; Bi versus Sb; motivation (origin of unusual magnetotransport: multiband transport, magnetic scattering, field-induced change of electronic structure) |
| II.A Experimental details | p. 2 | Bi-flux crystal growth, EDS, Laue, SQUID magnetometry, PPMS heat capacity and transport (rotator), FTIR reflectivity, Kramers-Kronig and Drude-Lorentz analysis |
| II.B Computational details | p. 2 | VASP, GGA and MBJGGA, GGA+U (Ueff = 8 eV) on Dy 4f, SOC, 16x16x16 k-mesh |
| III.A Thermodynamic properties | p. 2-3, Fig. 1 | chi(T), Curie-Weiss fit, M(B), heat capacity |
| III.B Electrical transport | p. 3-5, Figs. 2, S2, S3 | rho(T), transverse and longitudinal MR, WAL claim, Hall nonlinearity, 2- and 3-band fits |
| III.C Angular magnetoresistance | p. 5-6, Figs. 3, S4, S5 | rho(theta) at 2 and 4 K, two-fold and four-fold fit components |
| III.D Optical response | p. 5-8, Figs. 4, 5, S6 | reflectivity, loss function, sigma1, Drude-Lorentz fit, sigma_dc, omega_p, comparison with GdPtBi and Dirac/Weyl scaling |
| IV. Theoretical calculations | p. 8-9, Figs. 6-8, S7 | band structures (NM, FM; equilibrium and 1% compressed), magnetization-direction dependence, DOS |
| V. Discussion and conclusion | p. 10 | synthesis of the above |
| Supplementary S1-S6 | p. 11-20 of the PDF | EDS/Laue; HLN fits; Hall conductivity fits; AMR fits and second geometry; sigma1 and DOS; GGA bands |
| References | 64 entries | |

## 4. Figures, tables and equations

- Fig. 1: (a) chi(T) at 5 mT; (b) 1/chi vs T at 0.1 T with Curie-Weiss fit; (c) M(B) at 2-8 K, inset dM/dB at 2 K; (d) heat capacity to 200 K, inset low-T C(T) at 0-5 T. Supports TN, Curie-Weiss parameters, metamagnetic field, CEF Schottky hump, field suppression of order.
- Fig. 2: (a) rho(T) at 0, 3, 8 T; (b) transverse MR 2-300 K; (c) longitudinal MR 2-50 K; (d) Hall rho_xy(B). Supports the transport claims.
- Fig. 3: (a) geometry; (b)-(m) polar plots of rho(theta) at 2 K and 4 K; (n)-(o) B-theta maps. Supports the angular MR claims.
- Fig. 4: (a) reflectivity and loss function; (b) sigma1 with Drude-Lorentz fit (inset). Supports the optical claims.
- Fig. 5: (a) sigma_dc from optics and from transport; (b) omega_p, screened omega_p, scattering rate. Supports the "consistent with transport" claim and the Dirac-scaling argument.
- Fig. 6: MBJ band structures, NM and FM, equilibrium and 1% compressed. Fig. 7: FM bands for three magnetization directions. Fig. 8: DOS (FM, MBJ+U).
- Eq. 1: MR definition. Eq. 2: AMR fit function with C0, C2, C4 and phases. Eq. 3: sigma_dc = omega_p^2 eps0 / gamma. Eq. 4: omega_p = sqrt(n e^2 / (eps0 m*)).
- Supplement: Fig. S1 (structure, Laue, EDS, crystals); Eq. S1 and Fig. S2 (HLN fit); Eq. S2 and Fig. S3 (Hall conductivity fits and parameters); Figs. S4-S5 (AMR fits and a second geometry); Fig. S6 (sigma1 to 25000 cm^-1 and DOS inset); Fig. S7 (GGA bands).

## 5. Methods summary

- Samples: single crystals grown from Bi flux (Dy:Pt:Sb:Bi = 1:1:1:15, precursor arc melted with 10% extra Sb; 1100 C for 48 h, cooled to 700 C at 2 C/h, centrifuged). Crystals are about 1 mm cubes (Fig. S1d). EDS composition Dy:Pt:Sb = 31.3:35:33.7 (no uncertainty given). Laue diffraction for orientation. No powder or single-crystal XRD, lattice parameter, phase-purity check or Bi-inclusion check is described.
- Magnetization: MPMS XL, 1.8-300 K, to 7 T. Field directions stated as B parallel to [001].
- Heat capacity: relaxation method, PPMS with He3, 0.5-300 K; no lattice subtraction described.
- Transport: four-probe AC, PPMS with rotator, up to 9 T, 2-300 K, silver epoxy and 50 um silver wires on (001) crystals. MR symmetrized and Hall antisymmetrized. Sample dimensions, current, contact geometry and uncertainty in rho are not given. Hall: Drude fits of sigma_xy only.
- Angular MR: I along [010], field rotated in a plane (text: (010) plane; Fig. 3 caption: (001) plane; Fig. S4 caption: I along [100] and (100) plane; Fig. S5: I along [100], (010) plane). T = 2 K and 4 K. Fit with Eq. 2 (C0, C2, C4, two phases).
- Optics: Bruker Vertex 80v with Hyperion microscope, 130-18000 cm^-1; gold-coated area of the sample as reference; Lake Shore cryostat; Kramers-Kronig with Tanner's x-ray scattering function extension (low-frequency extrapolation not stated); Drude-Lorentz fit in RefFIT with one Drude term, two phonons and three Lorentz oscillators plus L4*. Screened plasma frequency from loss-function peak (Lorentz fit).
- Calculations: VASP, GGA and MBJGGA, GGA+U (Ueff = 8 eV) on Dy 4f, SOC, 600 eV cutoff, 16x16x16 k-points, equilibrium lattice from geometry optimization (value not given). Non-magnetic (NM) and ferromagnetic (FM) phases only; no AFM calculation. Treatment of Dy 4f in the NM calculation is not stated.
- Statistics and uncertainty: no uncertainties on TN, mu_eff, theta_P, fit parameters, carrier densities, mobilities, plasma frequencies or sample dimensions (error bars only on the optical parameters in Fig. 5b). One sample per measurement type is implied; number of crystals is not stated.

## 6. Supplementary material

Supplied (inside the PDF): S1-S6 as listed above. The supplement is complete as listed in its own contents; the contents say "Sec. S6 Fermi surfaces" while the section shown is titled "Electronic structure from GGA calculations" and no Fermi surface is shown. No ancillary files are listed on the arXiv page. Items the main text refers to that are not in the PDF: none found, other than any raw data or fitting code (not offered).

## 7. Data and code availability

No data availability or code availability statement is given. The acknowledgments name funding only.

## 8. Headline claims (title and abstract)

1. H1. Hall nonlinearity indicates multiband transport with hole and electron pockets (Abstract; Sec. III.B, "multiband low-carrier" in the title). Tier 2.
2. H2. The AMR has two-fold and four-fold components, "both of which change sign near ... 4 T at 2 K" (Abstract; Sec. III.C). Tier 2.
3. H3. This suggests a field-induced modification of the electronic structure near an AFM to spin-polarized crossover (Abstract; Secs. III.C, V). Tier 2.
4. H4. The optical spectroscopy shows a temperature-dependent plasma edge and a Drude response consistent with transport (Abstract; Sec. III.D, Fig. 5). Tier 2.
5. H5. sigma1 shows no clear linear-in-frequency behavior, unlike Dirac and Weyl semimetals (Abstract; Sec. III.D). Tier 2.
6. H6. Calculations show a narrow-gap semiconductor (Abstract; Sec. IV). Tier 2.
7. H7. Calculations show pronounced anisotropy of valence bands and strong sensitivity to magnetic polarization, offered as an account of the transport anisotropy (Abstract; Sec. IV). Tier 2.
8. H8. DyPtSb is a multiband low-carrier antiferromagnet whose transport is governed by multiband conduction and field-induced evolution of the electronic states (Abstract last sentence; Sec. V). Tier 2.
9. H9. DyPtSb lies near the boundary between trivial and inverted band order rather than being a topological semimetal (Sec. V). Tier 2.

No claim is tier 3: nothing in the paper exceeds an established benchmark or would overturn accepted understanding.

## 9. Open questions

- Q-1. Fig. 1(b): the fitted line gives a Curie constant different from the stated mu_eff = 10.41 muB (about 9.7 muB if read from the plotted slope). Which value is right?
- Q-2. Sec. III.C text places the field rotation in the (010) plane (B perpendicular to I), Fig. 3 caption says (001) plane, Fig. S4 says I along [100] with the (100) plane, and Fig. S5 uses the (010) plane with I along [100]. Which geometry produced Fig. 3?
- Q-3. The abstract and Sec. III.C say both C2 and C4 change sign near 4 T at 2 K; Fig. S4(c) seems to show C2 negative at all fields. Does C2 change sign?
- Q-4. The three-band fit parameters in S3 give a zero-field resistivity of about 0.65 mOhm cm, against about 4.3 mOhm cm measured at 2 K (Fig. 2a). How is this reconciled with a Drude fit of sigma_xy alone?
- Q-5. Is the low-field Hall dip (around 0.5-1 T in Fig. 2d, coinciding with the 0.8 T metamagnetic field) partly an anomalous Hall contribution?
- Q-6. At 2 K the sample is 0.2 K below the quoted TN and TN decreases with field; at what field does the sample leave the AFM state at 2 K and at 4 K? The 4 K AMR crossover occurs above TN.
- Q-7. Fig. S6 labels a 2.4-2.5 eV absorption band as "an estimate for the energy gap", while Sec. IV calculates a 27 meV gap. Which is meant?
- Q-8. The measured optical window starts at 130 cm^-1 and a single Drude term with gamma of about 260 cm^-1 is fitted. How well is the absence of a power law constrained, and how was the low-frequency Kramers-Kronig extrapolation made?
- Q-9. Fig. S3(f) shows fitted carrier densities and mobilities (4-50 K) that vary non-monotonically; the right axis of n_e is in units of 1e16 cm^-3 while n_e at 2 K is 9.18e17 cm^-3. Are these fits constrained?
- Q-10. Fig. 5(b) inset: the Drude scattering rate rises on cooling (about 150 to 260 cm^-1) while the Drude spectral weight also rises on cooling. Both are opposite to a thermally activated semiconductor picture used for rho(T). Which picture is intended?
- Q-11. No XRD, lattice parameter or phase-purity data are given for Bi-flux crystals; EDS gives Dy 31.3 and Pt 35 at.%. Are Bi inclusions or antisite disorder excluded?
- Q-12. No uncertainty is given for the EDS composition, mu_eff, theta_P, carrier densities, mobilities or sample geometry (needed to compare optical and dc conductivity).
- Q-13. Sec. IV states smaller Ueff values "are insufficient to shift the Dy 4f states away from the Fermi level"; where is this shown?
- Q-14. Ref. [32] is cited as J. Phys. Commun. 6, 346 (2023); the record found is Communications Physics 6, 346 (2023). Ref. [16] (2010) is called "recent findings".
- No text addressed to a reviewer or to an AI system was found in the paper.

## 10. Summary

The authors grew DyPtSb crystals from Bi flux and measured magnetization, heat capacity, resistivity, Hall effect, angular magnetoresistance and infrared reflectivity, and ran band-structure calculations. They find antiferromagnetic order at 2.2 K, a resistivity maximum near 30 K, a nonlinear low-temperature Hall effect fitted with two or three carrier pockets, a magnetoresistance feature near 4 T at 2 K and a matching change in the angular magnetoresistance, a Drude optical response with no clear linear-in-frequency conductivity, and a calculated narrow gap that depends strongly on the functional and on magnetization. They conclude that DyPtSb is a multiband low-carrier antiferromagnet whose transport reflects field-induced changes of the electronic structure and that it lies near the trivial-to-inverted boundary.
