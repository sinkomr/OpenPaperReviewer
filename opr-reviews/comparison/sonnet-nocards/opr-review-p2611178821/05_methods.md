# Phase 5: Methods deep-dive

## Topic 1: Device and transport measurement

**What the paper does.** A dual-gated, hBN-encapsulated ATTG device (θ ≈ 1.3°) measured in a dilution refrigerator at 60 mK-7.5 K (Sec. II; Fig. 1). ρxx, Rxy, V-I and dV/dI are recorded. Sample information is in SM Note 1, not supplied.

**What standard practice requires.** A statement of device geometry, contact configuration, excitation and filtering, thermometry and the conversion to sheet resistance. (P-5; no benchmark source needed: this is a matter of logic.)

**Assessment.** Gap. The main text gives none of these, so the 5% agreement of 6.8 kΩ with RQ and the 0.62 RQ value cannot be placed within a stated uncertainty.

**Claims affected.** B-04, C-03, C-04, D-01.

**What would close it.** Geometry factor, number of contact pairs, and an estimated sheet-resistance uncertainty.

## Topic 2: Superconducting transition and BKT analysis

**What the paper does.** Tc at 20% of the normal-state resistance with a 10-30% error bar (Fig. 1c); V ~ I³ line at TBKT = 1.05 K (Fig. 1e inset); a dome versus ν (Fig. 1d).

**What standard practice requires.** The V-I exponent a(T) crossing 3 and a resistance fit near TBKT [C-009].

**Assessment.** Gap (modest): the V ~ I³ line is plotted at one temperature, with no a(T). The dome and zero resistance are shown directly.

**Claims affected.** A-01, A-03.

**What would close it.** a(T) from the existing V-I data and an R(T) BKT fit.

## Topic 3: Field-tuned SIT: crossing point and finite-temperature scaling

**What the paper does.** ρxx(B⊥) at 0.3-1.9 K cross (Fig. 2b); scaling collapse for 0.3-1.1 K gives zν = 2.3 (Fig. 2c).

**What standard practice requires.** Bc, Rc and zν from a stated optimisation with uncertainties, tested against the temperature window and the critical-field choice [C-003, C-005] (P-24).

**Assessment.** Sound in showing a clean crossing and good collapse; gap in uncertainty, procedure and window stability, and the Bc value (0.345 T) differs from the arrow positions (~0.37-0.38 T).

**Claims affected.** C-02, C-05, C-06.

**What would close it.** Fitting procedure, zν ± σ, and results for several windows.

## Topic 4: Critical resistance versus normal-state resistance

**What the paper does.** Calls Rc = 0.62 RQ 'universal' and 'of the order of the quantum resistance'.

**What standard practice requires.** Comparison of Rc with the normal-state resistance at several conditions [C-008] (P-25).

**Assessment.** Gap. In Fig. 2a the B-curves converge near 4 kΩ above ~3 K, and at large bias dV/dI is ~4 kΩ for every B (Fig. 3a,d), the same number as Rc. The paper does not discuss this equality.

**Claims affected.** C-03, C-04, D-05, D-06, D-07.

**What would close it.** Rc and normal-state resistance at several (ν, D), including the doping-driven SIT in SM Note 4.

## Topic 5: Distinguishing a bosonic from a fermionic insulator

**What the paper does.** Rc near RQ, Rxy ≈ 0, ln T, zero-bias peak, large-bias convergence, a two-channel model.

**What standard practice requires.** A probe sensitive to charge-2e carriers or to the pairing amplitude in the insulator, or at least checks against unpaired explanations (P-6, P-8, P-27) [C-001, C-003, C-008].

**Assessment.** Gap. Every listed feature has an unpaired reading: Rxy ≈ 0 by particle-hole symmetry, ln T and the ZBA by Coulomb effects in granular or interacting systems (C-001), and the large-bias value by the normal state.

**Claims affected.** C-01, C-09, C-12, D-01, D-03, D-06, F-04, G-01.

**What would close it.** Shot noise, Little-Parks-type oscillations, tunnelling spectroscopy or a stiffness measurement.

## Topic 6: Large-bias (dc) measurements

**What the paper does.** dV/dI at up to ±200 nA at 60 mK (Fig. 3).

**What standard practice requires.** An estimate of electron heating (P-28; unverified judgement). At 200 nA and ~4 kΩ, P = (2 × 10^-7 A)² × 4000 Ω = 1.6 × 10^-10 W.

