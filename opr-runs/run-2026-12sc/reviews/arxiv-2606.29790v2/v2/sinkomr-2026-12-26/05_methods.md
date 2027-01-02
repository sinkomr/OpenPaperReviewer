# Phase 5: Methods deep-dive

## Topic 1: Circuit synthesis and element models

**What the paper does.** Lumped ladder (Table I), CPW line models (Table II), π-models of gaps and IDCs, element S-matrices from Sonnet fitted and cascaded (Sec. II).

**What standard practice requires.** Stated targets and a check of the fast model against full EM.

**Assessment.** Sound for Tables I–III, which recompute (B-01, B-02, B-05). Gap: the fitted-cascade model is not compared with full EM, and the optimizer's objective and ranges are not given.

**Claims affected.** C-01, C-04.

**What would close it.** Overlay of cascaded and full-Sonnet S-parameters; optimizer description.

## Topic 2: Film model, loss and tolerance

**What the paper does.** Zero-thickness sheet, Ls = 1 pH/□, lossless silicon, no radiation loss (stated, Secs. II-B, III-A).

**What standard practice requires.** A kinetic-inductance value tied to a film (it depends on the film, as in [C-001]), and attention to metallic loss at high frequency [C-007].

**Assessment.** Gap: no loss or optical-efficiency estimate and no tolerance to Ls or line width. Calculation: with a kinetic fraction of at least 35% of the narrow-line inductance, dln f0/dln Ls is up to about −0.18, so a 10% error in Ls would move a 150 GHz band by roughly 3 GHz (rough estimate, not a bound: it takes all the frequency-setting inductance to be in the narrow lines, while 35% is only the minimum kinetic fraction there).

**Claims affected.** D-01 (scope only), E-01.

**What would close it.** Simulation with finite conductivity and radiation boundary; sweep of Ls and line width.

## Topic 3: Junctions and ground continuity

**What the paper does.** Manifold with 90 Ω lines and ideal junctions (Sec. III-B, Fig. 6).

**What standard practice requires.** Ground ties across CPW where asymmetry excites the slot-line mode [C-005], [C-006]; EM modelling of manifold junctions [C-009].

**Assessment.** Gap: no junction EM, no crossovers mentioned.

**Claims affected.** A-04, D-07.

**What would close it.** Full-wave triplexer simulation with and without bridges.

## Topic 4: Scaled-model design and fabrication

**What the paper does.** Nb/β-Ta chip with backside Nb, 20× in-plane scaling, 1 mm Si (Sec. IV-A, B).

**What standard practice requires.** A test structure that keeps the properties that carry the risk of the real design, with its dimensions stated.

**Assessment.** Sound: the lossy ground and backside metal address substrate modes and holder gaps, and the thickness mismatch is stated. Gap: Nb and 50 Ω instead of NbTiN and 90 Ω, dimensions not given.

**Claims affected.** E-01.

**What would close it.** Dimensions of the tested filter; a test with representative kinetic inductance.

## Topic 5: Cryogenic measurement and normalization

**What the paper does.** 4 K, VNA calibrated outside the cryostat, division by a reference CPW on a separate matched cable path (Sec. IV-C).

**What standard practice requires.** Calibration at the device plane or a bounded error [C-003], [C-004].

**Assessment.** Sound for locating edges. Gap for absolute level and ripple: excursions to about +2 dB, no repeat, no raw traces, no S11.

**Claims affected.** E-05, E-07.

**What would close it.** Swapped-path or switched-calibration repeat; raw traces.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data and design files for the main results.

**Assessment.** Gap. Table IV gives lengths, but IDC finger geometry is only partly given and the scaled filter not at all.

**Claims affected.** E-01.

**What would close it.** Layout files and measured traces in a repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and design files | departs | Topic 6 |
| P-2 | Procedure repeatable | departs | Topic 1 |
| P-3 | Same devices throughout | departs | E-01; Topic 4 |
| P-4 | Numbers recompute | complies | B-01, B-02, D-05, D-08 |
| P-5 | Figures match text | complies | D-02, D-04; D-03 partly |
| P-6 | Lossy-ground control shown | departs | E-04, E-06 |
| P-7 | Alternatives for measured features | departs | E-03, E-07 |
| P-8 | Conclusions match results | departs | A-04, D-07, E-01 |
| P-9 | Independent support for validation | departs | E-01: one device, one method |
| P-10 | Normalization and raw data | departs | E-05 |
| P-11 | Number of devices | departs | one chip; F-01 |
| P-12 | Uncertainty and calibration | departs | E-05; Topic 5 |
| P-13 | Kinetic inductance tested | departs | E-01; Topic 2 |
| P-14 | Device-plane calibration | departs | Topic 5 |
| P-15 | Ground ties | departs | A-04, D-07; Topic 3 |
| P-16 | Full-structure EM check | departs | Topics 1, 3 |
| P-17 | Loss addressed | departs | Topic 2 |

## Effect on verdicts

No verdict changed.
