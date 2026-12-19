# Phase 5: Methods deep-dive

## Topic 1: Resistive upper critical field and the WHH comparison

**What the paper does.** H_x at R = (x/100)Rn for five criteria; linear (GL) and WHH fits to H50 where R(H=0) < 0.01 Rn; Tc and S with covariance; criterion and window dependence in Table II and S3 (pp. 3, 12–13).

**What standard practice requires.** A stated criterion, a fit range that avoids the zero-field transition width, and a comparison with the dirty-limit form that includes the effect of the initial slope [28] (C-001, abstract only).

**Assessment.** Sound. The paper reports the criterion dependence (S 0.20–0.24 and 0.26–0.35 T/K), the window dependence (up to 7%), the linear and WHH extrapolations, and checks that the Pauli limit is far above the fields (5.9 and 3.9 T against ≤ 0.6 T). The 90 Å H50(0) is an extrapolation from t > 0.9 and is mainly a model-dependent number; the paper presents it as such.

**Claims affected.** B-01, B-02, B-03.

**What would close it.** Hc2 data to lower t for the 90 Å film, which needs temperatures below 1.9 K (the paper's own proposal).

## Topic 2: Field–temperature equivalence test (T* collapse) and processing

**What the paper does.** T* = T + μ0H/S with S from H50; widths of lower (1–50%) and upper (50–90%) halves in T*; a 3 mΩ resolution floor; Rn from the median of the three highest-field points; interpolation between 10 mT (122 Å) or 5 mT (90 Å) steps (pp. 3–4, S4).

**What standard practice requires.** A collapse test is sensitive only at the sampling it is done with; widths should be given with their dependence on interpolation, and the choice of S should be shown not to drive the result.

**Assessment.** Sound with one gap. The paper gives the interpolation dependence (65–97 mK range) and the slope uncertainty. The gap: the 122 Å film is sampled in steps of 49 mK in T* (10 mT/0.206 T/K) and 0.1 K in T against a lower-half width of about 83 mK, so the test is resolution-limited, and the comparison with the 90 Å film (16 mK steps) is not at equal sampling. My check (C-05) is that an 80 mK widening would still have been seen in the 122 Å film, so the contrast survives. The widths by construction fix S at the 50% criterion, so the collapse is exact at 50% by definition; the information is in the lower and upper halves.

**Claims affected.** C-01, C-02, C-04, C-05.

**What would close it.** Finer field steps and a temperature grid in the 122 Å film, giving the same sampling as for the 90 Å film.

## Topic 3: Arrhenius (TAFF) analysis of the 90 Å tail

**What the paper does.** ln R versus 1/T at fixed field for 10⁻³ < R/Rn < 0.2 and R > 3 mΩ, 3–6 points, 0.7–1.9 decades; U0 as the slope; a shift-only reference by Eq. (5) at H_ref = 10 mT (and 5, 15, 20 mT); a fit U0 = U* ln(H0/H); a discussion of the drive energy (pp. 5, S5).

**What standard practice requires.** TAFF is recognised by an ohmic response at low drive (energy gained in a hop ≪ kBT) and Arrhenius behaviour over a wide 1/T range, with the barrier's temperature dependence stated [22] (C-002, abstract only). A distribution of local Tc gives similar tails [35] (C-003).

**Assessment.** Gap. Done well: the shift-only comparison, which removes the part of the apparent U0 that arises from the steepness of a shifted transition (9% against 41%); four reference fields; window dependence (≤ 3%); the explicit caveats in S5 (log form not established, apparent energies at this drive). The gaps: (i) the ohmic condition fails at 1 mA (8–23 K against T ≈ 2 K), and the response at zero field is nonlinear (a ≈ 2); (ii) over ΔT/T of 3–7% the Arrhenius form is not distinguished from an exponential in T (my calculation, D-01); (iii) with U = U0(1 − t) the barrier at the fitted temperatures is of the order of the drive energy (D-03 calculation); (iv) the baseline assumes one slope S for all regions (C-06).

**Claims affected.** D-01, D-02, D-03, D-05, D-06, D-07, D-09.

**What would close it.** I–V curves at several currents (0.01–1 mA) at fixed T and H; U0 from currents low enough for ohmic response; the same analysis on a second film.

## Topic 4: Contact geometry and sheet resistance

**What the paper does.** Unpatterned 10 × 10 mm² films, collinear four-contact rows bonded to the cap; geometric factors from a point-contact model with an image at the nearest edge; a second row along the diagonal as a check (S1).

**What standard practice requires.** A geometry in which the geometric factor is known (van der Pauw or patterned bars), or a stated uncertainty (P-5, P-29).

**Assessment.** Gap, handled openly. I reproduced the factors from the contact spacings in S1: 4.194 and 3.0925 (infinite sheet; paper 4.196, 3.092) and 2.35–2.41 and 2.196 with the image (paper 2.385, 2.194). The two rows differ by 18% and 30%, taken as the systematic uncertainty of R□. The model is for a linear response; in the tail the response at 1 mA is nonlinear, which changes the current distribution in a way the model does not include. The quantities derived from R□ (ρ, d*, ε0d, the AL comparison) carry 20–30% uncertainty; the conclusions that depend on them are ratios or orders of magnitude (D-08, F-08, F-09), which the paper handles with ranges.

**Claims affected.** B-04, D-04, D-05, D-08, E-01, E-03, F-08, F-09.

**What would close it.** A patterned bar or a van der Pauw geometry on the same films.

## Topic 5: Structural characterization and the elastic comparison

**What the paper does.** XRR thicknesses (GenX, ±1 Å); c from V(002); Table I; coherent-elastic c = 3.078 Å from C11 and C12; no in-plane lattice measurement; the series data are in Ref. [1] (pp. 2, 7, S8).

**What standard practice requires.** A stated uncertainty for the lattice parameter, a measured in-plane parameter (reciprocal-space map) to establish coherence, and the raw scans [55] (not opened).

**Assessment.** Gap. The arithmetic is sound (A-04, recomputed) and the sign of the excess excludes relaxation, but c has no uncertainty, in-plane coherence is inferred, the underlying XRD and XRR data are not shown, and the full series is only in a thesis that could not be reached (C-018).

**Claims affected.** A-03, A-05, F-04, F-05, F-06, F-07.

**What would close it.** Uncertainties on c, a reciprocal-space map, and the XRD/XRR scans in a repository.

## Topic 6: Proximity-effect modelling of Tc

**What the paper does.** Cooper-limit expression, Eq. (7), with η fitted to the 122 Å film; extrapolation to the other thicknesses; an inverse-thickness alternative (S8); a lattice-pressure estimate (pp. 7, S8).

**What standard practice requires.** A model whose coupling parameter is fixed independently, or a fit to several thicknesses with the parameters' covariance; a comparison with a model that has an explicit interface resistance [17] (C-004, abstract only).

**Assessment.** Sound for what is claimed, gap for what could be inferred. The paper presents the η values as dependent on Tc0, shows the model dependence of the extra suppression (0.3 against 0.6 K), and states that coupling and Tc0 are not separated. With two superconducting films, one free parameter fitted to one of them, the "additional suppression" is a statement about the 90 Å and the non-superconducting 75 Å film against a constant-coupling baseline that the paper itself says is not expected to hold.

**Claims affected.** F-02, F-03, F-04, F-10, F-11.

**What would close it.** Films of one V thickness with different caps or strains, measured below 1.9 K, as the paper proposes.

## Topic 7: Fluctuation and disorder estimates

**What the paper does.** AL conductance, BKT temperature and Coulomb-disorder estimates to exclude alternatives to inhomogeneity and to the proximity effect (pp. 6, 7, S6, S8).

**What standard practice requires.** The relevant fluctuation terms with the correct Tc, including the Maki–Thompson term where pair breaking is weak [44], [47], [48] (not opened).

**Assessment.** Sound for AL and BKT (recomputed 15.0, 32.3 mK; 0.4–0.9 mK); gap for MT, which the paper says it did not quantify and uses to label the attribution tentative.

**Claims affected.** E-01 to E-04, F-01.

**What would close it.** A Maki–Thompson estimate for the measured R□ and pair-breaking rate.

## Topic 8: Replication, statistics and availability

**What the paper does.** One film per thickness, no repeat film or repeat cooldown mentioned; fit errors and systematic ranges given; data and code "upon reasonable request"; AI use disclosed for code, fits, interpolations and figures (pp. 3, 8).

**What standard practice requires.** The number of independent samples for each comparison, shared data and code (P-1, P-2, P-20), and disclosure of analysis choices (P-22).

**Assessment.** Gap. The headline contrast rests on two films that differ in thickness, R□, Tc, RRR, temperature range and sampling; no repeat film or repeat cooldown is mentioned. Analysis choices (window ends, H_ref, 0.2 Rn, 3 mΩ floor) are disclosed and tested for sensitivity. The data and code are not deposited. The fit uncertainties are statistical or from stated variations, and are not combined with the geometric uncertainty in the derived quantities.

**Claims affected.** C-05, D-03, D-08, G-06.

**What would close it.** A second film at each thickness, and a repository with the field-scan data and analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available and where | departs | Topic 8 (on request only) |
| P-2 | Code available or repeatable analysis | departs | Topic 8 |
| P-3 | Uncertainty on each quantity | departs | A-03 (c has none); Topic 5 |
| P-4 | Uncertainty carried to derived quantities | departs | D-05, F-08, F-09; Topic 4 |
| P-5 | Calibration of T, H, geometric factor | departs | B-04; Topic 4 (thermometry and field not described) |
| P-6 | Comparison where effect should be absent | complies | C-05, D-09 (the 122 Å film) |
| P-7 | Protection against expectation | not enough detail to tell | Topic 8 |
| P-8 | Alternatives tested by measurement | departs | D-03, F-03, F-07 |
| P-9 | Each processing step described | complies | C-01; Topic 2 |
| P-10 | Unprocessed data shown or available | departs | Fig. 4a shows R(1/T); the R(H) scans are not shown raw; Topic 2 |
| P-11 | Robustness to processing choices | complies | C-01, C-02, D-02; Topics 1–3 |
| P-12 | Tier-3 evidence proportion | not applicable | no tier-3 claims |
| P-13 | Independent lines of evidence | departs | D-03, D-08, F-04 |
| P-14 | Conclusions matched to results | departs | F-11; D-03 (abstract omits limits) |
| P-15 | Values beyond established limits | complies | F-09 (d* < d_V noted by the paper); no value above a limit |
| P-16 | Same samples and values everywhere | departs | F-07 ("73 Å" film not in Table I); Fig. 1b thicker films without table entry |
| P-17 | Derived numbers recomputable | complies | all recomputations in Groups A–G; every checked number agreed to rounding (Phase 7 corrected a few intermediate figures, see 07_verification.md) |
| P-18 | Figures show what the text says | complies | C-01, C-04, D-07, E-03 |
| P-19 | Separate measurements, separate data | complies | Figs. 2–3 (each panel shows different films or levels; H99 and H50 lines are from the same scans, stated) |
| P-20 | Number of independent samples | departs | C-05, G-06; Topic 8 |
| P-21 | Effect sizes with uncertainties | complies | widths in mK, U0 with fit errors, S with errors |
| P-22 | Analysis choices disclosed | complies | Topics 2, 3 (windows, H_ref, floor) |
| P-23 | Scatter fits the measurement | complies | Figs. 2–4 scatter is small and monotone; no evidence of smoothing seen; Fig. 4a has 3–6 points |
| P-24 | Hc2 vs WHH, criterion dependence | complies | B-01, B-02; Topic 1 |
| P-25 | TAFF regime of validity | departs | D-03, D-05; Topic 3 |
| P-26 | Arrhenius vs other forms; inhomogeneity | departs | D-01, D-03, C-06 |
| P-27 | Cooper limit within its conditions; η constrained | departs | F-03, F-04; Topic 6 |
| P-28 | Elastic c, in-plane parameter, uncertainty | departs | A-03, A-05; Topic 5 |
| P-29 | Geometric factors in a nonlinear regime | departs | B-04; Topic 4 |

## Effect on verdicts

No verdict changed in Phase 5. Changes made in Phase 7 are listed in 07_verification.md.
