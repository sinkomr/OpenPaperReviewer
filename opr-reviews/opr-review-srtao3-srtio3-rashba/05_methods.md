# Phase 5: Methods deep-dive

## Topic 1: Separating film, interface and substrate conduction

**What the paper does.** All transport is measured on STA films on STO grown at 600-750 °C in 3×10⁻⁵ to 3×10⁻³ Torr O2 and cooled in the growth atmosphere (Sec. II). The paper recognizes parallel channels (p. 5) and fits three carriers at low temperature (p. 9-10), but asserts STA dominance at high temperature (p. 8-9) and reports all resistivities, RRR and Fermi-liquid coefficients as film properties. No bare-substrate control and no film on an insulating substrate are shown.

**What standard practice requires.** Growth of oxides on STO at low pO2 creates oxygen vacancies in the substrate, giving three-dimensional conduction with µH,4K ~10⁴ cm²/Vs and Rsheet,4K ~10⁻² Ω [C-004]. For STA/STO specifically, [37] used an insulating GdScO3 control to show the high RRR is not the film's [C-002]; [30] and [59] grew on insulating LSAT "to exclude interface conduction" [C-001, C-005]. T-THIN-FILM-GROWTH item 7 asks for a bare substrate taken through the same thermal and atmospheric cycle.

**Assessment.** Gap. The paper's own numbers show the channel problem directly: sheet resistance is nearly independent of film thickness at 300 K (63-92 Ω, 11.4-56.8 nm) and at 2 K (0.024-0.041 Ω), and the 300 K sheet carrier density is the same (≈2.3×10¹⁵ cm⁻²) for 11.4 and 32.5 nm. A film-dominated stack would scale with thickness. The low-field Hall coefficient and Rs at 2 K require a channel with µ ≥ ~2×10⁵ cm²/Vs, far above every channel in the paper's fit. Every transport claim depends on which layer carries the current, and the paper does not establish it.

**Claims affected.** B-04, B-10, C-01 (attribution), C-06, C-15, D-04, D-07, D-10, D-11, E-01, E-02.

**What would close it.** (1) A bare TiO2-terminated STO substrate taken through the identical deposition cycle without ablation, measured for ρ(T), MR and Hall. (2) The same STA growth on an insulating substrate (LSAT, GdScO3, or a buffered STO). (3) Sheet conductance versus thickness reported as such.

## Topic 2: Geometry and conversion to resistivity

**What the paper does.** Resistivity is computed with the film thickness from XRR (Sec. II); bar and van der Pauw samples were co-deposited (p. 2). Geometric factors, contact sizes and which sample produced which data set are not stated. "Nominal" is used once (p. 5).

**What standard practice requires.** T-TRANSPORT item 2: the thickness of the conducting layer must be known before a sheet resistance is converted to resistivity.

**Assessment.** Gap. Because conduction is not confined to the film (Topic 1), all resistivity values, the RRR and the Fermi-liquid coefficients are nominal, and comparisons with bulk metals and other oxides (p. 5) are not like with like. Contacts are wire-bonded to the film surface (P-23); ohmicity is not shown, and whether the bonds reach the substrate is not discussed.

**Claims affected.** B-03, B-04, B-06, B-09, B-10, B-11, D-02, D-03.

**What would close it.** Report sheet resistance and sheet carrier density; state sample geometry, contact layout and geometric factors; show I-V linearity.

## Topic 3: Weak-antilocalization analysis and the Rashba parameter

**What the paper does.** Eq. 2 (HLN with free α and a −DB² term) is fitted to Δσxx(B) from 2 to 50 K over 0-5 T (Fig. 5(a), S8); α ≈ 10⁶ is reported (p. 8); Bφ, BSO, lφ, lso are extracted; αR = ħ²/(2m lSO) with m and the lso used not stated.

**What standard practice requires.** T-QUANTUM-TRANSPORT item 4: show the formula's regime applies (a correction of order e²/h per coherent layer, small compared with the Drude conductance; dimensionality), state free parameters, interpret the prefactor, and consider other explanations. For a Rashba attribution, test D'yakonov-Perel against Elliott-Yafet relaxation (τso against τ) [C-003, C-005]. [30] fits STA WAL in units of e²/πh [C-001].

**Assessment.** Gap. A prefactor of 10⁶ means the fitted "correction" (≈11 S per square at 5 T for 22.3 nm) is ~45 % of the total sheet conductance (≈25 S): the fit describes classical magnetoresistance, and Bφ, BSO and αR lose their WAL meaning. No classical multi-carrier MR is subtracted; the −DB² term cannot represent saturating multi-carrier MR. The fit has four free parameters per curve with no uncertainties or correlations (P-49, P-54). αR depends linearly on an unstated mass; reproducing 1.2×10⁻¹² requires m ≈ 2.8 m₀ at lso ≈ 11 nm. No DP/EY test (P-61) and no evidence locating the spin-orbit scattering at the interface.

**Claims affected.** C-06 to C-16, C-18, E-01, E-02.

