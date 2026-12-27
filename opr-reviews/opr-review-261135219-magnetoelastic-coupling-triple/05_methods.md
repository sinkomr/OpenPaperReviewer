# Phase 5: Methods deep-dive

## Topic 1: Crystal growth and sample characterization

**What the paper does.** Floating-zone growth with stated feed and growth speeds, rotation, pressure and gas mixture; 20% RuO2 excess after failed attempts; phase purity checked by PXRD (detection limit ~2%), Laue, M(T) and resistivity; powder for HRPT made from individually checked crystals (Sec. II, III.A; Fig. 2).

**What standard practice requires.** Growth parameters, measured composition (including oxygen), homogeneity checks and the identity of the specimen used for each data set (T-CRYSTAL-GROWTH items 1, 5, 6, 8).

**Assessment.** Sound for phase purity against SrRuO3 (no 165 K signal) and against separate RP phases above ~2%. Gap: EDX is mentioned without results; oxygen content is not measured; which crystal (S1, S2, the ThALES, IN12 and Zebra crystals, the SCX crystal) came from which growth is not stated. This matters because the paper's main disagreement with [61] and [62] could be sample-dependent (T* "considerably varies", p. 2).

**Claims affected.** A-01, E-03, E-04, F-08.

**What would close it.** A table of specimens with growth run, mass or size, and the measurements made on each; EDX results.

## Topic 2: Structure refinements and consistency between probes

**What the paper does.** SCX at 250 and 90 K (Jana2020, twins, Becker–Coppens extinction); SCN at 110 K (153 reflections); PND Rietveld at several temperatures; results in Table I and Fig. 7 (Sec. II, III.B).

**What standard practice requires.** Shown fits and plausible models, not only agreement indices (T-XRD item 6); disclosed constraints (T-MODEL-FITTING item 6); uncertainties obtained in a stated way (item 7).

**Assessment.** Sound for the space group (Fig. 5 is a direct, high-dynamic-range test) and for the site-resolved rotation angles and elongations, which both probes reproduce in sign and trend. Gaps: (i) SCX and PND disagree on quantities the paper relies on: α differs by ~0.8–1°, and the O1 coordinates give no Ru1–O1 bond splitting in SCX at 90 K but a ~0.05 Å splitting in PND at 60 K (4σ apart); the paper does not discuss either. (ii) SCN angles are quoted with uncertainties (0.01–0.02°) inconsistent with the SCN coordinate uncertainties. (iii) U11 = U22 is imposed on every oxygen without being stated; SCN ADPs are ten times the SCX ones; two PND Sr2 Uiso values are compatible with zero. (iv) Table I gives Sr z in different origin choices for SCX and PND without comment, and c(250 K) = 28.58078(3) Å has an uncertainty ten times smaller than at 90 K.

**Claims affected.** C-07 (absolute values), C-09, C-10, C-11, F-01.

**What would close it.** A single-crystal refinement in the intermediate phase and below T* on one crystal; a statement of constraints; a discussion of the SCX–PND differences.

## Topic 3: Lattice parameters, thermal expansion and derivatives

**What the paper does.** Room-temperature PXRD lattice parameters (text); c, (a+b)/2 and V versus T from "XRD" and PND (Fig. 6), with smooth derivative curves and a Debye fit to V.

**What standard practice requires.** Calibration of the angular scale for lattice parameters (T-XRD item 4); every processing step described (C-PROCESSING item 1); derived numbers reproducible (C-CONSISTENCY item 2).

**Assessment.** Gap. The temperature-dependent PXRD measurement (cryostat, temperature range, calibration) is not described in Sec. II. The room-temperature values in the text disagree with Fig. 6 and Table I by 0.1–0.16% (B-05). The derivative curves are smooth with no stated procedure (C-03). The quoted ΔV/V ≈ 12·10^-4 cannot be reproduced; Table I and Fig. 6 give ~32–38·10^-4 (C-06). The sign of the volume anomaly below T* and the negative c expansion are robust (C-01, C-04).

**Claims affected.** B-05, C-03, C-06.

**What would close it.** A methods paragraph for the low-temperature PXRD; finite-difference derivatives; the ΔV/V calculation.

## Topic 4: Magnetic structure determination

**What the paper does.** Representation analysis for Bbem, k = 0 (Table II); PND refinements of Γ3 moments versus T; Zebra rocking scans at 60 and 110 K, differences integrated numerically for sin θ/λ < 0.25, corrected for structural changes using PND models, refined against several models with Rwp and χ² (Sec. III.D, Figs. 11–13).

