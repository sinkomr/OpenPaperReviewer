# Phase 5: Methods deep-dive

Sources marked [C-0nn] are in `citations.json`. The paper's own methods text is short; much of what a methods section would hold is in the missing Supplement, and where it is, the assessment says 'gap' on the main text only.

## Topic 1: Transport measurement, geometry and conversion to sheet resistance

**What the paper does.** rho_xx, Rxy and dV/dI are measured on a dual-gate hBN-encapsulated device (Sec. II.A, Figs. 1-3). Rc = 3980 Ohm, the 6.8 kOhm plateau and the large-bias 0.62 RQ plateau are all quoted in sheet-resistance units. The main text does not state the contact configuration, the geometry factor, the excitation (ac current or frequency, dc bias step), or the lock-in settings.

**What standard practice requires.** Which contacts carry current and sense voltage, the geometric factor and thickness used to convert to sheet resistance, ohmic contacts, and an excitation that does not change the result (checklist P-31, P-32, P-36).

**Assessment.** Gap. Every number compared with RQ (C-02, C-03, B-06, B-07, C-17, C-18) depends on the geometry factor, and a factor of order unity from the conversion would change '0.62 RQ' to something else. The paper does show smooth, reproducible curves with sensible zero-resistance behaviour, so the measurement itself looks competent, but its calibration is not documented in the main text. The Supplement is said to hold sample information but was not supplied.

**Claims affected.** C-02, C-03, C-17, C-18, B-06, B-07

**What would close it.** State the geometry factor, contact pairs and excitation; show that Rc is the same on different contact pairs (SM Note 3 would show this).

## Topic 2: Thermometry, electron temperature and heating at large bias

**What the paper does.** The base temperature is 60 mK and data run to 7.5 K (Figs. 1-3). The 'dynamic' regime uses Idc = 200 nA, about three to four times the critical-current peaks at ~55 nA (Fig. 3a). Temperature calibration, line filtering, thermal anchoring, electron temperature and thermometer behaviour in field are not described in the main text.

**What standard practice requires.** Electron temperature measured or estimated in the same setup, line filtering and anchoring, and an estimate of self-heating for bias-driven results (P-48, P-49, P-50); for non-equilibrium claims a check that the state is not a heated state of the same device (P-36).

**Assessment.** Gap. The convergence of the superconducting and insulating branches at ~4 kOhm under large bias (D-08, D-09, D-10) is what a heated normal state would give, since at 2-6 K the zero-bias resistance is also ~4 kOhm at every field (Figs. 2a, 3e). The 60 mK points in the scaling window start at 0.3 K, which may be above the electron temperature floor, but this is not shown. The equality in Fig. 3e is real; its interpretation as a distinct critical regime needs an electron-temperature estimate.

**Claims affected.** D-08, D-09, D-10, C-05, C-10

**What would close it.** Electron-temperature calibration (for example from the temperature dependence of a known feature), a power-versus-temperature estimate and a bias-scaling collapse.

## Topic 3: Finite-temperature scaling of the field-tuned transition

**What the paper does.** Isotherms 0.3-1.9 K (Fig. 2b) cross near 4 kOhm and are collapsed in 0.3-1.1 K to zvB = 2.3 with Rc = 0.62 RQ and Bc = 0.345 T (Fig. 2c, Sec. II.B). No fit procedure, error, window dependence or treatment of Bc is given; in-plane scaling and a doping-driven scaling (zv = 1.5) are quoted from the Supplement.

**What standard practice requires.** Fitted range, how Bc was fixed, correction terms and sensitivity of the exponent to those choices (P-28); uncertainties on Bc, Rc and zv (P-3, P-4); comparison with fixed expected exponents, as Steiner et al. do with 4/3 and 7/3 [C-001]; transition followed over a wide temperature range (P-29).

**Assessment.** Gap. The collapse is visible and the crossing is clean, which are real strengths. But zv is quoted without an uncertainty, the window ends just below Tc ~ 1.2 K, the arrows in Fig. 2b mark the crossing at ~0.375 T against the quoted 0.345 T, and the exponent in the published literature spans 0.6 to 2.4 [C-003]. Steiner et al. report zv with its error [C-001]; this paper does not.

**Claims affected.** C-01, C-04, C-05, C-06, C-15, D-06

**What would close it.** Report zv, Bc and Rc with uncertainties from a stated procedure; show collapses with fixed 4/3, 2 and 7/3; show the window dependence.

## Topic 4: Distinguishing a bosonic insulator from interacting-fermion insulating behaviour

**What the paper does.** The bosonic reading rests on the Rc ~ RQ coincidence, a logarithmic temperature dependence, a zero-bias peak, a small Hall resistance and a large-bias convergence (Secs. II.B-II.C). WL is excluded by the persistence of the logarithm at 1 T. The cited theory for the logarithm and the zero-bias anomaly is [67].

**What standard practice requires.** A measurement that distinguishes pair-bearing from pair-less insulators, and a test of the ordinary alternatives (P-6, P-7, P-53); a comparison of the Hall response with the theory the paper cites (P-56); a comparison with prior work on the same material family (P-57).

