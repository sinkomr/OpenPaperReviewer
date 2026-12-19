# Phase 5: Methods deep-dive

## Topic 1: Sample preparation, form and handling

**What the paper does.** High-purity In and Bi melted at 500 °C, then slowly cooled from 200 °C through the melting region to 75 °C (Sec. II); stored in an argon glove box because In2Bi decomposes to In5Bi3 and InBi in air (Sec. II, III.C). The specimen is called a single crystal in Sec. II and a polycrystalline pellet everywhere else. XRD on a polished pellet (Fig. 1). One preparation; dimensions given only for the magnetization specimen.

**What standard practice requires.** A stated specimen form, measured composition, phase purity with detection limit, and which specimen was used for each probe (T-CRYSTAL-GROWTH items 5-8; T-XRD items 1-2). For an air-sensitive compound, the air exposure before and during each measurement ([24] [C-001] shows In5Bi3 and InBi forming at the surface on air exposure).

**Assessment.** Gap, minor. The growth route is reported well and the storage precaution is sound. The single-crystal/polycrystal contradiction (A-01), no composition measurement, no XRD detection limit (A-02) and no statement of which piece served which probe or of air exposure during mounting leave the sample's identity less documented than it should be. The thermodynamic data (single sharp jump at 5.7 K, near-full ZFC shielding) make a large impurity fraction unlikely, so this does not change the gap analysis.

**Claims affected.** A-01, A-02, A-03, A-05.

**What would close it.** Specimen form and dimensions for each probe; EDX or ICP composition; Rietveld fit with impurity limits; exposure history.

## Topic 2: Derived superconducting parameters (consistency of numbers)

**What the paper does.** Computes ξ from Hc2 (Eq. 5), λ and κ from Hc1 and ξ (Eq. 7), θD from β, N(EF) and Ef from γ, λe-ph from McMillan (Eq. 14), and applies a demagnetization correction (p. 4).

**What standard practice requires.** Every derived number reproducible from stated inputs (C-CONSISTENCY item 2).

**Assessment.** Gap, with one consequential error. Reproduced: ξ (35.44 and 36.66 nm), Pauli limit (10.78 T), N(EF) (4.50), λe-ph = 1.049, Ef arithmetic. Not reproduced: λGL(0) = 101.9 nm (the stated Hc1 and ξ give ≈ 71 nm self-consistently, ≈ 81 nm at fixed κ = 2.88; B-09); θD = 106.11 K uses N = 6 atoms per formula unit, contradicting the paper's own 3nR = 9R (D-02); λe-ph = 0.67 is attributed to the same formula that gives 1.05 (D-05); the demagnetization correction is printed with the wrong sign, 1/(1 + N) instead of 1/(1 − N) (B-08); BG ρ0 = 2.211 μΩ cm exceeds the measured resistivity above Tc (A-08). The λ(0) error matters most because λ(0) sets the absolute scale of the TDO superfluid density (Topic 3).

**Claims affected.** A-08, B-08, B-09, C-02, C-05, D-02, D-05, D-06, E-01.

**What would close it.** A table of inputs and outputs for every derived quantity, with corrected λ(0), θD and λe-ph and their uncertainties.

## Topic 3: TDO penetration depth and superfluid density

**What the paper does.** TDO in a cryogen-free system, 1.6-7 K; ΔF = GΔλ with "G = 2.27 /Hz"; exponential fit (Eq. 10) over 0.27-0.54 Tc; T² comparison; ρs = [λ(0)/(λ(0)+Δλ)]² with λ(0) "from the upper critical field analysis"; single-gap fit (Fig. 5).

**What standard practice requires.** Calibration of G described (sample extraction or geometry) [C-004]; exponential fits restricted to ≲ Tc/3 and free-exponent power laws compared [C-003]; λ(0) determined independently and its uncertainty propagated into ρs [C-004]; for polycrystals, attention to grain size and intergranular currents [C-004].