**What standard practice requires.** Symmetry-based model space with alternatives refined against the same data (T-NEUTRON-SCATTERING item 2); moment normalisation, form factor and extinction stated (item 3); a stated criterion for preferring one model (T-MODEL-FITTING item 5); parameter correlations (item 2).

**Assessment.** The model space is derived properly from the irreps and the main competitor ([62]) is refined and decisively excluded; the analysis is repeated without the structural correction and gives the same parameters (P-16). Gaps: (i) the number of magnetic reflections and of refined parameters per model, and the program, are not given; (ii) no significance test supports preferring inner-only canting (7.1%) over uniform canting (7.8%); (iii) the (0,0,2) intensity gain persists below T* where the preferred low-T model predicts none, so the magnetic origin of the (0,0,2) gain at 60 K is not established, and the expected (0,0,4) signal of an in-plane FM component is not shown; (iv) extinction is invoked to explain others' data (E-04) but not quantified for the paper's own crystals; (v) only a Ru form factor is used although a large oxygen moment is cited.

**Claims affected.** E-04, E-06, E-09, F-02, F-08.

**What would close it.** The intensity list and parameter counts; a Hamilton-type test; (0,0,l) intensities through T* to 2 K.

## Topic 5: Magnetization and transport

**What the paper does.** SQUID M(T) and M(H) along [100], [110], [001], two samples, 2–150 K, with first and second derivatives; four-probe ρab and ρc (Figs. 2, 8–10, 14).

**What standard practice requires.** Sample dimensions, mass, demagnetising correction where internal fields matter (T-MAGNETOMETRY items 1, 5, 6); field-sweep hysteresis for first-order claims (CL-PHASE-TRANSITIONS item 4); contact configuration and geometry (T-TRANSPORT items 1, 2).

**Assessment.** Sound for the easy-axis and metamagnetic-splitting conclusions (D-01, D-02, D-04, D-06), which are robust to demagnetisation. Gaps: sample shapes and demagnetising corrections are not given, which matters for the low-field "jump" at TC (A-06) and the kink fields along c; no up/down sweep comparison (D-05); contact geometry, sample dimensions and currents for resistivity are not given (does not affect A-03).

**Claims affected.** A-04, A-06, D-05, F-06.

**What would close it.** Sample dimensions and demagnetising factors; M(H) isotherms through TC; hysteresis loops at 60–85 K.

## Topic 6: Symmetry arguments about the transitions

**What the paper does.** Uses the magnetic space groups of the proposed phases to argue about the order of the transitions at TC and T* (pp. 11, 14).

**What standard practice requires.** Symmetry decides which transitions are allowed to be continuous; the order is then measured (CL-PHASE-TRANSITIONS items 1, 2, 4).

**Assessment.** Sound for the paramagnetic-to-intermediate transition (two irreps; F-06 symmetry part). Gap: the intermediate-to-low-T change is a group–subgroup relation and may be continuous (F-04, Contradicted by C-008), and calling it a crossover conflicts with the stated change of magnetic space group (F-05).

**Claims affected.** F-04, F-05, F-06.

**What would close it.** A corrected symmetry statement and a measurement of the order of the T* change.

## Topic 7: Data and code availability

**What the paper does.** States that data and codes are on Zenodo [109]; cites ILL experiment DOIs [85], [86].

**What standard practice requires.** Data behind the main results available with their location (C-AVAILABILITY items 1, 2).

**Assessment.** Sound as stated. The Zenodo DOI resolves at doi.org, but zenodo.org could not be reached from this run, so the contents (e.g. the magnetic intensity lists needed for Topic 4) were not inspected.

**Claims affected.** none (limits of this review only).

