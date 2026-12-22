# Methods deep-dive

## Topic 1: Sample preparation and identity

**What the paper does.** Gold-assisted exfoliation, wet etch, anneal; identification in S1-S4.

**What standard practice requires.** Identification data per material and a map of measured positions.

**Assessment.** Sound in design (shared flakes); gap in documentation.

**Claims affected.** A-01 to A-05

**What would close it.** Optical maps marking Raman, SThM and FDTR locations, with measurement order.

## Topic 2: Raman thermometry

**What the paper does.** Stage calibration and power series; FEM inversion (Sec. 2.2). Calibration slopes and power slopes are shown for all four materials, and FWHM and focus checks are mentioned.

**What standard practice requires.** Measured absorption and spot radius with uncertainties [C-005].

**Assessment.** The calibration is sound; the conversion to G lacks spot radius, absorptance values and propagated uncertainty.

**Claims affected.** B-04, B-03, B-06

**What would close it.** Stated inputs and a combined uncertainty.

## Topic 3: SThM calibration and model

**What the paper does.** Three calibration points, three-parameter curve, two FEM models (Sec. 2.3). Both scan and logger modes are used.

**What standard practice requires.** Calibration with redundancy, and uncertainty of contact parameters [C-003].

**Assessment.** Gap: no degrees of freedom in the fit; several monolayer points lie below the lowest standard; contact conductance is of the same order as G.

**Claims affected.** C-01, C-03, C-04, C-06

**What would close it.** More references and a Monte Carlo over a, Gcont and calibration.

## Topic 4: FDTR model and fit

**What the paper does.** Single-parameter fit with fixed Au and sapphire values; bare Au/sapphire reference. The reference region on the same substrate is good practice.

**What standard practice requires.** Sensitivity over all fixed inputs and propagation [C-015].

**Assessment.** Gap: Au thickness and heat capacity omitted; the reviewer's consistency estimate of Fig. 4b does not give frequency-independent Geff.

**Claims affected.** D-02, D-05

**What would close it.** Overlaid fits and residuals for all samples.

## Topic 5: Consistency between techniques

**What the paper does.** Fig. 5 sets the three side by side.

**What standard practice requires.** The same quantity, or a measured conversion, with a control for the added transducer [C-006].

**Assessment.** Gap: FDTR Geff includes Au/TMD; if the lower interface were unchanged, G(TMD/sapphire) >= Geff, which conflicts with Raman and SThM by about 10 times for WS2 and 3 to 4 times for MoS2.

**Claims affected.** A-05, E-01, E-03, E-04

**What would close it.** Raman after Au removal, or transferred transducers.

## Topic 6: Statistics and uncertainty

**What the paper does.** Error bars in Fig. 5; FDTR from repeated measurements; Raman MoS2 from positions.

**What standard practice requires.** Stated number of positions and flakes, and definition of bars [C-005].

**Assessment.** Gap: bar definition and counts are not stated for SThM and FDTR; p. 9 says five Raman positions and Fig. 2f shows four.

**Claims affected.** B-04, C-03, D-05

**What would close it.** State n and the definition for every bar.

## Topic 7: Molecular dynamics

**What the paper does.** Simulation of four interfaces; spacings reported.

**What standard practice requires.** Potentials, convergence and the spectra behind the explanation.

**Assessment.** Gap: all details are in S20.

**Claims affected.** F-01 to F-04

**What would close it.** Supply S20.

## Topic 8: Availability

**What the paper does.** No data or code statement; 20 supplementary sections referenced, none attached.

**What standard practice requires.** Data and supplement available to readers.

**Assessment.** Gap.

**Claims affected.** A-02, A-03, A-06, B-05, B-11, B-12, D-07, E-09, F-01

**What would close it.** Upload the supplement and data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 8 |
| P-2 | uncertainties | departs | Topic 6; claim B-04 |
| P-3 | calibration | departs | Topics 2, 3 |
| P-4 | processing | not enough detail to tell | Topics 2, 4 |
| P-5 | recomputation | complies | claims B-02, E-02 |
| P-6 | model inputs | not enough detail to tell | claim B-03 |
| P-7 | evidence proportion | departs | claim E-04 |
| P-8 | conclusions match | departs | claims C-04, C-05 |
| P-9 | value consistency | departs | claims D-05, E-06 |
| P-10 | replicates | departs | Topic 6 |
| P-11 | technique control | departs | Topic 5; claim E-01 |
| P-12 | alternatives | departs | claims B-08, E-03 |
| P-13 | mechanisms measured | departs | claim B-09 |
| P-14 | positions and repeats | not enough detail to tell | claims A-04, A-06 |
| P-15 | SThM calibration | departs | claim C-01 |
| P-16 | SThM parameters | departs | claim C-03 |
| P-17 | scan artefacts | not enough detail to tell | claim C-02 |
| P-18 | like-for-like comparisons | departs | claim C-07 |
| P-19 | FDTR sensitivity | departs | claim D-02 |
| P-20 | FDTR propagation | departs | claim D-05 |
| P-21 | FDTR fits | departs | Topic 4 |
| P-22 | MD settings | not enough detail to tell | claim F-01 |
| P-23 | MD factor test | departs | claim F-02 |

## Effect on verdicts

No verdict changed in Phase 5.