**Assessment.** Gap: no heating estimate; the large-bias state matches the T ≳ 6 K state (Fig. 3d,e).

**Claims affected.** D-05, D-06, D-07, D-08.

**What would close it.** Electron-thermometry versus bias, or V-I curves at several bath temperatures matched to the bias response.

## Topic 7: Modelling

**What the paper does.** A two-channel (G_coh + G_inc) Bose-Hubbard/Andreev model; Fig. 4c compares simulated dV/dI(ε) with measured dV/dI(Idc) (Fig. 4b).

**What standard practice requires.** Stated parameters, the number of free parameters, a mapping between model and measured quantity, and a comparison with an alternative [C-001, C-007] (P-2, P-23).

**Assessment.** Gap (details in the SM, not supplied). The shape agreement in Fig. 4b,c is visually reasonable at the qualitative level the authors claim; amplitudes differ (23 vs 19.5 kΩ at 1 T).

**Claims affected.** F-01, F-02, F-03.

**What would close it.** Parameter table, a model-comparison, and out-of-sample prediction.

## Topic 8: Replication and supplementary material

**What the paper does.** Main text rests on one device; SM Notes 2, 3, 4, 5, 6 and 7 are cited for D = 0 and a second device, other contacts and sample, doping-driven SIT, ZBA vs D, saturation and in-plane scaling.

**What standard practice requires.** The material cited as evidence is available to the reader (P-1).

**Assessment.** Gap for this review: none of it was supplied, and the arXiv listing has no ancillary files. The claims that rest on it are Cannot Evaluate.

**Claims affected.** C-07, C-08, D-04, D-09, E-02, F-02.

**What would close it.** Posting the Supplemental Material and the data.

## Topic 9: Data and code

**What the paper does.** "The data that support the findings of this study are openly available." No repository.

**What standard practice requires.** A repository identifier or reason (standard data-availability practice; P-1, P-2).

**Assessment.** Gap: the statement gives no pointer; no code statement.

**Claims affected.** All (indirectly).

**What would close it.** A DOI for the data and analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9; C-07, C-08 |
| P-2 | Analysis repeatable | departs | Topics 3, 7; F-02 |
| P-3 | Uncertainty on headline quantities | departs | Topic 3; B-04, C-02, C-05 |
| P-4 | Uncertainty carried through | departs | Topic 1; C-03 |
| P-5 | Calibration and geometry | departs | Topic 1 |
| P-6 | Comparison where effect absent | departs | Topic 5; D-03 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 3 (window choice) |
| P-8 | Alternatives tested | departs | Topic 5; C-01, C-12, D-06 |
| P-9 | Processing steps described | departs | Topic 3; A-03, C-05 |
| P-10 | Unprocessed data shown | complies (Fig. 2b raw ρxx(B)) | C-02 |
| P-11 | Robustness to processing choices | departs | C-05, C-10 |
| P-12 | Evidence proportional to tier-3 claims | departs | B-02, G-01, F-04 |
| P-13 | Independent lines of evidence | departs | B-02, C-01, G-01 |
| P-14 | Conclusions matched to results | departs | G-01, G-02, F-03 |
| P-15 | Values beyond limits | not applicable (B∥ 7 T is noted for the Pauli limit but not claimed to be violated) | E-03 |
| P-16 | Same quantity, same value | departs (Bc, Ic, T*, 'universal') | C-02, D-08, B-01, C-04 |
| P-17 | Numbers recomputable | complies | B-04, C-03 (recomputed) |
| P-18 | Figures show what text says | complies except Ic and Bc | Fig. 1-4 claims |
| P-19 | Separate panels show different data | complies | D-05 |
| P-20 | Independent samples | departs (one main device) | C-04, C-08 |
| P-21 | Effect sizes with uncertainties | departs | C-05 |
| P-22 | Analysis choices disclosed | departs | C-05 |
| P-23 | Scatter fits measurement | complies for data; not enough detail for model overlay | F-02 |
| P-24 | SIT crossing and scaling analysis | departs (no uncertainty or window test) | Topic 3 |
| P-25 | Rc versus normal-state resistance | departs | Topic 4 |
| P-26 | BKT exponent jump and R(T) fit | departs | Topic 2 |
| P-27 | Bosonic vs fermionic insulator | departs | Topic 5 |
| P-28 | Heating at large bias | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