**Assessment.** Gap, major. The measurement is the right one and the data are of good quality (smooth, ≈1 Å scatter, sharp transition). The analysis has four linked problems. (1) The lowest temperature, 1.6 K = 0.28 Tc, is too high to reach the region where a full gap gives an unmistakable exponential; only 0.28-0.33 Tc lies below Tc/3. (2) Only T² is compared; a free power law (n ≈ 3) fits the same window as well as the exponential (group C, Check 2). (3) λ(0) is not stated, is described as coming from Hc2 (impossible), and the only candidate (101.9 nm) does not follow from the paper's own inputs; the gap ratio from ρs moves from 4.02 to ≈ 3.5-3.65 if λ(0) = 71-81 nm (group C, Check 1), and from Eq. 10 from 3.82 to ≈ 3.3-3.5. (4) G's calibration and unit are not given. Together, these mean the TDO data exclude line nodes but do not establish a full gap or its size.

**Claims affected.** C-02, C-03, C-04, C-05, C-06, C-07, E-01, E-02, E-03, F-04.

**What would close it.** Measurement to ≈ 0.1 Tc; free-n power-law fits with residuals; independent λ(0) (μSR, or Al-coating TDO) with uncertainty propagated; G calibration described.

## Topic 4: Specific heat: lattice subtraction and α-model fit

**What the paper does.** Cn from a γ + βT² + δT⁴ fit to 3000 Oe data (Fig. 6(a)); ΔC/T = Cp/T − Cn/T (Fig. 7); α-model fit (Eqs. 15-16) giving α ≈ 2.025; jump 1.61.

**What standard practice requires.** Lattice model and range stated, sensitivity of γn and the gap to that choice shown, entropy balance checked, jump compared with the fitted α, any residual γ reported (T-SPECIFIC-HEAT items 7-8; α-model relation ΔCe/γnTc ≈ 1.426(α/1.764)² [C-005]).

**Assessment.** Gap, major. Measuring Cp in a field above Hc2 to obtain Cn directly is sound practice, and the sharp jump at Tc is good evidence of bulk superconductivity. But: the lattice term is ≈ 95% of Cp at Tc, so γn and Cel are differences of large numbers; the stated δ does not reproduce the plotted curve (D-01); the fitted α-model curve tends to ≈ −7.2 rather than −γn ≈ −10.6 mJ mol⁻¹ K⁻² at low T, implying an unreported effective γ or residual term (D-10); and α = 2.025 predicts a jump of ≈ 1.88, not the measured 1.61. Data stop at ≈ 0.33 Tc. The analysis cannot therefore fix the gap size better than ≈ 3.7-4.5 or test for a full gap at low T.

**Claims affected.** D-01, D-09, D-10, E-01, E-02, E-03, F-04, F-05.

**What would close it.** Data to ≈ 0.4 K; the fit's parameters including any γres; entropy balance with the stated γn; sensitivity of γn to the lattice fit.

## Topic 5: Critical fields from transport and magnetization

**What the paper does.** Hc2(T) from resistive onset and zero (Fig. 2(c)-(d)) and from magnetic onset (Fig. 3(b)-(c)), GL extrapolation; Hc1 from deviation from the Meissner line with demagnetization correction (Fig. 4(a)-(b)).

**What standard practice requires.** Stated criteria, comparison of resistive and thermodynamic Hc2 (CL-SUPERCONDUCTIVITY item 5), demagnetization factor from geometry (T-MAGNETOMETRY item 6), and extrapolation uncertainty.

**Assessment.** Mostly sound. Criteria are stated, two probes agree on Hc2 within 7% (onset), the sample geometry and NL are given, and type-II behaviour is clear. Gaps: the WHH comparison is asserted but not shown (B-03); extrapolations carry no uncertainty (B-02); the correction formula sign (B-08); the differences from the single-crystal values of [24] (Hc2 ≈ 2×, κ ≈ 3×) are described as consistency (B-11) when they likely reflect a shorter mean free path, which bears on the clean/dirty question (E-05).

**Claims affected.** B-02, B-03, B-04, B-08, B-11, E-05.

**What would close it.** WHH curve on Fig. 2(d); uncertainties; a side-by-side comparison with [24]; ℓ and ξ0 estimated.

## Topic 6: Fitting practice and model comparison across the paper

**What the paper does.** Every gap ratio, Hc2(0), Hc1(0), θD and γ is a fitted parameter; only the BG fit quotes uncertainties; no residuals, χ² or fit ranges; "best described" asserted for s-wave in Δλ and Cel without a competing model fitted (except T² for Δλ).

