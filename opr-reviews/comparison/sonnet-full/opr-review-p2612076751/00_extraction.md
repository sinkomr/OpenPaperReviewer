# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Anisotropic magnetotransport and optical response of the multiband low-carrier antiferromagnet DyPtSb
- **Authors and affiliations, as printed:** Snehashish Chatterjee (1), Abhinav Agarwal (1) (equal contribution), Raphael Borkenhagen (2), Christine A. Kuntscher (2), Maciej J. Winiarski (1), Orest Pavlosiuk (1), Piotr Wisniewski (1), Dariusz Kaczorowski (1). (1) Institute of Low Temperature and Structure Research, Polish Academy of Sciences, Wroclaw, Poland. (2) Experimentalphysik II, Institute of Physics, University of Augsburg, Germany.
- **Venue:** arXiv preprint, cond-mat.str-el, submitted 4 Dec 2026. The arXiv comment field reads "Published in Phys. Rev. B, 10 pages, 8 figures, 6 pages supplementary information".
- **Identifier and version:** arXiv:2612.07675v1.
- **Publicly available:** yes (arXiv).
- **Landing page check (https://arxiv.org/abs/2612.07675v1, opened 2026-12-14):** no correction, expression of concern, withdrawal or retraction notice. No ancillary files listed.

## 2. Abstract (verbatim)

We report a combined study of the magnetic, electrical transport, optical reflectivity, and electronic properties of single-crystalline DyPtSb, a half-Heusler antiferromagnet that orders at 2.2 K. The electrical resistivity exhibits semiconductor-like behavior and the Hall response becomes strongly nonlinear at low temperatures, indicating multiband transport with hole and electron type pockets. Angular magnetoresistance measurements revealed occurrence of two-fold and four-fold symmetry components, both of which change sign near magnetic field of 4 T at 2 K, suggesting a field-induced modification of the electronic structure near the crossover from the antiferromagnetic to the spin-polarized regime. The optical spectroscopy revealed a temperature-dependent plasma edge and a Drude response, consistent with the bulk electrical transport data. In contrast to the characteristic feature of three-dimensional Dirac and Weyl semimetals, the optical conductivity of DyPtSb does not exhibit clear linear-in-frequency behavior at low energy. The results of ab-initio electronic band structure calculations revealed that the compound is a narrow-gap semiconductor, showing pronounced anisotropy of valence bands and strong sensitivity to magnetic polarization. DyPtSb was characterized as a multi-band low-carrier antiferromagnet whose electrical transport properties are closely tied to the evolution of its electronic structure.

## 3. Structure

| Section | Location | Content |
|---|---|---|
| I. Introduction | p. 1-2 | Rare-earth half-Heusler (HH) compounds; Bi-based vs Sb-based; aim: roles of multiband transport, magnetic scattering and field-induced electronic-structure change in DyPtSb |
| II.A Experimental details | p. 2 | Bi-flux growth, EDS, Laue, SQUID, heat capacity, transport (PPMS, rotator), infrared reflectivity, Kramers-Kronig and Drude-Lorentz fits |
| II.B Computational details | p. 2 | VASP, GGA and MBJGGA, GGA+U (Ueff = 8 eV on Dy 4f), SOC, 600 eV cutoff, 16x16x16 k mesh |
| III.A Thermodynamic properties | p. 2-3, Fig. 1 | chi(T), Curie-Weiss fit, M(B), C(T) with Schottky hump and field dependence |
| III.B Electrical transport | p. 3-5, Fig. 2 | rho(T), transverse and longitudinal magnetoresistance, WAL remark, Hall effect and band fits |
| III.C Angular magnetoresistance | p. 5-6, Fig. 3, Fig. S4 | rho(theta) at 2 K and 4 K, harmonic fit with C2 and C4 |
| III.D Optical response | p. 5-8, Figs. 4, 5 | reflectivity, loss function, sigma1, Drude-Lorentz fit, sigma_dc, plasma frequencies, comparison with Dirac/Weyl scaling |
| IV. Theoretical calculations | p. 8-9, Figs. 6-8 | MBJGGA band structures (non-magnetic and ferromagnetic), lattice-parameter and magnetization-direction dependence, DOS |
| V. Discussion and conclusion | p. 10 | Summary of the combined picture |
| Supplementary S1-S6 | SI p. 1-8 | Structural characterization, WAL fit, Hall conductivity fits, angular MR fits, optical conductivity and DOS, GGA band structures |
| References | p. 8-10 and SI | [1]-[64] |

## 4. Figures, tables and numbered equations

- Fig. 1: (a) chi(T) at 5 mT along [001] (TN = 2.2 K); (b) 1/chi vs T with Curie-Weiss fit; (c) M(B) at 2-8 K, inset dM/dB with Bc = 0.8 T; (d) C(T) to 200 K, inset low-T C in fields. Supports the AFM order, moment and CEF statements.
- Fig. 2: (a) rho(T) at 0, 3, 8 T; (b) transverse and (c) longitudinal magnetoresistance 2-300 K; (d) Hall resistivity with low-field inset. Supports the transport claims and the 4 T scale.
- Fig. 3: (a) AMR geometry; (b)-(g) polar plots at 2 K; (h)-(m) at 4 K; (n)-(o) field-angle maps. Supports the two-fold and four-fold claims.
- Fig. 4: (a) reflectivity and loss function; (b) sigma1 and the Drude-Lorentz fit at 5 K. Supports the plasma edge and absence of linear sigma1.
- Fig. 5: (a) dc conductivity from optics and transport; (b) plasma frequencies; inset scattering rate. Supports the optics-transport consistency and the temperature trend of the plasma frequency.
- Fig. 6: MBJGGA band structures, non-magnetic (a, b) and ferromagnetic (c, d), at equilibrium and 1 % reduced lattice parameter.
- Fig. 7: FM band structures near the Fermi level for magnetization along [001], [011], [111].
- Fig. 8: total and partial DOS (MBJGGA+U, FM).
- Eq. (1): magnetoresistance definition. Eq. (2): AMR harmonic expansion with C0, C2, C4 and phases. Eq. (3): sigma_dc = wp^2 eps0 / gamma. Eq. (4): wp = sqrt(n e^2 / (eps0 m*)).
- Supplement: Fig. S1 (structure, Laue, EDS, crystal photo); Fig. S2 (HLN fits, L_phi(T)); Fig. S3 (three- and two-band Hall conductivity fits, parameters vs T); Fig. S4 (AMR Cartesian plots, fits, C2 and C4 vs B); Fig. S5 (AMR for another geometry); Fig. S6 (sigma1 to 3 eV, DOS inset); Fig. S7 (GGA band structures). SM Eq. 1 (HLN), SM Eq. 2 (multiband Hall conductivity).

## 5. Methods summary

- **Growth:** Bi-flux; arc-melted precursor with 10 % extra Sb, mixed Dy:Pt:Sb:Bi = 1:1:1:15, sealed in quartz, 1100 C for 48 h, cooled to 700 C at 2 C/h, centrifuged. Crystals are about 1 mm cubes (Fig. S1d). Starting-material purities are not given.
- **Characterization:** SEM-EDS gives Dy:Pt:Sb = 31.3:35:33.7 (no uncertainty, number of spots or standards stated). Laue pattern along [001] (Fig. S1b). No powder or single-crystal X-ray diffraction, no lattice parameter measured, no check for Bi inclusions is described.
- **Magnetization:** MPMS XL, 1.8-300 K, up to 7 T. No sample mass or shape stated. The Curie-Weiss range is 100-300 K.
- **Heat capacity:** PPMS relaxation method with He3 insert, 0.5-300 K. No sample mass, addenda or lattice subtraction described.
- **Transport:** (001) surface, silver epoxy and 50 um silver wires, four-probe ac, PPMS with rotator, up to 9 T, 2-300 K. MR symmetrized and Hall antisymmetrized. Sample dimensions, contact geometry, excitation current and frequency are not stated.
- **Hall analysis:** sigma_xy = rho_xy/(rho_xx^2 + rho_xy^2) fitted with the semiclassical multiband expression (SM Eq. 2): three bands at 2 K, two bands at 4-50 K (text says "450 K"). Fit uncertainties are not given.
- **AMR:** I along [010] (text) with B rotating in a plane perpendicular to I; fits with C0 + C2 cos(2 theta + phi2) + C4 cos(4 theta + phi4); fitted at 2 K and 4 K.
- **Infrared:** Bruker Vertex 80v with Hyperion microscope, 130-18000 cm^-1, polished ab-surface partially gold-coated as reference, Lake Shore optical cryostat; Kramers-Kronig by Tanner's routines; Drude-Lorentz fit with RefFIT (one Drude term, two phonons, three or four Lorentz oscillators). Low-frequency extrapolation, sample size relative to beam and fit uncertainties are not stated.
- **DFT:** VASP, GGA (PBE) and MBJGGA, Ueff = 8 eV on Dy 4f, SOC, relaxed lattice parameter (no experimental lattice parameter given), non-magnetic and ferromagnetic configurations only, 600 eV, 16x16x16 k points. Treatment of the Dy 4f shell in the "non-magnetic" calculation is not stated.
- **Statistics:** no repeat samples, no error bars on most fitted quantities, no sample count.

## 6. Supplementary material

Supplied: Supplementary Information S1-S6 and Figs. S1-S7 are appended to the PDF reviewed. Referred to but not supplied: none of the headline items; the "Supplemental Material at [URL will be inserted by publisher]" (Ref. [35]) is represented by the appended pages. Fig. S5 (a second AMR geometry) is not referred to in the main text.

## 7. Data and code availability

None stated. No data repository, no code, no statement.

## 8. Headline claims

1. DyPtSb is a half-Heusler antiferromagnet that orders at 2.2 K (Abstract; Sec. III.A). Tier 1.
2. The Hall response is strongly nonlinear at low temperature, indicating multiband transport with hole and electron pockets (Abstract; Sec. III.B, Fig. S3). Tier 2.
3. Angular magnetoresistance shows two-fold and four-fold components (Abstract; Sec. III.C). Tier 1.
4. Both components change sign near 4 T at 2 K (Abstract; Sec. III.C, Fig. S4). Tier 2.
5. This suggests a field-induced modification of the electronic structure near the AFM to spin-polarized crossover, and a Fermi-surface reconstruction (Abstract; Secs. III.B, III.C, V). Tier 2.
6. Optics show a temperature-dependent plasma edge and Drude response consistent with bulk transport (Abstract; Sec. III.D). Tier 2.
7. sigma1 shows no clear linear-in-frequency behaviour, in contrast to Dirac and Weyl semimetals, so DyPtSb lacks the triple-point crossings of GdPtBi (Abstract; Sec. III.D). Tier 2.
8. DFT shows a narrow-gap semiconductor with anisotropic valence bands and strong sensitivity to magnetic polarization (Abstract; Sec. IV). Tier 2.
9. DyPtSb is a multiband low-carrier antiferromagnet whose transport is closely tied to the evolution of its electronic structure (Abstract; Sec. V). Tier 2.

## 9. Open questions

- Q-1: Fig. S4(c) shows the two-fold amplitude C2 at 2 K staying negative at every field. Does it change sign near 4 T, as the abstract and Sec. III.C say?
- Q-2: Do the fitted three-band parameters at 2 K (SM S3) reproduce the measured zero-field resistivity (about 4.3 mOhm cm in Fig. 2a)?
- Q-3: The fits in Fig. S4(a) at 7 T and 9 T (2 K) miss visible features of the data. How reliable are C2 and C4 there?
- Q-4: At 4 K, above TN, the AMR also crosses over from two-fold to four-fold near 4 T. Can the 4 T scale then be tied to the AFM to spin-polarized crossover, given that heat capacity shows AFM suppressed near 3 T?
- Q-5: The text says B rotates in the (010) plane, the Fig. 3 caption says (001), and SM Fig. S4 says I along [100] and B in the (100) plane. Which geometry was used?
- Q-6: How is the Hall nonlinearity at 2-8 K separated from an anomalous Hall term proportional to M, given the metamagnetic anomaly at 0.8 T and the extremum of rho_xy near 0.5 T in the Fig. 2d inset?
- Q-7: HLN prefactor alpha of order 10^6 (SM S2): what does a 2D formula mean for bulk transport, and how well do four field points per temperature constrain two parameters?
- Q-8: SM Fig. S6 calls the 2.4-2.5 eV absorption band an estimate of "the energy gap Egap", while Sec. IV reports a 27 meV gap. Which is meant?
- Q-9: The DFT calculations are non-magnetic and ferromagnetic only and use a relaxed lattice parameter; the measured sample is antiferromagnetic with an unmeasured lattice parameter. How is the "narrow-gap" and "trivial" assignment tied to the sample, given that a 1 % change of lattice parameter changes the gap from 27 to 250 meV?
- Q-10: The effective moment 10.41 muB is compared with a "free-ion" 10.48 muB; the Dy3+ value is 10.65 muB. Does the Curie-Weiss line in Fig. 1(b) give 10.41 muB?
- Q-11: Is the optical Drude weight consistent with the Hall carrier densities (what effective mass results), and is the optical scattering rate consistent with Hall mobilities?
- Q-12: The 3 T onset of AFM suppression (heat capacity) and the 4 T scale in transport: are they the same field?
- Q-13: No data or code availability statement is present.
- No text addressed to a reviewer or to an AI system was found in the paper or supplement.

## 10. Summary

The authors grew DyPtSb single crystals by Bi flux and measured magnetization, heat capacity, resistivity, magnetoresistance, Hall effect, angular magnetoresistance and infrared reflectivity, and computed band structures. They find antiferromagnetic order at 2.2 K, a resistivity maximum near 30 K, a nonlinear Hall effect at low temperature that they fit with three bands at 2 K, and a magnetoresistance upturn and change of angular harmonics near 4 T at 2 K. The infrared data show a plasma edge and a Drude term but no linear-in-frequency conductivity as in GdPtBi. Calculations give a narrow gap that depends on functional and magnetization. They conclude that DyPtSb is a multiband, low-carrier antiferromagnet near a trivial-inverted boundary, with transport linked to field-driven changes of the electronic structure.
