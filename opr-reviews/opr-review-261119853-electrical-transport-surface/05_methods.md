# Phase 5: Methods deep-dive

## Topic 1: Sommer-Tanner measurement and its circuit model

**What the paper does.** Capacitive Corbino geometry (Sec. II, Fig. 1), lock-in detection at 1.1 MHz (He) and 750 kHz (Ne), Vin = 10 mVrms. On helium the response is fitted by a Bessel-series solution with pool diameter free (Fig. 2(a)) and by the lumped model; R from the in-phase signal (Eq. 5) is validated against sigma from the full model (Fig. 2(b)-(c)). On neon only the lumped model is compared (Fig. 4 inset); it fails, and R is still taken from Eq. 5 with V0 estimated by scaling (Sec. V).

**What standard practice requires.** The circuit or field model used to extract R must describe both the in-phase and quadrature response in the regime used, with its capacitances either measured or fitted (Iye [C-010], Mehrotra and Dahm [C-011]; records only, unverified judgement).

**Assessment.** Sound on helium: a good validation step that many papers skip. Gap on neon: the lumped model misses the quadrature by ~15x at the plateau (D-01(ii)); V0 is not measured; the best (Bessel) model is not tried; frequency and excitation dependence are not shown, which would distinguish a resistance from a reduced capacitance.

**Claims affected.** C-06, D-01, D-03, D-07, D-08, E-01, E-02, E-04.

**What would close it.** Fit the neon data with the Bessel-series model; measure at two or more frequencies; show R(T) for a range of V0.

## Topic 2: Cross-talk calibration and subtraction

**What the paper does.** Cc measured on the empty cell (1.932 pF) and, for neon, the T-dependent cross-talk recorded in a separate warming run before charging and subtracted point by point (Sec. V). Annealing (Sec. IV) is used to make the cross-talk time independent.

**What standard practice requires.** The background at the reference frequency should be measured with the effect absent and its repeatability shown at the level of the smallest signal analysed (T-LOW-NOISE-ELECTRONICS item 2).

**Assessment.** Sound in recognising and reducing the thermal-history problem (B-05, B-07). Gap: the in-phase cross-talk is ~1.2 mV while the in-phase electron signal at 18-20 K is ~0.3-0.7 uV by the paper's own model (D-01(iii)); repeatability of the cross-talk between the two warming runs at the 0.03% level is not shown, and the raw (unsubtracted) signal is not presented.

**Claims affected.** D-01, D-03, D-06, E-01.

**What would close it.** Two cross-talk warming runs on the same annealed sample with their difference plotted against T, compared with the electron signal; or a repeat after removing the electrons (e.g. by reversing bias) at each T.

## Topic 3: Sample preparation and annealing

**What the paper does.** Neon condensed as liquid at ~25 K, frozen by cooling; thickness from CBT (Eq. 1); annealing at 18.2 K (Fig. 3) or 20 K for 36 h (transport sample).

**What standard practice requires.** Report the preparation of each sample, including thickness, purity and anneal history (T-REPRODUCIBILITY-ACROSS-SAMPLES item 4).

**Assessment.** Sound for the Fig. 3 sample, which is documented clearly. Gap: neon purity, cooling rate through the triple point, and thickness and anneal of two of the three transport samples are not stated; thickness was not re-measured after annealing, so a sublimation or redistribution explanation for Cc drift (B-03) is not excluded.

**Claims affected.** B-03, C-03, E-03.

**What would close it.** A table of all samples with thickness before and after annealing, anneal protocol and results.

## Topic 4: Thermometry and temperature control

**What the paper does.** Temperatures of the "cell" are quoted from 1.2 to 25 K; a 1 K continuous-flow refrigerator is used. No thermometer type, location or calibration is given.

**What standard practice requires.** Thermometer, calibration and thermal path to the sample (T-CRYOGENICS-THERMOMETRY items 1-2, 7).

**Assessment.** Gap. The vapour-scattering analysis depends exponentially on the neon surface temperature: from Eq. 6, d ln P/dT = B ln 10/(T+C)^2 ~ 0.81 /K at 18 K, so a 0.2 K offset changes P by ~16%. This moves ns/gamma and mu proportionally but would not by itself spoil the shape test in D-03.

**Claims affected.** D-03, D-04, E-01, E-02, E-04.

**What would close it.** State thermometer type, location and calibration; estimate the gradient between thermometer and neon surface during the R(T) sweep.

## Topic 5: Model inputs and the Eq. 7 fit

**What the paper does.** Two-parameter linear fit (Eq. 7) over 16-20 K, with fixed inputs gamma = 0.29 (from helium), C = 0.42 pF (scaled), b = 1.9 nm, as = 0.38 A [29], Antoine coefficients [30].

