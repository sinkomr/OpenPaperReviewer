# Phase 0: Intake and extraction

## Intake

Mode: standard. The request states "do a standard review" and that the run is automated, so the intake question was not asked (intake: `stated_in_request`). No concerns were given.

## 1. Bibliographic header

- **Title:** Anisotropic magnetotransport and optical response of the multiband low-carrier antiferromagnet DyPtSb
- **Authors (as printed):** Snehashish Chatterjee, Abhinav Agarwal, Raphael Borkenhagen, Christine A. Kuntscher, Maciej J. Winiarski, Orest Pavlosiuk, Piotr Wiśniewski, Dariusz Kaczorowski
- **Affiliations (as printed):** Institute of Low Temperature and Structure Research, Polish Academy of Sciences, Wrocław, Poland; Experimentalphysik II, Institute of Physics, University of Augsburg, Germany
- **Venue:** arXiv preprint, cond-mat.str-el. The arXiv page gives a related DOI 10.1103/lqnh-7d73 and the comment "Published in Phys. Rev. B"; Crossref lists it as Phys. Rev. B 114, 154412 (issued 2026-09-14).
- **Identifier:** arXiv:2612.07675
- **Version reviewed:** v1 (4 Dec 2026), the only version listed on the arXiv page on 2026-12-12. The published journal version was not reviewed.
- **Publicly available:** yes (arXiv).
- **Notices:** the arXiv landing page (https://arxiv.org/abs/2612.07675) and the Crossref record for 10.1103/lqnh-7d73 were opened in this run. Neither shows a correction, expression of concern or retraction (Crossref `updated-by`: none).

## 2. Abstract (verbatim)

"We report a combined study of the magnetic, electrical transport, optical reflectivity, and electronic properties of single-crystalline DyPtSb, a half-Heusler antiferromagnet that orders at 2.2 K. The electrical resistivity exhibits semiconductor-like behavior and the Hall response becomes strongly nonlinear at low temperatures, indicating multiband transport with hole and electron type pockets. Angular magnetoresistance measurements revealed occurrence of two-fold and four-fold symmetry components, both of which change sign near magnetic field of 4 T at 2 K, suggesting a field-induced modification of the electronic structure near the crossover from the antiferromagnetic to the spin-polarized regime. The optical spectroscopy revealed a temperature-dependent plasma edge and a Drude response, consistent with the bulk electrical transport data. In contrast to the characteristic feature of three-dimensional Dirac and Weyl semimetals, the optical conductivity of DyPtSb does not exhibit clear linear-in-frequency behavior at low energy. The results of ab-initio electronic band structure calculations revealed that the compound is a narrow-gap semiconductor, showing pronounced anisotropy of valence bands and strong sensitivity to magnetic polarization. DyPtSb was characterized as a multi-band low-carrier antiferromagnet whose electrical transport properties are closely tied to the evolution of its electronic structure."

## 3. Structure

| Section | Location | Content |
|---|---|---|
| I Introduction | pp. 1-2 | Rare-earth half-Heuslers; Bi- vs Sb-based compounds; motivation for DyPtSb |
| II.A Experimental details | p. 2 | Bi-flux growth, EDS, Laue, MPMS magnetization, PPMS heat capacity and transport, FTIR reflectivity, Kramers-Kronig and Drude-Lorentz analysis |
| II.B Computational details | p. 2 | VASP, GGA and MBJGGA, GGA+U (U_eff = 8 eV) on Dy 4f, SOC, 600 eV cutoff, 16x16x16 k-mesh |
| III.A Thermodynamic properties | pp. 2-3 | χ(T), Curie-Weiss fit, M(B), heat capacity, field dependence of T_N |
| III.B Electrical transport | pp. 3-5 | ρ(T), TMR and LMR, WAL, chiral-anomaly argument, Hall resistivity and multiband fits |
| III.C Angular magnetoresistance | pp. 5-6 | ρ(θ) at 2 K and 4 K, fits with Eq. (2), C2 and C4 field dependence |
| III.D Optical response and carrier dynamics | pp. 5-8 | Reflectivity, loss function, σ1, Drude-Lorentz fit, σ_dc comparison, ω_p and γ versus T, Dirac/Weyl scaling argument |
| IV Theoretical calculations | pp. 8-9 | NM and FM band structures (MBJGGA, GGA), lattice compression, magnetization-direction dependence, DOS |
| V Discussion and conclusion | p. 10 | Synthesis: multiband transport, common 4 T field scale, topology |
| Supplementary Information | pp. 11-18 of the PDF (numbered 1-8) | S1 structure, EDS, Laue; S2 WAL (HLN); S3 Hall conductivity fits; S4 angular resistivity fits and C2/C4; S5 σ1 to 25000 cm⁻¹ with DOS; S6 GGA band structures |
| References | pp. 18-20 | 64 references |

## 4. Figures, tables and equations

- **Fig. 1(a)** χ(T) at 5 mT, B ∥ [001], 2-4 K; cusp at T_N = 2.2 K. Basis of the T_N claim.
- **Fig. 1(b)** χ⁻¹(T) at 0.1 T with Curie-Weiss fit (100-300 K). Basis of μ_eff = 10.41 μB, θ_P = −14 K.
- **Fig. 1(c)** M(B) at 2-8 K up to 7 T; inset dM/dB at 2 K with peak at B_c = 0.8 T. Basis of the metamagnetic-transition and CEF claims.
- **Fig. 1(d)** C(T) 2-200 K approaching 3nR; λ anomaly at T_N; Schottky hump at T_m = 8 K; inset C(T) at 0-5 T. Basis of bulk AFM order and suppression above ~3 T.
- **Fig. 2(a)** ρ(T) at 0, 3, 8 T (4-8.4 mΩ cm), maximum near 30-40 K shifting up in field.
- **Fig. 2(b)** TMR (I ⊥ B ∥ [001]) at 2-300 K, ±9 T. At 2 and 4 K: peak about +14 % near 0.7-1 T, minimum about −10 % near 4 T, then rise to about −3 % at 9 T. 20 K: about −28 % at 9 T. 300 K: about +10 %.
- **Fig. 2(c)** LMR (I ∥ B ∥ [001]) at 2-50 K. At 2 K: peak about +9 %, minimum about +1.5 % near 3 T, then about +27 % at 9 T. At 2.5 K: minimum about −16 % near 3.5 T, about −7 % at 9 T.
- **Fig. 2(d)** ρ_xy(B) at 2-120 K up to 9 T; low-field negative dip near 0.7 T, positive high-field slope; inset ±1 T. The caption of Fig. 2 does not describe panel (d).
- **Fig. 3(a)** Schematic: I along [010], B rotated in the [001]-[100] plane, θ measured from [001]. The caption says B rotates "in the (001) plane"; the text says "(010) plane".
- **Fig. 3(b)-(m)** Polar plots ρ(θ) at 2 K and 4 K, 2-9 T.
- **Fig. 3(n)-(o)** B-θ colour maps of AMR at 2 K and 4 K.
- **Fig. 4(a)** Reflectivity 130-18000 cm⁻¹ at 5-295 K; inset loss function. Basis of plasma-edge and ω_p^scr claims. The legend lists "200K" twice.
- **Fig. 4(b)** σ1(ω) at 5-295 K; inset 5 K Drude-Lorentz fit with D1, P1, P2, L1-L3, L4*.
- **Fig. 5(a)** σ_dc(T) from the optical Drude term and from transport.
- **Fig. 5(b)** ω_p (about 150 meV at 295 K to 180 meV at 5 K) and ω_p^scr (about 29 to 34.5 meV) versus T; inset γ (about 150 cm⁻¹ at 300 K rising to about 260 cm⁻¹ below 35 K).
- **Fig. 6** MBJGGA band structures, NM (a, b) and FM (c, d), equilibrium and 1 % reduced lattice parameter.
- **Fig. 7** MBJGGA+U FM band structures for magnetization along [001], [011], [111], within ±0.15 eV.
- **Fig. 8** MBJGGA+U total and partial DOS, FM phase.
- **Fig. S1** Crystal model, Laue pattern along [001], EDS spectrum with SEM inset, optical photo of mm-sized crystals.
- **Fig. S2** Δσ_xx^L(B) at 2-15 K for B < 0.4 T (five field points per curve), HLN fits; inset L_φ(T).
- **Fig. S3(a)-(e)** σ_xy(B) at 2, 4, 8, 30, 50 K with multiband fits; (f) n_h, n_e, μ_h, μ_e at 4-50 K.
- **Fig. S4(a)-(b)** ρ(θ) at 2 K and 4 K with Eq. (2) fits. **Fig. S4(c)-(d)** C2 and C4 versus B. At 2 K, C4 goes from about −0.07 mΩ cm (2-3 T) to +0.24 mΩ cm (9 T), crossing zero near 4 T; C2 stays between about −0.085 and −0.145 mΩ cm at all fields. At 4 K both C2 (about −0.11 to −0.18) and C4 (+0.06 to +0.31) keep one sign.
- **Fig. S5** ρ(θ) with I ∥ [100], B rotated in the (010) plane, 2 K and 4 K (resistivity levels up to 7.4 mΩ cm at 4 K). Not discussed in the main text; caption labels the panels (c) and (d) but they are (b) and (c).
- **Fig. S6** σ1 at 5 K up to 25000 cm⁻¹, peak near 19500 cm⁻¹ (2.4 eV), called an estimate of "the energy gap E_gap"; inset NM DOS with arrow "~2.5 eV".
- **Fig. S7** GGA/GGA+U band structures, NM and FM, equilibrium and 1 % compressed.
- **Eq. (1)** MR definition. **Eq. (2)** AMR fit Δρ/ρ0 = C0 + C2 cos(2θ+ϕ2) + C4 cos(4θ+ϕ4). **Eq. (3)** σ_dc = ω_p²ε0/γ. **Eq. (4)** ω_p = (ne²/ε0m*)^½. **Eq. S1** HLN formula. **Eq. S2** multiband σ_xy.

## 5. Methods summary

- **Samples.** Single crystals grown from Bi flux (Dy:Pt:Sb:Bi = 1:1:1:15, 10 % extra Sb in precursor; 1100 °C for 48 h, cooled at 2 °C/h to 700 °C, centrifuged). EDS composition Dy:Pt:Sb = 31.3:35:33.7. Orientation by Laue. **Not stated:** powder XRD or refined lattice parameter; any check for Bi inclusion or Bi substitution; number of crystals; which crystal was used for which measurement; sample dimensions and shape (relevant to demagnetization); residual resistivity ratio; EDS uncertainty.
- **Magnetization.** MPMS-XL, 1.8-300 K, up to 7 T. χ(T) at 5 mT and 0.1 T, B ∥ [001]. No demagnetization correction stated.
- **Heat capacity.** PPMS relaxation with He-3, "0.5 K to 300 K" stated; Fig. 1(d) shows 2-200 K and the inset starts near 0.5 K.
- **Transport.** Four-probe AC, PPMS with rotator, 2-300 K, up to 9 T; silver-epoxy contacts on the (001) surface; MR symmetrized, ρ_xy antisymmetrized. **Not stated:** sample dimensions, contact geometry, excitation current, temperature stability at 2 K, rotator alignment accuracy, whether the same crystal was used for TMR, LMR, Hall and both AMR geometries.
- **Hall analysis.** σ_xy = ρ_xy/(ρ_xx²+ρ_xy²), fitted with Eq. S2: three bands at 2 K, two bands at 4-50 K. Only σ_xy is fitted; σ_xx is not stated to be fitted simultaneously. No parameter uncertainties. No anomalous-Hall term.
- **WAL analysis.** HLN formula fitted to Δσ_xx^L for B < 0.5 T at 2-15 K; α "of the order of 10⁶".
- **AMR analysis.** Eq. (2) fitted at 2 K and 4 K. Whether ϕ2 and ϕ4 were free or fixed is not stated. No uncertainties on C2, C4.
- **Optics.** Bruker Vertex 80v with Hyperion microscope, 130-18000 cm⁻¹ (0.02-2.23 eV); polished ab-surface with gold-coated reference area; Lake Shore optical cryostat; Kramers-Kronig with Tanner's routines; Drude-Lorentz fit in RefFIT. **Not stated:** low- and high-frequency extrapolations used for Kramers-Kronig; whether the dc conductivity was used in the fit; how the error bars in Fig. 5(b) were obtained.
- **Calculations.** VASP, GGA (PBE) and MBJGGA, GGA+U with U_eff = 8 eV on Dy 4f, SOC, equilibrium lattice parameter from geometry optimization (value not given), 600 eV cutoff, 16x16x16 mesh. Nonmagnetic and ferromagnetic phases only; no AFM configuration calculated. The value of the optimized lattice parameter and its comparison with experiment are not given.
- **Statistics.** No uncertainties are given for T_N, μ_eff, θ_P, B_c, carrier densities, mobilities, C2, C4, γ; Fig. 5(b) shows error bars on ω_p and ω_p^scr.

## 6. Supplementary material

Supplied: the Supplementary Information is appended to the arXiv PDF (sections S1-S6, Figs. S1-S7). The arXiv abstract page lists no ancillary files. Every supplementary item cited in the main text (Figs. S1-S4, S7, Sec. S3) is present. Missing: none identified; raw data are not supplied.

## 7. Data and code availability

No data-availability or code-availability statement appears in the paper.

## 8. Headline claims

| # | Claim (short) | Location | Tier |
|---|---|---|---|
| H1 | DyPtSb orders antiferromagnetically at T_N ≈ 2.2 K | Abstract; III.A; Fig. 1(a),(d) | 1 |
| H2 | Resistivity semiconductor-like; Hall strongly nonlinear at low T, indicating multiband transport with hole and electron pockets | Abstract; III.B; Fig. 2(a),(d); S3 | 2 |
| H3 | AMR has two-fold and four-fold components that both change sign near 4 T at 2 K | Abstract; III.C; Fig. 3, S4 | 2 |
| H4 | This suggests a field-induced modification of the electronic structure near the AFM to spin-polarized crossover | Abstract; III.C; IV; V | 2 |
| H5 | The common 4 T field scale in MR and AMR indicates Fermi-surface reconstruction | III.C; V | 2 |
| H6 | Optical spectroscopy shows a temperature-dependent plasma edge and Drude response consistent with dc transport | Abstract; III.D; Figs. 4, 5 | 2 |
| H7 | σ1 shows no clear linear-in-frequency behaviour at low energy, unlike 3D Dirac/Weyl semimetals | Abstract; III.D; Fig. 4(b) | 2 |
| H8 | DyPtSb is better described as a low-carrier narrow-gap semimetal or semiconductor-like state than as a Dirac system | III.D; V | 2 |
| H9 | Calculations show a narrow-gap semiconductor with trivial band order (MBJGGA), near a band-inversion instability | Abstract; IV; Fig. 6 | 2 |
| H10 | Calculations show pronounced valence-band anisotropy and strong sensitivity to magnetic polarization, which can account for the transport anisotropy | Abstract; IV; Figs. 6, 7 | 2 |
| H11 | DyPtSb is a multiband low-carrier antiferromagnet whose transport is tied to the evolution of its electronic structure | Abstract; V | 2 |

## 9. Open questions

- Q-1. The abstract and III.C say both C2 and C4 change sign near 4 T at 2 K. Does Fig. S4(c) show C2 changing sign? (Read from the figure: C2 appears negative at every field.)
- Q-2. For current along [010] and B rotating in the (010) plane, B ∥ [001] and B ∥ [100] are related by the cubic point symmetry. What produces a dominant two-fold component, which ideal cubic symmetry forbids in this geometry: misalignment, sample shape and demagnetization, strain, or magnetic domains?
- Q-3. The Fig. 3 caption says B rotates in the (001) plane; the text says (010); the schematic shows the [001]-[100] plane; Fig. S4's list entry says I ∥ [100] with B in the (100) plane. Which geometry was used?
- Q-4. Were the phases ϕ2 and ϕ4 in Eq. (2) fixed? If they were free, a sign change of C4 is not defined independently of the phase.
- Q-5. The TMR minimum near 4 T and the subsequent upturn appear at 4 K as well as at 2 K (Fig. 2(b)), and heat capacity puts the AFM state's suppression near 3 T. Is the 4 T feature tied to the AFM state, as Sec. V says ("near 4 T in the AFM state")?
- Q-6. LMR at 2 K (+27 % at 9 T) and at 2.5 K (−7 % at 9 T) differ sharply over 0.5 K (Fig. 2(c)). Is this reproducible, and was the temperature stable?
- Q-7. Is an anomalous Hall contribution from the Dy magnetization (M up to 6 μB/f.u.) considered in the multiband σ_xy fits? The low-field Hall dip near 0.7 T is close to B_c = 0.8 T.
- Q-8. Were σ_xx and σ_xy fitted simultaneously? With 6 free parameters at 2 K and no uncertainties, are the fits unique? The fitted n and μ in Fig. S3(f) vary non-monotonically by up to an order of magnitude between 4 and 50 K.
- Q-9. The σ_xy curves at 2, 4 and 8 K look alike (Fig. S3). Does needing three bands at 2 K and two at 4 K show Fermi-surface reconstruction?
- Q-10. The free-ion Dy³⁺ effective moment g_J√(J(J+1)) is about 10.65 μB, and the saturation moment g_J J is 10 μB. Where does "10.48 μB" come from, and why is the 6 μB magnetization at 7 T compared with the effective moment?
- Q-11. The optical ω_p increases on cooling (Fig. 5(b)), so n/m* grows as T falls. Is this compatible with the statement that ρ(T) reflects thermally activated carriers at high temperature?
- Q-12. The Drude scattering rate is about 260 cm⁻¹ and ω_p^scr about 230-280 cm⁻¹, close to the 130 cm⁻¹ lower limit of the data and to the phonons at 130-150 cm⁻¹. How well are the Drude parameters constrained, and was σ_dc from transport used in the fit?
- Q-13. Fig. S6 shows σ1 to 25000 cm⁻¹ although the stated range ends at 18000 cm⁻¹; the "absorption band centred at around 2.4 eV" lies beyond the measured range. Is the peak an extrapolation? Calling it "the energy gap E_gap ≈ 2.5 eV" conflicts with the narrow-gap (27 meV) description.
- Q-14. The calculations use an optimized lattice parameter (value not given), and a 1 % reduction changes the gap from 27 meV to 0.25 eV. What is the experimental lattice parameter, and how does it compare?
- Q-15. No AFM configuration is calculated. How do NM and FM calculations bear on the AFM ground state at 2 K?
- Q-16. Fig. 7 compares magnetization along [001], [011], [111]. In the AMR geometry B passes through [001] and [100], which are equivalent by cubic symmetry. Can this anisotropy produce a two-fold AMR component?
- Q-17. The HLN prefactor α of order 10⁶ is far outside the range for which the HLN formula has its usual meaning. Is the low-field cusp WAL, or classical orbital MR (μB ≈ 0.46 at 1 T for μ = 4571 cm²/Vs)?
- Q-18. Sample-to-sample: Fig. S5 shows ρ ≈ 7.4 mΩ cm at 4 K and 1 T, while Fig. 2(a) and Fig. S4(b) give about 4-5.3 mΩ cm near 4 K. Were different crystals used?
- Q-19. Fig. 2 caption omits panel (d) and gives 2-100 K while (b) includes 300 K; Fig. 4(a) legend lists 200 K twice; Fig. S5 caption panel letters are wrong; text uses φ and θ for the same angle.
- Q-20. The Bi flux could leave Bi inclusions or Bi on the Sb site; EDS shows Pt-rich composition (35 %). Was Bi checked?
- Q-21. Discussion says the Hall response is nonlinear "below about 100 K"; results say it becomes nearly linear "above 120 K"; the optics section says Hall shows "hole-dominated transport above 50 K". Are these consistent?
- Q-22. Several reference entries drop leading zeros from APS article numbers (e.g. [1] "96404", [5] "35130"); [32] gives "J. Phys. Commun. 6, 346 (2023)". Are the records correct?

No text addressed to a reviewer or an AI system was found in the paper.

## 10. Summary

The paper grows single crystals of the half-Heusler compound DyPtSb and measures magnetization, heat capacity, resistivity, magnetoresistance, Hall effect, angle-dependent magnetoresistance and infrared reflectivity, and computes its band structure. It reports antiferromagnetic order at 2.2 K, a resistivity with a broad maximum near 30 K, a nonlinear Hall effect fitted with two or three carrier pockets of about 10¹⁸ cm⁻³, and magnetoresistance and angular magnetoresistance that change behaviour near 4 T at 2 K, which it reads as a field-driven change of the electronic structure. Infrared data show a small Drude response whose plasma frequency rises on cooling and no linear-in-frequency conductivity, which the authors take as evidence against Dirac or Weyl physics. Calculations give a narrow-gap, topologically trivial band order close to band inversion, with bands sensitive to magnetization direction. The paper concludes DyPtSb is a multiband low-carrier antiferromagnet whose transport follows its electronic structure.
