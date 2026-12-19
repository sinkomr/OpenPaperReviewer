# Methods deep-dive

Citation ids: C-001 Hutt et al. (ref. [46]); C-008 Beck and Anderson, J. Appl. Phys. 62, 541 (1987); C-009 Hikami, Larkin and Nagaoka, Prog. Theor. Phys. 63, 707 (1980); C-010 Dressel and Gruner, Electrodynamics of Solids (2002); C-011 JCGM 100:2008; C-012 Feng et al., Phys. Rev. B 82, 235121 (2010). Benchmark sources: in Phase 7 the abstracts of C-008 and C-012 were opened; C-009, C-010 and C-011 remain at record level only (C-009: its title confirms the two-dimensional setting). None of the standard-practice statements below is a quotation from a benchmark; they are this reviewer's judgement, and the benchmark ids mark where a reader can look.

## Topic 1: Crystal growth, composition and sample description

**What the paper does.** Crystals are grown from Bi flux; composition is given as close to nominal (Sec. II A, claims A-01, A-02); Sec. II A also lists the cuts used for magnetic, transport and optical work. The crystal face is called (100) in one place and (001) in another, and the Fig. 3 caption puts the field rotation in the (001) plane with the current along [010]. The number of crystals measured, their dimensions, contact geometry and residual-resistance ratio are not stated; the SI gives no second crystal.

**What standard practice requires.** The number of independent samples and the unit of replication are stated, and a geometry that fixes the angular measurements is given unambiguously (P-19, P-30). Bi-flux growth can leave Bi inclusions that matter for a low-carrier compound; a statement about excluded flux is normally made.

**Assessment.** Gap. The growth and composition are described adequately for a first report; the missing crystal count and the inconsistent face labelling matter because every angular and Hall conclusion depends on the orientation.

**Claims affected.** A-01, A-02, C-02, F-03.

**What would close it.** The number of crystals measured per technique, sample dimensions and contact layout, a statement on flux inclusions, and one unambiguous orientation convention.

## Topic 2: Magnetization and specific heat

**What the paper does.** Susceptibility, magnetization and specific heat (SQUID and relaxation calorimetry) give T_N = 2.2 K, a metamagnetic step near 0.8 T, a Schottky anomaly near 8 K and field suppression of order above about 3 T (Fig. 1; A-03, A-05, A-08, A-09). The Curie-Weiss fit reports mu_eff = 10.41 mu_B.

**What standard practice requires.** Reported moments are reproducible from the plotted data; the transition temperature is defined (peak, onset or derivative) with an uncertainty.

**Assessment.** Largely sound for the existence of antiferromagnetic order, which has two independent signatures (susceptibility and heat capacity, A-03, A-07). Gaps: the plotted inverse susceptibility implies mu_eff of about 9.7 mu_B, not 10.41 (1/chi at 300 K of 26.5 against 23.2 in the same units); the definition of T_N is not given; the M(7 T) comparison with the crystal-field expectation is offered without a crystal-field model (A-04, A-06). The effect on the central claims is small, since the antiferromagnet label does not depend on the Curie-Weiss constants.

**Claims affected.** A-04, A-06 (Partially Supported, Minor).

**What would close it.** The fit window and data behind the Curie-Weiss fit, with uncertainties, and the definition of T_N.

## Topic 3: dc resistivity, magnetoresistance and weak antilocalization

**What the paper does.** rho(T) at several fields (Fig. 2(a)), magnetoresistance at fixed temperatures (Fig. 2(b), 2(c)) in transverse and longitudinal geometries, an HLN fit of the low-field cusp (B-04), and the assertion of a "semiconductor-like" resistivity (B-01).

**What standard practice requires.** The same magnetoresistance should come out of the rho(T) series at fixed field and the MR(B) sweeps at fixed temperature; the HLN form is used within the field range where it applies, with the prefactor in the correct units and the number of free parameters small against the data (C-009; P-27). A semiconductor-like claim is supported by thermal activation across a gap or a stated crossover (P-14).