**What would close it.** Nothing on the paper's side; a reviewer with access can check whether the deposit contains the 60/110 K intensity lists.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | complies | Topic 7 |
| P-2 | Code or analysis detail | not enough detail to tell | Topic 4, Topic 7 |
| P-3 | Same quantity, same value | departs | B-05, C-07, C-10, E-07; Topic 2 |
| P-4 | Derived numbers recomputable | departs | C-06; Topic 3 |
| P-5 | Figures show what text says | departs | C-03, C-11 |
| P-6 | Separate data are separate | complies | Figs. 8 and 14 share S1 [100] by design; Fig. 14 says so |
| P-7 | Control where effect absent | departs | E-09 ((0,0,2) below T*) |
| P-8 | Protection against expectation | not enough detail to tell | Topic 4 |
| P-9 | Alternatives tested | departs | D-02 complies; E-04, A-05 depart |
| P-10 | Evidence vs tier | complies | no tier-3 claims |
| P-11 | Independent lines of evidence | departs | C-07, C-08 comply; C-10 not reproduced by SCX |
| P-12 | Conclusions matched to results | departs | F-01, F-08, E-09 |
| P-13 | Values beyond limits | complies | moments < 2 µB; RRR plausible |
| P-14 | Processing steps described | departs | C-03 (derivatives); Topic 3 |
| P-15 | Unprocessed data shown | complies | Figs. 3, 13 |
| P-16 | Robustness to processing | complies | magnetic refinement with and without structural correction (p. 12–13) |
| P-17 | Number of samples stated | departs | Topic 1 |
| P-18 | Effect sizes with uncertainties | departs | C-09, C-10, E-09 |
| P-19 | Analysis choices disclosed | departs | E-09 (data count, parameters) |
| P-20 | Scatter vs uncertainties | departs | C-07 (SCN angle uncertainties), C-10 |
| P-21 | Uncertainty stated | departs | C-06, kink fields, T* |
| P-22 | Uncertainty carried through | departs | Fig. 7 bond lengths and elongation without visible error bars; C-09 |
| P-23 | Calibration described | departs | B-05; Topic 3 |
| P-24 | Magnetic origin shown | departs | E-01 complies; E-09 ((0,0,2) gain) departs |
| P-25 | Symmetry-based model and alternatives | complies | Table II; E-05, E-06 |
| P-26 | Moment normalisation, form factor, extinction | departs | E-02, E-04; Topic 4 |
| P-27 | Absorption and composition | not applicable | Ru, Sr, O are weak absorbers |
| P-28 | Spurious scattering | complies | velocity selector, Be/PG filters (Sec. II) |
| P-29 | Every peak assigned | complies | Fig. 2(a), Fig. 3 |
| P-30 | Detection limit stated | complies | A-02 |
| P-31 | Peak-position calibration | departs | B-05 |
| P-32 | Fit and model shown | complies | Figs. 2(a), 3, 5 |
| P-33 | Order parameter named | complies | Γ5 component, B.e′ vs Bb′e′m (F-05 inconsistency noted) |
| P-34 | Transition or crossover | departs | F-05, D-05 |
| P-35 | Bulk thermodynamic signature | complies | M(T), thermal expansion at T* (C-04) |
| P-36 | Order of transition | departs | A-06, F-04, D-05 |
| P-37 | Transition width | not enough detail to tell | T* "considerably varies" not quantified |
| P-38 | Long-range static order | complies | Bragg intensities (E-01) |
| P-39 | Signal from main phase | complies | A-01, A-02 |
| P-40 | Disorder quantified | not enough detail to tell | twin fractions only (Table I) |
| P-41 | Sample dimensions and mounting | departs | Topic 5 |
| P-42 | Contamination excluded | complies | A-01 (no 165 K signal) |
| P-43 | Normalisation per Ru | complies | µB/Ru throughout |
| P-44 | Demagnetising correction | departs | A-06; D-04 robust |
| P-45 | Terminal configuration | departs | Topic 5 (four-probe stated, layout not) |
| P-46 | Geometry to resistivity | departs | Topic 5 |
| P-47 | Growth conditions | complies | Topic 1 |
| P-48 | Competing phases checked | complies | A-01 |
| P-49 | Measured composition | departs | Topic 1 |
| P-50 | Homogeneity | not enough detail to tell | rod centre/border segregation reported for early growths only |
| P-51 | Single grain / twins | complies | Table I twin fractions; Laue |
| P-52 | Which specimen per data set | departs | Topic 1 |
| P-53 | Model form and parameter count | departs | E-08, E-09 |
| P-54 | Parameter correlations | departs | E-02 (PND), E-09 |
| P-55 | Residuals beyond one number | departs | E-09 (Rwp only for magnetic models) |
| P-56 | Model-comparison criterion | departs | B-02 (Pbam numbers not given), E-09 |
| P-57 | Fixed and constrained parameters | departs | B-04 (U11 = U22 unstated) |
| P-58 | How uncertainties were obtained | departs | C-07 (SCN angles) |
| P-59 | Illuminated sample characterised | complies | Zebra 2D detector check (p. 5) |
| P-60 | Resolution vs absent features | departs | E-11 |
| P-61 | Instrument configuration | complies | Sec. II |
| P-62 | Yield and typical specimen | complies | "Numerous growths only yielded multi-phase samples" |
| P-63 | Independent preparations | not enough detail to tell | S1, S2 origin not stated |
| P-64 | Comparison with other laboratories | departs | E-03, E-04, F-08 |

## Effect on verdicts

No verdict changed.