**Assessment.** Gap. Each feature is non-specific: the source cited for the logarithm and the zero-bias anomaly [67] treats normal granular metals and gives both with no pairs [C-004]; the zero-bias anomaly of the cited Larkin-Feigel'man theory is a normal-metal Coulomb-phase effect [C-008]; the dirty-boson theory predicts a finite universal Hall resistivity [C-006, abstract]; and the closest prior work in twisted trilayer graphene assigns a similar insulating state to Anderson localisation [C-002]. The exclusion of conventional WL by a 1 T field is sound. The review notes this is where the paper's headline conclusion is weakest.

**Claims affected.** C-07, C-09, C-12, D-03, E-07, F-01

**What would close it.** One pair-sensitive probe on the insulating side (h/2e flux periodicity, shot noise, Nernst or tunnelling spectroscopy), plus the slope of the logarithm against sheet resistance and field.

## Topic 5: Device characterisation, homogeneity and replication

**What the paper does.** A single main device (theta ~ 1.3 deg, Fig. 1c), with a separate 1.26 deg sample and different contact pairs mentioned in the Supplement (Sec. II.B). Claims of 'clean' and 'universal' rest on these. No twist-angle map, bubble images or mean-free-path estimate appears in the main text.

**What standard practice requires.** The number of devices made and measured, independence of replicates, evidence of homogeneity, and images locating bubbles and wrinkles (P-37 to P-39, P-51, P-52).

**Assessment.** Gap. Contact pairs on one flake share the same stack and are not independent samples; one further sample is replication, not an ensemble. Universality (C-03, C-14) and cleanliness (A-01, F-02) are each only as strong as this replication, and the paper's own puddle picture (E-05) implies the opposite of 'clean'.

**Claims affected.** A-01, A-05, C-03, C-14, F-02

**What would close it.** Several independent devices with stated twist-angle homogeneity and the scatter of Rc and zv among them.

## Topic 6: Model fitting and the Bose-Hubbard / Andreev-dissipation simulation

**What the paper does.** Fig. 4c simulates dV/dI against energy with G_total = G_coh + G_inc, with field-dependent J, G_A and C*; agreement is called 'qualitative'; details are in the Supplement (Sec. II.D).

**What standard practice requires.** Model form and number of free parameters justified; correlations among them; residuals; fixed and bounded parameters; comparison against alternative models (P-44 to P-47).

**Assessment.** Gap. The paper does not present the fit as a quantitative test, which is honest, but then 'powerful evidence' (E-04) is not supported. The mapping between simulated energy and measured current, the number of parameters per curve and any alternative-model fit are not given. The source theories [C-008, C-009] support an Andreev-dissipation framework but not this specific network picture.

**Claims affected.** E-01, E-02, E-03, E-04, D-03

**What would close it.** The fit parameters with uncertainties and a competing model fitted to the same curves.

## Topic 7: Consistency between figures, captions and text

**What the paper does.** Quantities are quoted in the abstract, body and captions: Ic ~ 85 nA, Bc = 0.345 T, 0.62 RQ, 6.8 kOhm, T* ~ 6 K, TBKT = 1.05 K, Tc ~ 1.2 K.

**What standard practice requires.** The same value, with the same units, wherever it appears; figures that show what the text says (P-19 to P-22).

**Assessment.** Gap. Most values agree (3980 Ohm = 0.617 RQ; 6.8 kOhm = 1.05 RQ; Tc and TBKT within the stated criterion spread). Two do not: Ic ~ 85 nA (Fig. 3a, 3d peaks at ~55 nA) and Bc = 0.345 T (Fig. 2b arrows at ~0.375 T). The abstract also states 'universal' where the body says 'not expected to be strictly universal', and 'nearly quantized RQ' for the insulator and 0.62 RQ for the critical value.

**Claims affected.** D-01, C-01, C-03, C-18

**What would close it.** Correct or explain the two numerical mismatches and bring the abstract wording in line with the body.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** The Supplement (Notes 1-7) is cited for sample information, the 1.26 deg sample, the doping-driven SIT, in-plane scaling, the zero-bias anomaly versus D, the saturation, and the fits. It was not supplied (reference [47] has a placeholder URL). The data statement says the data are 'openly available' with no repository.

**What standard practice requires.** Data in a repository with an identifier or a stated reason it cannot be shared; analysis described precisely enough to rewrite (P-1, P-2).

**Assessment.** Gap. Six claims receive Cannot Evaluate because their evidence is in the missing Notes (A-05, C-14, C-15, D-04, D-06, E-02). The main text does give the principal data (Figs. 1-4) at a quality that allows most of the argument to be assessed.

**Claims affected.** A-04, A-05, C-14, C-15, D-04, D-06, E-02

