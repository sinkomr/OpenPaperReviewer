# Phase 0: Extraction

## 1. Bibliographic header

- **Title (as printed):** Anisotropic magnetotransport and optical response of the multiband low-carrier antiferromagnet DyPtSb
- **Authors (as printed):** Snehashish Chatterjee, Abhinav Agarwal, Raphael Borkenhagen, Christine A. Kuntscher, Maciej J. Winiarski, Orest Pavlosiuk, Piotr Wisniewski, Dariusz Kaczorowski
- **Affiliations (as printed):** Institute of Low Temperature and Structure Research, Polish Academy of Sciences, Wroclaw, Poland; Experimentalphysik II, Institute of Physics, University of Augsburg, Germany
- **Server and identifier:** arXiv:2612.07675v1 [cond-mat.str-el], submitted 4 Dec 2026. The arXiv comments field reads "Published in Phys. Rev. B, 10 pages, 8 figures, 6 pages supplementary information"; the arXiv record lists DOI 10.1103/lqnh-7d73.
- **Version reviewed:** v1 (the 20-page PDF supplied: 10 pages main text, then 8 pages of supplementary information with Figs. S1 to S7, then the reference list).
- **Publicly available:** yes (arXiv).
- **Notices:** the landing page https://arxiv.org/abs/2612.07675v1 was opened on 2026-12-15. It carries no correction, expression of concern or retraction notice. No ancillary files are listed on it.

## 2. Abstract (verbatim)

We report a combined study of the magnetic, electrical transport, optical reflectivity, and electronic properties of single-crystalline DyPtSb, a half-Heusler antiferromagnet that orders at 2.2 K. The electrical resistivity exhibits semiconductor-like behavior and the Hall response becomes strongly nonlinear at low temperatures, indicating multiband transport with hole and electron type pockets. Angular magnetoresistance measurements revealed occurrence of two-fold and four-fold symmetry components, both of which change sign near magnetic field of 4 T at 2 K, suggesting a field-induced modification of the electronic structure near the crossover from the antiferromagnetic to the spin-polarized regime. The optical spectroscopy revealed a temperature-dependent plasma edge and a Drude response, consistent with the bulk electrical transport data. In contrast to the characteristic feature of three-dimensional Dirac and Weyl semimetals, the optical conductivity of DyPtSb does not exhibit clear linear-in-frequency behavior at low energy. The results of ab-initio electronic band structure calculations revealed that the compound is a narrow-gap semiconductor, showing pronounced anisotropy of valence bands and strong sensitivity to magnetic polarization. DyPtSb was characterized as a multi-band low-carrier antiferromagnet whose electrical transport properties are closely tied to the evolution of its electronic structure.

## 3. Structure

| Section | Location | Content |
|---|---|---|
| I Introduction | p. 1-2 | Rare-earth half-Heusler (HH) background; Bi vs Sb; motivation (multiband vs magnetic scattering vs field-induced band change) |
| II.A Experimental details | p. 2 | Flux growth, EDS, Laue, MPMS, PPMS heat capacity, transport with rotator, FTIR reflectivity, Kramers-Kronig, RefFIT |
| II.B Computational details | p. 2 | VASP, GGA and MBJGGA, GGA+U (Ueff = 8 eV on Dy 4f), SOC |
| III.A Thermodynamic properties | p. 2-3, Fig. 1 | chi(T), Curie-Weiss, M(B), metamagnetic anomaly, heat capacity, Schottky hump, field dependence of TN |
| III.B Electrical transport | p. 3-5, Fig. 2 | rho(T), transverse and longitudinal MR, WAL claim, negative MR origin, Hall nonlinearity, multiband fits |
| III.C Angular magnetoresistance | p. 5-6, Fig. 3 | Polar plots, harmonic fit (Eq. 2), 2-fold and 4-fold components, 4 T scale |
| III.D Optical response | p. 5-8, Figs. 4, 5 | Reflectivity, plasma edge, sigma1, Drude-Lorentz fit, no linear-in-frequency sigma1, sigma_dc comparison, Drude weight vs T, Dirac/Weyl comparison |
| IV Theoretical calculations | p. 8-9, Figs. 6-8 | MBJGGA band structure, gap 27 meV, lattice compression, FM phase, magnetization-direction dependence, DOS |
| V Discussion and conclusion | p. 10 | Synthesis of the above; proximity to trivial/inverted boundary |
| Supplementary S1-S6 | p. 11-18 | Structure, EDS, WAL fit, Hall fits, angular fits, optical conductivity to 3 eV, GGA bands |
| References | p. 19-20 | [1]-[64] |

