# Phase 5: Methods deep-dive

## Topic 1: Samples, growth and which crystal was measured

**What the paper does.** Bi self-flux growth with slow cooling from 1050 °C to 400 °C (Sec. 2); orientation by (00l) XRD and Laue (Fig. 1(b), S1); EDX on two spots of one crystal (S2). The main text does not say how many crystals were used or which crystal gave which figure; the SM says the ac result was repeated on a crystal from an independent batch (S4).

**What standard practice requires.** Growth profile, phase-purity checks against known competing phases, measured composition, and a statement of which specimen each data set comes from (T-CRYSTAL-GROWTH 1, 3, 5, 8). [12] (C-002) documents that TbTi3Bi4 competes with Tb2−xTi6+xBi9 under Bi-flux growth.

**Assessment.** Gap (moderate). The bulk properties match independent reports, so the crystals are predominantly TbTi3Bi4. The competing phase is not mentioned, and its absence is not checked beyond two EDX spots. Not knowing which crystal was used for M, ρ, Cp and Hall matters for the Hall simulation (Topic 5), which combines M(H) and ρ(H).

**Claims affected.** A-01, A-02, B-02, E-06.

**What would close it.** A table of crystals (batch, mass, dimensions, which measurements); powder XRD of crushed crystals or SCXRD; EDX maps on each measured crystal.

## Topic 2: ac susceptibility as used for the dynamics claim

**What the paper does.** MPMS3 ac option; 57 Hz, 9 Oe for Fig. 3; 23–273 Hz at 9 Oe (1.5 T) and 13–603 Hz at 5 Oe (2.7 T, 2.8 T) for Fig. 4; replicate at 5 Oe, 13–603 Hz on a second crystal (S4). Temperature sweeps at fixed dc field. Not stated: sweep direction and rate, whether ZFC or FC preparation, whether each frequency was a separate sweep, how the χ″ phase was set.

**What standard practice requires.** For dynamics at a hysteretic transition, the thermal and field history must be stated and controlled (T-SAMPLE-ENVIRONMENT 2, 3); the drive-amplitude dependence should be checked because domain-wall contributions to χ″ are typically non-linear in drive amplitude (ad hoc P-44; [39], C-008, unverified); peak shifts are normally quantified by the Mydosh parameter and compared with established ranges ([48], C-005).

