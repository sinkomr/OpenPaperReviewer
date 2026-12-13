# Phase 5: Methods deep-dive

## Topic 1: Samples and thickness

**What the paper does.** Isotopically enriched h10B15N bulk crystals, neutron irradiated at three fluences, exfoliated onto SiO2/Si; thickness by AFM step height (Fig. 1e,f; SM I.A, SM Table I). Each condition appears to be represented by one flake; a 10 nm flake is added at the highest fluence (SM Fig. 8a).

**What standard practice requires.** Thickness of each measured flake, and replication on more than one flake for a claim that rests on one flake's decay shape (cards van-der-waals-materials 1; reproducibility-across-samples 1-3).

**Assessment.** Sound for preparation and thickness. Gap in replication: how many flakes were made and measured is not stated, and the 2D result rests on H2 alone. The stated neutron flux ("approximately 10^12" n cm^-2 s^-1) gives fluences ~4× lower than those quoted for 1, 10 and 60 h; the fluences themselves are internally consistent with each other.

**Claims affected.** C-04, C-05, C-06, C-07, E-06, E-07.

**What would close it.** Number of flakes per condition, and β and C^ZZ for a second 3 nm high-fluence flake.

## Topic 2: XY-8 decay fits and the stretch exponent

**What the paper does.** Single stretched-exponential fits to differential XY-8 contrast, first two points excluded (SM III.A); β and T2 with ± values (Table I).

**What standard practice requires.** Fit window, weighting, residuals, uncertainty method and parameter correlations (model-fitting card 1, 2, 4, 6, 7); a model matching the physics believed to be present.

**Assessment.** Gap. The physics the paper itself describes is a product of a nuclear-induced and a dipolar decay (SM IV, SM Fig. 8b), but the experimental fit is a single stretched exponential and is compared with the pure-2D value 2/3 rather than with the product model's prediction (0.83 for H2). Fit window, residuals and uncertainty method are not given. Late-time points near C ≈ 0.05 can flatten −log C.

**Claims affected.** C-04, C-05, C-07, F-04.

**What would close it.** Fit H2 with the product model (measured nuclear decay × free-β dipolar decay); report fit windows, residuals and uncertainty method.

## Topic 3: Density calibration

**What the paper does.** Densities from T2XY8 via DTWA (A = 6.5e3 ns·ppm), driven fraction 0.34, nuclear baseline 850 ns added as a rate (SM Eq. 11); cross-check by ODMR E-splitting with a donor ratio chosen to agree (SM Fig. 7); literature comparison (SM Table III).

**What standard practice requires.** Propagated uncertainty and an independent measurement for a density that sets the 2D criterion (analog-quantum-simulation card 2, 4; monte-carlo-inference card 1).

**Assessment.** Gap. The arithmetic reproduces (68.6 and 26.5 ppm), the method is clearly described, and the discussion of other methods is thorough. But no uncertainty is given, the cross-check is tuned rather than independent, and the 2D criterion (3 nm < 5 nm spacing) depends on it. The ppm basis (per atom) is not stated. The nuclear correction explains only part of the difference from Ref. [51] (D-05).

**Claims affected.** D-01 to D-05, C-07.

**What would close it.** Calibrated spin counting on the bulk crystal; uncertainty on A and on the driven fraction.

## Topic 4: Nuclear-spin decoherence model

**What the paper does.** Second-order effective nuclear Hamiltonian with DFT hyperfine tensors (analytic τg ≈ 0.5 µs) and ED of one V_B^− with nine nuclei and phenomenological broadening (T1/e ≈ 0.6-0.9 µs) (SM III.C).

**What standard practice requires.** A mechanism claim is usually tested by varying a parameter it predicts the effect to depend on.

**Assessment.** Sound as a model calculation, with two independent estimates and a clear statement of approximations. Gap as evidence of mechanism: no experimental parameter (Rabi frequency, isotope, field) is varied to test it, and the predicted τ dependence is not compared with SM Fig. 1.