**What would close it.** A repository DOI for the data and the Supplement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available and located | departs | A-04; Topic 8 |
| P-2 | Analysis described for repetition | departs | C-05, E-01; Topics 3, 6 |
| P-3 | Uncertainty on each quantity | departs | C-01, C-05; Topic 3 |
| P-4 | Uncertainty carried into derived values | departs | C-05, C-16; Topic 3 |
| P-5 | Calibration of thermometry and geometry | not enough detail to tell | Topics 1, 2 |
| P-6 | Comparison where effect should be absent | departs | C-07, E-07; Topic 4 |
| P-7 | Alternatives tested by measurement | departs | B-03, C-07, C-12, D-03; Topic 4 |
| P-8 | Evidence strength against claim size | departs | B-03, C-03, F-01; Topic 4 |
| P-9 | Independent lines of evidence | departs | C-07, F-01; Topic 4 |
| P-10 | Conclusions match results | departs | F-01, E-04, C-03; Topic 7 |
| P-11 | Values beyond established limits | departs | E-06, C-18; Topic 4 |
| P-12 | Processing steps described | not enough detail to tell | C-05; Topic 3 |
| P-13 | Unprocessed data available | not enough detail to tell | C-05, C-10; Topic 3 |
| P-14 | Robustness to processing choices | departs | C-05; Topic 3 |
| P-15 | Number of independent samples | departs | C-03, C-14; Topic 5 |
| P-16 | Effect sizes with uncertainty | departs | C-05, E-03; Topics 3, 6 |
| P-17 | Analysis choices disclosed | not enough detail to tell | C-05, E-01; Topics 3, 6 |
| P-18 | Scatter fits the measurement | complies | Fig. 2b, 2c; Topic 3 |
| P-19 | Same value everywhere | departs | D-01, C-01; Topic 7 |
| P-20 | Numbers can be recomputed | complies | C-02, B-07, C-18 (0.617, 1.05); Topic 7 |
| P-21 | Figures show what text says | departs | D-01; Topic 7 |
| P-22 | Separate panels show separate data | complies | Fig. 3c, 3d, 3e; Topic 7 |
| P-23 | Zero resistance with residual in ohms | not enough detail to tell | A-02; Topic 1 |
| P-24 | Tc criterion and agreement of probes | complies | A-03 |
| P-25 | Field and current response, criteria stated | not enough detail to tell | C-01, D-01; Topic 3 |
| P-26 | Order parameter for the 'density wave' | departs | B-02, B-08 |
| P-27 | BKT as transition not crossover | not enough detail to tell | A-01, A-03 |
| P-28 | Scaling range, Bc, sensitivity | departs | C-05; Topic 3 |
| P-29 | Quantum criticality over wide range, disorder considered | departs | C-05, C-06; Topic 3 |
| P-30 | Transition width intrinsic or inhomogeneous | not enough detail to tell | A-01, E-05; Topic 5 |
| P-31 | Contacts and ohmic behaviour | not enough detail to tell | Topic 1 |
| P-32 | Conversion to sheet resistance | departs | B-06, C-17; Topic 1 |
| P-33 | Hall signal separated from offsets | not enough detail to tell | C-08 |
| P-34 | Hall data and carrier model | departs | C-08, C-09 |
| P-35 | Result independent of contact pair | not enough detail to tell | C-14; Topic 5 |
| P-36 | Excitation level and heating | departs | D-08, D-09, D-10; Topic 2 |
| P-37 | Twist angle determined in finished device | not enough detail to tell | A-05; Topic 5 |
| P-38 | Twist-angle and strain homogeneity | departs | A-01, F-02; Topic 5 |
| P-39 | Images of bubbles and wrinkles | not enough detail to tell | A-01, F-02; Topic 5 |
| P-40 | Density wave static and distinguished | departs | B-02 |
| P-41 | WL exclusion, other explanations allowed for | departs | C-11, C-12 |
| P-42 | Carrier density from capacitance and Hall | not enough detail to tell | B-01 |
| P-43 | Gate leakage small | not enough detail to tell | Topic 1 |
| P-44 | Model form and parameter count | not enough detail to tell | E-01; Topic 6 |
| P-45 | Parameter correlations | not enough detail to tell | E-01, E-02; Topic 6 |
| P-46 | Residuals and goodness of fit | departs | E-03, E-04; Topic 6 |
| P-47 | Fixed and bounded parameters | not enough detail to tell | E-01, E-02; Topic 6 |
| P-48 | Electron temperature measured | departs | D-09, D-10; Topic 2 |
| P-49 | Filtering and anchoring of lines | not enough detail to tell | Topic 2 |
| P-50 | Thermometer behaviour in field | not enough detail to tell | Topic 2 |
| P-51 | Devices made, measured, best vs typical | departs | C-03, F-02; Topic 5 |
| P-52 | Independent preparations | departs | C-14; Topic 5 |
| P-53 | Bosonic vs fermionic discrimination | departs | C-07, C-12, D-03, E-07; Topic 4 |
| P-54 | Rc compared with spread and normal-state resistance | departs | C-03, B-07, C-18 |
| P-55 | Exponent compared with known classes and spread | departs | C-05, C-06 |
| P-56 | Hall compared with dirty-boson prediction | departs | C-09 |
| P-57 | Comparison with prior TTG SIT | departs | C-07, D-07, E-06, F-02 |

## Effect on verdicts

No verdict changed.
