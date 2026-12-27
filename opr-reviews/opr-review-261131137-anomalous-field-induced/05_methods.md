# Phase 5: Methods deep-dive

## Topic 1: Samples, their identity and their characterization

**What the paper does.** Arc-melted polycrystal with 2-3% unnamed secondary phase; crystals grown from a Ga-rich melt in graphite inside sealed Ta, slow cooled (Supp. a). Powder XRD with Rietveld refinement using a modified Ce2Ir3Ga5 CIF (Fig. S1, Table S1); EDX mentioned without data. χ measured on a crystal with H || [001]; AC susceptibility on a ~1 mm crystal; resistivity on "an approximately millimetre-sized irregularly-shaped sample"; the specimen for specific heat is not identified.

**What standard practice requires.** Growth details (complied), measured composition, a stated XRD detection limit, and for each data set the specimen used and its characterization (checklist items P-36, P-39, P-53, P-54, P-64-P-66).

**Assessment.** Gap. The growth route is well described and the structure assignment is plain. But it is not stated which specimen (polycrystal or which crystal) gave the specific heat and the resistivity, nor their orientation; refinement quality and site occupancies are not reported; composition numbers are absent. This matters because the central interpretive question (is the large, field-dependent residual resistance intrinsic or disorder-driven?) depends on the disorder in exactly those specimens, and because all field scales depend on orientation (moment anisotropy 0.8 vs 0.44 µB).

**Claims affected.** A-01, B-05, C-01, E-06, F-01, F-02, F-15, F-16, G-02.

**What would close it.** A table listing, for each figure, the specimen, its growth batch, mass/dimensions, orientation and characterization; refined occupancies and agreement factors; EDX compositions.

## Topic 2: Electrical transport and the absence of absolute resistivity

**What the paper does.** Four-probe ac resistance with gold wires and silver paste, 30 µA rms at 37 Hz; PPMS ³He above 0.5 K, dilution refrigerator 0.02-5 K to 18 T (Supp. a). R reported in mΩ or normalized; no geometric factor "because of the difficulty in evaluating the geometrical factor of the small, irregular crystals" (II.a). Magnetoresistance isotherms are interpolated from fixed-field temperature sweeps at 0-8, 10 and 18 T (Supp. e).

**What standard practice requires.** Resistivity in absolute units, contact configuration, current homogeneity, a check that excitation does not heat the sample at 20 mK, and the field direction relative to current and crystal axes (P-40-P-43).

**Assessment.** Gap. The data are clean and the 0-18 T, 20 mK-5 K coverage is a strength. But without absolute resistivity, "huge"/"anomalously large" residual resistivity (F-15) and the Kadowaki-Woods comparison (D-09) cannot be assessed, and grain-boundary or crack contributions in an irregular sample cannot be bounded. 30 µA through a ~12 mΩ sample dissipates about 11 pW in the sample itself (contact resistances, not given, add to this); no excitation-dependence check is shown, so heating at 20 mK cannot be excluded or confirmed. The field direction is not given. Fig. 3(b) contains points at 12 and 14 T that do not appear among the fields of Fig. 2(b) or Fig. S5, and the normalized values at 1 and 2 T differ from those implied by Fig. 2(b) by about 0.02.

**Claims affected.** B-05, D-02, D-08, D-09, F-03, F-07, F-15, G-01.

**What would close it.** A geometric factor (even approximate, or via a bar-shaped crystal), the field and current directions, an excitation check at base temperature, and the source of the 12 and 14 T points.

## Topic 3: Specific heat and its background subtraction

**What the paper does.** Relaxation (³He PPMS) and compensated heat-pulse calorimetry (25 mK-4 K). Phonon term from La2Rh3Ga5; nuclear term from fitting C/T = γ + α/T³ at low T; entropy from Cmag/T (Supp. d; Figs. 1c, S3, S4).

**What standard practice requires.** Sample mass, addenda, thermal-contact quality, the fitting range of each background term and the sensitivity of the extracted γ to it (P-44-P-47).

**Assessment.** Partly sound. The use of the non-magnetic analogue is good practice and the raw data are shown (Fig. 1c, Fig. S3a), so the large zero-field γ and the flat zero-field plateau are directly visible. Gap: γ(H) above 1 T depends on the nuclear subtraction, whose fitting window and α(H) are not reported; γ and α are fitted over the same range where γ is read off, so their correlation sets the uncertainty on γ(H), which is never given. γ(H) feeds E-02, D-05 and the field-scale comparison F-04.

**Claims affected.** D-04, D-05, E-02, F-04, F-06, F-13.

**What would close it.** α(H) with fitting windows, compared with the expected nuclear Zeeman/quadrupole terms of Rh and Ga, and γ(H) with uncertainties.

## Topic 4: Magnetic order: probes and their limits

**What the paper does.** Three probes (dR/dT, d(C/T)/dT, χ′ at 5 Hz) locate a transition at 0.45 K; field dependence in χ′ to 0.15 T and in C to 0.3-0.5 T (II.b).

