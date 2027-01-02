# Phase 5: Methods

## Topic 1: Acquisition, specimen stability, drift and beam

**What the paper does.** 200 kV, 8.9 pA, 133 us dwell, 0.27 nm step, 600 or 300 frames at 1.9 s (II). Carbon coating on both faces. No statement on drift, fluence, equilibration time or temperature order.

**What standard practice requires.** Drift alignment for long series [C-002]; a check that the beam does not set the measured times [C-003]; equilibration at temperature, stated for the same method in [C-005].

**Assessment.** Gap. Fluence per frame = 8.9 pA x 133 us / e = 7.4e3 electrons per step area (0.27 nm)^2 = 7.3 A^2, about 1.0e3 e/A^2; over 600 frames about 6e5 e/A^2. In metallic glasses at 300 kV, decay times fell inversely with dose rate at room temperature [C-003, abstract only]; how much that applies here near Tg at 200 kV is not known. The agreement of the tau_s activation energy (604 kJ/mol) with the fragility estimate (about 640) argues that thermal relaxation dominates tau_s; it says less about tau_fast (423 kJ/mol). The same abstract reports the stretching exponent independent of dose rate in Pd40Ni40P20, so a beam effect would more likely shift times than create a two-step shape, though that is untested here. For drift, the persistence of fluctuation maps (SM III B, III C) makes drift of many nanometres unlikely, but not drift of about a probe width.

**Claims affected.** B-01, C-01, C-02, D-02.

**What would close it.** Measured drift and aligned data; a repeat at two dose rates; equilibration times and temperature sequence.

## Topic 2: Model comparison

**What the paper does.** One KWW with |B| <= 0.1 against two KWW without B; BIC with n_eff (SM II).

**What standard practice requires.** Competing models with the same treatment of the plateau, so the comparison tests the number of decays (judgement, P-19).

**Assessment.** Gap. The second term can act as a free constant, although Fig. 3(e) indicates that most slow times are short enough not to. Correction for serial correlation and an F-test cross-check are good practice and are done. Fits at bounds are frequent in Fig. S3 and not reported.

**Claims affected.** C-01, C-06 (bears on the meaning of B-01, not on the count).

**What would close it.** Free constant in both models; report bound occupancy.

## Topic 3: Nulls and detection power

**What the paper does.** 600 synthetic one-component curves per temperature (false positives 0-0.5%); truncation test.

**What standard practice requires.** A false-positive and a detection rate under the conditions of each temperature (judgement, P-20).

**Assessment.** The null is a real strength. Gap: no plateau, time-varying rate or V-dependent noise in the null, and no recovery test at high temperature.

**Claims affected.** B-02, D-02, D-03, E-02.

**What would close it.** Injection-recovery runs.

## Topic 4: Spatial sampling and projection

**What the paper does.** 2500 positions, 0.8 nm probe, 0.27 nm step, 50-60 nm thickness; thickness test at 533 K.

**What standard practice requires.** Account for probe overlap and projection [C-002 discusses spatial scales].

**Assessment.** Gap. Neighbors share most of their probed volume (Gaussian estimate 0.85), and the thickness test cannot see stacking of small regions. The paper states the beam-direction limitation in IV.

**Claims affected.** C-03, C-04, C-05.

**What would close it.** Stacked-domain and overlapping-probe forward model.

## Topic 5: Structure-dynamics statistics

**What the paper does.** Spearman correlations, toroidal-shift surrogates, false-discovery-rate correction, partial correlation on V, split-half analysis.

**What standard practice requires.** Spatial autocorrelation handled and independence of the two estimates.

**Assessment.** Sound on autocorrelation and multiplicity, and effect sizes are reported. Gap: f and V are estimated from the same frames.

**Claims affected.** E-02, E-03, E-05, E-06.

**What would close it.** Interleaved-frame estimates.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data or a stated reason; analysis detail enough to repeat.

**Assessment.** Gap. Fit bounds are given; the BIC formula, noise generator and starting values are not.

**Claims affected.** none directly.

**What would close it.** Deposit of correlation functions g(r,t) and fitting code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Code and analysis detail | departs | Topic 6 |
| P-3 | Uncertainties stated | departs | B-05, D-04 |
| P-4 | Uncertainty propagation | departs | D-05 |
| P-5 | Control with no effect | complies | B-02, Topic 3 |
| P-6 | Alternatives tested | departs | C-01, E-05 |
| P-7 | Processing described, robust | not enough detail to tell | Topic 2 |
| P-8 | Evidence proportionate, independent | departs | C-01 |
| P-9 | Conclusions match results | departs | C-01, E-04 |
| P-10 | Consistency and recomputation | departs | A-02, B-04, B-05 |
| P-11 | Figures show what text says | departs | B-03 |
| P-12 | Replication unit | departs | D-01 |
| P-13 | Effect sizes and choices | complies | E-01, C-09 |
| P-14 | Drift | departs | Topic 1 |
| P-15 | Beam influence | departs | Topic 1 |
| P-16 | Series length adequate | departs | C-01, D-02 |
| P-17 | Two-time correlation and delay range | complies | II, SM II |
| P-18 | Projection along beam | departs | C-03 |
| P-19 | Equal baseline freedom | departs | Topic 2 |
| P-20 | Bounds and detection power | departs | Topic 3 |

## Effect on verdicts

No verdict changed in this phase (Phase 7 changes are logged in 07_verification.md).
