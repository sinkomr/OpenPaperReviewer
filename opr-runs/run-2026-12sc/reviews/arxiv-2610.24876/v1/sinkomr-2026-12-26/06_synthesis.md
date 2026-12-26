# Review of "Scaling laws for contamination traversal times during vacuum breaks in superconducting accelerators"

| | |
|---|---|
| Paper | arXiv:2610.24876v1 |
| Notices on the paper | none found (arXiv listing) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper builds a 2D axisymmetric condensing-flow model of a vacuum break, fits one exponent on a uniform LHe-cooled tube, compares it with a tube containing one cylindrical cell, and then simulates a nine-cell TESLA cavity. The simulations show a cell-by-cell front and a traversal time close to t = (5.4 ms) L_A^-1.19, and that law does describe the six simulated points. The main weakness is how far this carries: the measurements test only arrival times in a narrower, single-cell tube on a slower time scale, no run varies the model or threshold choices behind the law, and the stated copper wall thickness conflicts with the apparatus descriptions. The figure comparing tube-cell measurement and simulation also does not say consistently which series is which.

**In plain language.** The authors ask how fast gas leaking into a very cold accelerator cavity would reach the far end. Their computer model gives tens of milliseconds and a simple rule for how the time shrinks with a bigger leak. The rule fits their own simulations well, but no experiment has tested it in a multicell cavity or on such short time scales. The idea of hearing a leak through sound from a shock wave has not been calculated or measured here.

## 2. What the paper establishes

- With one fitted exponent, the model follows the measured uniform-tube arrival curve to about 0.1 s (B-01).
- A tube with one cell shows the downstream sensor crossing 4.7 K before the side-wall sensor, in both plotted series, a sign of non-one-dimensional filling (B-03, B-04). The group reported this ordering in a 2024 review [C-007].
- In the simulations: a jet and recirculation pattern, deposition weighted to downstream walls, a stepwise front, and a Mach disk that stays at the first iris over a tenfold range of breach size (C-02, C-03, D-02, E-02, E-03).
- The printed power law reproduces the six simulated traversal times to within -4 to +9 percent, with linear-scale R² = 0.999 on recomputation (D-04).
- The wall and frost energy balances are algebraically consistent (A-06), and the second validation step reuses h without retuning (B-06, in part). The front and shock extraction rules are stated clearly.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The validation does not cover the regime of the predictions, so the protection-time guidance is untested (A-02, D-07)

Only wall-temperature arrival times are compared, in a 25.4 mm tube with one cell that passes 18.3 g/s at 100 kPa [C-003], over about 0.5 s at the cell. The nine-cell runs have a 70 mm bore, about 44-442 g/s and last 12-193 ms, with shocks and frost that no measurement probes. Mass flow per bore area does overlap; the untested step is in geometry, total flow and time scale. The guidance is for one cavity, one breach position and one stagnation state. A larger or multicell experiment with a pressure observable would resolve this.

#### I-2: The copper wall thickness conflicts with the apparatus descriptions (A-07)

The Methods give 2.5 mm for the experimental copper tubes. The papers describing this apparatus give 2.8 cm outer and 25.4 mm inner diameter, a 1.25 mm wall [C-002, C-004], and the 2024 review gives 1.25 mm for the cavity too [C-007]. If 2.5 mm entered Eq. (8), wall heat capacity is doubled and h = 1.3 was fitted with that error. If it is only a misprint, the finding reduces to a correction. The diameter used in the model would settle it.

#### I-3: The cause of the stepwise front is not isolated (D-03)

Fig. 4a shows that condensation removes much of the inflow, and the smooth uniform-tube curve points to geometry for the steps. But no run without condensation, and no comparison geometry, separates cryopumping from the filling of alternating wide and narrow volumes.

#### I-4: "Little mass" does not show that particle contamination follows the bulk front (D-01)

The inset of Fig. 4b shows the threshold front past the last iris near 1.2 ms for the largest breach, then retreating; t_trav is 12 ms. The exclusion rule is unstated, no particle transport is computed, and the title and guidance are about contamination.

#### I-5: Robustness of the scaling law is not tested (D-05)

Six runs over one decade, with no variation of h, frost density, mesh, front threshold or P0. The fixed 0.001 kg/s threshold is about 2.3 percent of the inflow in the smallest breach and 0.23 percent in the largest. The narrower statement that stands: for this model and settings, t_trav varies roughly as L_A^-1.2.

#### I-6: Disk tracking of the front is stated more strongly than shown (E-04)