## 4. Figures, tables and numbered equations

- **Fig. 1 (a-d):** chi(T) at 5 mT; chi^-1(T) with Curie-Weiss fit; M(B) at 2-8 K with dM/dB inset (Bc = 0.8 T); C(T) with TN, Schottky hump at 8 K and low-T C(T,B) inset. Supports TN, mu_eff, theta_P, metamagnetic field, AFM suppression near 3 T.
- **Fig. 2 (a-d):** rho(T) at 0, 3, 8 T; transverse MR (2-300 K); longitudinal MR (2-50 K); rho_xy(B) 2-120 K with low-field inset. Supports semiconductor-like rho(T), MR sign changes and the ~4 T feature, Hall nonlinearity.
- **Fig. 3 (a-o):** geometry; polar plots of rho(theta) at 2 K and 4 K; B-theta colour maps. Supports 2-fold to 4-fold crossover.
- **Fig. 4 (a-b):** reflectivity with loss-function inset; sigma1 with Drude-Lorentz decomposition inset. Supports plasma edge, Drude term, absence of linear sigma1.
- **Fig. 5 (a-b):** dc conductivity from Drude parameters vs transport; omega_p, screened omega_p, scattering rate gamma vs T.
- **Fig. 6 (a-d):** MBJGGA bands, NM and FM, equilibrium and 1% compressed. Supports gap 27 meV, trivial order, FM Gamma6/Gamma8 inversion.
- **Fig. 7 (a-d):** FM bands for magnetization along [001], [011], [111]. Supports "pronounced anisotropy".
- **Fig. 8:** FM total and partial DOS (MBJGGA+U).
- **Eq. 1:** MR definition. **Eq. 2:** Delta rho/rho0 = C0 + C2 cos(2 theta + phi2) + C4 cos(4 theta + phi4). **Eq. 3:** sigma_dc = omega_p^2 eps0 / gamma. **Eq. 4:** omega_p = sqrt(n e^2 / (eps0 m*)).
- **Supplement:** Fig. S1 (structure, Laue, EDS, crystal photo); Eq. S1 and Fig. S2 (HLN fit, B < 0.5 T, four field points per temperature); Eq. S2 and Fig. S3 (Hall conductivity fits, carrier parameters); Fig. S4 (AMR fits and C2, C4 vs B); Fig. S5 (second geometry, no fits, not discussed in the main text); Fig. S6 (sigma1 to 25000 cm^-1, "Egap approx 2.5 eV"); Fig. S7 (GGA bands).

## 5. Methods summary

- **Samples.** Single crystals grown from Bi flux (Dy:Pt:Sb:Bi = 1:1:1:15, precursor with 10% extra Sb, 1100 C for 48 h, cooled to 700 C at 2 C/h, centrifuged). EDS composition Dy:Pt:Sb = 31.3:35:33.7 ("close to the nominal stoichiometry"). Laue diffraction for quality and orientation. Number of crystals and which crystal was used for which measurement: not stated.
- **Magnetization.** MPMS XL SQUID, 1.8-300 K, up to 7 T, B along [001].
- **Heat capacity.** PPMS relaxation method with He3 insert, 0.5-300 K; shown 2-200 K.
- **Transport.** Four-probe AC in a PPMS with rotator, up to 9 T, 2-300 K; silver epoxy and 50 um silver wires on (001) surface; MR symmetrized and Hall antisymmetrized to remove contact misalignment. Current density, frequency, sample dimensions and geometric factors: not stated. Treatment of angular scans (symmetrization, offset removal, Hall pickup): not stated.
- **Optics.** Bruker Vertex 80v with Hyperion microscope, 130-18000 cm^-1; polished ab-surface partly gold-coated as reference; Lake Shore optical cryostat; Kramers-Kronig by Tanner's routines [36]; Drude-Lorentz analysis with RefFIT [37]. Extrapolations below 130 cm^-1 and above 18000 cm^-1 used in Kramers-Kronig: not stated. Fit parameters (Drude and Lorentz values, eps_inf): only partly shown (Fig. 5).
- **Calculations.** VASP; GGA and MBJGGA; GGA+U with Ueff = 8 eV on Dy 4f; SOC; 600 eV cutoff; 16x16x16 k-mesh; equilibrium lattice parameter from geometry optimization (value not given). Magnetic configurations computed: nonmagnetic (NMO) and ferromagnetic (FM) only; the AFM ground state is not computed. How Dy 4f states are treated in the "nonmagnetic" calculation: not stated.
- **Analysis.** Hikami-Larkin-Nagaoka fit of longitudinal magnetoconductivity for B < 0.5 T (S2); semiclassical multiband Drude fits of sigma_xy = rho_xy/(rho_xx^2 + rho_xy^2) (S3); harmonic fit of AMR (Eq. 2) with free phases.
- **Statistics, uncertainties.** No uncertainties are given on mu_eff, theta_P, carrier densities, mobilities, omega_p, gamma, L_phi, alpha, C2, C4 or the 4 T field scale. Error bars appear only on omega_p and omega_p^scr in Fig. 5b.