**What would close it.** WAL on a sample whose classical MR is small (insulating substrate), fitted with α near its quantum value; joint modelling of classical MR from the Hall parameters; angle dependence; τso against τ across thickness; stated mass and uncertainties.

## Topic 4: Multi-carrier Hall fitting

**What the paper does.** Single-band analysis at 100-300 K; three-carrier Drude fit to Rxy(B) at 2-20 K with sign of each channel set in advance (2DEG hole-like), nSTA and µSTA fixed at room-temperature values, µSTO fixed at ~1000 cm²/Vs (p. 9-10); fitted n2DEG, µ2DEG, nSTO reported without uncertainties.

**What standard practice requires.** T-TRANSPORT item 4 and T-MODEL-FITTING items 1, 2, 6, 7: fit ρxx and ρxy jointly; justify fixed values and show sensitivity to them; report uncertainties and correlations; compare models (two vs three carriers, or a mobility spectrum, as in [60]).

**Assessment.** Gap. µSTA fixed at 25 cm²/Vs contradicts the paper's own Fig. S9(b) (730-1050 cm²/Vs at 100 K) under its own attribution (D-08). The fitted parameters cannot reproduce the measured zero-field conductance (≈0.1 S implied vs ≈32 S measured, for an assumed 0.5-mm substrate) or the low-field Hall coefficient (which requires µ ≥ ~2×10⁵ cm²/Vs). The erratic n2DEG(T) (Fig. 6(d)) indicates poorly determined parameters. The qualitative inference of an opposite-sign contribution (D-06) is sound and does not depend on the fit.

**Claims affected.** D-07 to D-14, E-01, E-02.

**What would close it.** Joint, unconstrained ρxx-ρxy fits or mobility-spectrum analysis with uncertainties; the substrate thickness; the same analysis on bare-substrate and insulating-substrate controls.

## Topic 5: Film growth and structural characterization

**What the paper does.** Growth parameters (fluence, rate, distance, Td, pO2, cooling) are stated; substrate termination is shown by AFM (Fig. S2); XRR for thickness; θ-2θ, rocking curves, φ-scans and one RSM; AFM roughness.

**What standard practice requires.** T-THIN-FILM-GROWTH items 1, 2, 5; T-XRD items 1, 4, 8.

**Assessment.** Sound for the claims made, with two limits: in-plane lattice parameters are measured for one film of unstated thickness, and no angular calibration or error bars are given for c (P-38). The measured c (4.02-4.05 Å) is below an elastic estimate for −2.5 % strain (~4.09 Å), unremarked. The direction of the c(Td) trend is misstated in the text (A-08).

**Claims affected.** A-01 to A-10.

**What would close it.** RSMs across the thickness series; a stated angular reference.

## Topic 6: XPS chemical-state analysis

**What the paper does.** Ex situ XPS with C 1s at 284.8 eV; Ta 4f fitted with two doublets under equal-FWHM and 4:3 area constraints; Ta4+ fraction 5.6-10.7 % versus pO2; survey and O 1s fits (Fig. S6).

**What standard practice requires.** T-PHOTOELECTRON-SPECTROSCOPY items 3-7: background and line shapes stated, assignments justified by references, quantification with sensitivity factors, information depth related to the claim, air exposure described.

**Assessment.** Partly sound: fits are shown with components and envelope, and constraints are stated. Gaps: background type and uncertainties not stated; no reference spectra; ex situ surface measurement used to discuss bulk valence; ~89-94 % Ta5+ in nominal SrTaO3 is not discussed; "stoichiometric" is asserted from a survey spectrum (A-11).

**Claims affected.** A-11 to A-14.

**What would close it.** Depth-resolved or capped-sample XPS (or HAXPES), quantified composition, a Ta4+ reference.

## Topic 7: Uncertainties, replication and internal consistency

**What the paper does.** No uncertainty is given for any quantity (αR, µ2DEG, n2DEG, Bφ, BSO, RRR, ρ0, A, B, lattice parameters). One film per growth condition; headline values come from single films. Several values disagree across the paper: ρ0/A/B (text vs Table S1, B-11); Table S1 rows that do not reproduce Fig. S7 (B-09); "five" vs "four" orders (B-01); c(Td) direction (A-08); n2DEG described as flat but varying 3-5 times (D-12); thickness end points 8.3/8.6 nm and 56.2/56.8 nm; 41.2 nm (Fig. 3, 4, 5) vs 44.6 nm (Fig. S3, Table S1); [28] = [37]; [30] cited as an SrNbO3 source.

**What standard practice requires.** C-UNCERTAINTY 1-2; C-STATISTICS 1; C-CONSISTENCY 1-3; T-REPRODUCIBILITY-ACROSS-SAMPLES 1-3.

**Assessment.** Gap. None of these alone changes a headline verdict, but together they mean the quantitative values cannot be relied on to better than their order of magnitude.

**Claims affected.** A-08, B-01, B-09, B-11, C-15, D-11, D-12.

**What would close it.** Uncertainties for all fitted quantities; number of films per condition; corrected tables and text.

## Topic 8: Data availability

**What the paper does.** "available from the corresponding author upon reasonable request" (p. 10); no code.

