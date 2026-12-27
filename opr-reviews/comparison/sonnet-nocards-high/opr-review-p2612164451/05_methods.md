# Phase 5: Methods deep-dive

Done in a single agent. Citation ids refer to `citations.json`; every source cited here was opened in this run (levels in Appendix B of the synthesis).

## Topic 1: Growth, thickness calibration and the substrate as a second conductor

**What the paper does.** Films of 8.3 to 56.8 nm are grown by PLD on TiO2-terminated SrTiO3 from a polycrystalline Sr2Ta2O7 target at Td 600-750 C and pO2 stated as 1e-5 to 1e-3 Torr in Sec. II but 3e-5 to 3e-3 Torr in Sec. III.A (Sec. II; Sec. III.A). Thickness comes from XRR fits calibrated to pulse count. The substrate is annealed and etched before growth. No film is grown on an insulating substrate, and no bare or identically treated STO substrate is measured.

**What standard practice requires.** A film whose resistivity is read from a substrate-supported measurement needs a control showing the substrate's contribution. The closest published work on the same material did this: [28] (C-002) grew STA on insulating GdScO3 and found a high resistivity and low RRR, concluding that the single-slab interpretation is not valid; [30] (C-001) used insulating LSAT "to exclude interface conduction".

**Assessment.** Gap. Without a control, the low resistivity (B-06), the RRR (B-03), the MR (C-01) and the Hall data (E-03 to E-09) cannot be assigned to the film, to an interfacial 2DEG, or to oxygen-vacancy doped STO that the oxygen-poor growth is likely to produce. Disclosure is also incomplete: the pO2 ranges disagree between sections, and which film the "optimised" RRR belongs to is not stated.

**Claims affected.** B-03, B-05, B-06, C-01, D-11, E-03, E-07, E-09, F-01.

**What would close it.** The same film grown at the same Td and pO2 on an insulating substrate (for example LSAT or GdScO3) and the bare STO substrate taken through the same vacuum and temperature cycle, measured in the same way; a thickness series of the STO-side conductance.

## Topic 2: Structural characterisation (XRD, RSM, rocking curves, AFM, SEM)

**What the paper does.** theta-2theta scans, rocking curves (FWHM 0.08 degrees), phi scans and an RSM near (103) (Fig. 1); lattice parameter c versus Td and pO2 (Figs. S3, S4); AFM roughness (Fig. S5). SEM and elemental homogeneity are stated but no SEM or EDS figure appears in the paper or supplement.

**What standard practice requires.** Coherent strain is shown by an RSM with film and substrate at the same in-plane wavevector; a relaxation threshold is taken from measurement or a cited result; a rocking-curve width is compared with the substrate's and does not stand for dislocation density without several reflections or TEM; any image or map described is shown.

**Assessment.** Mostly sound with gaps. The phase purity, coherent RSM, sub-nanometre AFM roughness and strain arithmetic (A-01, A-03, A-08; -2.55 percent recomputed from 3.905 and 4.007 A) hold. Gaps: the 80 nm critical thickness is attributed to [30], which reports no such figure (A-04); the bulk lattice parameter is a DFT value (A-02); c versus Td is stated with the wrong sign (A-05); the rocking-curve interpretation goes beyond the data and the substrate width is missing (A-07); the SEM and EDS evidence is absent (A-09).

**Claims affected.** A-02, A-04, A-05, A-07, A-09.

**What would close it.** An SEM/EDS figure; the substrate rocking-curve width; a thickness series RSM showing where relaxation starts; the correct source for the critical thickness.

## Topic 3: XPS valence analysis

**What the paper does.** Ta 4f spectra at three pO2 are fitted with spin-orbit doublets, equal FWHM and a 4:3 area ratio; the Ta4+ fraction is 10.7, 7.9 and 5.6 percent (Fig. 2). It is then used to argue that oxygen vacancies dope the film and set the carrier density.

**What standard practice requires.** A surface-sensitive probe of an air-exposed film gives a surface-weighted fraction; a doping argument needs the bulk density measured against the same variable and an uncertainty on the fraction.

**Assessment.** Sound for the observation, gap for the inference. The fit constraints are stated and the values match the figure (A-10). However the carrier density was measured only at one pO2 (A-11), and even in the best film about 89 percent of the probed Ta is Ta5+. No uncertainty is given.

**Claims affected.** A-10, A-11.

**What would close it.** Hall density versus pO2 on the same set of films; fit uncertainties; a depth-resolved or in-situ XPS measurement.

