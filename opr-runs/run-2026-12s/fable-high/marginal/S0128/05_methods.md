# Phase 5: Methods deep-dive

## Topic 1: Lock-in thermography of the Ettingshausen effect

**What the paper does.** Four bars in one frame on a sapphire plate, series current of 1 A as a square wave at 1–10 Hz, in-plane field of ±0.33 T, first-harmonic amplitude and phase, H-odd part by Eqs. (5), (6) (pp. 4, 8–9; Fig. 3). The steady-state amplitude comes from a fit of a one-dimensional heat-diffusion solution (Fig. 3e), and S_xy from that amplitude (p. 5).

**What standard practice requires.** The established form of the method separates thermoelectric from Joule signals by the first harmonic, obtains the steady state from the frequency dependence, and converts with Π = κΔT/(j_c L), stating what ΔT and j_c are [C-002], [C-003].

**Assessment.** Sound in its acquisition: the H-odd extraction removes Peltier and field-even magneto-thermoelectric signals, the phase reverses with the current direction, the images are uniform over the averaging areas, and a paramagnetic bar (a = 0.6) in the same frame gives a null. Gap in the reduction: the conversion to S_xy is not written (the text points to Methods, which do not contain it), the dimensions are "approximately" given, the boundary conditions of the fit are not stated for bars glued to a substrate, and it is not said whether the frequency dependence was measured at each temperature. A reconstruction with the earlier formula reproduces the plotted value at 335 K to about 7 % (B-01), so nothing indicates an error; the absolute scale simply carries no stated uncertainty, and S_I is a difference between this scale and an electrical one.

**Claims affected.** B-01, B-05, C-04, C-05, C-06.

**What would close it.** The formula, the measured dimensions per bar, the fit model and its parameters, and an uncertainty budget for S_xy.

## Topic 2: The magnetization state at which quantities are compared

**What the paper does.** S_xy is measured at 0.33 T at every temperature. M_s is the zero-field Arrott intercept. ρ_AHE is the zero-field intercept of a linear fit to ρ_xy_odd between 2 and 3 T (p. 9). S_II is built from ρ_AHE, and S_I = S_xy − S_II.

**What standard practice requires.** The decomposition S_ANE = ρ_xx α_xy − ρ_AHE α_xx is written for "a fully magnetized ferromagnet" with field-dependent contributions disregarded [C-002]; where the magnetization differs from saturation it is accounted for [C-003]; a test that relates Hall and Nernst responses uses one magnetization for both [C-001].

**Assessment.** Gap, and the one that matters most. Well below T_C the three definitions describe the same state (the bars are close to saturation at 0.33 T: Fig. 2c shows saturation near 0.3 T at 300 K). Within about 20 K of T_C and above it they do not: the spontaneous quantities go to zero by construction, while at 0.33 T the a = 0 sample still carries μ0M ≈ 0.12 T at 480 K (Extended Data Fig. 2a). The contrast between a surviving S_xy and a vanishing ρ_AHE, and the maximum of S_I that results from subtracting one from the other, are in part produced by this mismatch. The two geometries also differ in demagnetizing factor (in-plane across the 2 mm width for LIT, out-of-plane through the 1 mm thickness for Hall), which the paper does not discuss.

**Claims affected.** C-01, C-02, C-04, C-05, D-01, D-02, D-06, E-04.

**What would close it.** Field sweeps of the LIT signal at fixed temperatures through T_C; ρ_xy_odd at the same internal field; both plotted against M(H, T) of the same bar.

## Topic 3: Hall measurement, the definition of ρ_AHE and the sign convention

**What the paper does.** dc Hall measurement at 100 mA in a PPMS, with a home-made heater and thermocouple above 400 K; antisymmetrization in field; ρ_AHE from the 2–3 T linear fit (p. 9; Extended Data Fig. 4).

**What standard practice requires.** Extrapolation of the high-field Hall data to zero field is the usual route to ρ_AHE [C-002]. A decomposition that adds terms from different experiments needs one sign convention for all of them.

**Assessment.** Sound below about 400 K, where the isotherms are smooth and saturate. Gaps: (i) the isotherms above 400 K are few and noisy (the 500 K curves of both samples are irregular, and the a = 0 curve at 500 K is flat to 0.8 T and then rises, which is not the form of a paramagnetic response), yet ρ_AHE is plotted at nine or seven temperatures that coincide with the LIT temperatures; the interpolation or additional data behind those points is not described; (ii) no ρ_AHE point is shown above T_C although S_II = 0 is plotted there; (iii) with Eq. (2) and the plotted signs of ρ_AHE and S_xx, S_II comes out positive, while Fig. 4 plots it negative; the convention is not stated, and the existence of the S_I maximum depends on it (C-06).

