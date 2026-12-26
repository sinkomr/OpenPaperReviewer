# Methods deep-dive

## Topic 1: Structure and composition

**What the paper does.** SXRD 100-400 K with Rietveld refinement, THz, Laue, SEM-EDS (Sec. III A, supp. I-III).

**What standard practice requires.** Refinement statistics and uncertainties per dataset; composition by a calibrated method when it is used to exclude inhomogeneity.

**Assessment.** Transition well shown. Gaps: identical R factors in Tables I and II; oxygen positions fixed below Ts; bond table (Fig. S2d) inconsistent in one length; EDS numbers far from nominal.

**Claims affected.** A-04, A-05, A-08, A-10, A-12, E-07.

**What would close it.** CIF files, per-dataset statistics, WDS or ICP composition.

## Topic 2: Magnetometry

**What the paper does.** χ(T) and M(H) on crystals, 0.4-300 K (Sec. III B, supp. IV). Three-directional information is limited to H∥c and H⊥c.

**What standard practice requires.** Demagnetization treatment for platelets at low field, and control of magnet remanence for hysteresis statements.

**Assessment.** Sound for θ, µeff and saturation. Gap: platelet demagnetization (4πM up to ≈0.43 kG against fields of 50-100 Oe) is not mentioned, so the low-field anisotropy of Fig. S6 and χ values there are partly geometric; hysteresis statement conflicts with the inset.

**Claims affected.** B-04, B-07.

**What would close it.** Demagnetization factors, calibrated remanent field, ZFC/FC below TN2.

## Topic 3: Heat capacity subtraction

**What the paper does.** One Debye plus three Einstein terms fitted over 17-109 K with fixed weights 1:4:3:5 (supp. V).

**What standard practice requires.** A non-magnetic analogue, or a range of lattice models and fit windows, when the lattice term exceeds the magnetic one (unverified judgement).

**Assessment.** Gap. At 15 K the model lattice term is ≈23 J/mol K against Cm ≈ 0.3; Cm is forced to zero at 17 K by the window.

**Claims affected.** C-02, C-04, C-05.

**What would close it.** Spread of ΔS over fit windows and models.

## Topic 4: NMR and ESR in field

**What the paper does.** 133Cs spectra, shift and 1/T1 at 45-70 kOe; X-band ESR at ≈3.3 kOe (Sec. III D, supp. VI-VII).

**What standard practice requires.** K-χ analysis with magnetization that represents the field used [C-006]; g-tensor compared with local bond geometry [C-004].

**Assessment.** Data look good (single-exponential recovery over two decades, Fig. S8). Gap: field effects are read as correlation effects; low-field χ set against high-field K; platelet demagnetization not treated; orbital assignment conflicts with g and bond lengths.

**Claims affected.** D-01, D-02, D-03, D-04, D-06, D-07. The 8 K scale (G-01) also rests on zero- and low-field data.

**What would close it.** K against M/H at matching field, low-field 1/T1, angular ESR.

## Topic 5: Neutron diffraction

**What the paper does.** 4 K nuclear reference, difference patterns, IR3 and IR4 compared, moment from (002) against T (Sec. III E, supp. VIII). Refinement framework as in [C-005].

**What standard practice requires.** Comparison of all allowed representations with mixed basis vectors, peak widths to state long-range order.

**Assessment.** A-type stacking is well supported by the strong (002). Gaps: two of four representations shown; b versus a marginal; no data 2.2-4 K; no correlation length at 2 K; low-Q tail on (002) unexplained; 4 K fit χ² ≈ 860 by the quoted R factors.

**Claims affected.** E-03, E-05, E-06, E-07.

**What would close it.** Single-crystal neutron data; powder points at 2.3-3 K.

## Topic 6: Muon spin relaxation

**What the paper does.** ZF-µSR on a pulsed source, Bessel-function fits, power-law fits of two frequencies (Sec. III F, supp. IX). A Bessel line shape is used as a description of broad field distributions in [C-007], where volume fractions are also discussed.

**What standard practice requires.** Parameter table with asymmetries and goodness of fit; volume fraction from transverse-field data.

**Assessment.** Static fields shown. Gaps: no volume fraction, fit parameters for the oscillating regime not tabulated, excluded points used in Fig. 12c, FFT peaks up to 10 MHz against two fitted branches.

**Claims affected.** F-01, F-02, F-03, F-06, E-05.

**What would close it.** Full parameter tables and a transverse-field run.

## Topic 7: Consistency and availability

**What the paper does.** No data or code statement; an ILL data DOI for neutrons.

**What standard practice requires.** Deposited data and structure files [core cards].

**Assessment.** Gap. Ts 140/146 K; interlayer spacing label; TN1 drawn at 2.56 K in Fig. 10 and called 2.6 K in Fig. 11; caption "double" Bessel against single-Bessel Eq. 3; supplement refers to "Sx(b)".

**Claims affected.** A-07, A-13.

**What would close it.** Deposit of data and CIFs, one value per quantity.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Uncertainties on headline numbers | departs | B-01, E-04; Topic 7 |
| P-3 | Model uncertainty propagated | departs | C-04, E-04 |
| P-4 | Comparisons with effect absent | not enough detail to tell | B-04, D-03 |
| P-5 | Alternatives tested by measurement | departs | D-02, D-03, G-01, E-07 |
| P-6 | Processing and fit ranges robust | departs | C-05, E-08, F-03 |
| P-7 | Independent support, matched conclusions | departs | E-05 |
| P-8 | Internal consistency of values | departs | A-05, A-07, A-12, A-13 |
| P-9 | Sample numbers and scatter | not enough detail to tell | Topic 1; A-08 |
| P-10 | Lattice model tested | departs | C-04; Topic 3 |
| P-11 | K against field-matched M | departs | D-02 |
| P-12 | g and bonds against orbital | departs | D-07, A-04 |
| P-13 | All representations compared | departs | E-03 |
| P-14 | µSR fractions and parameters | departs | F-01; Topic 6 |

## Effect on verdicts

No verdict changed.