## Topic 4: Resistivity analysis (RRR and rho(T) fit)

**What the paper does.** rho(T) at several pO2, Td and thickness values (Fig. 3); RRR up to about 4e3 (the text quotes up to 3897); a fit rho0 + A T^2 + B T^3 over 2 to 250 K with parameters in Table S1 (Fig. S7); the T^2 term attributed to electron-electron scattering because B is said to be orders of magnitude below A.

**What standard practice requires.** RRR is a defect metric only for a single conducting slab (the same point as in Topic 1, [28] C-002); a T^2 term does not discriminate between electron-electron and electron-phonon scattering in these oxides, and [42] (C-003) attributes it to electron-phonon scattering in SrTaO3, SrNbO3 and SrVO3; coefficients quoted in the text must match the table.

**Assessment.** Gap. The measured RRR values and the large drop with pO2 are shown (B-02 up to cosmetic mismatches). The text coefficients A and B (5.54e-6 and 5.54e-8) match nothing in Table S1 (A about 1e-4, B 1e-7 to 8e-6; B-08), B T^3 exceeds A T^2 above about 17-19 K for three films (B-09), the claim of no upturn at low T is not what Fig. 3 shows (B-01), and the interpretation rests on a source that says the opposite (B-09).

**Claims affected.** B-01, B-02, B-03, B-04, B-07, B-08, B-09.

**What would close it.** Table S1 coefficients quoted in the text; a fit with only physically motivated terms and uncertainties; the substrate control of Topic 1.

## Topic 5: Magnetoresistance and the HLN weak-antilocalization analysis

**What the paper does.** MR [rho(B)-rho(0)]/rho(0) with symmetrisation to 9 T (Fig. 4; 1220 percent at 2 K for the 11.4 nm film); a magnetoconductance Delta sigma_xx = sigma_xx(B) - sigma_xx(0) with sigma_xx = rho_xx/(rho_xx^2 + rho_yx^2) in S/um, fitted with the HLN expression plus D B^2 over 0 to 5 T at 2-50 K, with free alpha, B_phi, B_so and D (Eq. 2; Fig. 5; Fig. S8); alpha of about 1e6 is reported and attributed to many parallel channels.

**What standard practice requires.** A WAL correction in a 2D conductor is of order e^2/(pi h) per channel with a prefactor of order 1; [30] (C-001) and [56] (C-008) both express the correction in units of e^2/(pi h). A WAL claim also needs its low-field cusp separated from the classical orbital MR, its dependence on field direction and on temperature, and phase and spin lengths consistent with the film thickness.

**Assessment.** Gap, and the most serious one in the paper. The amplitude of the fitted field dependence (about 5e2 S/um at 5 T and 2 K for the 22.3 nm film, about 11 S as a sheet conductance, about 9e5 times e^2/(pi h)) is the classical magnetoconductance, not a quantum correction; the fitted alpha of about 1e6 is the same discrepancy, not a channel count (D-01, D-02). The fits follow smooth, quadratic-like curves with four free parameters and so do not discriminate between mechanisms (D-03). No out-of-plane versus in-plane comparison, no check of the 2D condition across all films (D-07), no robustness test, no uncertainty.

**Claims affected.** C-01 (MR size only), D-01 to D-07, D-11, D-12.

**What would close it.** Magnetoconductance below about 0.5 T in units of e^2/h per square after subtracting the classical term; its field-direction dependence; fits with alpha fixed near its theoretical value; parameter uncertainties.

## Topic 6: Extraction of the Rashba parameter

**What the paper does.** alpha_R = hbar^2/(2 m l_SO) with l_SO from the HLN B_SO (Fig. 5(f)); no mass, film, temperature or l_SO value is given for the quoted 1.2e-12 eV m; a ranking against other systems (Fig. 5(d)) places the result "among the highest".

**What standard practice requires.** The relation depends on the effective mass and on a D'yakonov-Perel relaxation mechanism, which is shown by tau_so versus the momentum scattering time (P-26; [56] C-008 and [59] C-007 do so). [56] gives tau_so = hbar^4/(4 alpha^2 m^2 2D), so the same l_so gives an alpha smaller by a factor of sqrt(2) than the paper's relation. A benchmark chart should include the systems that are higher.