**What standard practice requires.** Fit ranges, fixed parameters, residuals and a stated model-comparison criterion (M-FITTING items 1, 4-7) [C-003].

**Assessment.** Gap, major for the headline: the paper's central conclusions are model-comparison claims (full gap vs nodes, single gap vs multiband), and no comparison is quantified.

**Claims affected.** C-03, C-04, D-10, E-01, E-03, F-04.

**What would close it.** For each probe, single-gap, two-gap, anisotropic and free-power-law fits with residuals and an information criterion.

## Topic 7: Availability of data and supplementary material

**What the paper does.** No data or code statement; one supplementary figure referred to but not supplied.

**What standard practice requires.** Data for main figures available (C-AVAILABILITY items 1-2).

**Assessment.** Gap, minor for the verdicts (only A-03 needs the missing figure) but it prevents anyone from redoing the λ(0) and α-model analyses that this review questions.

**Claims affected.** A-03; indirectly C-05, D-10.

**What would close it.** Deposit Δλ(T), Cp(T, H), M(H, T) and ρ(T, H) data and the supplementary file.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis described for repetition | departs | Topics 3, 6; C-06 |
| P-3 | One value per quantity | departs | Topic 2; A-01, A-08, D-02, D-05 |
| P-4 | Derived numbers recomputable | departs | Topic 2; B-09, D-02 |
| P-5 | Figures match text | departs | B-03; C-02 (Fig. 5(b) vs 5(a)); Fig. 6(b) cited as 5(b); Fig. 7 caption |
| P-6 | Control comparison | complies | Topic 4 (3000 Oe normal-state Cp); no TDO reference sample (note) |
| P-7 | Alternatives tested | departs | C-03, C-04, E-03, F-04 |
| P-8 | Independent probes agree | complies in part | E-01 (consistent nodeless gap; spread 17%) |
| P-9 | Conclusions match results | departs | E-02, E-05, F-01, C-04 |
| P-10 | Processing steps described | not enough detail to tell | Topics 3, 4 |
| P-11 | Robustness to processing choices | departs | Topic 3 Check 1; Topic 4 |
| P-12 | Number of samples | departs | Topic 1 |
| P-13 | Uncertainties stated and propagated | departs | Topic 2, 6 |
| P-14 | Calibration described | departs | C-07; B-08 |
| P-15 | Zero resistance shown | complies | A-04, B-01 |
| P-16 | Shielding fraction | not enough detail to tell | A-05 (my estimate ≈ full; paper gives none) |
| P-17 | Bulk thermodynamic signature | complies | D-09, B-01 |
| P-18 | Tc criteria and agreement | complies | B-01 |
| P-19 | Critical-field criteria compared | complies | B-02, B-05 |
| P-20 | Which phase superconducts | complies | B-01, A-02 |
| P-21 | Cp sample mass, addenda | not enough detail to tell | D-01 |
| P-22 | Lattice subtraction and sensitivity | departs | D-01, D-10, Topic 4 |
| P-23 | Jump and entropy balance | departs | D-10 |
| P-24 | Dimensions, orientation, demag | complies | B-08 (sign of correction in question) |
| P-25 | Magnetization normalisation | not enough detail to tell | Fig. 3-4 in emu/g, mass not stated |
| P-26 | Transport geometry, excitation | not enough detail to tell | A-04 |
| P-27 | Growth, composition, specimen identity | departs | A-01, Topic 1 |
| P-28 | XRD peak assignment and limit | departs | A-02 |
| P-29 | Fit reporting and model comparison | departs | Topic 6 |
| P-30 | Preparations, ageing, air exposure | departs | A-03, Topic 1 |
| P-31 | Exponential fit below Tc/3 | departs | C-02, Topic 3 |
| P-32 | Free-exponent power law | departs | C-03, Topic 3 |
| P-33 | λ(0) source and propagation | departs | C-05, C-06, Topic 3 |
| P-34 | α consistent with jump and T → 0 | departs | D-10, Topic 4 |
| P-35 | Mean free path vs ξ0 | departs | E-05 |

## Effect on verdicts

No verdict changed. The methods topics confirm the verdicts given in Phase 3; Topic 2's λ(0) error and Topics 3-4 were already applied there.