The linear trends of Fig. 5e,f exist, but only for front positions of 0.8-1.5 m. The disk moves 1.6 cm, in steps of about 0.14 cm, while the front moves 0.66 m; the collapse shows a systematic L_A dependence, and at a fixed disk position the front spans nearly two cells. Residuals on a refined mesh would show what front position can be read back. The confinement of the disk at the first iris is supported (E-03).

## 4. Minor and cosmetic points

- B-05: Fig. 2d is labelled inconsistently. The legend pairs blue with squares and red with circles; the plot has blue circles and red squares. The "Simulated" traces of Fig. 2c cross threshold within 2 ms of the blue series, which the legend colour calls "Exp". Either the legend colours are swapped or panel c is not the simulation. Both series keep the S4, S6, S5 order and agree to about 30 ms, so the comparison survives a correction.

![Fig. 2c and 2d of the paper](figures/fig2cd.png)

*Compare the legend of panel d with the plotted markers, and the threshold crossings in panel c with the blue points. From Fig. 2 of Qi et al., arXiv:2610.24876v1; cropped from the page render.*

- C-04: the frost density is not stated. Integrating Fig. 3c over the TESLA wall gives 11.0 cm³ at 40 ms against at most 7.1 g of inflow (Fig. 4a), so the density must be at most about 0.65 g/cm³. The model equations tie the deposit to the gas sink (p. 2), so a porous frost of that density would explain it; state the value and a mass balance.
- D-07: S_tube in the scaling law is written with D_i, defined as 25.4 mm for the test tube; the nine-cell inflow implies a 70 mm bore. The paper should state it.
- F-01: no acoustic or localization calculation supports the sensing suggestion; the paper defers it to future work.
- E-05: a time correlation is called a direct coupling.
- E-01: shocks "near the advancing gas front" are illustrated at 50 and 70 ms, after the front has left (36 ms).
- C-05: integrated mass flow is not lowered by a small cross-section; Eq. (1) forbids that explanation, and the minima need another one.
- B-02: the uniform-tube step is a calibration of h; the condensation closure differs from the group's earlier one without comment.
- B-06: the transport responsible for the inversion is not displayed for the tube-cell.
- D-06: the mass needed to reach the exit falls from about 8.5 to 5.4 g across the sweep; the cause of the exponent's departure from -1 is not tested.
- A-08: grid convergence rests on an unsupplied figure.
- C-01: "approximately 40 ms" against about 36 ms.
- F-04: outlook statement too general to test.
- The 2024 review with the same cavity experiment [C-007] is not cited.

## 6. References

The geometry matches the TESLA design paper (ref. 2). The apparatus papers (refs. 17, 25, 32) were read and support the uses made of them, except that their wall thickness differs from the value in the Methods. The He I / He II statement holds approximately (refs. 17, 24, 25). Ref. 26 supports the 1D-model statement. Refs. 16 and 35 could not be read. Ref. 36 and most background references were not opened.

## 7. Methods

Stated definitions for the front and Mach disk, consistent energy balances, and an unchanged h in the second test are sound. Gaps: no repeats or uncertainties; calibration and validation only partly separated; no convergence shown for the claimed quantities; unstated frost density, initial pressure, inlet geometry and beam-tube bore; data, code and supplement not supplied.

## 8. What would settle the open questions

Smallest set first (there are no Critical findings; these resolve the largest Major ones):