**Assessment.** Sound in its main design: the 1.5 T run is a genuine null comparison, the unshifted 10.8 K peak in the 2.7 T run is an internal control against thermal lag, and the replicate on an independent crystal with matched drive and frequencies (S4) is good practice. Gaps: protocol and history not stated, although ZFC and FCW M(T) differ at 2.7 T below ~5 K (Fig. 2(d)); no amplitude dependence; no Ω reported (it is ≈ 0.11 at 2.7 T and ≲ 0.01 at 1.5 T on this review's reading); only one field per boundary; the field-driven MMTs at fixed temperature were not measured at several frequencies; χ″ baselines go negative.

**Claims affected.** D-02, D-03, D-07, D-08, D-11.

**What would close it.** Stated protocol; χ(T) at 2.7 T after ZFC and after FC; χ(H) sweeps through both MMTs at several frequencies and drive amplitudes at 2–8 K; Ω values.

## Topic 3: Fitting the frequency shift (Fig. 4(e))

**What the paper does.** Power law τ = τ0(Tf/Tg − 1)^(−zν) fitted to five points following [48]; τ0 = 5.41(4) × 10⁻³ s, zν = 11.57(5), Tg = 3.2 K.

**What standard practice requires.** A stated fit range in reduced temperature close to the critical point, a free Tg with the covariance reported, residuals, and comparison with Arrhenius and Vogel–Fulcher forms; parameters compared with typical ranges ([48], C-005; T-MODEL-FITTING 1, 2, 5, 7; CL-PHASE-TRANSITIONS 5).

**Assessment.** Gap (significant for the quantitative claim, not for the observation). Reduced temperature 0.93–1.30; uncertainties conditional on fixed Tg; τ0 four to ten orders of magnitude above typical values without comment. The paper's own points are equally well described by an Arrhenius law with Ea/kB ≈ 149 K and τ0′ ≈ 4 × 10⁻¹³ s, which is the natural description of activated phase-front or domain-wall motion at a first-order boundary.

**Claims affected.** D-04, D-05, D-06, D-07.

**What would close it.** Report Ω; compare Arrhenius, Vogel–Fulcher and power-law fits with free parameters and covariances; extend the frequency window.

## Topic 4: Consistency between techniques and instruments

**What the paper does.** M and ac χ in an MPMS3 (7 T); ρ, Hall and Cp in a PPMS (9 T); M(H) to 14 T for [010]/[001] from an unstated instrument. Results from different instruments are compared (Cp vs M) and combined (Hall model uses M and ρ).

**What standard practice requires.** Field calibration and demagnetization corrections when transition fields from different instruments or crystals are compared or combined (T-SAMPLE-ENVIRONMENT 1; T-MAGNETOMETRY 6).

**Assessment.** Gap. Cp transition temperatures differ from M(T) ones by 1–2.5 K, in opposite directions at the two boundaries, which matches a higher effective field in the Cp measurement by ~0.1–0.2 T (C-08). The 2.7 T and 2.8 T dM/dT traces in Fig. 4(d) are identical although Fig. 2(d) shows different M(T) at those fields (D-09). The 1/3→2/3 temperature at 2.7 T is placed at "near 9 K" (text), 6.3–7.5 K (ac) and ~3 K (dM/dT).

**Claims affected.** C-05, C-08, D-09, E-06.

**What would close it.** Internal fields with demagnetization factors for each crystal; the corrected Fig. 4(d); a single stated temperature for the 1/3→2/3 boundary at 2.7 T with its criterion.

## Topic 5: Hall measurement and anomalous-Hall decomposition

**What the paper does.** Hall ρzy for H∥[100], I∥[010] (voltage along [001], the plate normal); no description of the Hall contacts, of antisymmetrization, or of excitation. Ordinary term from a linear fit above 3 T; anomalous term (αρyy + βρyy²)M with α, β set by hand; "simulated" curve compared by eye.

**What standard practice requires.** Contact geometry and (anti)symmetrization (T-TRANSPORT 1, 3); fitted coefficients with uncertainties and residuals; M and ρ from the same crystal or with aligned field scales (T-MODEL-FITTING 1, 6, 7). [57] (C-006) fits its coefficient from high-field data; [56] (C-007) shows that conclusions depend on the representation.

**Assessment.** Gap. The spike is odd in field, which argues against longitudinal pickup, so the observation stands (E-04). The decomposition does not establish the AHE origin of the spike: the two hand-set terms nearly cancel in the polarized state and the modelled spike arises in the narrow window where M has saturated and ρ has not yet dropped, which is set by the relative field scales of two instruments (E-06). The SM's σA ≈ 2300 Ω⁻¹ cm⁻¹ does not match the model's near-zero anomalous term at high field, and is about 30–65 times smaller than the AHCs (6.7×10⁴–1.5×10⁵ Ω⁻¹ cm⁻¹) reported in [13] (C-003) for the same compound; neither point is discussed.

**Claims affected.** E-04, E-05, E-06, E-07, E-08.

**What would close it.** Hall-contact description and antisymmetrization procedure; same-crystal M(H) and ρ(H); a fit of α, β away from the transition that predicts the spike; a comparison with [13].

## Topic 6: Specific heat and entropy

**What the paper does.** Zero-field Cp to 200 K; Debye + Einstein + γT fitted over 80–200 K; Cmag by subtraction; Smag by integration. Field-dependent Cp to 7 T.

**What standard practice requires.** Lattice reference from a non-magnetic analogue or a fit with parameters and covariance; γ from low temperature; entropy balance with the construction stated (T-SPECIFIC-HEAT 7, 8); mass and addenda; method for sharp first-order peaks (T-SPECIFIC-HEAT 1, 2, 4).

**Assessment.** Gap for the derived quantities, sound for the transitions. γ cannot be determined from 80–200 K data at ±4% accuracy (C-10); "R ln 3" is not visible in Fig. 5(b) (C-11); R ln 13 agrees with [11] (C-001), which used LaTi3Bi4. The sharp AFM→1/3 peaks are shown; how relaxation calorimetry was analysed across these first-order peaks is not stated.

**Claims affected.** C-08, C-10, C-11, C-12.

**What would close it.** LaTi3Bi4 (or YTi3Bi4) Cp as lattice reference; the R ln 3 construction; the Cp method near first-order peaks.

## Topic 7: Data, uncertainty and availability

**What the paper does.** No uncertainties on TN, transition fields, anisotropy ratio, R0, γ, α, β; uncertainties only on τ0 and zν. Data "included within the article (and any supplementary files)", i.e. as plots.

**What standard practice requires.** Uncertainties on reported quantities and their propagation (C-UNCERTAINTY 1, 2); numerical data available (C-AVAILABILITY 1).

**Assessment.** Gap. Several of the issues found here (the Fig. 4(d) duplication, the Hall-model sensitivity, the Ω and Arrhenius values) could be checked directly from numerical data.

**Claims affected.** B-03, D-04, E-05, E-06, C-10.

**What would close it.** Deposit the numerical data and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | Topics 3, 5, 6 |
| P-3 | Same quantity, same value | departs | C-05, C-08, E-02, Topic 4 |
| P-4 | Derived numbers recomputable | complies | D-04 (τ0, zν reproduce), C-09, E-05, B-03 |
| P-5 | Figures show what text says | departs | E-02, F-02, D-11 |
| P-6 | Separate panels, separate data | departs | D-09, Topic 4 |
| P-7 | Null comparison shown | complies | D-02, D-03, Topic 2 |
| P-8 | Alternatives tested by measurement | departs | D-07, E-07, E-08 |
| P-9 | Independent lines of evidence | departs | E-08, G-03 |
| P-10 | Conclusions matched to results | departs | D-07, G-04, G-05 |
| P-11 | Values beyond typical ranges addressed | departs | D-04, D-05 |
| P-12 | Processing described and robust | departs | Topics 3, 5, 6 |
| P-13 | Unprocessed data shown | complies | Raw M, χ, ρ, Hall curves shown in Figs. 2–7, S3–S6 |
| P-14 | Number of samples stated | departs | Topic 1 |
| P-15 | Effect sizes with uncertainties | departs | D-02, D-03 (no Ω or bound given) |
| P-16 | Representative data disclosed | not enough detail to tell | Topic 1 |
| P-17 | Scatter consistent with uncertainty | departs | D-04 (uncertainties at fixed Tg) |
| P-18 | Uncertainties stated and propagated | departs | Topic 7 |
| P-19 | Calibration described | departs | Topic 4 |
| P-20 | Growth route reported | complies | A-01 (Bi purity missing) |
| P-21 | Competing phases checked | departs | A-01, Topic 1 |
| P-22 | Composition measured, homogeneous | not enough detail to tell | A-01 (two spots, one crystal) |
| P-23 | Single grain shown | complies | A-02 (by Laue and anisotropy, not by XRD) |
| P-24 | Specimen per data set | departs | Topic 1 |
| P-25 | Order-parameter probe for phases | departs | B-02, C-05 (magnetization fractions only) |
| P-26 | Bulk thermodynamic signature | departs | B-02, C-08 (no Cp at <7 K or at 1/3→2/3) |
| P-27 | Order of transition | complies | C-03, C-06 |
| P-28 | Scaling fit range and critical point | departs | D-04, Topic 3 |
| P-29 | Static order vs freezing on probe timescale | departs | D-06, D-08 |
| P-30 | Signal from main phase | not enough detail to tell | B-02, Topic 1 |
| P-31 | Contact configuration incl. Hall | departs | E-04, Topic 5 |
| P-32 | Resistivity geometry and uncertainty | departs | B-03 |
| P-33 | Hall offsets, antisymmetrization | not enough detail to tell | E-04 (odd-in-field spike), Topic 5 |
| P-34 | Hall model assumptions | complies | E-05 (single-band limitation stated by the paper); F-05 |
| P-35 | Excitation level | not enough detail to tell | Sec. 2 gives none |
| P-36 | Cp mass, addenda, first-order method | not enough detail to tell | Topic 6 |
| P-37 | Lattice background and entropy balance | departs | C-10, C-11, Topic 6 |
| P-38 | Moment normalization, demagnetization | departs | C-08, Topic 4 |
| P-39 | M(T)/χ(T) protocols | departs | C-06, D-03, Topic 2 |
| P-40 | Fit justification, covariance, residuals, alternatives | departs | B-04, D-04, E-06, F-04, Topic 3 |
| P-41 | Mydosh parameter reported | departs | D-03, Topic 2 (≈ 0.11 recomputed) |
| P-42 | τ0, zν against typical ranges | departs | D-04, D-05 |
| P-43 | Arrhenius/VF comparison | departs | D-04, Topic 3 |
| P-44 | ac-amplitude dependence | departs | D-07, Topic 2 (unverified benchmark) |
| P-45 | χ″ phase setting | not enough detail to tell | D-01 |
| P-46 | Field consistency between instruments | departs | C-08, E-06, Topic 4 |
| P-47 | Sample count and independent replicate | complies | D-10 (one independent-batch replicate for ac) |
| P-48 | Comparison with other laboratories | departs | C-04, F-01, E-06, ref_13 |

## Effect on verdicts

No verdict changed.
