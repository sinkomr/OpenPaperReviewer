
# Methods deep-dive

## Topic 1: film matching between techniques

**What the paper does.** Calorimetry on samples 1-8, loss on samples 9-19 (Tables SM1, SM2); says both are measured "on the same materials" (p. 11).

**What standard practice requires.** A stated matching rule and its uncertainty; ref. [49] [C-001] says its films were grown separately and compares them against density.

**Assessment.** Gap. No pairing, interpolation or v_t substitution is stated; the tabulated gamma_t is reproduced only to within about 7-25%, depending on the pairing.

**Claims affected.** D-01, D-02, D-04, E-13.

**What would close it.** A pairing table, or co-deposited films.

## Topic 2: nanocalorimetry and fitting

**What the paper does.** Relaxation calorimetry, 2% absolute accuracy quoted for 30 nm films; fits over 2-10 K; c_D from density and velocities.

**What standard practice requires.** Fit range, covariance and comparison of models with data [C-001 shows C/T against T^2 with fits].

**Assessment.** Sound measurement with very large signals in the low-density films; gaps in the fit reporting (c5 both included and excluded; errors on c5 large; figure error bar of sample 8 much larger than the tabulated 10%).

The oxygen content stated on p. 7 (below 0.1 at.%) differs from that reported for the shared films in [C-001] (about 4-5 at.% at 45 C, up to 1 at.% higher up).

**Claims affected.** B-03, B-04.

**What would close it.** Fit plots and covariances.

## Topic 3: internal friction and sound velocity

**What the paper does.** Double-paddle oscillators at 5.5 kHz, 0.3-100 K; beta from 2-20 K fits.

**What standard practice requires.** A visible plateau where Q0^-1 is read off [C-006].

**Assessment.** Sound: clear plateaus and well-resolved slopes. The two 425 C films have a peak instead of a plateau; the averaging window is not given here.

**Claims affected.** C-01, C-03, C-04, E-12.

**What would close it.** State the averaging window.

## Topic 4: combined STM analysis

**What the paper does.** Solves Eq. 6 iteratively at 2 K for gamma; gets P from Eq. 4.

**What standard practice requires.** One consistent coupling and velocity; propagated uncertainty.

**Assessment.** Gap. Fig. 4c uses the averaged gamma with v_t; text calls the averaged gamma transverse; sample 8 error of +-362 meV is not traceable to the tabulated 10% on c1.

**Claims affected.** D-02, D-03, D-04, D-06, E-10.

**What would close it.** Script or worked example for one film.

## Topic 5: atomistic simulation

**What the paper does.** One 1,000-atom Tersoff cell at 4.98e22 cm^-3; 1,989 double wells without cuts.

**What standard practice requires.** Structure matched to the measured films and selection of the thermally active subset [C-001].

**Assessment.** Gap. Density matches none of the films; selection, strain protocol, relaxation and size dependence are not described.

**Claims affected.** E-01, E-02, E-03.

**What would close it.** Void-containing cells, asymmetry and barrier selection, second potential.

## Topic 6: forward test of the distributed-coupling model

**What the paper does.** Argues qualitatively; Fig. 6 is schematic.

**What standard practice requires.** Predict the observables from the model and compare [C-003 does this for universality].

**Assessment.** Gap. Under Eqs. 2 and 4 with independent gamma, the inferred gamma is close to the rms of the distribution, which contradicts using breadth to explain low values.

**Claims affected.** E-03, E-04, E-05, E-06, E-14, E-16.

**What would close it.** A stated distribution per film, propagated to n0 and Q0^-1.

## Topic 7: availability

**What the paper does.** Tabulates fitted values; no data or code statement.

**What standard practice requires.** Archived raw curves and analysis code.

**Assessment.** Gap (modest): Tables SM1 and SM2 allow partial recomputation; curves and simulation inputs are not provided.

**Claims affected.** none.

**What would close it.** A repository with curves, the pairing and the simulation cell.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 7 |
| P-2 | propagated uncertainties | departs | Topic 4; D-02 |
| P-3 | calibrations described | not enough detail to tell | Topics 2, 3 |
| P-4 | null control present | complies | dense films give little signal; Fig. 4a |
| P-5 | alternatives tested | departs | E-13, E-14, E-15 |
| P-6 | processing steps described | departs | Topic 1; B-03 |
| P-7 | robustness to fit choices | departs | E-10, B-05 |
| P-8 | evidence proportionate | departs | E-14, E-16 |
| P-9 | conclusions match results | departs | E-12, E-03 |
| P-10 | consistent samples and values | departs | C-02, B-06 |
| P-11 | numbers recomputable | departs | D-03, D-04, E-08 |
| P-12 | figures show the statement | complies | B-01, B-02, C-01; exception D-05 |
| P-13 | sample numbers | departs | D-05 |
| P-14 | matched films | departs | Topic 1 |
| P-15 | STM averaging consistency | departs | Topic 6 |
| P-16 | plateau present | complies | Topic 3 |
| P-17 | simulation matches films | departs | Topic 5 |
| P-18 | prior work compared | departs | E-13 |

## Effect on verdicts

No verdict changed.