**Assessment.** Gap in internal consistency and in the WAL analysis. At 30 K and 50 K the 8 T/0 T ratio read from Fig. 2(a) is about -15% and -2%, against about -26% and -14% read from Fig. 2(b) (open question Q-3); the paper does not explain the difference. The HLN prefactor needs about -3.4 x 10^7 m^-1 at 2 K whereas the text states a value of order 10^6, and a magnetic contribution competes at 2 K, close to T_N (B-04, Unsupported). On the positive side, the observation of negative MR in both geometries (B-05) is a fair argument against a chiral anomaly origin, and the upturn above 4 T is reproduced in the data (B-03, Supported).

**Claims affected.** B-01, B-04, B-05, B-06.

**What would close it.** A reconciliation of Fig. 2(a) and 2(b), the HLN fit with parameter uncertainties and field range, and an activation analysis of rho(T).

## Topic 4: Multiband Hall analysis

**What the paper does.** The Hall conductivity sigma_xy(B) is fitted with two bands at 4-50 K and three bands at 2 K (Sec. S3, Fig. S3), giving densities of order 10^18 cm^-3 and mobilities of order 10^3 cm^2 V^-1 s^-1; the change from two to three bands is read as supporting Fermi-surface reconstruction (B-08 to B-11).

**What standard practice requires.** A multicarrier fit to the Hall curve alone does not fix the parameters; the same parameters must reproduce sigma_xx(0) and the magnetoresistance, and the number of species is justified against alternatives with uncertainties on the parameters (reviewer's judgement; C-008 introduces the mobility-spectrum approach to the same problem, abstract level; P-23, P-24).

**Assessment.** Gap. Recomputation shows that the 2 K parameters give sigma(0) = 1.54 x 10^3 S cm^-1 against about 2.2-2.3 x 10^2 measured (a factor 6.6) and a model magnetoresistance of +520% against -3% measured; the two-band sets at 4-50 K are 1.6 to 2.5 times too conductive (B-09). Densities at 4 K and 2 K differ by about a factor of 12 across a 2 K step (B-11). The qualitative statement that the Hall curve is nonlinear and needs more than one carrier type is sound (B-08, B-10); an anomalous Hall contribution is a competing explanation that is not discussed. This topic carries the largest effect on the central interpretation (F-02).

**Claims affected.** B-07 to B-11, F-02, F-03.

**What would close it.** Joint fits to sigma_xx(B) and sigma_xy(B) with uncertainties, the same model at 1.8, 2, 2.5 and 4 K, and an assessment of an anomalous Hall term; quantum oscillations across the AFM boundary.

## Topic 5: Angular magnetoresistance and Fourier analysis

**What the paper does.** Polar plots of rho(theta) at 2 K and 4 K, field 2-9 T, are fitted with Eq. 2 (C_0 + C_2 cos(2 theta + phi_2) + C_4 cos(4 theta + phi_4)); the extracted C_2 and C_4 versus field are shown in Fig. S4(c) (C-01 to C-07).

**What standard practice requires.** Fit phases are fixed or reported, uncertainties of C_2 and C_4 are stated so that a sign change is meaningful, and the fit residuals are shown where the line shape departs from a sinusoid (C-011; P-30).

**Assessment.** Mixed. The existence of two-fold and four-fold components and the sign change of C_4 near 4 T at 2 K are visible in the data (C-01, C-04, Supported). Gaps: C_2 stays negative in Fig. S4(c), so the statement that both components "change sign near magnetic field of 4 T" is contradicted for C_2 (C-05); several fits at 5-9 T miss flat and clipped plateau segments of the data, so the Fourier coefficients carry unquantified systematic error (C-03); no uncertainties are given for C_2, C_4 or the phases; the same crystal geometry is described with (001) and (010) in different places.

**Claims affected.** C-03, C-04, C-05, F-01.

**What would close it.** Coefficients with uncertainties and phases, a fit including a sixth harmonic or a mixed form for the plateaus, and the raw rho(theta) at each field in the SI.

## Topic 6: Optical reflectivity, Kramers-Kronig analysis and Drude-Lorentz fits

**What the paper does.** Far-infrared to 18000 cm^-1 reflectivity at 5-295 K (Fig. 4(a)), Kramers-Kronig and a Drude-Lorentz decomposition (Fig. 4(b), Fig. 5), Eq. 3 for the optical dc conductivity, and an energy-gap statement from the absorption band near 2.4 eV (Fig. S6) (D-01 to D-09).

**What standard practice requires.** Extrapolations at both ends are stated and their effect on the Drude parameters assessed, fit parameters carry uncertainties, and the optical dc conductivity and carrier density are compared with transport and Hall values (C-010; P-25, P-26).

**Assessment.** Mixed. The reflectivity edge, the loss-function shift and the numerical value of sigma_dc from Eq. 3 are reproducible from the figures (D-01, D-07; Eq. 3 gives 135 S/cm against the plotted 133). Gaps: the extrapolations are not stated; the spectra begin at 130 cm^-1, close to the screened plasma frequency and the scattering rate and overlapping phonons, so the Drude width and weight are weakly constrained; optical and dc conductivities differ by 26% at 295 K and in temperature dependence by a factor of about three (the paper itself says the minimum and temperature dependence are "more pronounced in the transport data"), and omega_p^2 changes by 4% over 5-35 K while the fitted Hall density changes sevenfold, which points to the poorly constrained Hall fits (B-09) as much as to the optics (D-02); the "gap" of 2.5 eV in Fig. S6 lies at the edge of the measured range and conflicts with a calculated gap of 27 meV and an onset near 0.25 eV (D-09). At the lowest temperatures the comparison with GdPtBi understates the factor between the plasma frequencies, and it ignores the condition for linear sigma_1 (C-001; D-03, D-05).

**Claims affected.** D-02, D-03, D-05, D-06, D-08, D-09.

**What would close it.** The extrapolations and fit parameters with uncertainties, a simultaneous Drude analysis with the Hall data, and a calculated sigma_1 compared with the measurement.

## Topic 7: Electronic-structure calculations

**What the paper does.** VASP calculations with GGA and MBJGGA, with and without U_eff = 8 eV on Dy 4f, for nonmagnetic and ferromagnetic states and for lattice parameters changed by 1% (Figs. 6, 7, 8, S7) (E-01 to E-08).

**What standard practice requires.** The calculated state matches the measured one (here antiferromagnetic), the 4f treatment is stated, the gap and band order are tested against functional and lattice parameter, and the calculated quantity is compared with a measured one (C-012, C-001; P-28, P-29).

**Assessment.** Gap. The equilibrium lattice parameter, the 4f treatment in the nonmagnetic calculation and the k-mesh are not given; no antiferromagnetic calculation is shown; the gap changes from 27 meV to 0.25 eV under a 1% lattice change and between zero and 0.11 eV with the functional; the paper states the dependence in the text but the abstract does not. The figures themselves are consistent with the text (E-02, E-03, E-04, E-05). No Fermi surface, transport or optical quantity is calculated, so the link to experiment is argued only (E-06, E-08).

**Claims affected.** E-01, E-06, E-07, E-08, F-04, F-07.

**What would close it.** A calculation for the antiferromagnetic state at the measured lattice parameters, Fermi surfaces at the experimental chemical potential, and a calculated sigma_1.

## Topic 8: Statistics, uncertainty and replication

**What the paper does.** Almost no quantity carries an uncertainty (T_N, mu_eff, Hall parameters, C_2, C_4, omega_p, gamma, gaps); fit windows and the choice of model by temperature (two bands against three) are not justified; a single crystal set appears to underlie all results.

**What standard practice requires.** Uncertainties with stated origin and propagated into derived quantities; replication across samples; effect sizes in place of thresholds for sign changes (P-3, P-4, P-19, P-20, P-21).

**Assessment.** Gap, affecting every quantitative statement. The headline interpretations rest on sign changes and onsets at 3-5 T that are read by eye, and a sign change is meaningful only if the coefficient is distinguishable from zero.

**Claims affected.** C-04, B-09, B-11, D-02, F-01.

**What would close it.** Uncertainties on the fit parameters and on all coefficients, and a second crystal with at least the MR, Hall and angular data.

## Topic 9: Availability of data, code and supplementary material

**What the paper does.** The supplementary material is bound into the PDF (SI pp. 11-17). No data-availability statement is given; no data deposit, fit scripts, structure files or calculation inputs are mentioned.

**What standard practice requires.** A stated place for the data behind the main figures and for calculation inputs (P-1, P-2).

**Assessment.** Gap. The SI is substantial and was read in full, but nothing here lets a reader repeat the Hall or optical fits or the calculations.

**Claims affected.** all quantitative claims (limits a reproduction, not a verdict).

**What would close it.** A data statement with a repository for the raw sweeps, spectra and inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability and place | departs | Topic 9 |
| P-2 | Analysis precise enough to repeat | departs | Topics 4, 6, 7, 9 |
| P-3 | Uncertainties with stated origin | departs | Topic 8 |
| P-4 | Uncertainties propagated to derived quantities | departs | Topics 4, 6, 8; B-09, D-02 |
| P-5 | Calibrations described | not enough detail to tell | Topic 1; Sec. II A |
| P-6 | Control where effect should be absent | departs | Topic 3; 4 K data serve in part; B-06, F-01 |
| P-7 | Ordinary alternatives tested for headline interpretations | departs | Topics 3, 4, 5; F-01, F-02 |
| P-8 | Each processing step described | not enough detail to tell | Topics 5, 6; C-03 |
| P-9 | Unprocessed data shown alongside processed | complies | reflectivity, rho(B) and polar plots shown; Topic 5 |
| P-10 | Features survive changes to processing | departs | Topics 4, 5; B-09, C-03 |
| P-11 | Tier-3 evidence excludes ordinary explanations | departs | F-01, F-02, F-04 |
| P-12 | More than one independent measurement per headline | departs | F-01 rests on transport only; complies for F-03 |
| P-13 | Conclusions traced and not stated too strongly | departs | E-01, F-04; Topic 7 |
| P-14 | Values beyond established limits accounted for | departs | D-03, D-09; Topic 6 |
| P-15 | Same value and units throughout | departs | A-04, Fig. 2(a) against 2(b); Topics 1, 2, 3 |
| P-16 | Derived numbers recomputable | departs | B-09, A-04, D-02; Topics 2, 4, 6 |
| P-17 | Figures show what the text says | departs | C-05, D-09; Topics 5, 6 |
| P-18 | Separate panels show different data | complies | no duplicated panels seen at page resolution; no image forensics performed |
| P-19 | Number of independent samples stated | departs | Topic 1 |
| P-20 | Effect sizes with uncertainties | departs | Topic 8; C-04 |
| P-21 | Analysis choices disclosed | departs | Topics 4, 5; B-09 |
| P-22 | Spread and fit quality plausible | departs | C-03, B-09; Topics 4, 5 |
| P-23 | Hall parameters reproduce sigma(0) and MR | departs | B-09; Topic 4 |
| P-24 | Number of carrier species justified | departs | B-09, B-11; Topic 4 |
| P-25 | KK extrapolations and fit parameters adequate | departs | D-02, D-09; Topic 6 |
| P-26 | Optical and dc conductivity agree | departs | D-02; Topic 6 |
| P-27 | HLN applied where valid | departs | B-04; Topic 3 |
| P-28 | Calculation matches magnetic state, robust to functional | departs | E-01, E-06; Topic 7 |
| P-29 | Calculated quantity compared like for like | departs | D-05, E-08; Topic 7 |
| P-30 | AMR fit phases, uncertainties and geometry | departs | C-03, C-05; Topics 1, 5 |

## Effect on verdicts

No verdict changed in Phase 6. (Phase 7 changed one verdict after the defence pass; see `07_verification.md`.)
