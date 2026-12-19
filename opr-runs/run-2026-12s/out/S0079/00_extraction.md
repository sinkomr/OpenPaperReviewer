# Phase 0: Extraction map

A map of where the evidence is. Page numbers are the printed page numbers of the arXiv PDF (15 pages; figures are at the end: Fig. 1 p. 11, Fig. 2 p. 12, Figs. 3-4 p. 13, Fig. 5 p. 14, Fig. 6 p. 15). Values read off plots were read from panels cropped and rendered at 300 dpi.

## 1. Bibliographic header

- **Title:** Magnetically coupled charge-transport crossover and giant negative magnetoresistance in iodine-incorporated Cr2Se3
- **Authors, as printed:** Bikash Das, Shibnath Mandal, Kapildeb Dolui, Oleksi Laguta, Sambit Choudhury, Suvadip Masanta, Tanima Kundu, Jorge Andres Navarro Giraldo, Alexey Barinov, Shibabrata Nandi, Kai Rossnagel, Sanjoy Kr Mahatha, Rajib Mondal, Petr Neugebauer, Subhadeep Datta
- **Venue:** arXiv preprint, cond-mat.mtrl-sci (cross-list cond-mat.str-el); v1 submitted 16 Sep 2026
- **Identifier:** arXiv:2609.17945v1; https://arxiv.org/abs/2609.17945v1
- **Version reviewed:** v1 (only version). Publicly available.
- **Notices:** The arXiv abstract page (opened in this run) shows no journal reference, no comments field, no withdrawal or replacement notice, and no ancillary files. No correction or retraction notice found.

## 2. Abstract (verbatim, from the PDF)

"We report the synthesis and comprehensive investigation of iodine-incorporated Cr2Se3, a non-van der Waals quasi-two-dimensional magnetic material, using structural, magnetic, transport, spectroscopic, and first-principles methods. Magnetization and electron spin resonance measurements reveal an antiferromagnetically ordered state below TN ≈ 52 K. At higher temperatures, a second, broader anomaly emerges near T* ≈ 150 K, coinciding with a shallow minimum in the temperature-dependent resistivity that resembles a metal-to-insulator-like crossover. Hall measurements indicate predominantly hole-like conduction at high temperatures (≥ 150 K), while the nonlinear Hall response below T*, together with an anomaly in the third-harmonic electrical signal, suggests the emergence of mobility-dependent multichannel and spatially inhomogeneous transport. A large, non-saturating negative magnetoresistance reaching approximately -78% at 25 K and 12 T further demonstrates strong coupling between charge transport and the magnetic state. Temperature-dependent Raman spectroscopy reveals no symmetry-changing structural transition near T*, whereas angle resolved photoemission spectroscopy (ARPES) measurements show no major reconstruction of the electronic structure occupied across the crossover. Taken together, these results identify the high-temperature anomaly as a broad magnetically coupled transport crossover arising from the interplay of short-range magnetic correlations, chemical disorder, and redistribution among competing conduction channels. These findings demonstrate that anion incorporation provides an effective route to tuning the coupled electronic and magnetic properties of non-layered Cr2Se3, establishing this system as a promising platform for investigating correlated transport and emergent spintronic functionalities in transition-metal chalcogenides."

The arXiv listing abstract is the same text (LaTeX markup aside).

## 3. Figures, tables and equations

There are no tables. Equations: (1) modified Curie-Weiss, chi(T) = chi0 + C/(T - theta_p), p. 4; (2) IRM relaxation, M_IRM(t) = M0 - S(T) ln(1 + t/t0), p. 4; (3) MR(%) = [rho_xx(H) - rho_xx(0)]/rho_xx(0) x 100, p. 5; (4) Khosla-Fischer-type fit, MR = -a^2 ln(1 + b^2 H^2) + c^2 H^2/(1 + d^2 H^2), p. 5; (5), (6) definitions of a^2 and b^2 from the s-d model, p. 5; (7) Hall antisymmetrisation, rho_xy = [rho_xy(+H) - rho_xy(-H)]/2, p. 5. The fitted values of a, b, c, d are not given anywhere.

