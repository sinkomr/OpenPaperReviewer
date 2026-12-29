# Phase 5: Methods deep-dive

## Topic 1: Volumetric light-sheet imaging

**What the paper does.** Galvo-scanned sheet, 80 slices at 4 um, 20 ms per volume (Sec. 2.4); PSF picture (App. C).
**What standard practice requires.** Field of view, lateral pixel size, sheet thickness and PSF widths.
**Assessment.** Gap. The hardware and timing are clear; the spatial figures are missing.
**Claims affected.** A-02, A-03, A-05.
**What would close it.** A table of optical parameters and bead FWHM.

## Topic 2: Particle localization and linking

**What the paper does.** trackpy with Gaussian refinement, a documented parameter sweep on pixel locking, RAFT links, a cumulative predictor and a 3 s.d. / 10 um filter (App. D, E).
**What standard practice requires.** Parameters (given), and linked and rejected fractions for the deforming data.
**Assessment.** Sound description and a useful sweep. Pixel-locking uniformity does not measure position accuracy. No link statistics for the fracture data.
**Claims affected.** C-07 to C-12.
**What would close it.** Linked fraction, rejected fraction and their locations.

## Topic 3: Local deformation gradient and energy density

**What the paper does.** Least squares over 15 neighbours (Eq. 7); W from Eq. 8 with mu = 20 kPa.
**What standard practice requires.** Component errors with particle spacing and neighbourhood radius [C-006]; uncertainty carried into W.
**Assessment.** Gap. Only det(F) is characterized; W has no error; incompressibility is not imposed on F, so W is linear in volume noise (E-04). The spatial resolution of F (about 140 um across by estimate) is not stated.
**Claims affected.** C-06, E-04.
**What would close it.** Component errors, W computed on the translation data, the neighbourhood radius.

## Topic 4: Motion correction

**What the paper does.** Linear interpolation of particle positions (Eq. 12) and signed distance fields (Eq. 15).
**What standard practice requires.** A test on a known motion (unverified judgement).
**Assessment.** Algebra is consistent for a sawtooth scan; untested. The sign convention of d differs between the text of App. G and the Fig. 17 caption.
**Claims affected.** D-02, D-03, E-01.
**What would close it.** A moving target imaged in dynamic mode.

## Topic 5: Mechanical sensing and modulus

**What the paper does.** LVDT, custom capacitive force sensor with calibration, noise and magnetic-force curves (App. B); mu = 20 kPa (Fig. 6).
**What standard practice requires.** Reference loads; an independent modulus with uncertainty; sample dimensions.
**Assessment.** The calibration curves are a strength. The reference loads, the cross-section and the modulus measurement are not given; cited works give about 30 to 35 kPa for the recipe [C-002, C-003, C-004].
**Claims affected.** B-05, B-06, B-08, E-04.
**What would close it.** Dead-weight description, dimensions, the modulus measurement.

## Topic 6: Benchmarks and controls

**What the paper does.** Static rigid translations (Fig. 5, 7) and 11 tensile tests (Fig. 6).
**What standard practice requires.** Benchmarks that cover the conditions of use.
**Assessment.** Good null test for static tracking. It does not cover motion within a stack, large strain or free surfaces; the optical and mechanical stretch are not compared.
**Claims affected.** B-07, C-01 to C-06.
**What would close it.** Stretch cross-check; moving and deforming benchmarks.

## Topic 7: Replication and availability

**What the paper does.** 11 tensile samples; one fracture sequence shown; no data or code statement.
**What standard practice requires.** Number of fracture experiments; data and code access.
**Assessment.** Gap.
**Claims affected.** E-01.
**What would close it.** A repository and the count of fracture runs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Uncertainties on quantities | departs | B-06, C-02, E-04 |
| P-3 | Calibration references described | not enough detail to tell | Topics 1, 5 |
| P-4 | Uncertainty carried into W | departs | E-04 |
| P-5 | Null or control tests | complies | static translation; limits in Topic 6 |
| P-6 | Processing described and robust | not enough detail to tell | Topics 2, 4; C-12 |
| P-7 | Conclusions match results | departs | E-03, A-02 |
| P-8 | Independent lines of evidence | departs | B-07 |
| P-9 | Consistency across sections | departs | A-05, C-09, F-02 |
| P-10 | Figures show what text says | departs | C-02, C-04, B-07 |
| P-11 | Independent sample numbers | departs | Topic 7 |
| P-12 | Local F error characterized | departs | C-06 |
| P-13 | Modulus against literature | departs | B-06 |
| P-14 | Time-skew correction validated | departs | D-02 |
| P-15 | Volume rate against event speed | departs | E-02 |

## Effect on verdicts

No verdict changed.