**Assessment.** Gap. My recomputation: with hbar^2/(2 m_e) = 3.81e-20 eV m^2, l_so = 11.3 nm and m = 2.8 m_e (the value used in [30], an assumption taken from SrNbO3) gives 1.2e-12 eV m; the free-electron mass gives 3.4e-12; the free-electron mass with l_so = 4 nm (the 12 K value) gives about 9.5e-12. The result depends on unstated choices by a factor of about 8, it uses a relation that differs from [56] by sqrt(2), and no DP versus EY test is shown although Ta is a 5d element. The film conducts mainly in a bulk-like channel, not in a single 2D Rashba band. Fig. 5(d) itself shows AlOx/KTO, EuO/KTO, CaZrO3/STO and LAO/STO above this work. A value of the same size on an insulating substrate is already in [30] (C-001), so it is not specific to the STO interface.

**Claims affected.** D-08, D-09, D-10, D-11, D-12, F-01.

**What would close it.** The mass, the film and the temperature stated; tau_so versus tau_p; gate or thickness dependence; a measurement of the spin splitting (SdH, ARPES or spin pumping); the same relation as in [56].

## Topic 7: Hall measurements and the three-carrier model

**What the paper does.** Single-band n and mu at 100-300 K (Fig. 6(b), S9); a three-carrier model (Eqs. 3, 4) fitted to Rxy(B) at 2-20 K with n_STA, mu_STA fixed at the room-temperature values and mu_STO fixed at 1000 cm2/Vs; free: n_2DEG, mu_2DEG, n_STO; the sign of the 2DEG imposed as hole-like (Fig. 6(a,c,d)).

**What standard practice requires.** A multi-carrier fit should reproduce the measured zero-field sheet conductance (P-28; [28] C-002 writes G_total = G_STO + G_2DEG + G_STA and checks it against rho) and be constrained by rho_xx(B) as well as Rxy(B); fixed parameters should be consistent with the paper's own data.

**Assessment.** Gap. The nonlinear Hall effect is real (E-05) and shows more than one channel (E-06). But mu_STA is fixed at about 25 cm2/Vs while Fig. S9(b) gives 740 cm2/Vs at 100 K and Table S1 with n = 2e21 cm^-3 implies about 9e4 cm2/Vs at 2 K; I evaluated Eqs. (3, 4) with the stated inputs and the model sheet conductance is 0.01 to 0.02 S against t/rho0 = 32 S measured (about 1600 to 3000 times too resistive, E-07). The substrate thickness needed to turn n_STO into a sheet quantity is not given. The interfacial channel accounts for about 0.04 to 0.15 percent of the sheet conductance; its density falls three- to five-fold on cooling (Fig. 6(d); E-12), the sheet carrier density is nearly the same for two films of different thickness (n times t about 2.3e15 cm^-2, E-03), and the hole sign is a modelling choice [28] (C-002). The 3000 cm2/Vs is therefore not a measurement of an interfacial mobility.

**Claims affected.** E-02, E-03, E-05 to E-12, F-01.

**What would close it.** A fit to Rxy and rho_xx with the fixed values replaced by the measured ones and with the conductance sum enforced; fit uncertainties; Shubnikov-de Haas oscillations or gated Hall data; the same measurement on the control samples of Topic 1.

## Topic 8: Controls, alternatives and independent evidence

**What the paper does.** No control sample is shown (Topic 1). The alternatives to a quantum reading of the low-field MR (classical multi-band MR), to a spin-orbit coupling from the bulk (Elliott-Yafet) and to a substrate channel are not tested. The headline claims rest on one transport technique (Hall, MR) per claim.

**What standard practice requires.** Each tier-3 claim needs tests aimed at the ordinary explanations, with at least two independent measurements (P-12, P-13).

**Assessment.** Gap. Giant Rashba splitting, a high-mobility interfacial 2DEG and a mobility an order of magnitude above LAO/STO are each exceptional (tier 3) and each rests on a fit of a smooth transport curve. None has a second, independent probe.

**Claims affected.** D-08, D-10, D-11, D-12, E-08, E-09, E-10, F-01.

**What would close it.** The list in the synthesis, section 8.

## Topic 9: Uncertainty, statistics and consistency across text, figures and supplement

**What the paper does.** One film per condition; no uncertainty on any fitted or derived value; some films omitted from Figs. 4 and S8 (8.3 and 44.6 nm); the film thickness for Figs. 3(a,b) and 6(b) is unstated; the Fig. 3(a,b) blue curve looks like the 8.3 nm film, not the film in the caption.

