# Phase 5: Methods deep-dive

## Topic 1: iSCAT and PL edge tracking (LED)

**What the paper does.** Change-map ridge for iSCAT, Otsu threshold for PL, smoothing in time and along the edge (p. 20-21); jitter ≤126 and ≤72 nm.

**What standard practice requires.** Recovery of a known edge, and the same noise measure for both channels.

**Assessment.** Sound in outline and unusually explicit for the LED data; gap: backward motion and channel disagreement of 1-2 µm late in Fig. 2 are not reported, and no accuracy test is shown.

**Claims affected.** A-03, A-04, A-06, B-05.

**What would close it.** Synthetic-data recovery figures, excluded intervals, and the PL-iSCAT difference against time.

## Topic 2: Threshold detection and two-step fitting (laser)

**What the paper does.** Pixels below a fixed 12 % level count as degraded; radii in 36 directions are fitted with a shared-t_c two-step law (p. 8-10, SI).

**What standard practice requires.** Show that fitted quantities are stable to the threshold, show residuals, compare models with equal freedom [C-006 for the competing law].

**Assessment.** Gap. The threshold scan (Fig. S3) is a good step and shows the slow speed is stable; it also shows the fast speed changing 15-fold. Fit parameters differ between Figs. 3c-d on one hand and Figs. S2, S3 and 4b on the other. The SI section on laser edge detection announced on p. 13 is absent.

**Claims affected.** C-05, C-06, C-08, C-09, C-10.

**What would close it.** One declared fit per dataset, a parameter table with uncertainties, and the missing SI section.

## Topic 3: Excitation and dose

**What the paper does.** 405 nm spot described as 250 nm FWHM; measured profile with tails used for dose (Fig. S7).

**What standard practice requires.** Report irradiance where the measurement is made, including the LED (a general expectation; the consensus on stability reporting [C-011] was read as an abstract only and its list of items was not seen).

**Assessment.** Gap: the measured profile (itself a useful, careful addition) is wider than stated, extends over the region where the front moves, and gives doses that are not 1 µJ/µm². LED irradiance is not stated.

**Claims affected.** C-01, C-02, C-10, C-14, B-01, E-01.

**What would close it.** Power-calibrated irradiance maps for pump and LED.

## Topic 4: Environment control and encapsulation

**What the paper does.** Bare against drop-cast PMMA flakes under LED; point source inside bare flakes (p. 10).

**What standard practice requires.** Vary or remove the environmental agent, or use a barrier shown to work; report atmosphere and humidity (general expectation; see the note on [C-011] in Topic 3).

**Assessment.** Gap, and the main one. Atmosphere is never varied; the film is uncharacterized; coated flakes were also re-exfoliated and heated; bare flakes have open top faces [C-001].

**Claims affected.** D-01, D-02, E-01, E-02.

**What would close it.** Inert-gas, dry-air and humid-N2 runs at fixed irradiance, plus hBN-sealed flakes.

## Topic 5: Kinetic-model inference

**What the paper does.** Deal-Grove against √t (LED); two-step against Deal-Grove (laser); linear fits (PMMA).

**What standard practice requires.** Residuals, parameter uncertainties, more than one flake, and a scaling test of the mechanism.

**Assessment.** Gap for mechanism assignment; the descriptive statement that bare edges decelerate and others are near-linear is sound.

**Claims affected.** B-03, B-04, B-06, D-03.

**What would close it.** Oxygen-pressure and irradiance dependence of B/A and B.

## Topic 6: Replication and availability

**What the paper does.** 2 bare and 3 coated flakes (Fig. 4b); one flake per laser power; code and data linked.

**What standard practice requires.** Stated numbers of flakes and selection rule.

**Assessment.** Gap: small numbers, no selection rule, no blinding statement. The repository was not opened.

**Claims affected.** C-08, C-11, D-04, E-04, E-05.

**What would close it.** More flakes per condition and a table of all recorded flakes.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | number of flakes | departs | Topic 6; C-08, C-11 |
| P-2 | values consistent, recomputable | departs | C-09, C-10, C-14, D-05 |
| P-3 | conclusions scoped to samples | departs | E-04 |
| P-4 | control with effect absent | departs | E-02; Topic 4 |
| P-5 | processing and exclusions | departs | Topics 1, 2 |
| P-6 | alternatives measured | departs | B-04, E-02 |
| P-7 | fair model comparison | departs | B-03, C-05, C-06, D-03 |
| P-8 | uncertainties carried through | departs | B-05, B-06, C-10 |
| P-9 | localization precision shown | complies | A-03; Topic 1 (precision only) |
| P-10 | data and code | not enough detail to tell | E-05 |
| P-11 | probe non-invasiveness shown | not enough detail to tell | A-02 |
| P-12 | environment varied or barrier tested | departs | D-02, E-02 |
| P-13 | irradiance and ambient reported | departs | B-01, E-01; Topic 3 |
| P-14 | independent lines of evidence | departs | E-02 rests on kinetics alone; A-05, B-01 use two channels |
| P-15 | separate panels, separate data | complies | no repeated data noticed by eye |
| P-16 | values beyond limits | not applicable | no limit is approached |
| P-17 | calibrations described | departs | C-02; no pixel or power calibration |
| P-18 | selection by expectation | not enough detail to tell | Topic 6 |

## Effect on verdicts

No verdict changed.