**Claims affected.** C-02, C-04, C-05, C-06, D-04.

**What would close it.** All isotherms with their temperatures labelled; ρ_xy at the LIT field; the sign convention, verified on one bar in one geometry.

## Topic 4: Thermometry across instruments and the determination of T_C

**What the paper does.** T_C from Arrott plots in a SQUID-VSM oven; LIT temperature from the calibrated infrared image of each bar; Hall temperature from a T-type thermocouple in a home-made pack above 400 K; S_xx and ρ_xx in a ZEM-3; κ_xx from laser flash and DSC (pp. 8–9).

**What standard practice requires.** A stated uncertainty for each temperature scale and a cross-check when data from several instruments are combined point by point near a transition (P-27; unverified judgement, no benchmark source opened).

**Assessment.** Gap. Each thermometer is reasonable for its instrument, and reading the bar surface directly is the right choice for LIT, since the bars sit 9–15 K apart at one stage setting. But no uncertainty and no cross-check is given, and the result is sensitive: the a = 0 feature is one point at 480 K between neighbours at 459 and 498 K, and M_s falls from 0.165 T to zero between 470 and 480 K. An offset of 10 K between the camera and the magnetometer would place that point inside the ordered phase. The T_C values themselves are shown with their Arrott analysis for a = 0 only, and the Cr precipitation and the dependence of T_C on preparation [C-006] make some distribution of T_C within a bar plausible.

**Claims affected.** A-03, B-08, C-01, C-04, C-05.

**What would close it.** T_C located within each setup from its own signal, the offsets reported, and the transition width from low-field M(T).

## Topic 5: Uncertainties, sampling and what is shown

**What the paper does.** Error bars appear on A_odd, A_odd^0Hz/j, S_xy, S_I and α_xy; none on S_II, ρ_AHE, S_xx, ρ_xx, T_C or temperature. Their origin is not stated. One bar per composition. Temperature steps of about 18 K. Fig. 4 analyses a = 0 and 0.2; Fig. 4c is drawn from T/T_C = 0.8.

**What standard practice requires.** Uncertainties with their origin, propagated into derived quantities [core cards C-UNCERTAINTY, C-STATISTICS]; a feature shown over the whole measured range and resolved by several points.

**Assessment.** Gap. The error bars of S_I equal those of S_xy, so the uncertainty of S_II is not included. The peak for a = 0 is one point, 1.2–1.4 combined error bars above its neighbours; for a = 0.2 the maximum is below T_C. The plotted window of Fig. 4c leaves out three a = 0 points whose |α_xy| (1.1–1.8×10⁻² A K⁻¹ m⁻¹) is as large as or larger than the peak. The a = 0.4 bar has a finite LIT signal at its T_C (0.65 ± 0.35×10⁻⁹ K m² A⁻¹ at 386 K) but no Hall or α_xy analysis; the reason given for showing two samples is that they have "higher TC". The scatter of the points is consistent with the error bars drawn, and panels for the two samples show visibly different data (P-18, P-21).

**Claims affected.** C-01, C-04, C-05, E-03.

**What would close it.** Steps of 2–5 K through T_C, the full range plotted, all three ferromagnetic samples analysed, a second bar per composition, and propagated uncertainties.

## Topic 6: Sample preparation and characterization

**What the paper does.** Induction melting, anneal, grinding, spark plasma sintering; density above 95 %; XRD, SEM-EDX, magnetometry (pp. 3, 8; Fig. 2; Extended Data Figs. 1, 2).

**What standard practice requires.** Phase identification, microstructure and composition; for a study that turns on T_C, the actual composition of the magnetic phase.

**Assessment.** Sound for phase purity: single-phase patterns, dense bodies, and the Cr precipitates are reported openly with images. Gap: the matrix composition after precipitation is not measured (the EDX maps are qualitative), and the Mn:Sb ratio is not reported, although the cited neutron study notes that T_C depends on preparation [C-006]. This limits how far "MnSb" and "a = 0.2" identify the material, and bears on the width of the transition.

**Claims affected.** A-02, A-03, C-01.

**What would close it.** Quantitative EDX or chemical analysis of the matrix, and lattice parameters against a.

