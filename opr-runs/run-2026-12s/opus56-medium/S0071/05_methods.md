# Methods deep-dive

## Topic 1: Oscillation analysis

**What the paper does.** Averages 45.9–46.3 eV, draws a sine fit (Fig. 4a), shows an FFT (Fig. 4b) and states 270 fs and 3.6 THz (p. 10).

**What standard practice requires.** A fitted frequency and phase with uncertainties and a comparison with a known mode frequency, as in a comparable tellurium experiment [C-008].

**Assessment.** Gap. The drawn sine has a period of 0.559 ± 0.01 ps (1.79 THz), about twice the stated one.

| Trace, from time zero onward | Best frequency | Residual sum of squares: background only → best → at 3.6 THz |
|---|---|---|
| Fig. 4a, digitized from 0.07 ps, linear background | 1.80 THz | 23.4 → 9.4 → 22.3 |
| Fig. 4a, digitized from 0.21 ps, linear background | 1.80 THz | 22.8 → 8.9 → 21.2 |
| Fig. 2a colour map, 45.9–46.3 eV | 1.85 THz | 63% of variance at best; 3% at 3.6 THz |

The FFT procedure (window, background, padding, time range) is not described, and the FFT in Fig. 4b does not resemble the FFT of the plotted points.

**Claims affected.** E-01, E-02, E-03, E-04, E-05, E-06.

**What would close it.** The numerical trace, the fit parameters with errors, and an energy-resolved Fourier map.

## Topic 2: Core levels and energy axis at the Re edge

**What the paper does.** Models the 40–49 eV range with Re 5p transitions only (Figs 1b, 2c). Energy calibration is not described.

**What standard practice requires.** All core levels in the window assigned, as for WS2, where 4f and 5p edges are treated separately [C-007].

**Assessment.** Gap. Re 4f levels in this compound lie at about 40.7 and 43.1 eV [C-003], inside the window. The energy axis of the SVD reconstruction (Fig. S2c) is also about 0.7 eV above that of Fig. 2a.

**Claims affected.** B-01, B-06, B-09, C-02.

**What would close it.** A calculation with 4f included, and a calibration statement.

## Topic 3: State-filling BSE model

**What the paper does.** Calculates spectra with all states filled up to cutoffs Eh and Ee, and compares four values of each with two line-outs per edge.

**What standard practice requires.** Unverified judgement: a fit with uncertainties, and a model that keeps the carrier number fixed when it is used to describe cooling.

**Assessment.** Sound in part. A first-principles calculation of the transient spectra goes beyond a qualitative assignment, and the paper states openly that the model omits carrier density. The gap is in use: lowering Eh removes holes, so the cutoffs do not measure cooling at fixed carrier number. The nearly constant signal at 45.9–46.3 eV (Fig. 4a) argues against loss as the only cause. Peak errors of 0.5 to 0.9 eV are not discussed. The SI defines Ee twice and never Eh, although Eq. S1 shows what is meant.

**Claims affected.** B-05, B-06, C-05, C-07, D-02.

**What would close it.** Spectra at fixed carrier number for a set of temperatures, fitted at every delay.

## Topic 4: Excitation density

**What the paper does.** 9 mJ/cm2 at 400 nm, 4.1e21 cm-3 (p. 4). One fluence only.

**What standard practice requires.** A fluence series, to separate single-carrier relaxation from density-driven processes. Auger loss that is cubic in density is reported for this material [C-004].

**Assessment.** Gap. With a cell of at most 382 Å3 [C-003] the density is about 1.4 to 1.6 pairs per cluster, or about 4.4 eV per 16-atom cell. If all of it became heat, the classical limit of 3 kB per atom gives a rise of order 1000 K. This is an upper-scale estimate and ignores transport. No damage check, base temperature or fluence dependence is given. Rigid-band state filling is doubtful at this density.

**Claims affected.** B-06, C-05, D-02, E-06. This supports the alternatives listed there and changes no verdict by itself.

**What would close it.** Transients at three or more fluences, and static spectra before and after.

## Topic 5: Singular value decomposition

**What the paper does.** Assigns SVD components 1, 2 and 3 to holes, electrons and gap renormalization (p. 17).

**What standard practice requires.** Unverified judgement: SVD vectors need a kinetic or spectral model before they are given physical labels.

**Assessment.** Gap. Component 1 has one fixed shape and contains the electron bleach. Component 3 is not shown alone.

**Claims affected.** B-07, B-08, B-09.

**What would close it.** A global fit with calculated basis spectra.

## Topic 6: Replication, uncertainty and availability

**What the paper does.** Gives ± values on four time constants. The number of crystals, scans and repeats, and the origin of the ± values, are not stated. There is no data or code statement.

**What standard practice requires.** Number of independent samples and the source of each uncertainty (core cards C-STATISTICS, C-UNCERTAINTY, C-AVAILABILITY).

**Assessment.** Gap in reporting. It matters most for E-02, where the oscillation is comparable to fluctuations elsewhere in the map.

**Claims affected.** E-02; minor for B-03, C-03, D-01.

**What would close it.** Repeat scans and deposited data.

## Topic 7: Sample and measurement design

**What the paper does.** Grows single crystals by a published route, described in full with masses, temperatures and times (p. 16). Measures two edges in one probe pulse with edge-pixel referencing.

**What standard practice requires.** Reproducible growth and a common time axis for spectra that are to be compared.

**Assessment.** Sound. One probe pulse for both edges means that time zero and excitation are shared, which is the right design for comparing Re and Se dynamics.

**Claims affected.** None adversely.

**What would close it.** Not needed; structural characterization of the measured crystals would help.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Code or repeatable analysis | departs | Topics 3, 5, 6 |
| P-3 | Uncertainties and their origin | departs | B-03, B-04, E-01; Topic 6 |
| P-4 | Uncertainty carried through | departs | A-04, C-07 |
| P-5 | Energy calibration | not enough detail to tell | Topic 2 |
| P-6 | Null comparison | departs | D-02, E-02, E-05 |
| P-7 | Alternatives tested by measurement | departs | B-06, C-05, D-03, E-06 |
| P-8 | Processing steps described | departs | Topics 1, 3, 5 |
| P-9 | Unprocessed data shown | complies | Figs 2a, 3a, 4a show the traces |
| P-10 | Robust to processing | departs | E-01 |
| P-11 | Independent lines of evidence | departs | C-05, D-03, D-05, E-06 |
| P-12 | Conclusions match results | departs | D-05, F-01, F-02 |
| P-13 | Extreme values acknowledged | departs | A-04; Topic 4 |
| P-14 | Same values everywhere | departs | A-06, C-04, D-02 |
| P-15 | Numbers recomputed | departs | E-01; A-01 and A-04 agree |
| P-16 | Figures show what text says | departs | B-04, B-07, C-04, E-01 |
| P-17 | Separate panels, separate data | complies | Figs 2a and 4a agree, as they should for one data set |
| P-18 | Samples and replication | not enough detail to tell | Topic 6 |
| P-19 | Scatter fits the measurement | complies | Figs 2d, 3d, 4a show ordinary scatter |
| P-20 | All core levels identified | departs | B-01; Topic 2 |
| P-21 | Loss separated from cooling | departs | B-06, D-02; Topic 4 |
| P-22 | Frequency with uncertainty | departs | E-01; Topic 1 |
| P-23 | Phase quantified | departs | E-04 |
| P-24 | Model conserves carriers | departs, and says so | B-06, F-03; Topic 3 |

## Effect on verdicts

No verdict changed in Phase 5. Changes made in Phase 7 are logged in `07_verification.md`.
