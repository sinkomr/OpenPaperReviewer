# Phase 5: Methods deep-dive

## Topic 1: Simultaneous transport and reflectivity measurement

**What the paper does.** Four-probe van der Pauw resistance with two lock-ins at ~9 Hz, 100 MOhm-input preamplifier, current from the drop across 5.2 kOhm; reflectivity of a modulated 521 nm LED with reference photodiode, two more lock-ins (End Matter, Fig. EM1). Cryostat with ±10 mK control and linear ramps to 20 K/min [96].

**What standard practice requires.** Stated excitation and evidence that the result does not depend on it (self-heating near an MIT matters, cf. electrothermal effects in VO2 [5], [56], not opened); contact geometry and conversion to sheet conductance; for two probes compared point by point during a ramp, matched filter time constants and a check that both see the same temperature.

**Assessment.** Gap. The setup is sensible and the data are clean. Missing: excitation amplitude, lock-in time constants and filter orders, contact layout, optical spot size and position, and any estimate of the temperature difference between the optical spot, the contacted area and the thermometer during ramps. Because the whole analysis eliminates temperature between two channels, a relative lag between them maps directly onto the sigma~(p) loop.

**Claims affected.** A-02, A-03, B-02, B-03, D-01, D-02, D-05.

**What would close it.** State the missing parameters; measure both channels in step-and-hold mode at several temperatures on each branch and overlay on the swept data; put the optical spot in the van der Pauw area or measure reflectivity over the whole film.

## Topic 2: Converting reflectivity to metallic fraction

**What the paper does.** Linear scaling of reflectivity between its values at the ends of the loop, "where p is presumed to be 0 and 1" (p. 2), citing [17], [18], [54]-[56].

**What standard practice requires.** A calibrated or modelled relation between reflectance and area fraction for the film stack; Rozen et al. used an effective-medium model to link optics and coverage and found an offset between optical and electrical switching temperatures [C-012].

**Assessment.** Gap. The mapping is the foundation of every sigma~(p) curve and of the p <-> 1 - p comparison; its linearity is assumed.

**Claims affected.** A-03, D-01, D-02, D-05, E-03.

**What would close it.** Imaging-based area fraction on the same region (or an optical model of a 40 nm VO2/sapphire stack with sub-wavelength domains) against scaled reflectivity.

## Topic 3: Analysis chain from curves to duality, thresholds and collapse

**What the paper does.** Defines h from the end points (assumed T-independent), pc by sigma~(pc) = sqrt(h), fits GEM with pc2 = 1 - pc1 and global t = 2.25, and collapses with fixed t = s = 1.3 (pp. 2-3, Figs. 1-3).

**What standard practice requires.** That each test is independent of the assumptions built into the quantities it tests; uncertainties on derived quantities (C-UNCERTAINTY); for scaling, a range of the scaling field and fitted exponents with sensitivity [C-004], [C-005].

**Assessment.** Gap. The steps are not independent of one another: (i) a GEM pair with pc2 = 1 - pc1 is exactly dual (reviewer algebra and numerics), so the GEM fits embed Eq. 2; (ii) the sqrt(h) threshold definition plus Eq. 2 imply pc1 + pc2 = 1 algebraically; (iii) the collapse forces every curve through (0, 1) and, at a single h, cannot distinguish percolation exponents (GEM curves with t = 2.25 collapse within ~4% under the same procedure). The three results the paper presents as convergent evidence reduce to one empirical observation, Eq. 2. That observation itself is sound as plotted. No uncertainties are given anywhere.

**Claims affected.** C-04, D-05, E-03, E-04.

**What would close it.** Treat Eq. 2 as the single empirical result; quantify its deviation with uncertainties; obtain thresholds and exponents from independent quantities or by varying h.

## Topic 4: Ordinary alternatives to the duality interpretation

**What the paper does.** Interprets Eq. 2 as heating and cooling proceeding through statistically phase-interchanged microstructures (p. 3).

**What standard practice requires.** Each ordinary alternative tested by a measurement (C-CONTROLS 3). The Keller-Dykhne-Mendelson relation holds for a medium and its exact phase-inverse in 2D with fixed phase conductivities [C-002]; the converse is not part of the theorem.

