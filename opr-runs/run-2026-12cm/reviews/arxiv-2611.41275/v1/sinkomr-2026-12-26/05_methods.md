# Phase 5: Methods deep-dive

## Topic 1: Side-wall imaging of a quarter column

**What the paper does.** One camera views one glass wall; that profile stands for every azimuth (p. 4).

**What standard practice requires.** A check of wall influence, as Sarlin et al. report for their channel width [C-005].

**Assessment.** Gap. The check of axisymmetry is stated, not shown; the wall-friction argument compares coefficients only. The quarter geometry does give height and radius of the same form as full cylinders, which is in its favour, with a ~20 % radius offset at large a.

**Claims affected.** A-02, A-03, B-02.

**What would close it.** Second-wall and top views; one half-cylinder series.

## Topic 2: Static-zone mapping and the interface angle

**What the paper does.** Sums frame differences, thresholds, and draws a line between geometric points on the map (p. 10–11). Angles are computed from deposit height or truncation radius (Table 2).

**What standard practice requires.** A boundary extracted from the map and fitted, independent of the model it tests (unverified judgement, P-24).

**Assessment.** The maps are a sound qualitative demonstration of a static core. Gap: the angle that carries the framework is never measured from them.

**Claims affected.** C-02, C-03, D-01.

**What would close it.** Fitted boundary slopes for every run, with threshold sensitivity.

## Topic 3: Volume, mass and barycentre reconstruction

**What the paper does.** Guldinus theorem on areas, barycentre from moments of h(r), uniform packing (pp. 16–17, Appendix A).

**What standard practice requires.** Volume conservation as a check, and propagated uncertainty (JCGM guide, as cited by card C-UNCERTAINTY).

**Assessment.** Sound in principle; the appendix algebra was re-derived for eqs. (3.9)–(3.14), (4.3)–(4.6), (4.10), (4.12), (B 2), (B 3) and is consistent. The mean φ∞/φ0 = 0.99 ± 0.11 is a useful closure check. Gap: the flowing-grain μeff breaks an exact identity in several runs, so uncertainties on Mf and ΔGf are larger than shown.

**Claims affected.** E-01, F-01, F-07.

**What would close it.** Per-run uncertainty from threshold variation.

## Topic 4: Model-to-data comparison and figures

**What the paper does.** Compares a two-regime cone model with a_c = 0.7 to measurements.

**What standard practice requires.** Plotted curves that match stated equations; idealisations checked against profiles.

**Assessment.** Mostly sound and openly limited (a_c = 0.52 regime-I fit). Gaps: cone volume is about 1.5 times the initial volume; Fig. 7a's curve matches a_c ≈ 0.74; Fig. 6b shows error bars that its caption says are omitted.

**Claims affected.** D-02, D-05, F-02, F-03, E-04.

**What would close it.** Shape-factor model; regenerated Fig. 7a.

## Topic 5: Statistics, uncertainty and sample

**What the paper does.** Error bars on points; D from Monte Carlo; repeats "performed" (p. 6); about 50 runs.

**What standard practice requires.** Run list, repeat spread, origin of error bars, uncertainties on fitted parameters.

**Assessment.** Gap: none of the run list, repeat spread, error-bar construction or fit uncertainties for β, μ−, μ+, I0* is given. The number of regime-I runs is about six.

**Claims affected.** B-05, D-01, F-08.

**What would close it.** A table of runs with derived quantities.

## Topic 6: Finite size, packing and aspect ratio

**What the paper does.** Four radii (R0/d = 6–40); φ0 from 0.59 to 0.65 (p. 3). Large a uses small R0.

**What standard practice requires.** Separate R0/d from a [C-006].

**Assessment.** Gap for large-a trends: a is mixed with R0/d and φ0. The paper flags this for regime III. The conclusion's "preliminary observations" of a static zone in regime III with decreasing θ2 show no data and were not evaluated. φ0 = 0.65 for poured, untapped beads is at or above the usual random close packing of equal spheres (about 0.64, recalled, unverified), so φ0 deserves an uncertainty.

**Claims affected.** B-01, C-02, F-08.

**What would close it.** Overlapping a at two or more R0.

## Topic 7: Field comparison

**What the paper does.** Takes seven events with centre-of-mass data from one compilation (Table 3), assumes density and Hmax/2.

**What standard practice requires.** Dimensionless comparison, as in [C-007].

**Assessment.** Gap: Fig. 10b's axes share the mass; the ratio differs by a factor of about 4 from the laboratory. Assumptions are stated openly.

**Claims affected.** G-01, G-03, G-04.

**What would close it.** Plot the ratio against size for field and laboratory.

## Topic 8: Data and code availability

**What the paper does.** States data and movies are supplementary (p. 27); MATLAB routine not offered.

**What standard practice requires.** Accessible data and reproducible analysis (card C-AVAILABILITY).

**Assessment.** Gap for this version: nothing is attached on arXiv; no threshold or fit-window values.

**Claims affected.** All measured claims, for checking.

**What would close it.** Deposit data and code in a repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs (not obtainable for v1) | Topic 8 |
| P-2 | Analysis code or detail | not enough detail to tell | Topic 8 |
| P-3 | Values agree across sections | departs | D-03, A-04 |
| P-4 | Derived numbers recompute | departs | D-04, D-06, E-02, G-03 |
| P-5 | Figures match text | departs | F-03, E-02, F-04 |
| P-6 | Contrasting comparison | departs (one bead, one base) | Topic 2; C-02 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 5 |
| P-8 | Alternatives tested | departs | C-03, F-06, G-04 |
| P-9 | Independent evidence | departs | C-02, D-01 |
| P-10 | Conclusions match results | departs in part | F-06, G-04 |
| P-11 | Values beyond limits | departs | F-07, F-08 |
| P-12 | Processing parameters given | departs | Topic 2 |
| P-13 | Raw beside processed | complies in part | Fig. 2b, Fig. 4 |
| P-14 | Robust to processing | not enough detail to tell | C-01 |
| P-15 | Run and repeat numbers | departs | Topic 5 |
| P-16 | Effect sizes with uncertainty | complies in part | Topic 5 |
| P-17 | Exclusions disclosed | complies (regime III and field subset stated) | B-01, G-03 |
| P-18 | Scatter fits error bars | departs for flowing-grain μeff | F-07 |
| P-19 | Uncertainty origin stated | departs | Topic 5 |
| P-20 | Uncertainty propagated | not enough detail to tell | Topic 3 |
| P-21 | Scale and perspective | complies in part (resolution and camera distance given) | §2 |
| P-22 | Wall view representative | departs | Topic 1 |
| P-23 | Finite size separated | departs | Topic 6 |
| P-24 | Boundary from the map | departs | Topic 2 |
| P-25 | Compared with earlier values | departs in part | C-04, B-02 |
| P-26 | Field comparison meaningful | departs | Topic 7 |

## Effect on verdicts

No verdict changed.
