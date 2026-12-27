# Phase 5: Methods deep-dive

## Topic 1: Crystal growth and characterization

**What the paper does.** In-flux growth "as reported in earlier studies" (Sec. II A); powder XRD with Rietveld fit (Fig. 1(a)); Laue on (100) (Fig. 1(c)); SEM image (Fig. 1(d)).

**What standard practice requires.** Growth parameters, measured composition, a check for flux inclusions, and a statement of which crystal was used for each measurement (T-CRYSTAL-GROWTH items 1, 4, 5, 8).

**Assessment.** Sound for phase and orientation; gap for composition, growth details and sample identity. µeff = 7.99 µB and a clean λ peak indicate that the material is close to stoichiometric GdIn3, so the gap does not threaten any headline.

**Claims affected.** A-01, A-03.

**What would close it.** EDX/WDX on the measured crystals; growth profile; masses and identity of the specimens used for χ, M(B) and Cp.

## Topic 2: Magnetometry along one axis

**What the paper does.** χ(T) at 0.01-5 T and M(B) at 2-60 K up to 7 T, B ∥ [100] only (Figs. 3, 4). Curie-Weiss fit at 0.1 T.

**What standard practice requires.** Fit range and uncertainty for µeff and θCW; sample mass and shape; demagnetization correction where a low-field transition field is quoted; field sweep direction and hysteresis for a claimed first-order transition; for a spin flop in a cubic system, measurements along more than one axis (T-MAGNETOMETRY 1, 5, 6, 7; CL-PHASE-TRANSITIONS 4).

**Assessment.** Gap. The data are clean and the main observations (cusp, χ plateau ≈ χ(TN) above 1 T, M(B) anomaly near 0.5 T) are well shown and internally consistent: the 2 K low-field χ ≈ 0.63 χ(TN) agrees with a domain average of χ∥ and χ⊥ (D-02). But fit ranges, uncertainties, mass, demagnetization and hysteresis are missing, and with one field direction the moment direction and flop mechanism cannot be fixed. The demagnetizing field of a Gd compound (M ≈ 0.05 µB/Gd at 0.5 T) is small compared with 0.5 T, so Bsf is not strongly shifted.

**Claims affected.** C-02, D-03, D-05.

**What would close it.** χ and M(B) along [110] and [111]; up/down sweeps through 0-1 T at 2 K; stated fit range and uncertainties.

## Topic 3: Heat-capacity background, Cmag extraction and the low-temperature fits

**What the paper does.** Fits Cp above TN with γT + Debye + Einstein (γ = 19.18, θD ≈ 170 K, θE ≈ 150 K, 75/25); subtracts this to get Cmag; integrates Cmag/T for Smag; separately fits Cp/T vs T² at 2-6.5 K (γ = 33.18, β = 4.4, θD = 121 K); fits Cmag below ≈ 14 K with Eq. (19) for n = 3 and n = −1/2; compares with an MFT simulation (Fig. 6).

**What standard practice requires.** A measured non-magnetic reference (LaIn3, YIn3) for the lattice term, stated fit ranges and uncertainties, a check of how Cmag, Smag and any fitted gap change with the background choice, and a fit comparison with matched parameter counts, residuals and a criterion (T-SPECIFIC-HEAT 7, 8; T-MODEL-FITTING 1, 2, 4, 5, 7; C-PROCESSING 3).

**Assessment.** Gap, and it bears on the headline. The steps interact: (i) the two analyses give incompatible lattice and electronic terms (θD 121 vs 170 K; γ 33 vs 19 mJ mol⁻¹ K⁻²), and the paper does not say which was subtracted at low T; (ii) the low-T T³ coefficient is about three times the phonon value implied by θD ≈ 170 K, which is most simply a gapless magnon T³ term, the very contribution the gap fit says is absent; (iii) Eq. (19) carries its own free γT term, which absorbs part of whatever background is left; (iv) the fit range (2-14 K) is short and no residuals are given; (v) the activated form with ∆ ≈ 28 K is what the S = 7/2 mean-field model produces (energy scale 3kBTN/(S+1) = 30.7 K), a behaviour Johnston calls a failure of MFT [C-001]. Done well: the entropy balance is presented and broadly closes (F-02), and the MFT jump formula is applied correctly (F-05).

**Claims affected.** F-02, F-03, F-04, F-07, F-08, F-13, F-14.