**Assessment.** Gap. A near self-dual quasistatic curve plus a symmetric, rate-proportional displacement of the two branches reproduces Eq. 2 and pc1 + pc2 = 1 exactly for any displacement. The data look like this (loops closing toward a near self-dual curve as rate falls). A symmetric probe lag would produce such a displacement. The paper does not test this, and has no direct microstructural measurement. The temperature dependence of sigma_I between branches (different T at the same p) is not estimated.

**Claims affected.** B-03, D-02, D-05, G-01.

**What would close it.** Step-and-hold data (Topic 1); spatially resolved imaging at p and 1 - p on opposite branches; an estimate of the error in Eq. 2 from T-dependent sigma_I.

## Topic 5: Samples and replication

**What the paper does.** One ~40 nm PLD film for all main data; one ~100 nm film at one rate for the "absence of duality" (SM I, SM IV). XRD symmetric scan, rocking curve, AFM.

**What standard practice requires.** Thickness measured on the films; more than one film per condition; for a thickness argument, a series under the same growth conditions (T-REPRODUCIBILITY 1-3; T-THIN-FILM-GROWTH 2).

**Assessment.** Gap. Growth is well described; characterization is adequate for "a VO2 film" but not for an epitaxy claim or for the 2D-vs-3D argument. A single film carries every headline claim.

**Claims affected.** A-01, D-02, D-06, G-01.

**What would close it.** Repeat on a second ~40 nm film and on a thickness series with measured thickness (XRR) and domain size.

## Topic 6: Resistor-network simulations

**What the paper does.** Square bond networks with four-corner, two-orientation van der Pauw-like readout, validated against Kirkpatrick [86] (Fig. S5); Bernoulli comparison (Fig. 4a); trial-and-error correlated matching (Figs. 4b, S6); cluster counts (Figs. 4c, S8); systematic correlated model (Fig. EM2); finite-size check for Bernoulli networks (Fig. S7).

**What standard practice requires.** Validation (done), tests of an inverse procedure on known synthetic data, predictions not used in selection, finite-size checks for the model actually used, code availability (T-MONTE-CARLO-INFERENCE 1, 2, 5, 8; C-AVAILABILITY 2).

**Assessment.** Sound for the solver and the Bernoulli comparison; gap for the inverse simulations, which match by construction, are not tested on synthetic data, have no finite-size check, and produce cluster statistics constrained by duality-obeying targets. Code availability is not stated.

**Claims affected.** F-03, F-04, F-06.

**What would close it.** Release code; test the trial-and-error scheme on synthetic correlated configurations; repeat at larger N.

## Topic 7: Availability

**What the paper does.** Data on Zenodo (doi:10.5281/zenodo.24921672). The DOI resolves (doi.org redirect) but zenodo.org was not reachable from this session, so the contents were not inspected. No code statement.

**Assessment.** Sound for data as stated (contents not checked); gap for code.

**Claims affected.** none directly.

