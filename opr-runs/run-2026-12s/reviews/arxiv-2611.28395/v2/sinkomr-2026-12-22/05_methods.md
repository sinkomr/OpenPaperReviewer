# Methods deep-dive

## Topic 1: XPCS normalisation and baseline

**What the paper does.** g2 = beta|F|^2 + g_inf, with g_inf = 1 where there is no plateau (p. 6). For (3 2 -4), SM Fig. 9 takes g_inf as the last measured value and beta as the difference from the first; SM Fig. 11 fits with baseline fixed at 0.

**What standard practice requires.** A baseline that is measured or justified independently of where the record stops (judgement); [C-004] shows a static control for the instrument.

**Assessment.** Gap, and the central one. The plotted curves do level off before they stop, so the plateau is a defensible baseline for the part that decays, but not for 'complete decorrelation': about 90 % of the excess remains at 200 K. The plotted lags end at 500-1400 s although each series lasted 30 min, and fitted times are 0.42-0.45 of the plotted range.

**Claims affected.** C-05, C-06, C-07, C-08, D-01, D-02.

**What would close it.** Records many times longer than the decay, a stated contrast and baseline, and refits.

## Topic 2: Stability, speckle resolution and controls in XPCS

**What the paper does.** 30 min at 1 Hz, 1 h equilibration, background removal by a filtered time average, percentile ROIs (SM Sec. I).

**What standard practice requires.** A static reference reflection and a check that speckle contrast is consistent with the optics [C-004].

**Assessment.** Gap. No reference, two-time map, dose or beam-heating statement. Estimate: speckle lambda*D/d = 1.105e-10 m x 1.5 m / 50e-6 m = 3.3e-6 m against 75e-6 m pixels; contrast of order (3.3/75)^2 = 0.002 if 50 um is the coherent size (assumption). Observed g2-1 runs from 0.003 to 0.094, non-monotonic in temperature, which suggests static intensity variation across the ROI contributes (hypothesis; a per-pixel normalisation would test it). Series of one nominal length are plotted over different lag ranges at different temperatures, unexplained.

**Claims affected.** C-01, C-02, C-03, C-07.

**What would close it.** Structural-Bragg XPCS under identical conditions, two-time maps, per-pixel normalisation, coherence parameters.

## Topic 3: Order-parameter and width fits

**What the paper does.** Seven-parameter two-term power law over 100-250 K; single power law over 100-227 K; two-peak width fits.

**What standard practice requires.** Critical window, fit-range and TN sensitivity, covariance [C-002 shows chi^2 and beta against TN].

**Assessment.** Gap. Raw rocking curves are shown (sound), but decomposition constraints are absent, T3D is quoted to +/-0.03 K on a coarse grid, and Pk2 widths extend beyond its stated disappearance.

**Claims affected.** A-01, A-03, A-04, A-05, A-07, A-08.

**What would close it.** Tabulated areas and widths with errors, fit-window study.

## Topic 4: Powder refinement and structural derivatives

**What the paper does.** Rietveld on powder data, 5 K steps; derivatives of d(Ir-O1) and c.

**What standard practice requires.** Coordinates with uncertainties consistent between tables and figures (judgement).

**Assessment.** Gap. Lattice parameters at fine temperature steps are well shown (sound). Oxygen coordinates in SM Table I do not reproduce Fig. 3; GOF 62-66; negative Uiso; tied O1/O2 Uiso; apical bond length in SM Fig. 5 oscillates by about 0.035 A, more than ten times the basal-bond change discussed; Fig. 3(c) units are wrong. No pair-distribution analysis.

**Claims affected.** B-03, B-04, B-05, B-06, B-07, B-08.

**What would close it.** CIF files, constraints, uncertainties.

## Topic 5: Data and code availability

**What the paper does.** No statement.

**Assessment.** Gap. Frame stacks and refinement files would settle most of the points above.

**Claims affected.** none directly.

**What would close it.** Deposit frames, analysis code and CIFs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Replication stated | not enough detail to tell | Topic 2 |
| P-2 | Effects against uncertainties | departs | B-06 |
| P-3 | Analysis choices disclosed | departs | Topic 3 |
| P-4 | Scatter against errors | departs | A-04, B-02 |
| P-5 | Null comparison | departs | Topic 2 |
| P-6 | Alternatives tested | departs | C-07, D-02 |
| P-7 | Tier-3 evidence | departs | D-02, D-05 |
| P-8 | Independent evidence | departs | B-06, B-07 |
| P-9 | Conclusions match results | departs | D-05 |
| P-10 | Against established values | departs | A-04, B-03 |
| P-11 | Processing described | departs | Topics 1, 4 |
| P-12 | Raw data shown | complies | SM Figs. 7-9 |
| P-13 | Robust to processing | departs | Topic 1 |
| P-14 | Uncertainties stated | not enough detail to tell | Topic 3 |
| P-15 | Uncertainty propagation | departs | B-06 |
| P-16 | Calibration | not enough detail to tell | SM Figs. 2-3 |
| P-17 | Consistent values | departs | A-01, Topic 3 |
| P-18 | Recomputable numbers | departs | B-03, C-06 |
| P-19 | Figures match text | departs | A-07, B-07 |
| P-20 | Separate data | complies | SM Figs. 7-9 |
| P-21 | Data available | departs | Topic 5 |
| P-22 | Code available | departs | Topic 5 |
| P-23 | Static XPCS reference | departs | Topic 2 |
| P-24 | Baseline reached | departs | Topic 1 |
| P-25 | Speckle size and contrast | departs | Topic 2 |
| P-26 | Critical window | departs | Topic 3 |
| P-27 | 2D window use | departs | B-05 |
| P-28 | Oxygen positions | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
