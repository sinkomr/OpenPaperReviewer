# Methods deep-dive

## Topic 1: Bending-strain application
**What the paper does.** Bends a 25 µm polyimide substrate on convex/concave moulds, 0-0.25%; also deposits on pre-bent substrates and flattens (p.2).
**What standard practice requires.** Radius, total thickness and ε = t/2R stated; which method gave which data; stress from a stated modulus [C-001].
**Assessment.** Gap: no radii, no modulus, mixed methods not mapped to data. Sound: both signs and both field geometries are measured.
**Claims affected.** B-02, C-01, C-05.
**What would close it.** A table of radius, method and film for every data point.

## Topic 2: MOKE loops and anisotropy
**What the paper does.** Loops at 0 and ±0.25%, remanence vs strain, coercivity angular maps at ±0.12%.
**What standard practice requires.** Loops to saturation, repeats, uncertainties.
**Assessment.** Sound for the qualitative easy-axis exchange. Gap: hard-axis loops unsaturated at 30 mT, no repeats, θ/θ+180° differences up to about 2.5 mT in Fig. 3b.
**Claims affected.** B-01, B-03, B-06.
**What would close it.** Higher fields and repeated loops.

## Topic 3: Saturation magnetization on bent films
**What the paper does.** Ms from "measured M-H hysteresis data" (Fig. 4a).
**What standard practice requires.** Raw loops, volume, substrate subtraction, geometry, uncertainty.
**Assessment.** Gap, decisive: none given; 14-22% changes and a high absolute value [C-001].
**Claims affected.** C-01, C-02, D-08, D-11, F-01.
**What would close it.** Repeated SQUID on one film in each strain state with a strain-free return.

## Topic 4: Ku and λ analysis
**What the paper does.** Ku from hard-axis saturation field; λ from Ku vs stress (Figs. 4b, 4c).
**What standard practice requires.** Formula, field geometry, stress units and modulus, uncertainty [C-001].
**Assessment.** Gap: Ku scale incompatible with in-plane loops; slope sign contradicts λ sign; stress unit missing.
**Claims affected.** C-03, C-05, C-06.
**What would close it.** Recompute from in-plane loops with all inputs.

## Topic 5: DFT+U modelling
**What the paper does.** Ordered L21 and Al2CoFe cells, fixed U, 1-5% strain.
**What standard practice requires.** Disorder models or justification, initialisation and solution continuity checks [C-010], experimental-range strains, U tests.
**Assessment.** Gap: Table I and Fig. 5b disagree at 0%; model Ms well below experiment; Ref. [36] is PBEsol [C-011]. Sound: k-mesh, cutoff, convergence and U values are stated.
**Claims affected.** D-01, D-03, D-06, D-07, D-08.
**What would close it.** Disordered supercells, several initial moments, small strains, all site moments.

## Topic 6: Characterization and availability
**What the paper does.** SEM, AFM, EDXS, structure in SM.
**What standard practice requires.** Data supplied or deposited.
**Assessment.** Gap: the supplement was not available with v1 and no data statement is given.
**Claims affected.** A-01 to A-04, B-07, D-02, D-09, D-10.
**What would close it.** Post the supplement and data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability stated | departs | Topic 6 |
| P-2 | analysis repeatable | departs | Topic 4 |
| P-3 | uncertainties stated | departs | Topic 3 |
| P-4 | uncertainty propagation | departs | Topic 4 |
| P-5 | calibration described | not enough detail to tell | Topics 1, 3 |
| P-6 | controls present | departs | claims B-02, F-01 |
| P-7 | expectation bias protection | not applicable | dropped |
| P-8 | alternatives tested | departs | claim D-11 |
| P-9 | tier-3 evidence strength | departs | claims C-01, D-08 |
| P-10 | independent lines of evidence | departs | claim C-01 |
| P-11 | conclusions match results | departs | claims B-02, F-01 |
| P-12 | values beyond limits | not enough detail to tell | claim C-01 |
| P-13 | consistent values everywhere | departs | claim D-07 |
| P-14 | derived numbers recomputable | departs | claims C-03, C-05 |
| P-15 | figures match text | departs | claim B-03 |
| P-16 | separate measurements differ | complies | claim B-04 |
| P-17 | processing described | departs | Topic 3 |
| P-18 | unprocessed data available | departs | Topic 6 |
| P-19 | robust to processing | not enough detail to tell | Topic 3 |
| P-20 | sample size stated | departs | Topic 1 |
| P-21 | effect sizes with uncertainty | departs | Topic 3 |
| P-22 | analysis choices disclosed | not enough detail to tell | Topic 2 |
| P-23 | scatter fits measurement | not enough detail to tell | claim B-06 |
| P-24 | magnetoelastic analysis consistent | departs | claim C-05 |
| P-25 | Ku from in-plane field | departs | claim C-03 |
| P-26 | bent-film Ms supported | departs | Topic 3 |
| P-27 | DFT+U solutions checked | not enough detail to tell | Topic 5 |

## Effect on verdicts

No verdict changed.