**What would close it.** A non-magnetic reference measured to 2 K; Cmag to 0.4 K (He-3); fits of gapless (γ′T + bT³) and gapped forms with equal freedom, residuals and parameter uncertainties; and, decisively, a direct spectroscopic measurement of the magnon gap.

## Topic 4: Consistency between techniques

**What the paper does.** Relates the heat-capacity gap to a field scale Bc = ∆/gµB and to a 32 T transition from [15]; separately reports a spin flop at 0.4-0.5 T.

**What standard practice requires.** Quantities that describe the same physics, obtained by different methods, agree in scale (C-CONSISTENCY 1, 2; C-EVIDENCE 2).

**Assessment.** Gap. The paper's own three energy scales disagree: the spin-flop field (0.4-0.5 T ⇒ k = 0 gap ≈ 0.5-0.7 K, by the standard relation [C-003, C-004]), the χ(T) plateau already at χ⊥ by 1 T, and ∆ = 28.45 K (⇒ 21 T). The 21 T vs 32 T comparison is presented as agreement although the two differ by a factor 1.5. Separately, Bc′ is quoted as 78 T where the stated inputs give 74 T. The magnetic-structure and molecular-field parts, by contrast, are mutually consistent (C-type structure from [17], MFT C-over-G condition, χ⊥ = χ(TN)).

**Claims affected.** F-08, F-09, F-11, C-04.

**What would close it.** AFMR or inelastic neutron scattering on an isotope-enriched crystal to measure the zero-field gap and its field dependence along [100].

## Topic 5: Molecular-field exchange analysis

**What the paper does.** Three exchange constants constrained by TN and θCW; C-type vs G-type condition (Sec. III C; App. A, B).

**What standard practice requires.** Correct algebra, explicit statement of what is and is not determined, uncertainties propagated (T-MODEL-FITTING 6, 7; C-UNCERTAINTY 2).

**Assessment.** Sound algebra (all equations recomputed, E-01 to E-04), with the underdetermination stated clearly by the authors. Gaps: no uncertainties propagated (j3 = −(3TN − |θCW|)/336 moves by about ±18% for ±1 K in TN and ±5 K in θCW, added in quadrature), comparison only against G-type (A-type and FM also checked here and found higher in energy), and the reading of f = 2.29 as strong frustration (C-03) goes beyond what the model shows.

**Claims affected.** C-03, E-02.

**What would close it.** Propagated uncertainties; independent exchange constants.

## Topic 6: DFT calculations

**What the paper does.** PBE + SOC; NM with 4f in core; C-type AFM with 4f explicit in a 2×2×1 supercell; band unfolding (Sec. II B, III B).

**What standard practice requires.** Same treatment of the 4f shell when comparing phases; a correlated treatment (DFT+U) for 4f; symmetry analysis for protected crossings; comparison of magnetic configurations (T-FIRST-PRINCIPLES-EVIDENCE 4, 5, 7; CL-TOPOLOGICAL-SEMIMETALS 1).

**Assessment.** Gap. The NM-vs-AFM comparison changes two things at once (4f treatment and order), so differences cannot be attributed to order (B-04). No U, no irreps, no energy comparison of orders; convergence not reported. The text says no spin-polarized calculations were performed, although the AFM calculation must be spin-polarized. The calculations neither test nor bear on the headline magnetic claims.

**Claims affected.** B-02, B-03, B-04, B-05, B-06.

**What would close it.** Consistent 4f treatment across phases with DFT+U; irreps of the crossing bands; total energies of FM/A/C/G orders; comparison with [20].

## Topic 7: Uncertainties, replication and availability

**What the paper does.** Reports nearly all derived values to three to five significant figures without uncertainties (θCW = −105.16 K, ∆ = 28.45 K, γ = 19.18, J3 = −0.09774 K). Number of crystals not stated. No data or code statement.

**What standard practice requires.** Uncertainties with stated origin; number of samples; data availability (C-UNCERTAINTY 1-2; C-STATISTICS 1; C-AVAILABILITY 1-2).

**Assessment.** Gap. The precision conveys more certainty than the analyses support, most consequentially for ∆.

**Claims affected.** C-02, E-02, F-03, F-04, F-08.