**What standard practice requires.** A probe of the order parameter, the anomaly size and entropy, and for a susceptibility cusp a frequency test (P-24-P-27, P-30, P-68).

**Assessment.** Sound for the existence of a transition (three independent probes agreeing on T0, field-sensitive). Gap for its nature: no microscopic probe, single frequency, χ′ only in arbitrary units (filling factor 5-15%), no entropy balance; the "third-order" label is not demonstrated.

**Claims affected.** C-01 (supported), C-02, C-04, C-06.

**What would close it.** µSR or neutron diffraction; χ′ at several frequencies; entropy released at T0.

## Topic 5: Comparison with single-ion Kondo theory

**What the paper does.** Digitizes Costi's A↑(0,0,H) and ρ(T→0,H) (six fields) [C-001] and a Schlottmann T = 0 curve [C-002]; scales each with free vertical and horizontal factors and, for R0, a field-independent fraction; compares the fitted field scales (2.25, 4.3, 6.9 T); converts them to Kondo temperatures with assumed g-factors.

**What standard practice requires.** A model that predicts the measured quantity; stated free parameters with uncertainties and correlations; residuals; alternative fits to test whether a model really fails (P-58-P-63); finite-temperature theory where data are at finite temperature.

**Assessment.** Gap, and the most consequential one. (i) γ(H) is compared with the impurity spectral density, which the source shows is pinned by the phase shift (A(0,0,0) = 1/π for any TK) and is not a calculation of γ; the paper's own reference [32] reports specific-heat curves in field [C-003]. (ii) Only six theoretical resistivity points are used, one above 7.2 T. (iii) The static fraction r0,∞ is fixed per fit and its correlation with H*r is not explored. (iv) A T = 0 curve is fitted to a 4 K isotherm at T ≈ 1.6 TK. (v) No parameter carries an uncertainty, so "significantly larger" field scales cannot be judged. (vi) The source itself notes that a real dilute Ce alloy departs from S = 1/2 theory at large fields in the same direction [C-001]. Each point weakens the step from "the simplest single-ion model fails" (which is shown, F-14) to "an additional scattering mechanism exists" (F-16).

**Claims affected.** E-01, E-02, E-06, F-03, F-04, F-05, F-09, F-13, F-14, F-16.

**What would close it.** Fit γ(H) with the Bethe-ansatz specific heat in field; fit R0(H) and the isotherms with finite-temperature NRG or Bethe-ansatz curves at a common TK and g, with r0,∞ free and uncertainties from the fit; include a P(TK) distribution as the alternative model and compare the fits.

## Topic 6: Consistency of quantities across the paper

**What the paper does.** Quotes T0, suppression fields, msat and onset fields of Fermi-liquid behaviour in several places.

**What standard practice requires.** One value per quantity, or an explanation (P-16-P-18).

**Assessment.** Gap (minor). T0 = 0.45 K (abstract, II.b), 0.5 K (II.a), 0.4 K (III); suppression field "0.5 T", "of the order of 0.5 T", "< 0.5 T"; Fermi liquid "for fields larger than 1 T", "H ≥ 1.5 T in C(T) and H ≥ 2 T in R(T)", "well-established for ≥ 3 T"; msat ≥ 0.8 µB (M(H)), 1.04 µB (Schottky), 0.544 µB (scaling), not reconciled, and the 1.04 µB value would remove much of the g-factor discrepancy in E-06. "Ki = a + b×Ki" for a + b·T; "3 K < T < 0.5 K"; "supplementary section 4" for section d; A labelled in µΩ K⁻² while R is in mΩ; units of the Fig. 3(c) fit constants not given. All recomputed numbers (µeff, Hsat, TK values, g, H*scaling, msat from b, Tmax slope) agree with their inputs (07_verification.md, section 2).

**Claims affected.** C-01, C-03, D-06, E-06, F-10.

**What would close it.** One stated value with uncertainty for each quantity; reconcile the three msat values.

## Topic 7: Replication, uncertainties and data availability

**What the paper does.** One specimen per measurement as far as can be told; uncertainties only on the Curie-Weiss parameters; no data or code statement.

**What standard practice requires.** Number of samples, independent preparations, uncertainties on headline quantities, available data (P-1, P-3, P-20, P-64, P-65).

**Assessment.** Gap. The headline transport anomaly is from one irregular sample with no reported replication, and none of γ(H), A(H), R0(H) or the fitted field scales has an uncertainty. The data are not available, so the fits cannot be redone by a reader.

**Claims affected.** D-05, F-03, F-04, F-13, F-15, F-16, G-02.

