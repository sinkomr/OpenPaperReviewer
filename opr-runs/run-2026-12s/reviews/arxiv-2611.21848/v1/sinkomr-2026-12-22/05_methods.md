# Phase 5: Methods

## Topic 1: Lithography and proximity correction
**What the paper does.** 125 kV EBL; four PEC strategies written together on HSQ10 (Fig. 2); ZEP single-spot writing for large areas (Sec. II.A).
**What standard practice requires.** Same-chip comparison with a stated metric and spread [C-007].
**Assessment.** Sound design and clear layout figures; gap: no spread on w or ROC, one device per strategy, and the PEC used for transport and TEM devices is not stated.
**Claims affected.** A-05, A-06.
**What would close it.** Distributions over openings and replicate devices.

## Topic 2: Resist adhesion and development studies
**What the paper does.** Describes half-masked Si cap, developer temperature and salty-developer tests.
**What standard practice requires.** Images or counts for each comparison.
**Assessment.** Gap: none of the three studies has data shown.
**Claims affected.** A-02, A-03, A-04.
**What would close it.** A supplementary figure per study, and a statement of which chips carried Si.

## Topic 3: Dimensional metrology (SEM, TEM, AFM)
**What the paper does.** SEM top view, one FIB lamella, AFM topography; states AFM tip convolution.
**What standard practice requires.** Dimensions with spread; charging images not used for size.
**Assessment.** TEM preparation with offset wires is a sensible way to hit a hole row. Gaps: no uncertainties; NbN hole size from a charging image; no dimension shared between techniques.
**Claims affected.** B-03, C-02, C-03, C-04, E-06.
**What would close it.** Replicate measurements, elemental mapping, AFM of etched holes.

## Topic 4: Magneto-transport
**What the paper does.** Four-terminal R(T), logistic midpoints, R(H) at five temperatures, Isw(H) with 15 sweeps and error bars.
**What standard practice requires.** Matching-field location; mechanism separated from Little-Parks near TC [C-004].
**Assessment.** R(H) is clean and symmetric, and Isw data with error bars and both polarities are a strength. Gaps: mechanism not separated; Isw phase not examined; one field device; no unpatterned field control.
**Claims affected.** D-05 to D-10.
**What would close it.** Low-temperature critical current versus field, replicate device, unpatterned strip.

## Topic 5: THz analysis
**What the paper does.** Thin-film transmission ratio, ω Im[1/r] over 0.3–0.6 THz, pristine region of the same film as comparison.
**What standard practice requires.** Stated time window, echo handling, apertures, G_N, n, uncertainties.
**Assessment.** Same-film comparison and flatness of the estimator are sound. Gaps: the two regions have different frequency spacing (about 0.11 vs 0.049 THz) and visibly different smoothness, with no processing described; G_N and n not given; no uncertainty. A speculative concern, resting on a sapphire index near 3.1 (recollection): the 650 µm substrate echo arrives about 13 ps after the main pulse, so a window of about 1/0.049 THz = 20 ps would contain it unless the finer grid comes from zero padding.
**Claims affected.** E-04, E-05, E-07.
**What would close it.** Raw time traces and processing parameters for both regions.

## Topic 6: Sample accounting, statistics, reporting and availability
**What the paper does.** Lists 18 HSQ and 6 ZEP chips and names which chip each measurement used.
**What standard practice requires.** Replication and yield where "robust" is claimed; consistent labels.
**Assessment.** Naming chips is good practice. Gaps: no yield; "A chips" and "B chips" undefined; "Fig. 2(c)" (Sec. III.B) and two "Fig. 4" references point to Fig. 3 content; Fig. 1(c,d) repeat the micrographs of Fig. 3(c,d) without saying so (scale bars are consistent); data on request only.
**Claims affected.** F-01.
**What would close it.** A chip table, yield, corrected references, deposited data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Analysis repeatable | not enough detail to tell | Topic 5 |
| P-3 | Uncertainties | departs | A-05, E-05, C-01 |
| P-4 | Calibration | not enough detail to tell | Topic 3 |
| P-5 | Absent-effect comparisons | departs | A-02; Topic 4 |
| P-6 | Alternatives measured | departs | D-06, E-06 |
| P-7 | Processing described | departs | Topic 5 |
| P-8 | Robust to processing | not enough detail to tell | A-05, B-03 |
| P-9 | Evidence proportionate | departs | F-01 |
| P-10 | Conclusions match results | departs | D-08, F-01 |
| P-11 | Same samples and values | departs | B-03; Topic 6 |
| P-12 | Numbers recompute | departs | E-05 (D-04 complies) |
| P-13 | Figures match text | departs | Topic 6; D-08 |
| P-14 | Separate data | departs | Topic 6 (undisclosed reuse, not presented as separate measurements) |
| P-15 | Replication | departs | F-01 |
| P-16 | Selection rules | departs | B-01, F-01 |
| P-17 | Scatter | not enough detail to tell | Topic 5 (patterned THz curves very smooth) |
| P-18 | Maxima and minima at matching | departs | D-05 complies; D-08 |
| P-19 | Little-Parks separated | departs | D-06 |
| P-20 | PEC comparison | complies | A-05 |
| P-21 | THz formula assumptions | departs | Topic 5 |
| P-22 | Charging and tip artefacts | departs | B-03, C-02 (AFM caveat stated) |

## Effect on verdicts

No verdict changed.
