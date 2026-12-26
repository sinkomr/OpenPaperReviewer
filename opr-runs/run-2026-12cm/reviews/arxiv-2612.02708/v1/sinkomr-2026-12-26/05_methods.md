# Phase 5: Methods deep-dive

## Topic 1: Sample geometry and preparation

**What the paper does.** Epoxy replica wells, DMOAP immersion, spin-coated 5CB (p. 7).

**What standard practice requires.** One set of measured dimensions, consistent with the figures.

**Assessment.** Gap: three sizes (25 × 50, 50 × 100, scale-bar values) and no filling height or meniscus information, which affects depth and top-interface shape. The SEM image is a sound geometry check in principle.

**Claims affected.** A-01, A-04, D-04.

**What would close it.** Measured well dimensions and LC fill depth.

## Topic 2: Anchoring calibration

**What the paper does.** Conoscopy of glass/epoxy hybrid cells (p. 7).

**What standard practice requires.** Images, model, and the same surface treatment [C-001].

**Assessment.** Gap: no images or model; the treatment is named only in the Methods C heading. Checking the true wall anchoring instead of assuming DMOAP is homeotropic is a sound idea.

**Claims affected.** A-03, C-07, E-01.

**What would close it.** Data and analysis for the treated epoxy.

## Topic 3: Polarized microscopy and defect tracking

**What the paper does.** Images at two polarizer angles, video of line motion.

**What standard practice requires.** Rotation series, depth-sensitive imaging for 3D lines [C-001 for orthoscopic and conoscopic practice].

**Assessment.** Showing both angles with paired simulation is sound. Gaps: no frame rate, tracking or sign method, temperature, quench protocol or image-processing statement.

**Claims affected.** B-03, C-02, D-03, D-11, D-04.

**What would close it.** Methods detail and raw videos.

## Topic 4: Simulation

**What the paper does.** Hybrid lattice Boltzmann with Table I parameters.

**What standard practice requires.** Physical units, matched aspect ratio, initial conditions, time step count (reviewer judgement).

**Assessment.** Equations and parameters are listed, which is sound. Gaps: no units or initial conditions; box depth does not match; one elastic constant only, so splay and bend cost the same although 5CB constants differ (general knowledge, not checked here).

**Claims affected.** A-04, B-01, D-07, D-09.

**What would close it.** Rerun at true aspect ratio with time series and unequal constants.

## Topic 5: Statistics and selection

**What the paper does.** One example per state; three tracked annihilations.

**What standard practice requires.** Counts and selection rule.

**Assessment.** Gap: no sample numbers anywhere.

**Claims affected.** C-01, C-02, C-04, D-01.

**What would close it.** Census of wells and lines.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Deposited images, videos and solver input.

**Assessment.** Gap.

**Claims affected.** D-07, D-09.

**What would close it.** A repository with videos and simulation inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | Topics 2, 3 |
| P-3 | Control without the effect | departs | B-05, C-07, D-07 |
| P-4 | Alternatives tested | departs | C-02, D-07 |
| P-5 | Processing steps described | departs | Topic 3; D-06 |
| P-6 | Independent lines of evidence | departs | B-01, D-08 |
| P-7 | Conclusions matched to results | departs | E-01, E-02 |
| P-8 | Values consistent throughout | departs | A-01, A-02 |
| P-9 | Figures show what text says | departs | B-03, C-06, D-11 |
| P-10 | Counts and example choice | departs | Topic 5 |
| P-11 | Polarizer angles and inclusions | departs | B-03, C-02 |
| P-12 | Conoscopy data and model | departs | A-03 |
| P-13 | Simulation mapping and reproducibility | departs | A-04; Topic 4 |
| P-14 | Independent sign assignment | not enough detail to tell | D-04 |

## Effect on verdicts

No verdict changed.