**What standard practice requires.** The number of independent samples per condition and the unit of replication; fit uncertainties carried into derived quantities; the same quantity the same everywhere.

**Assessment.** Gap. Besides the points in Topics 2 to 7: the pO2 range disagrees between Sec. II and Sec. III.A, the orders of magnitude differ between caption and text (B-02), the "tenfold" MR enhancement is 3.5 to 6.7 times (C-02), and Fig. 5(c,e,f) at 50 K does not show B_so above B_phi (D-05). The numbers I recomputed that do agree are the strain, the Ta4+ percentages, the MR peak and the Table S1 means for rho0.

**Claims affected.** A-05, B-02, B-08, C-02, D-05, E-12.

**What would close it.** A table with every number of samples and every uncertainty; correction of the text values.

## Topic 10: Availability of data and analysis

**What the paper does.** "Available from the corresponding author upon reasonable request"; no code; the supplement is inside the PDF; the SI section for the three-carrier fit is cited as S7 but holds only high-temperature Hall data.

**What standard practice requires.** Raw Hall and MR traces for the films analysed and the fit scripts with all fixed parameters.

**Assessment.** Gap, easy to close. The reported fits cannot be repeated from the paper alone (Topics 5 to 7), and the missing items include the mass, substrate thickness and fit ranges.

**Claims affected.** All claims that rest on the fits (D-01 to D-12, E-06 to E-12).

**What would close it.** A data and code deposit for Figs. 4 to 6 and S8, S9.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 10; request-only statement |
| P-2 | Analysis repeatable | departs | D-08; E-07; Topics 5-7 |
| P-3 | Uncertainty on headline quantities | departs | D-08; E-08; Topic 9 |
| P-4 | Uncertainty carried to derived values | departs | D-08; E-08; Topic 6 |
| P-5 | Calibration described | not enough detail to tell | Topic 1; thickness from XRR described, thermometry and geometry factors not |
| P-6 | Control where effect absent | departs | Topic 1; D-11; E-09 |
| P-7 | Disclosure of choices and omitted films | departs | C-02; Topic 9 |
| P-8 | Alternatives tested | departs | Topic 8; D-01; D-11; E-07 |
| P-9 | Processing steps described | departs | D-01 (no stated fit range or window); Topics 5-7 |
| P-10 | Raw and processed shown together | departs | E-05; D-01 |
| P-11 | Robustness to processing | departs | D-01; E-07; Topics 5-7 |
| P-12 | Evidence strength matches tier 3 | departs | D-08; D-10; E-08; Topic 8 |
| P-13 | Independent measurements | departs | Topic 8; F-01 |
| P-14 | Conclusions match results | departs | D-12; E-08; E-09; F-01 |
| P-15 | Values beyond established limits | departs | D-02 (alpha about 1e6); E-04; E-10 |
| P-16 | Same value everywhere | departs | A-05; B-02; B-08 |
| P-17 | Derived numbers recomputable | departs | D-08; E-04; A-02 (strain recomputes), C-02 |
| P-18 | Figures match text | departs | B-01; D-05; E-12 |
| P-19 | Separate panels are different data | departs | Topic 9; Fig. 3(a,b) blue curve; B-04 |
| P-20 | Number of independent samples | departs | Topic 9; A-07; B-04 |
| P-21 | Effect sizes with uncertainties | departs | D-03 |
| P-22 | Choices affecting results disclosed | departs | D-08; E-07; C-02 |
| P-23 | Scatter consistent with measurement | not enough detail to tell | D-03; B-07; Fig. 3 has about 20 points below 300 K |
| P-24 | WAL magnitude of order e^2/(pi h) | departs | D-01; D-02 |
| P-25 | 2D condition and bulk excluded | departs | D-07; D-11; Topic 5 |
| P-26 | DP versus EY mechanism identified | departs | D-08; Topic 6 |
| P-27 | Mass and relation consistent with DP | departs | D-08; Topic 6 |
| P-28 | Conductance sum and rho_xx constraint | departs | E-07; Topic 7 |
| P-29 | Parallel STO conduction control | departs | Topic 1; B-05; D-11 |
| P-30 | T^2 term interpretation and coefficient hierarchy | departs | B-09; B-08; Topic 4 |

## Effect on verdicts

No verdict changed. All 49 claims were scrutinised with the same sources and calculations that are used in this section; the topic assessments restate the Phase 3 findings. The Phase 5 check that mattered most was the repeat of the conductance sum for the three-carrier model (Topic 7), which agrees with E-07 as written.