**Claims affected.** B-04, B-05.

**What would close it.** T2XY8 plateau versus Rabi frequency compared with the ED.

## Topic 5: Disorder-winding protocol and extraction of C^XX, C^ZZ

**What the paper does.** Disorder winding with τ_wind = 35 ns chosen from W, T2* and echo T2 of H3 (SM VI.A); pulse-error coefficients from single-spin rotations averaged over the measured spectrum (Eqs. 65-68); assumption C^XX = C^YY; extraction from two measured combinations.

**What standard practice requires.** Conditions of the protocol checked (Ref. [26], C-002); detection-error propagation (analog-quantum-simulation card 8).

**Assessment.** Sound in design and derivation; the coefficient approach is transparent and the dilute control is the right one. Gap: no error bars on extracted correlators (Fig. 3c,d; SM Figs. 14b, 15b), and the winding conditions are characterised only for H3.

**Claims affected.** E-01, E-03, E-06.

**What would close it.** Error bars from repeated runs propagated through the coefficient inversion; W and T2* for H2.

## Topic 6: Separating transport from extrinsic decay

**What the paper does.** Models C^ZZ as C1 (pulse errors) × C2 (spin-locking envelope) × C3 (DTWA) and shows agreement for L3 (C1·C2 only) and H3 (all three) (SM VI.C, Figs. 13-16).

**What standard practice requires.** Show that the interaction term is required (model with and without it), with uncertainties; the same extrinsic characterisation for every sample compared (controls card 1, 3).

**Assessment.** Gap. The L3 control shows the C^ZZ > C^XX hierarchy without interactions, so the hierarchy is not diagnostic; the interaction part in H3 is a factor of a few against a total decay of ~100; H3's spin-locking envelope decays strongly; H2's envelope is not reported. The 2D-vs-3D transport comparison therefore rests on an incompletely characterised extrinsic background.

**Claims affected.** E-02, E-04, E-07, E-11, F-01.

**What would close it.** Spin-locking envelope for H2; plots of C^ZZ/(C1·C2) for H2 and H3 with uncertainties against DTWA.

## Topic 7: Simulations (DTWA)

**What the paper does.** Cluster DTWA with ~100 spins (convergence checked against 50 and 200), 100 × 100 samples, periodic images in x, y, z; ~1000 spins for long-time tails (SM III.B, VII).

**What standard practice requires.** Named method and approximations, convergence, and which inputs are measured or fitted (analog-quantum-simulation card 4; monte-carlo-inference card 5).

**Assessment.** Mostly sound: convergence in N is reported, and the C^ZZ comparison has no fitted parameter. Not stated: whether periodic images in z are used for the 3 nm geometry (they would stack the slab), and how the DTWA treats undriven spins (Ising fields from other hyperfine manifolds).

**Claims affected.** C-05, D-01, E-09, E-11.

**What would close it.** State the boundary conditions and the treatment of undriven spins for the 2D runs.

## Topic 8: Availability and reporting

**What the paper does.** SM is included; no data or code availability statement; reference [42] carries a "[URL]" placeholder; [8] and [63] duplicate.

**What standard practice requires.** Data and code for the main figures (availability card 1, 2).

**Assessment.** Gap: no data or code. Reporting of SM derivations is detailed.

**Claims affected.** none directly.