**What standard practice requires.** C-AVAILABILITY 1-2.

**Assessment.** Gap. The headline numbers come from fits whose inputs (raw ρxx, ρxy, geometry) would let a reader redo Topics 3 and 4; they are not deposited.

**Claims affected.** C-15, D-11.

**What would close it.** Depositing raw transport data and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis reproducible | departs | Topics 3, 4 |
| P-3 | Same value everywhere | departs | Topic 7; A-08, B-01, B-11 |
| P-4 | Derived numbers recomputable | departs | C-15 (mass unstated); D-10 |
| P-5 | Figures match text | departs | C-16, D-12, A-08, B-02 |
| P-6 | Separate data in separate panels | not enough detail to tell | B-03 (same curve in Fig. 3(a,b), presumably same film) |
| P-7 | Control where effect absent | departs | Topic 1 |
| P-8 | Alternatives tested | departs | C-06, C-15, D-07, A-09 |
| P-9 | Tier-3 evidence strength | departs | C-15, E-01, E-02 |
| P-10 | Independent lines of evidence | departs | D-07 (fit only), C-15 (fit only) |
| P-11 | Conclusions matched to results | departs | E-01, E-02 |
| P-12 | Values beyond limits | departs | C-07 (α ≈ 10⁶ not addressed) |
| P-13 | Processing steps described | complies | symmetrization, Δσ conversion stated (p. 7-8) |
| P-14 | Unprocessed data shown | complies | Fig. 4, 6 show measured MR and Rxy |
| P-15 | Robustness to processing | departs | D-08 |
| P-16 | Sample numbers | departs | Topic 7 |
| P-17 | Effect sizes with uncertainties | departs | Topic 7 |
| P-18 | Analysis choices disclosed | departs | C-15 (which lso, which m) |
| P-19 | Scatter fits measurement | departs | D-12, C-14 |
| P-20 | Uncertainty stated | departs | Topic 7 |
| P-21 | Uncertainty propagated | departs | C-15 |
| P-22 | Calibration described | not enough detail to tell | Topic 5 (XRD), Topic 6 (C 1s only) |
| P-23 | Contacts, terminal configuration | not enough detail to tell | Topic 2 |
| P-24 | Conducting-layer thickness | departs | Topics 1, 2 |
| P-25 | Hall offsets | complies | antisymmetrization p. 8 |
| P-26 | Hall model assumptions | departs | Topic 4; D-04 |
| P-27 | Current homogeneity | not enough detail to tell | C-01, C-06 |
| P-28 | Excitation, heating | not enough detail to tell | not stated |
| P-29 | WAL fit regime and prefactor | departs | Topic 3 |
| P-30 | Growth conditions | complies | Topic 5 |
| P-31 | Thickness calibration | complies | XRR, Topic 5 |
| P-32 | Film composition measured | departs | A-11, Topic 6 |
| P-33 | Strain measured | complies | one RSM; A-03, A-04 (partly) |
| P-34 | Interface abruptness | departs | D-07 (no interface characterization) |
| P-35 | Substrate contributions excluded | departs | Topic 1 |
| P-36 | Phase identification | complies | A-02 |
| P-37 | Detection limit for absent phases | not enough detail to tell | A-02 |
| P-38 | Angular calibration | not enough detail to tell | Topic 5 |
| P-39 | Oriented-film evidence beyond θ-2θ | complies | φ-scan, RSM |
| P-40 | XPS charging | complies | conductive film, C 1s reference |
| P-41 | XPS energy referencing | complies | C 1s 284.8 eV |
| P-42 | XPS fitting | complies | constraints and components shown (background not stated) |
| P-43 | Chemical-state assignment | not enough detail to tell | Topic 6 |
| P-44 | XPS quantification | departs | A-11 |
| P-45 | Surface sensitivity | departs | Topic 6 |
| P-46 | Sample history | not enough detail to tell | ex situ, not described |
| P-47 | AFM step heights | complies | Fig. S2 0.4 nm steps |
| P-48 | Model form justified | departs | Topics 3, 4 |
| P-49 | Parameter correlations | departs | Topics 3, 4 |
| P-50 | Weighting | not enough detail to tell | not stated |
| P-51 | Residuals | departs | C-08, D-09 |
| P-52 | Model comparison | departs | C-06, Topic 4 |
| P-53 | Fixed parameters | departs | D-08 |
| P-54 | Fitted uncertainties | departs | Topic 7 |
| P-55 | Best vs typical | not enough detail to tell | C-01, D-11 |
| P-56 | Independent preparations | not enough detail to tell | Topic 7 |
| P-57 | Variation vs measured properties | departs | B-07, C-02; Topic 1 (thickness-independent Rs not discussed) |
| P-58 | Preparation details | complies | Sec. II, S1-S2 |
| P-59 | Ageing, history | not enough detail to tell | not stated |
| P-60 | Comparison with other labs | departs | C-16, C-18, D-13, B-05 |
| P-61 | DP vs EY tested | departs | C-15 |

## Effect on verdicts

No verdict changed.