**What would close it.** A code repository for the simulations and the analysis chain (reflectivity scaling, h, pc, collapse).

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available with identifier | complies | Topic 7 |
| P-2 | Simulation code available | departs | Topic 6, 7 |
| P-3 | One value per quantity | complies | h, t, sizes consistent; run counts vary by figure but are labelled |
| P-4 | Derived numbers recomputable | complies | E-03 (window 0.05 recomputed), D-01 |
| P-5 | Figures show what text says | complies | D-01, D-04, E-02 |
| P-6 | Separate panels, separate data | complies | Figs. 1, 2, S6 differ as expected |
| P-7 | Control where effect absent | departs | D-06, G-01 (one confounded control) |
| P-8 | Analysis fixed in advance | not enough detail to tell | Topic 3 |
| P-9 | Alternatives tested by measurement | departs | B-03, D-02; Topic 4 |
| P-10 | Tier-3 evidence strength | departs | D-02, D-05, E-03, E-04 |
| P-11 | Independent lines of evidence | departs | D-02; Topic 3 |
| P-12 | Conclusions match results | departs | E-04, G-01, G-02 |
| P-13 | Values beyond limits | complies | t = 2.25, 0.78 used as empirical, stated so |
| P-14 | Processing steps described | departs | Topic 2, 3 (anchors, h, conversion partly) |
| P-15 | Raw data shown | departs | B-02 (raw for 3 of 7 rates) |
| P-16 | Robust to processing choices | not enough detail to tell | Topic 3 |
| P-17 | Independent samples stated | departs | Topic 5 |
| P-18 | Effect sizes with uncertainty | departs | D-01 |
| P-19 | Selection choices disclosed | not enough detail to tell | note [71]; Topic 1 |
| P-20 | Scatter fits measurement | complies | Figs. 1-2 smooth, consistent with lock-in data |
| P-21 | Uncertainties stated | departs | Topic 3 |
| P-22 | Calibration described | departs | A-03; Topic 2 |
| P-23 | Scaling procedure and sensitivity | departs | E-03 |
| P-24 | Hysteresis belongs to sample | departs | B-03; Topic 1 |
| P-25 | Transition width origin | not enough detail to tell | B-01 |
| P-26 | Transition vs crossover | departs | E-03 (finite h, no singularity) |
| P-27 | Contacts and configuration | not enough detail to tell | A-02 |
| P-28 | Conversion to conductivity | not enough detail to tell | Topic 1 |
| P-29 | Current uniformity, contact pairs | not enough detail to tell | D-02 (isotropy) |
| P-30 | Excitation level, heating | not enough detail to tell | Topic 1 |
| P-31 | Reflectance scale | departs | A-03; Topic 2 |
| P-32 | Growth conditions | complies | A-01 |
| P-33 | Thickness determination | departs | A-01, G-01 |
| P-34 | Stoichiometry | not enough detail to tell | A-01 |
| P-35 | Strain state | not enough detail to tell | A-01, G-01 |
| P-36 | Signal from film | complies | sapphire is insulating; transition is VO2's |
| P-37 | XRD phase identification | departs | A-01 (symmetric scan only) |
| P-38 | Model choice justified | complies | C-01 (stated empirical) |
| P-39 | Parameter correlations | not enough detail to tell | C-02 |
| P-40 | Weighting | not enough detail to tell | C-01 |
| P-41 | Residuals | departs | C-01 |
| P-42 | Model comparison | departs | C-03 |
| P-43 | Fixed/tied parameters | departs | C-04, D-05 (tied pc2 = 1 - pc1 then used as evidence) |
| P-44 | Fit uncertainties | departs | C-01 |
| P-45 | Simulation validated | complies | F-07 |
| P-46 | Inverse procedure tested | departs | F-03 |
| P-47 | Simulated sample sizes | departs | F-06 |
| P-48 | Random numbers | not enough detail to tell | Topic 6 |
| P-49 | Unfitted features compared | departs | F-04 (cluster counts constrained) |
| P-50 | Thermal history | not enough detail to tell | B-03, note [71] |
| P-51 | Rate dependence of hysteresis | complies | B-02 (shown), interpretation open in B-03 |
| P-52 | Atmosphere | not enough detail to tell | End Matter |
| P-53 | Grounding | not enough detail to tell | Topic 1 |
| P-54 | Pickup at reference | not enough detail to tell | Topic 1 |
| P-55 | Input impedance adequate | complies | 100 MOhm vs <~1e5 Ohm sample |
| P-56 | Noise floor | complies | Fig. 1(a) clean at insulating end |
| P-57 | Lock-in output plotted | not enough detail to tell | Topic 1 |
| P-58 | Time constant vs ramp | not enough detail to tell | B-03, Topic 1 |
| P-59 | Gain calibration | not enough detail to tell | normalized data reduce its impact |
| P-60 | Number of samples | departs | Topic 5 |
| P-61 | Independent preparations | not enough detail to tell | D-06 |
| P-62 | Variation tied to properties | departs | G-01 (h differs) |
| P-63 | Ageing and cycling | not enough detail to tell | note [71] |
| P-64 | Comparison with other labs | complies | F-08 (C-010) |
| A-1 | Duality preconditions | departs | D-02; Topic 4 |
| A-2 | Finite-h collapse test | departs | E-03; Topic 3 |

## Effect on verdicts

No verdict changed.