**What would close it.** Deposit the XY-8 and disorder-winding data and the DTWA/ED code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 8 |
| P-2 | Code available | departs | Topic 8 |
| P-3 | Uncertainties stated, origin given | departs | C-04, D-01; Topics 2, 3 |
| P-4 | Uncertainty propagated into densities | departs | D-01; Topic 3 |
| P-5 | Field, Rabi, AFM calibration | not enough detail to tell | Topic 1 |
| P-6 | Control where effect absent | complies | C-05 (L2, M2), E-04 (L3) |
| P-7 | Blinding or pre-fixed analysis | not enough detail to tell | note only |
| P-8 | Alternatives tested by measurement | departs | B-05, C-05, E-07 |
| P-9 | Processing steps described | complies | SM III.A, VI.C; Topic 5 |
| P-10 | Unprocessed signals shown | complies | SM Figs. 12, 14a, 15a |
| P-11 | β robust to fit window | not enough detail to tell | C-04; Topic 2 |
| P-12 | Independent lines of evidence | departs | C-05, D-01 |
| P-13 | Conclusions match results in scope | departs | C-07, E-05, F-01 |
| P-14 | One value per quantity | departs | 28 vs 27 ppm; 3/8 vs 0.34; donor ratio wording (D-04); flux vs fluence (Topic 1) |
| P-15 | Derived numbers recomputable | complies | D-01, D-02 recomputed |
| P-16 | Figures show what text says | departs | C-05 (SM Fig. 8b vs main text); Fig. 3 no error bars |
| P-17 | Separate panels separate data | complies | Fig. 2c-e and SM Fig. 8a compared: SM Fig. 8a appears to replot the same H2 and H3 data as Fig. 2e (same samples) with the 10 nm flake added; not a duplication concern |
| P-18 | Number of flakes stated | departs | Topic 1 |
| P-19 | Effect sizes with uncertainties | complies | β values with ± in Table I |
| P-20 | Analysis choices disclosed | complies | τ0 range, N = 2 exclusion, τ_wind choice stated |
| P-21 | Scatter consistent with errors | not enough detail to tell | Fig. 3 lacks error bars |
| P-22 | Charge state handled | complies | differential readout; charge fraction discussed (D-03) |
| P-23 | Hyperfine and partial driving | complies | A-03 |
| P-24 | Coherence time named, fit, T1 | departs | sequence and fit named; T1 not reported |
| P-25 | Model derived, neglected terms | not enough detail to tell | Eq. (2); undriven spins not discussed (Topic 7) |
| P-26 | Parameters measured independently | departs | D-01 |
| P-27 | Validation in tractable regime | complies | L3 control (E-04) |
| P-28 | Numerics named, converged, fitted vs measured | complies | Topic 7 |
| P-29 | Decoherence scales vs protocol | departs | E-02 (H2 envelope missing; T1 not given) |
| P-30 | Infinite-temperature state | complies | E-01 |
| P-31 | Spot inhomogeneity | not enough detail to tell | C-05 alternatives |
| P-32 | Detection errors propagated | departs | Topic 5 (no error bars) |
| P-33 | Layer number method | complies | A-01 |
| P-34 | Probed spot in clean region | not enough detail to tell | Fig. 1d-f |
| P-35 | Processing history, dielectric environment | complies | SM I.A (SiO2/Si, unencapsulated); L2/M2 control for substrate effects |
| P-36 | Right model for decay | departs | Topic 2 |
| P-37 | T2-β correlation | not enough detail to tell | C-04 |
| P-38 | Residuals | departs | Topic 2 |
| P-39 | Fixed parameters and sensitivity | departs | D-01 |
| P-40 | Fitted uncertainty method | not enough detail to tell | C-04 |
| P-41 | Simulation validated where target irrelevant | complies | L3, SM Fig. 13 |
| P-42 | Finite-size control | complies | SM III.B (50/100/200 spins), VII (~1000) |
| P-43 | Yield, best vs typical | not enough detail to tell | Topic 1 |
| P-44 | Variation tied to properties | departs | C-06 |
| P-45 | Comparison with other labs | complies | SM III.D discussion; D-05 |
| P-46 | Stretch-power rule in its regime | departs | C-02 |
| P-47 | Winding conditions met | complies | E-01 (for H3) |
| P-48 | Window in hydrodynamic regime | departs | E-05, E-08 |
| P-49 | Matched coupling in 2D/3D comparison | departs | E-07 |

## Effect on verdicts

No verdict changed.