**What would close it.** Uncertainties from fit covariance and from varying fit ranges and backgrounds; a second crystal; deposited data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis detail to repeat | departs | Topic 3 |
| P-3 | Uncertainties stated | departs | Topic 7; C-02, F-08 |
| P-4 | Uncertainty propagation | departs | Topic 5; E-02 |
| P-5 | Control comparisons | departs | Topics 2, 3 |
| P-6 | Alternatives tested | departs | F-07, F-06, D-05 |
| P-7 | Processing steps described | departs | Topic 3 |
| P-8 | Robustness to processing | departs | Topic 3; F-07 |
| P-9 | Evidence for tier-3 claim | departs | F-07, F-08 |
| P-10 | Independent lines of evidence | departs | Topic 4; D-05, F-09 |
| P-11 | Conclusions match results | departs | C-03, F-08, G-05 |
| P-12 | Values beyond expectation addressed | departs | F-08, F-10 |
| P-13 | Same value everywhere | departs | Topic 3 (γ, θD); C-01 (45/46 K) |
| P-14 | Derived numbers recompute | departs | C-04 (74 vs 78 T); others comply (E-02, F-04, F-05, F-09) |
| P-15 | Figures show what text says | departs | F-02 (ln 8 line); F-07 (T³ fit) |
| P-16 | Separate panels separate data | complies | Figs. 3(a)/(b), 6(c)/(d) show distinct data ranges |
| P-17 | Number of samples | not enough detail to tell | Topic 7 |
| P-18 | Analysis choices disclosed | departs | Topic 3; C-02 |
| P-19 | Scatter fits measurement | complies | D-04 (smooth M(B), small scatter as expected for SQUID) |
| P-20 | Growth conditions | departs | Topic 1 |
| P-21 | Composition measured | departs | A-03 |
| P-22 | Flux inclusions checked | not enough detail to tell | A-01 |
| P-23 | Single grain | complies | A-01 (Laue) |
| P-24 | XRD peaks assigned | complies | A-02 |
| P-25 | Impurity detection limit | not enough detail to tell | A-03 |
| P-26 | Rietveld fit shown | complies | A-02 |
| P-27 | Sample dimensions, mounting | not enough detail to tell | Topic 2 |
| P-28 | Moment normalization | not enough detail to tell | Topic 2 (µeff agrees with free ion) |
| P-29 | Demagnetization | not enough detail to tell | Topic 2 |
| P-30 | Curie-Weiss fit details | departs | C-02 |
| P-31 | Sample mass, share of Cp | not enough detail to tell | Topic 3 |
| P-32 | Addenda subtraction | not enough detail to tell | Topic 3 |
| P-33 | Sharp-transition data taking | not enough detail to tell | F-01, F-06 |
| P-34 | Lattice background determination | departs | Topic 3; F-03, F-04 |
| P-35 | Anomaly size and entropy balance | complies | F-02, F-05 |
| P-36 | Order parameter of spin flop | departs | D-05 (bulk magnetization only) |
| P-37 | Transition vs crossover | not enough detail to tell | D-02, D-03 |
| P-38 | Order of spin flop | departs | D-03 |
| P-39 | Width intrinsic or inhomogeneous | not enough detail to tell | D-04 |
| P-40 | Field-induced structure is bulk long-range | not applicable | D-07 (authors do not claim it) |
| P-41 | Symmetry protecting crossings | departs | B-02, B-03 |
| P-42 | Functional named and justified | complies | B-01 (PBE + SOC named) |
| P-43 | Convergence details | departs | Topic 6 |
| P-44 | 4f correlation treatment | departs | B-04; Topic 6 |
| P-45 | Magnetic configurations compared | departs | B-05 |
| P-46 | DFT tests the interpretation | departs | B-04, B-06 |
| P-47 | Model form and parameter count | departs | F-07; F-03 |
| P-48 | Correlated parameters | departs | F-03, F-07 |
| P-49 | Residuals shown | departs | F-07 |
| P-50 | Model-comparison criterion | departs | F-07 |
| P-51 | Fixed parameters and constraints | not enough detail to tell | F-03 |
| P-52 | Fitted uncertainties | departs | Topic 7 |
| P-53 | Number of crystals, typical vs best | not enough detail to tell | Topic 7 |
| P-54 | Comparison with other laboratories | departs | F-09 (21 vs 32 T); C-01 complies (TN within 1-2 K of [17]) |

## Effect on verdicts

No verdict changed.