1. State the copper outer diameter used; rerun the validation if the wall was 2.5 mm.
2. Repeat the power-law sweep for other front thresholds, the fine mesh and another h.
3. Run the nine-cell case without wall condensation.
4. A larger or multicell experiment with pressure sensors.
5. A particle or tracer estimate for the precursor, and an acoustic calculation before claiming detection.
6. Correct Fig. 2d, overlay measured traces on Fig. 2c, and state the frost density and beam-tube bore.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: experimentally validated framework | established in part |
| D-02: staircase-like front | established (in simulation) |
| D-03: retardation by impingement, recirculation, cryopumping | established in part |
| D-04: fitted power law | established (for the six runs) |
| D-05: robust scaling over a broad range | established in part |
| D-07: quantitative guidance for protection | established in part |
| E-03: geometry-confined Mach disk | established (in simulation) |
| E-04: disk tracks the front | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | A cavity-resolved framework was lacking | 1 | Supported | none | Medium |
| A-02 | Develop and experimentally validate the framework | 2 | Partially Supported | Major | High |
| A-03 | Gas slows strongly in cold beamlines | 1 | Supported | none | Medium |
| A-04 | 1D models reproduce uniform-tube data | 1 | Supported | none | High |
| A-05 | He I and He II give similar propagation | 1 | Supported | none | Medium |
| A-06 | Generalized wall energy balance | 1 | Supported | none | High |
| A-07 | Experimental tube wall thickness | 1 | Contradicted | Major | Medium |
| A-08 | Grid convergence | 1 | Cannot Evaluate | Minor | High |
| B-01 | Uniform-tube agreement | 1 | Supported | none | Medium |
| B-02 | Stage one as validation with fitted h | 2 | Partially Supported | Minor | High |
| B-03 | Arrival inversion measured | 1 | Supported | none | Medium |
| B-04 | Inversion shows central penetration | 2 | Supported | none | Medium |
| B-05 | Tube-cell arrival times match | 2 | Partially Supported | Minor | High |
| B-06 | Model captures the coupled transport without tuning | 2 | Partially Supported | Minor | Medium |
| C-01 | Traversal in about 40 ms | 1 | Partially Supported | Cosmetic | High |
| C-02 | Repeated jet, impingement, separation sequence | 1 | Supported | none | Medium |
| C-03 | Deposition concentrated on the downstream wall | 1 | Supported | none | High |
| C-04 | Frost reaches about 20 micrometres by 40 ms | 2 | Cannot Evaluate | Minor | Medium |
| C-05 | Why integrated mass flow dips at irises | 1 | Contradicted | Minor | High |
| D-01 | Precursor is unimportant to contamination | 2 | Partially Supported | Major | Medium |
| D-02 | Staircase-like front | 2 | Supported | none | Medium |
| D-03 | Cause of the retardation | 2 | Partially Supported | Major | High |
| D-04 | Power-law fit | 2 | Supported | none | High |
| D-05 | Robust scaling over a broad range | 2 | Partially Supported | Major | High |
| D-06 | Physical argument for the exponent | 1 | Partially Supported | Minor | Medium |
| D-07 | Quantitative guidance for protection systems | 2 | Partially Supported | Major | High |
| E-01 | Transient shocks follow the front | 1 | Partially Supported | Minor | High |
| E-02 | A Mach disk forms near the first iris | 2 | Supported | none | Medium |
| E-03 | Geometry-confined Mach disk | 2 | Supported | none | Medium |
| E-04 | Disk position and size track the front | 2 | Partially Supported | Major | High |
| E-05 | Direct coupling to global state | 2 | Unsupported | Minor | Medium |
| F-01 | Acoustic detection and localization | 2 | Unsupported | Minor | High |
| F-02 | Thermometers alone are inadequate | 1 | Supported | none | High |
| F-03 | Elastic waves are much faster than the front | 1 | Supported | none | Medium |
| F-04 | New generation of diagnostics | 1 | Unsupported | Cosmetic | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Aune et al. 2000 (TESLA) | full_text | confirmed |
| C-002 | Garceau et al. part III (2021) | full_text | confirmed |
| C-003 | Garceau et al. mass flow (2020) | full_text | confirmed |
| C-004 | Garceau et al. design (2019) | full_text | confirmed |
| C-005 | Garceau et al. part I (2019) | full_text | confirmed |
| C-006 | Bao et al. freeze range (2024) | full_text | confirmed |
| C-007 | Qi and Guo 2024 review | full_text | confirmed |
| C-009 | Oberkampf and Trucano 2002 | full_text | confirmed |
| C-010 | Bao et al. part II (2020) | metadata | unverified |
| C-011 | Gounko 2017 | metadata | unverified |
| C-012 | della Ventura et al. 2025 | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Table S1, Figs. S1-S4 and Videos 1-2 were not available.
- Refs. 16, 35 and 36 were not read; refs. 2, 17 and 26 were read as preprints, and refs. 24, 25 and 32 as repository copies. The erratum of ref. 17 was not opened.
- Plot values were digitized from page renders; the frost-mass estimate assumes mid-cell geometry for all nine cells and takes the inflow from Fig. 4a.
- The bulk density of solid nitrogen is recollection and no verdict rests on it.
- The 70 mm bore used for the mass-flow range is taken from the iris radius of Fig. 3 and checked against the inflow in Fig. 4a; the text does not state it as the beam-pipe bore.
- Phase 7 (fresh context) read the plots again for the Fig. 2 crossings, the frost volume, the fit and the Mach-disk ranges.
- No simulation was rerun.