**What would close it.** A second, independently grown crystal measured in the same way; tabulated values with uncertainties; deposited data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | Topic 5 |
| P-3 | Uncertainties stated | departs | Topic 7; D-02, D-05, F-04 |
| P-4 | Uncertainty propagated to TK | departs | E-06 |
| P-5 | Calibration described | not enough detail to tell | Topic 2 |
| P-6 | Control comparison | complies (La analogue for C); departs for transport | Topic 3; F-15 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 5 (fit choices) |
| P-8 | Alternatives tested | departs | F-01, F-02, F-16 |
| P-9 | Processing steps described | departs (nuclear fit window, R0 extraction) | Topic 3; D-04 |
| P-10 | Raw data shown | complies | Topic 3 |
| P-11 | Robustness to processing | departs | F-03; D-02 |
| P-12 | Tier-3 evidence strength | departs | F-15, F-16 |
| P-13 | Independent lines of evidence | complies for T0 and FL; departs for extra scattering | C-01, D-06, F-16 |
| P-14 | Conclusions match results | departs (Sec. III on static disorder) | F-15 |
| P-15 | Values beyond limits | complies | B-01, B-08 |
| P-16 | Same value everywhere | departs | Topic 6 |
| P-17 | Recomputable numbers | complies | 07_verification.md §2 |
| P-18 | Figures show what text says | departs (12/14 T points, units) | Topic 2; F-03, D-09 |
| P-19 | Separate data are separate | complies (Fig. 1a inset vs S2 inset; Fig. 2b vs S5 show different fields/temperatures) | Topic 2 |
| P-20 | Number of samples | departs | Topic 7 |
| P-21 | Effect sizes with uncertainties | departs | F-04, F-13 |
| P-22 | Analysis choices disclosed | complies (4 K reference and midpoint stated) | F-07 |
| P-23 | Scatter fits measurement | not enough detail to tell | D-05 |
| P-24 | Order parameter probed | departs | C-02 |
| P-25 | Transition vs crossover | complies | C-01 |
| P-26 | Bulk signature, volume | not enough detail to tell | C-01, C-06 |
| P-27 | Order of transition | departs | C-04 |
| P-28 | Quantum-critical range | departs | B-09 |
| P-29 | Width and inhomogeneity | not enough detail to tell | C-06 |
| P-30 | Long-range static order | departs | C-02 |
| P-31 | Order from main phase | not enough detail to tell | C-01, A-01 |
| P-32 | Disorder quantified | departs | F-02, F-15 |
| P-33 | Growth route | complies | Topic 1 |
| P-34 | Phase relations | complies (DTA, near-congruent melting) | Topic 1 |
| P-35 | Residue phases | not enough detail to tell | A-01 |
| P-36 | Measured composition | departs | A-01 |
| P-37 | Homogeneity | not enough detail to tell | Topic 1 |
| P-38 | Single grain | not enough detail to tell | Topic 1 |
| P-39 | Specimen per data set | departs | Topic 1 |
| P-40 | Contacts | complies in part (four-probe stated; ohmicity not shown) | Topic 2 |
| P-41 | Resistivity conversion | departs | Topic 2; D-09, F-15 |
| P-42 | Current homogeneity | not enough detail to tell | Topic 2 |
| P-43 | Excitation and heating | not enough detail to tell | Topic 2 |
| P-44 | Sample mass | departs | Topic 3 |
| P-45 | Addenda | not enough detail to tell | Topic 3 |
| P-46 | Thermal contact | not enough detail to tell | Topic 3 |
| P-47 | Background subtraction ranges | departs | Topic 3; D-04 |
| P-48 | Anomaly size, entropy at T0 | departs | C-04 |
| P-49 | Orientation, moment determination | complies for χ; departs for C and R orientation | Topic 1 |
| P-50 | Normalization | not enough detail to tell (mass not given) | B-01 |
| P-51 | CW fit details | complies | B-01 |
| P-52 | Peaks assigned | complies | A-02 |
| P-53 | Detection limit | departs | A-01 |
| P-54 | Refinement quality | departs | A-02 |
| P-55 | Thermometer calibration | not enough detail to tell | Topic 2 |
| P-56 | Sample temperature at 20 mK | not enough detail to tell | Topic 2; D-02 |
| P-57 | Thermometers in field | not enough detail to tell | D-02 |
| P-58 | Model choice justified | departs | E-01, Topic 5 |
| P-59 | Correlated parameters | departs | F-03; D-04 |
| P-60 | Residuals | departs | E-02, F-03 |
| P-61 | Model comparison | departs | F-03, F-16 |
| P-62 | Fixed parameters | departs | F-03, F-15 |
| P-63 | Fit uncertainties | departs | Topic 7 |
| P-64 | Number of samples | departs | Topic 7 |
| P-65 | Independent preparations | not enough detail to tell | Topic 7 |
| P-66 | Characterization on measured samples | not enough detail to tell | Topic 1 |
| P-67 | Comparison with other labs | departs | G-01 |
| P-68 | χ′ frequency dependence | departs | C-02 |
| P-69 | Kadowaki-Woods in absolute units | departs | D-09 |
| P-70 | Kondo disorder considered | departs | F-01, F-02, F-16 |

## Effect on verdicts

No verdict changed.