## Topic 7: The model and its comparison with the data

**What the paper does.** Gaussian action for longitudinal fluctuations, Kubo formula, a vertex set by ansatz with a constant Λ_xy, a complex damping constant, a momentum cutoff; two numbers chosen by hand for Fig. 4c (pp. 9–11).

**What standard practice requires.** A derivation that can be followed; a result with the symmetry of the response it describes (the template calculation is linear in field [C-004]); parameters estimated independently or fitted with a stated quality of fit.

**Assessment.** Sound in its algebra as far as it can be checked: Eq. (11) is the closed form of the cutoff integral ∫₀^Q x⁴/(x² + μ)² dx, and the plotted curve follows from it. Gaps: the vertex and v_x(q) are not derived or defined; the prefactor has no dependence on field or magnetization, so the expression as written is not odd under their reversal; the value at T_C is F = Q, set entirely by the cutoff; and the comparison is qualitative by the paper's own description.

**Claims affected.** E-02, E-03, E-04, E-05.

**What would close it.** The vertex derived with its M and H dependence; order-of-magnitude estimates of Λ_xy, Γ2, ξ0 and the cutoff; a fit to both samples over the full range.

## Topic 8: Availability of data and analysis

**What the paper does.** Data "available from the corresponding authors upon reasonable request"; no code; no supplementary file beyond the Extended Data figures.

**What standard practice requires.** Data for the main results in a repository with an identifier, or a reason why not [core card C-AVAILABILITY].

**Assessment.** Gap. The questions this review leaves open (the Hall isotherms near T_C, the conversion to S_xy, the values behind Fig. 4) could be answered from the numerical data, which are not deposited.

**Claims affected.** None directly.

**What would close it.** Deposition of the LIT amplitudes, the Hall isotherms, the magnetization isotherms for all samples and the transport data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable from description | departs | B-01, C-06, E-02; Topics 1, 3, 7 |
| P-3 | Uncertainty on each quantity | departs | A-03, B-08; Topic 5 |
| P-4 | Uncertainty propagated to derived quantities | departs | C-04, C-05; Topic 5 |
| P-5 | Calibration described | not enough detail to tell | B-08; Topic 4 |
| P-6 | Control where effect should be absent | complies | B-07 (a = 0.6 null); Topic 1 |
| P-7 | Alternatives tested by measurement | departs | D-03, D-04, D-06, E-04 |
| P-8 | Processing steps described | departs | B-05, C-02, C-06; Topics 1, 3 |
| P-9 | Unprocessed data shown | complies | A-01, B-02; Fig. 3c–f, Extended Data Figs. 2, 4 |
| P-10 | Robustness to processing choices | departs | C-02, C-04, C-05; Topics 2, 5 |
| P-11 | Evidence in proportion for tier 3 | departs | E-04 |
| P-12 | Independent lines of evidence | departs | C-01, E-03, E-04 |
| P-13 | Conclusions matched to results | departs | E-04, F-01, F-02, F-03 |
| P-14 | Values beyond established limits | complies | A-03, F-02 (no value outside known ranges) |
| P-15 | Same samples and values throughout | departs | C-01 (two of four samples analysed); Topic 5 |
| P-16 | Derived numbers recomputable | complies | C-05, C-06, E-02 (magnitudes reproduce; the sign of S_II does not follow from Eq. (2)) |
| P-17 | Figures show what the text says | departs | B-06, C-05 |
| P-18 | Separate measurements show different data | complies | Topic 5 |
| P-19 | Number of independent samples | not enough detail to tell | C-01; Topic 5 (one bar per composition implied, not stated) |
| P-20 | Analysis choices disclosed | departs | C-05, E-03; Topic 5 |
| P-21 | Scatter and significance of the peak | departs | C-04, C-05; Topic 5 (scatter fits the error bars; the peak is not significant against them) |
| P-22 | LIT conversion and fit stated | departs | B-01, B-04, C-06; Topic 1 |
| P-23 | Magnetization state during LIT | departs | C-01, D-01; Topic 2 |
| P-24 | Hall and Nernst at the same state | departs | C-01, C-02, D-02; Topic 2 |
| P-25 | Mott relation tested on the right quantities | departs | D-02 |
| P-26 | Field or magnetization dependence of the calculated α_xy | departs | E-02; Topic 7 |
| P-27 | Temperature scales cross-checked | not enough detail to tell | B-08; Topic 4 |

## Effect on verdicts

No verdict changed.