**Fig. 1 (p. 11): structure and composition.** (a, b) structure, (c) exchange-path sketch, (d) powder XRD at room temperature with pristine-Cr2Se3 Bragg ticks; inset photo of crystals, 5 mm scale bar, (e) HRTEM with FFT/SAED inset, (f) XPS Cr 2p and I 3d.
- EDS (text, p. 3): "Cr : Se : I = 40 : 55 : 5 = 2 : 2.75 : 0.25, indicating 8.33% iodine incorporation". No uncertainty; EDS is called "qualitative" in the same paragraph; no maps shown.
- Lattice constants used (text, p. 3, citing [28]): a = 6.33 Å, c = 17.66 Å, R-3. No refined lattice parameters for the grown crystal are given.
- HRTEM spacings (text p. 3; Fig. 1e): d(015) = 0.30 ± 0.01 nm, d(021) = 0.31 ± 0.01 nm, d(104) = 0.36 ± 0.01 nm. The review recomputes, from the stated cell, d(015) = 0.297, d(021) = 0.271, d(104) = 0.344 nm (see 03_scrutiny).
- XPS: Cr 2p at 576.4 and 585.8 eV; I 3d at 619.4 and 630.9 eV (text, p. 3); the plot labels the I peaks as I⁻ and the Cr peaks as Cr3+. Fig. 1f shows no Se 3d region, no survey, no depth profile.
- Fig. 1d: PXRD shows reflections matching pristine Cr2Se3 positions; no peak position table, no Rietveld fit; the text says "no additional crystalline phase is detected within the resolution of the laboratory PXRD measurement".