## 6. Supplementary material

- **Supplied** (inside the PDF, pages 11-18): S1 structural characterization (Fig. S1), S2 weak antilocalization (Fig. S2), S3 Hall conductivity (Fig. S3), S4 angular variation of resistivity (Figs. S4, S5), S5 optical conductivity and DOS (Fig. S6), S6 GGA electronic structure (Fig. S7).
- **Referred to in the main text but not supplied:** none found. Reference [35] says the Supplemental Material is "at [URL will be inserted by publisher]" and lists content including "Ref. [6, 29]"; the PDF contains the content listed, apart from that.
- **Mislabelled in the supplement:** the contents list calls S6 "Fermi surfaces" while the section is titled "Electronic structure from GGA calculations" and shows band plots; no Fermi surface is shown anywhere.

## 7. Data and code availability

No data availability or code availability statement is given. The acknowledgment lists funding and computing resources only.

## 8. Headline claims

| # | Claim (location) | Tier |
|---|---|---|
| H1 | DyPtSb is a multiband low-carrier AFM: "the Hall response becomes strongly nonlinear at low temperatures, indicating multiband transport with hole and electron type pockets" (Abstract; Sec. III.B; Sec. V) | 2 |
| H2 | "Angular magnetoresistance measurements revealed occurrence of two-fold and four-fold symmetry components, both of which change sign near magnetic field of 4 T at 2 K" (Abstract; Sec. III.C; Fig. S4) | 2 |
| H3 | The ~4 T scale marks a "field-induced modification of the electronic structure near the crossover from the antiferromagnetic to the spin-polarized regime", i.e. "reconstruction of Fermi surface" (Abstract; Sec. III.B-C; Sec. V) | 3 |
| H4 | "The optical spectroscopy revealed a temperature-dependent plasma edge and a Drude response, consistent with the bulk electrical transport data" (Abstract; Sec. III.D; Fig. 5) | 2 |
| H5 | "The optical conductivity of DyPtSb does not exhibit clear linear-in-frequency behavior at low energy", and DyPtSb "lacks the three-fold band crossings present in GdPtBi" (Abstract; Sec. III.D) | 2 |
| H6 | DyPtSb "is a narrow-gap semiconductor, showing pronounced anisotropy of valence bands and strong sensitivity to magnetic polarization" (Abstract; Sec. IV; Figs. 6-7) | 2 |
| H7 | The band anisotropy "can account for the observed transport anisotropy" (Sec. IV) and the calculations "provide a consistent framework" for the field-dependent transport (Sec. IV) | 3 |
| H8 | "The resistivity exhibits semiconductor-like behavior" (Abstract) and TN = 2.2 K (Abstract; Fig. 1) | 1 |
| H9 | Transport properties "are governed by the combined influence of multiband conduction and magnetic-field-induced evolution of the electronic states" (Sec. V) | 3 |

## 9. Open questions

