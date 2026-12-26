# Phase 5: Methods deep-dive

## Topic 1: Optical readout and amplitude calibration

**What the paper does.** Reflected-intensity photon counting with a Gaussian spot (FWHM 494 nm, Fig. S3); sensitivity from shot noise, compared with an undescribed independent calibration.
**What standard practice requires.** A stated amplitude calibration and a check on readout linearity when motion approaches the spot size [C-001 uses direct mapping of mode trajectories].
**Assessment.** Gap: a Gaussian response is nonlinear at 0.3 µm amplitude and generates harmonics and intermodulation lines; no control separates these from mechanical mixing. The scale calibration is not described.
**Claims affected.** A-10, B-01, B-07.
**What would close it.** Reconstruct x(t) through the fitted response, or compare two focal positions.

## Topic 2: Nonlinear coefficient extraction

**What the paper does.** Duffing fit (Fig. S5a,b) and frequency pulling (S5c,d).
**What standard practice requires.** Coefficients that reproduce the measured backbone with a stated frequency convention [C-003].
**Assessment.** The data are clean and linear; the conversion to λx is wrong by about 55 times, and g2 inherits it.
**Claims affected.** A-06, A-07, A-08.
**What would close it.** Publish the fit slope and convention.

## Topic 3: Spectral data and figure consistency

**What the paper does.** Photon-count spectra, a sweep map, and g(2) traces with spectra.
**What standard practice requires.** Drive frequency and run stated for each panel; each comb line indexable [C-001].
**Assessment.** Fig. 3 is self-consistent (drive, lock and ratio). Fig. 2b does not show its stated drive; Fig. 2a has an unstated drive and a spacing unlike that of the plotted sweep window; the Fig. 4 red trace and spectrum differ. The Fig. 4 blue row agrees with Fig. 3.
**Claims affected.** B-08, B-09, D-01, D-02.
**What would close it.** Replot Figs. 2 and 4 from raw records with run and ωd.

## Topic 4: Mechanism attribution and simulation

**What the paper does.** Analytical envelope theory for the two-mode lock; three-mode simulation with phenomenological parameters.
**What standard practice requires.** Direct observation of each mode said to take part, or parameters constrained by measurement [C-002].
**Assessment.** The two-mode theory is sound and checks out. The γ step rests on the simulation, whose frequencies, damping and coupling differ from measured values.
**Claims affected.** C-04, C-05, C-06.
**What would close it.** Measured Ωγ and amplitude through onset; simulation with measured ω, Q and g.

## Topic 5: Replication, controls and availability

**What the paper does.** One particle; one downward sweep shown; no statement on repeats; no data or code statement.
**What standard practice requires.** A stated number of sweeps and particles, and accessible data.
**Assessment.** Gap. Different panels appear to come from different conditions (S4a, S5c, Fig. 4 yellow).
**Claims affected.** A-01, B-09, D-01.
**What would close it.** Disclose runs and deposit spectra and time tags.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code | departs | Topic 5 |
| P-2 | uncertainty and calibration | departs | Topic 1; A-10 |
| P-3 | controls | departs | C-02, C-04 |
| P-4 | processing described | not enough detail to tell | B-07 |
| P-5 | evidence in proportion | departs | C-04, D-04 |
| P-6 | internal consistency | departs | Topic 3 |
| P-7 | sample size and selection | departs | Topic 5 |
| P-8 | Duffing coefficient versus shift | departs | A-06 |
| P-9 | comb lines indexable with drive | departs | B-08 |
| P-10 | γ observed or inferred | departs | C-04 |
| P-11 | thermal sideband size | departs | C-06 |

## Effect on verdicts

No verdict changed.