**What standard practice requires.** Fixed parameters stated with their basis and varied to show sensitivity; fit uncertainties and residuals (T-MODEL-FITTING items 1, 4, 6, 7).

**Assessment.** Gap. The inputs are stated clearly, which allows the reader to recompute everything (a strength). But none carries an uncertainty and none is varied. The scattering length is about three times the values in the opened literature (D-05; C-001, C-002), shifting ns and mu by ~10x. gamma is transferred from a helium geometry with a fitted pool diameter to a neon sample of different thickness. The paper's own caveat that a T-dependent roughness term "can not be excluded even at high temperatures up to 20 K" applies directly to the slope.

**Claims affected.** D-05, D-06, E-01, E-02, E-04, E-05.

**What would close it.** A sensitivity table for ns and mu against A, b, gamma, C and fit range; a justified cross section for 1-2 meV electrons in neon.

## Topic 6: Uncertainty and replication

**What the paper does.** Three annealed samples measured; one shown in Fig. 5; numbers quoted for the other two (E-03, E-04). No error bars or uncertainties anywhere.

**What standard practice requires.** Uncertainty on each reported quantity and replicate data shown with the same analysis (C-UNCERTAINTY, C-STATISTICS, T-REPRODUCIBILITY-ACROSS-SAMPLES).

**Assessment.** Gap. The spread 41-94 m^2/Vs among three samples is itself a factor of two, the only indication of uncertainty given.

**Claims affected.** C-03, E-02, E-03, E-04.

**What would close it.** Error bars on R(T), fit uncertainties, and Fig. 5 for all three samples.

## Topic 7: Data and code availability

**What the paper does.** No data or code statement; no supplementary material.

**What standard practice requires.** A statement of where the data behind the figures can be obtained (C-AVAILABILITY).

**Assessment.** Gap (disclosure). The analysis is simple enough to repeat from the text, except for the Bessel-series solution used on helium.

**Claims affected.** none directly.

**What would close it.** Deposit the Argand-plot data and cross-talk runs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis repeatable from text | complies | Topic 7; recomputations in A, D, E |
| P-3 | Same value everywhere | departs | A-04 (Fig. 2(c) vs 2(b)); 2.17 vs 2.3 K |
| P-4 | Derived numbers recomputable | complies | A-02, A-05, C-01, C-04, D-04, E-04, E-06 |
| P-5 | Figures show what text says | complies | Groups A-D |
| P-6 | Null comparison | departs | Topic 2 |
| P-7 | Alternatives tested | departs | B-03, C-06, D-07, E-02, F-01 |
| P-8 | Tier-3 evidence strength | departs | E-02, E-04 |
| P-9 | Independent lines of evidence | departs | E-02 |
| P-10 | Conclusions match results | departs | F-01 (Intro "implies"), F-04 |
| P-11 | Values beyond earlier limits | complies | E-04, E-05 (paper flags it) |
| P-12 | Processing steps described | complies | D-01 |
| P-13 | Unprocessed data shown | departs | Topic 2 |
| P-14 | Robustness to processing choices | departs | D-01, Topic 5 |
| P-15 | Sample number and typicality | departs | C-03, E-03, Topic 6 |
| P-16 | Effect sizes with uncertainties | departs | Topic 6 |
| P-17 | Scatter vs noise | not enough detail to tell | D-06 |
| P-18 | Input uncertainties propagated | departs | D-05, Topic 5 |
| P-19 | Calibration described | complies | A-01 |
| P-20 | Geometric factor appropriate | departs | E-02 (gamma from helium) |
| P-21 | Excitation and frequency independence | departs | D-07, Topic 1 |
| P-22 | Thermometry | departs | Topic 4 |
| P-23 | Settling time | not enough detail to tell | Topic 4 (sweep rate 3 K/h given only for Fig. 3) |
| P-24 | Sweep history and hysteresis | complies | B-02, B-05 (protocol stated for Fig. 3) |
| P-25 | Model justified, residuals shown | departs | D-03, D-06, D-08 |
| P-26 | Fit parameter determination | departs | E-01 |
| P-27 | Background at reference frequency | departs | Topic 2 |
| P-28 | Noise floor | not enough detail to tell | D-01 (no noise level stated) |
| P-29 | Lock-in phase and quadrature | complies | C-05 (both components shown) |
| P-30 | Variation linked to sample properties | departs | C-03 |
| P-31 | Cross-lab comparison like for like | departs | E-05 |
| P-32 | Model fits both components | departs | C-06, D-01 |
| P-33 | Independent density | departs | E-02 (proposed in Sec. VI, not done) |
| P-34 | Vapour-scattering inputs from accepted source | departs | D-05 |

## Effect on verdicts

No verdict changed.