- **Q-1.** The abstract says both the two-fold and four-fold components "change sign near ... 4 T at 2 K". Fig. S4(c) shows C2 negative at all fields from 2 to 9 T. Is the sign change of C2 shown anywhere?
- **Q-2.** Can the three-band parameters at 2 K (n_h1 = 1.3e18, n_h2 = 1.16e18, n_e = 9.18e17 cm^-3; mu = 691, 3873, 4571 cm^2/Vs) reproduce the measured zero-field resistivity (about 4.3 mOhm cm at 2 K, Fig. 2a) and the measured MR? Their sum e*sum(n_i mu_i) gives a much larger conductivity.
- **Q-3.** The Hall nonlinearity at 2 K has its extremum near 0.7-0.8 T, close to the metamagnetic field Bc = 0.8 T. Was an anomalous Hall contribution (known in the closely related DyPtBi, refs [21], [25]) considered and excluded?
- **Q-4.** Is the "4 T" scale the same at 2 K (below TN) and 4 K (above TN = 2.2 K)? At 4 K the 2-fold to 4-fold crossover also occurs near 4 T, where there is no AFM order.
- **Q-5.** In a cubic F-43m crystal with I along a 4-fold axis and B rotating in the plane normal to I, which sources of a 2-fold component are expected (misalignment, sample shape, magnetic anisotropy, contact pickup)? The fit phases phi2 and phi4 are not reported, so is the "sign" of C2 or C4 distinguishable from a pi phase shift?
- **Q-6.** The text says the AMR plane is (010) (Sec. III.C), the Fig. 3 caption says (001), Fig. S4 is described as "I || [100], B in (100) plane", and Fig. S5 as "I || [100], B in (010) plane" while its drawing shows B rotating in a plane normal to I. Which geometry is which, and is Fig. S5 a different measurement that should be discussed?
- **Q-7.** The HLN prefactor alpha is stated as "of the order of 10^6" with no unit and sign, from four field points per temperature in B < 0.5 T, a range that contains the rise toward the 0.8 T metamagnetic feature. Is the cusp WAL or magnetic scattering?
- **Q-8.** The Drude scattering rate in Fig. 5b increases from about 150 cm^-1 at 295 K to about 260 cm^-1 below 35 K, and the lowest measured frequency is 130 cm^-1. How well is the Drude term constrained, and how do omega_p and gamma trade off against the broad L1 oscillator?
- **Q-9.** The optical dc conductivity varies by about 25% over 5-295 K while the transport conductivity varies by a factor of about 1.9. Is "consistent with the bulk electrical transport data" a statement about trend only?
- **Q-10.** Fig. S6 labels the 2.4-2.5 eV absorption band as the "energy gap Egap", while the main text uses a calculated gap of 27 meV. The measured range ends at 18000 cm^-1 (2.23 eV) but sigma1 is plotted to 25000 cm^-1. What fixes the band position beyond the data?
- **Q-11.** The text compares the FM calculations (Dy 4f moments fully polarized) with transport at about 4 T, where M(7 T) is about 6 mu_B of a possible 10 mu_B. Does the FM calculation represent the state at 4 T? Is the AFM state computed?
- **Q-12.** Sec. IV cites LuPtSb [16] as a "recent finding" of trivial band order. [16] is dated 2010 and [62] (MBJ, 2010) lists LuPtSb among inverted-order candidates. What do they say for LuPtSb?
- **Q-13.** Statements about temperature ranges differ: Hall response "nonlinear below about 100 K" (Sec. V) vs "nearly linear above 120 K" (Sec. III.B); "temperatures ranging from 450 K" (a typographical error for 4-50 K); two-band fits are shown only for 4-50 K.
- **Q-14.** The "free-ion value of Dy3+ (10.48 muB)" is compared with the magnetization at 7 T. For Dy3+ the effective moment is about 10.6 muB and the saturation moment gJ is 10 muB. Which is meant, and is the "approaches saturation" statement supported when M still rises at 7 T (Fig. 1c)?
- **Q-15.** No data or code availability statement; no uncertainties on the extracted parameters; one reflectivity legend label (200 K) appears twice in Fig. 4a.

## 10. Summary

The authors grew DyPtSb single crystals and measured magnetization, heat capacity, resistivity, magnetoresistance, Hall effect, angular magnetoresistance and infrared reflectivity, and calculated band structures. DyPtSb orders antiferromagnetically at 2.2 K. The Hall effect is nonlinear at low temperature and is fitted with a three-band model, which the authors read as multiband transport. Magnetoresistance and angular magnetoresistance both change behavior near 4 T, which they attribute to a field-induced change of the Fermi surface. Optical data show a Drude term and no linear-in-frequency conductivity, so they argue the material is a low-carrier narrow-gap system, not a Dirac or Weyl semimetal. Calculations give a narrow gap, strong sensitivity to the exchange-correlation functional and band anisotropy that depends on magnetization direction.
