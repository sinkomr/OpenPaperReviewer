# Phase 5: Methods deep-dive

## Topic 1: Spatial resolution of low-loss STEM-EELS

**What the paper does.** Probe-based mapping at 1.6–2.5 eV, quoting approximately 1 Å (p. 6), with site masks.

**What standard practice requires.** An estimate of inelastic delocalization with the collection geometry [C-003]; the earlier study of this system quotes about 1 nm [C-001].

**Assessment.** Gap. No angles or voltage are given. A worst-case dipole estimate is about 10 nm (C-01), comparable to the period.

**Claims affected.** C-01, D-02, D-03, F-01.

**What would close it.** Geometry, a point-spread measurement, and a forward simulation of the site signals.

## Topic 2: Site spectra, normalization and background

**What the paper does.** Averages about 10 sites (2.5 cells), subtracts a background (Figs. S17–S19), plots arbitrary units.

**What standard practice requires.** Normalization that removes thickness and collection differences between heavy-column and other sites, and spread across sites (judgement, not tied to a verified source).

**Assessment.** Gap. The AA excess in Fig. 4c covers a wide energy range. Sound: three sites are compared in one data set, and a second twist angle gives nearly flat contrast (Fig. 4d), which argues against a fixed mask artefact of the same size in both.

**Claims affected.** D-02, D-07, D-09.

**What would close it.** Zero-loss-normalized spectra, raw data and errors.

## Topic 3: ADF structure, strain and calibration

**What the paper does.** Filtered images, area ratios, periods and layer strains (Fig. 2); multislice comparison.

**What standard practice requires.** A calibrated image scale or an internal lattice reference, and a stated segmentation rule (judgement).

**Assessment.** Sound: atomic-resolution images of both samples; the 25 % period excess at 0° is larger than any plausible scale error. Gap: no calibration or segmentation rule; 2.3° period is above its calculated value.

**Claims affected.** A-04, A-05, B-01, B-04, B-07.

**What would close it.** Calibration against hBN and per-cell tables.

## Topic 4: Optical and EELS peak fitting, and the phase plot

**What the paper does.** "Dielectric response fitting" of reflectance maps (Fig. 3e), deconvolution of EELS, a two-coordinate plot (Fig. 4e).

**What standard practice requires.** The fit model, and a traceable table of plotted points.

**Assessment.** Gap. Fig. 4e experimental ordinates are half those of Fig. 3e. Sound: Fig. 3e shows ranges from large-area mapping.

**Claims affected.** E-02, E-03, E-04, E-05.

**What would close it.** Fit model and point-by-point table.

## Topic 5: GW-BSE

**What the paper does.** Spectra at 0° and 2.3° and fixed-hole densities.

**What standard practice requires.** Convergence parameters and comparison with published wavefunctions [C-002].

**Assessment.** Sound as far as visible: peak I agrees with earlier work and the spectra reproduce the trend in ratio. Gap: parameters are in the unavailable supplement; peak III differs from ref. 13 and is not shown alone; no external strain in the main-text calculations.

**Claims affected.** C-04, C-10, D-01, D-06.

**What would close it.** Per-peak densities and computational parameters.

## Topic 6: Controls, replication and availability

**What the paper does.** Compares a strained 0° sample, a 2.3° sample and, in the supplement, an unstrained 0° region.

**Assessment.** Gap. Twist, period and strain change together; the number of devices and regions is not stated; supplement on request; no data or code statement.

**Claims affected.** D-04, E-01, F-03, F-04.

**What would close it.** Strained and unstrained regions of one device shown in the main text; a public supplement and data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis repeatable | not enough detail to tell | Topic 6 |
| P-3 | Uncertainties stated | departs | A-05, Topic 4 |
| P-4 | Uncertainty propagation | departs | B-07 |
| P-5 | Scale calibration | not enough detail to tell | Topic 3 |
| P-6 | Effect-absent control | departs | D-04, Topic 6 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 2 |
| P-8 | Alternatives tested | departs | D-02, D-03 |
| P-9 | Processing described | not enough detail to tell | Topic 3 |
| P-10 | Raw data shown | departs | Topic 2 |
| P-11 | Robust to processing | not enough detail to tell | D-02, D-08 |
| P-12 | Evidence proportionate | departs | F-01, F-02 |
| P-13 | Independent method | complies | Fig. 3 (optics, EELS, theory); localization itself rests on EELS and theory |
| P-14 | Conclusions match results | departs | F-03, E-05 |
| P-15 | Values within limits | departs | C-01 |
| P-16 | Same values everywhere | departs | E-02, D-05 |
| P-17 | Numbers recompute | departs | B-07, C-06 |
| P-18 | Figures match text | departs | C-04 |
| P-19 | Separate data in panels | complies | no repeated traces noticed by eye |
| P-20 | Sample numbers | departs | Topic 6 |
| P-21 | Effect sizes with errors | departs | D-04 |
| P-22 | Selection disclosed | not enough detail to tell | Topic 6 |
| P-23 | Scatter fits measurement | not enough detail to tell | Topic 4 |
| P-24 | Delocalization addressed | departs | Topic 1 |
| P-25 | Site normalization | not enough detail to tell | Topic 2 |
| P-26 | Strain reference | not enough detail to tell | Topic 3 |
| P-27 | Strain against shift | departs | C-09 |
| P-28 | Wavefunctions against literature | departs | C-10 |

## Effect on verdicts

No verdict changed.