**Fig. 2 (p. 12): dc magnetization.** (a, b) chi(T) at 1 kOe, ZFC/FCC/FCH, H//c and H//ab, with insets on the high-T kink; (c) dchi/dT; (d) inverse susceptibility; (e, f) M(H) at 4, 100, 300 K.
- T_N = 52 K from the minimum of dchi/dT of the FCC curve (both directions) (text p. 4; Fig. 2c).
- ZFC peaks: 31 K (H//c), 40 K (H//ab) (text, p. 4). FCC/FCH rise monotonically on cooling to 6 x 10^-3 emu g^-1 Oe^-1 (H//c, read ±0.1 x 10^-3) and 1.7 x 10^-3 (H//ab).
- T*: "kink-like transition ... at 150 K (and 156 K) for H//c (and H//ab)" (p. 4). The kink in Fig. 2a inset is a change of slope of about 1% of the signal, in 0.05-0.08 x 10^-3 range, read ±2 K.
- Curie-Weiss, 200-300 K: theta_p = -92 ± 7 K (H//c), -66.4 ± 7 K (H//ab) (p. 4). No Curie constant or effective moment is given. Review recomputation: chi(300 K) = 1/(31 x 10^3 g Oe emu^-1) = 3.2 x 10^-5 emu g^-1 Oe^-1 (read ±0.5 x 10^3 on 1/chi), molar mass of Cr2Se2.75I0.25 = 352.9 g mol^-1, so C_mol = 0.0114 x (300 + 92) = 4.5 emu K mol^-1 Oe^-1, i.e. mu_eff ≈ 4.2 mu_B per Cr (spin-only Cr3+: 3.87), assuming chi0 = 0.
- M(H) at 4 K, H//c: weak hysteresis, unsaturated at 50 kOe (M ≈ 11.5 emu g^-1, ±0.3), "field-induced transition occurs around 20 kOe only for H//c" (p. 4). At 100 K, M(H) linear for H//c and nonlinear for H//ab. At 300 K linear for both.

**Fig. 3 (p. 13): ac susceptibility and IRM.** (a, b) real part of ac moment, H_ac = 4 Oe, 77-1284 Hz (H//c, 35-65 K; H//ab, 5-90 K); (c) IRM at 16 K versus time.
- Read from the 300 dpi crop: M' for H//c peaks at ≈ 55 K (±2 K) and falls steeply between ≈ 58 and ≈ 63 K; M' for H//ab (noisy) has a small maximum at ≈ 49 K and a step at ≈ 62 K (±2 K). The curves at 77-1284 Hz (H//c) and 77-877 Hz (H//ab) coincide within the symbol size, i.e. any shift is below ≈ 0.5 K over about 1.2 decades of frequency (p. 4).
- IRM decay in 100 min: 0.9% (H//c) and 3.4% (H//ab); S = 0.0018 and 0.0071 "emu g^-1" (p. 4; Fig. 3c), plotted as M/M0.

**Fig. 4 (p. 13): magnetoresistance and Hall.** (a) MR(H), H//c, to 120 kOe, with fits; (b) Hall resistivity at 100, 150, 200 K.
- MR at 120 kOe, H//c (read ±2 percentage points unless noted): 5 K -53%; 25 K -78% (text p. 5 also says -78%); 50 K -23%; 75 K -16%; 100 K -9%; 150 K -2.0 ± 0.1%; 200 K -0.6% (text: -0.6% at 200 K).
- 5-100 K fits with Eq. 4 "excluding 50 K" (text, p. 5), 50 K shown as H^(2/3); caption says "Above 100 K, the data are well described by the model adapted from Ref. [43], except at 50 K"; insets show -H^2 at 150 and 200 K. No fit parameters, no residuals.
- "no detectable change in the MR with the current applied parallel to the field" is stated in the text (p. 5), with no data shown.
- Hall (read from the 300 dpi crop, ±0.01 µΩ cm; the 200 K curve is linear within the scatter, ≈ 0.155 at 60 kOe): rho_xy(120 kOe) = 0.31 (200 K), 0.45 (150 K), 0.95 (100 K). Text: "At 200 K ... hole concentration of 1.43 ∗ 10^22 cm^-3" (p. 5). The review recomputes from the plot: n = B/(e rho_xy) = 12 T/(1.602 x 10^-19 C x 3.1 x 10^-9 Ω m) = 2.4 x 10^28 m^-3 = 2.4 x 10^22 cm^-3 (±8% from the reading alone). Cr atom density from the stated cell (a = 6.33, c = 17.66 Å, 12 Cr per cell) is 1.96 x 10^22 cm^-3.
- At 100 K rho_xy is "sublinear, with a change in slope near 40 kOe"; no two-band fit shown.

**Fig. 5 (p. 14): resistivity, third harmonic, heat capacity, Raman.** (a) rho/rho_min versus T at zero field; inset: third-harmonic resistivity (a.u.); (b) C_p (a.u.) at 0 and 30 kOe; (c) Raman spectrum at 300 K, six modes P1-P6; (d) Raman contour map.
- Fig. 5a (read ±0.01 on the ratio, ±5 K on T): rho/rho(3 K) = 1.00 at 3 K, 0.90 at ≈ 38 K, 0.70 at ≈ 55 K, 0.60 at ≈ 100 K, flat minimum 0.54 from ≈ 125 to ≈ 215 K, 0.59 at 275 K. The axis label reads rho/rho_min, but the text says normalised "to the resistivity at the lowest measured temperature (≈ 3 K)", and the plotted maximum is 1 at 3 K. The upturn on cooling is ≈ 85% of the minimum value, most of it below 100 K.
- Text, p. 5: "below 162 K, it starts to increase with decreasing temperature"; "absolute resistivity remains of the order of ≈ 1 µΩ cm". The absolute resistivity is not plotted and no sample geometry is given.
- Third-harmonic inset (a.u.): minimum at ≈ 135 K (text: "around 135 K"); signal rises steeply below ≈ 90 K and above ≈ 175 K. Excitation current not given; lock-in at 37 Hz (p. 6).
- Fig. 5b: T_N marked at ≈ 40 K (±2 K); the curve has a step-like kink there, not a peak. T* is marked at ≈ 160 K, at the end of the measured range (≈ 180 K); the 0 kOe and 30 kOe curves differ by 1-2% of the plotted range above ≈ 150 K. Text, p. 6: "a weaker change in the slope of the C_p(T) curve is evident near T* (at 156 K)"; "TN ... remains essentially unchanged" at 30 kOe. C_p is plotted in arbitrary units with no tick values.
- Raman: six modes at 120.6, 156.7, 173.6, 190.2, 204.5, 245.9 cm^-1 at 300 K; text p. 6 says the temperature range is "100-340 K"; the caption of Fig. 5d says "120-230 K"; the contour in Fig. 5d spans ≈ 125-230 K. Fit results are in the Supporting Information (Fig. S3), not supplied.

**Fig. 6 (p. 15): DFT and ARPES.** (a-c) HSE06 band structure and DOS of pristine Cr2Se3 for AFM, FM, NM configurations; (d, e) orbital-resolved bands for AFM and FM; (f, g) ARPES at 87 K and 250 K, hν = 445 eV, K-Γ-K, with the AFM bands overlaid.
- Text, p. 7: cAFM, FM and PM (non-magnetic) phases are "semiconducting, half-metallic, and metallic, respectively"; iodine is represented by a rigid-band shift for 8.33% doping.
- ARPES (read ±0.05 eV): a dispersive band at Γ with its top at ≈ -0.2 eV at both 87 K and 250 K; no band crosses E_F; a weakly dispersing feature from ≈ -1.8 to -0.8 eV. Text, p. 7: "the absence of a clearly resolved band crossing at EF is consistent with a semiconducting-like electronic structure". Two crystals "at the DESY and Elettra beamlines" are said to give the same qualitative structure; only DESY data are shown.

## 4. Methods (as stated; pages)

- **Growth (p. 2):** CVT; "Elemental Cr (99.999%), Se (99.999%) and I (99.99%) were mixed and sealed under a vacuum of 10^-5 mbar"; hot end 850 °C, cold end 700 °C, 5-7 days; "millimeter-sized crystals were collected from the hot and middle regions of the tube". No masses, no Cr:Se:I ratio, no iodine loading, no cooling protocol.
- **Samples:** a single composition, "I@Cr2Se3" (EDS Cr:Se:I = 40:55:5). The abstract, methods, results and conclusion name only this one sample type. No pristine Cr2Se3 crystal was grown or measured in this work; every comparison with pristine Cr2Se3 uses the literature ([16], [33]). The number of crystals measured per technique is not stated, except ARPES (two crystals, p. 7).
- **XRD/TEM (p. 2):** Rigaku SmartLab, Cu Kα; JEOL JEM-F200, 200 kV. **Magnetization, ac susceptibility, specific heat (p. 2):** QD DynaCool 9 T PPMS. **Resistivity (p. 2):** ARS cryostat; **magnetotransport (p. 2-3):** 15 T cryogen-free system (Cryogenic Ltd). Contact material, geometry, dimensions, excitation current: not stated. **ESR (p. 3):** home-built, 90-1100 GHz, ±16 T, 2-320 K, H//c, results in the Supporting Information only. **Raman (p. 3):** 633 nm, ~1 µm spot; laser power not stated. **DFT (p. 3):** HSE06 in QuantumATK, no SOC, 6x6x2 k-mesh, pristine Cr2Se3 only; U not used. **ARPES (p. 3):** P04/PETRA III, spot ~10 µm, 87 K and 250 K, normal emission, ~80 meV resolution.
- **Analysis:** MR defined by Eq. 3; Hall antisymmetrised by Eq. 7; MR fitted with Eq. 4 at 5-100 K; Curie-Weiss fit at 200-300 K; IRM fit with Eq. 2; Raman phonon modes fitted with Lorentzians and a three-phonon anharmonic model (in the Supporting Information).

**Left unstated:** nominal composition and iodine amount in growth; refined lattice parameters; EDS uncertainty and spatial distribution; sample dimensions, contact layout and current for transport; absolute resistivity data; fit parameter values for Eq. 4 and their uncertainties; whether MR, Hall, 3ω and ρ(T) come from one crystal; Curie constant/effective moment; mass or molar normalisation of C_p; the third-harmonic excitation current and phase; Raman laser power; DFT iodine configuration and the direction and size of the rigid shift; the data in Figs. S1-S3.

## 5. Supplementary material

Referred to in the text and not supplied: Fig. S1(a, b) (field dependence of the T* anomaly, p. 4); Fig. S2(a, b) (ESR spectra at 95 GHz and the temperature evolution, p. 4-5, "described in detail in the supporting information file"); Fig. S3 (Raman fits and anharmonic analysis, p. 6). The arXiv abstract page lists no ancillary file, and no published version exists in the arXiv record (no journal reference). The ESR claim in the abstract rests on this missing material.

## 6. Data and code availability

No data or code availability statement.

## 7. Headline claims (tier from the rubric)

1. Abstract/p. 4: AFM order below T_N ≈ 52 K from magnetization and ESR (tier 1; ESR evidence is in the missing supplement). Phase 2 reclassifies this as non-headline: the title, and the conclusions the abstract draws, depend on the T* crossover, the MR and the iodine attribution, not on the T_N of a host whose antiferromagnetism is already known.
2. Abstract/p. 4: a second broader anomaly near T* ≈ 150 K "coinciding with" a shallow resistivity minimum (tier 2).
3. Abstract/p. 5: predominantly hole-like conduction at ≥ 150 K from the Hall effect (tier 2).
4. Abstract/p. 6: nonlinear Hall below T* plus a third-harmonic anomaly "suggests" multichannel, spatially inhomogeneous transport (tier 2).
5. Abstract/p. 5: −78% non-saturating negative MR at 25 K, 12 T, which "demonstrates strong coupling between charge transport and the magnetic state" (tier 2).
6. Abstract/p. 6: Raman shows no symmetry-changing structural transition near T* (tier 1).
7. Abstract/p. 7: ARPES shows no major reconstruction of the occupied electronic structure across the crossover (tier 2).
8. Abstract/p. 8: the anomaly is "a broad magnetically coupled transport crossover arising from the interplay of short-range magnetic correlations, chemical disorder, and redistribution among competing conduction channels" (tier 2).
9. Abstract/p. 1-3: the crystals are iodine-incorporated Cr2Se3 (8.33% iodine), established by EDS and XPS (tier 2, since all attribution to iodine rests on it).
10. Abstract: "anion incorporation provides an effective route to tuning the coupled electronic and magnetic properties of non-layered Cr2Se3" (tier 3: a claim of causal tuning, with no pristine reference of the authors' own).
11. p. 2: the −78% MR "surpasses the magnitude observed in the initially reported giant magnetoresistance (GMR) material, the Fe/Cr/Fe heterostructure [21]" (tier 2). Phase 2 reclassifies this as non-headline: the abstract does not repeat it and no conclusion depends on it.

## 8. Open questions

- Q-1 (p. 5): the Hall carrier density 1.43 x 10^22 cm^-3 at 200 K; the plot gives ≈ 2.4 x 10^22 cm^-3. Which is right, and is a one-band hole density near one carrier per Cr atom credible next to a semiconducting-like ARPES spectrum?
- Q-2 (p. 5-6): the absolute resistivity "≈ 1 µΩ cm" is not plotted; what are the sample dimensions, contacts and thickness used for rho_xx and rho_xy, and how many crystals?
- Q-3 (p. 6, Fig. 5b): the heat-capacity anomaly is at ≈ 40 K in the figure, but T_N = 52 K in the text; is it the same transition? C_p is in arbitrary units.
- Q-4 (p. 3): which plane is the 0.31 nm spacing? From the stated cell, d(021) = 0.271 nm, d(110) = 0.317 nm.
- Q-5 (p. 3): no pristine Cr2Se3 crystal from the same growth route is measured; how much of T*, the resistivity upturn, the magnetic anisotropy and the MR is due to iodine?
- Q-6 (p. 6): is the third-harmonic voltage of thermal (Joule) origin? Current amplitude, phase and current dependence are not given.
- Q-7 (p. 5): MR for current parallel to the field is described but not shown; the abstract statement "strong coupling" rests on H//c, current ⟂ field only.
- Q-8 (p. 4): S in the IRM fit is quoted in emu g^-1 though the plotted quantity is M/M0 (dimensionless).
- Q-9 (p. 6): Raman range differs between text (100-340 K) and caption (120-230 K).
- Q-10 (p. 2): [21] is cited as the "initially reported" GMR material; it is a 1992 study of sputtered Fe/Cr multilayers. The MR definition here is bounded at −100% and is evaluated at 12 T.
- Q-11 (p. 3): reference [28] (Cr2Te3 thin films) is cited for the Cr2Se3 lattice parameters and space group.
- Q-12 (p. 7): the DFT result for pristine Cr2Se3 (cAFM semiconducting) is compared with an iodine-doped sample by a rigid-band shift; ARPES places E_F ≈ 0.2 eV above the band top.
- Q-13 (p. 4-5): ESR is cited in the abstract for T_N; the ESR data are only in the unsupplied Supporting Information.
- Q-14 (p. 4): ac susceptibility is used to exclude a spin glass, but the frequency test covers only the 35-65 K (H//c) range; the ZFC peak at 31 K (H//c) lies below it.
- Q-15 (p. 5): the text says negative MR is "ruled out" as arising from weak localization, chiral anomaly or Kondo screening; on what measurement?
