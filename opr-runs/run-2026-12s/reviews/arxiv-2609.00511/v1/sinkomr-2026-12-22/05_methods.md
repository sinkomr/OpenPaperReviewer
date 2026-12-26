# Phase 5: Methods deep-dive

## Topic 1: HHG spectrum and energy calibration

**What the paper does.** Odd orders assigned as n x 1.197 eV; quadratic pixel fit per series, with Mg/Al edges when resolved (supp. II).
**What standard practice requires.** An absolute anchor and residuals that are small against the line spacing and width.
**Assessment.** Gap: plotted peaks deviate from assigned energies by up to 1 eV (B-01). Anchoring by edges is sound.
**Claims affected.** B-01, A-02, A-04.
**What would close it.** Residual table; grating-equation calibration.

## Topic 2: Transmittance determination and normalization

**What the paper does.** Gas-off background, same window in reference and sample (Eq. S5); one acquisition of each.
**What standard practice requires.** Stated window, repeated reference-sample cycles, a flux drift and zero-level measurement.
**Assessment.** Gap, and it affects everything quantitative. Fig. 5b cannot be recovered from Fig. 5a (E-01); Si3N4 residuals are those an offset would give (C-02); beam (340 um FWHM) against a 500 um window leaves at most about 84% inside for the Si3N4 frame if centred, unaddressed. The Eq. S5 definition itself is sound.
**Claims affected.** C-02, C-03, E-01, E-02, F-01.
**What would close it.** Interleaved repeats, blocked-beam spectrum, window stated, integrated counts tabulated.

## Topic 3: Controls and samples

**What the paper does.** One Si3N4 membrane; one Mg/Parylene-N film. No support-only or standard film.
**What standard practice requires.** A support-only reference for a supported film; an independent thickness.
**Assessment.** Gap. Parylene-N transmits only 0.05 at 32 eV and 0.32 at 49 eV (calculated, 100 nm), so its thickness enters strongly.
**Claims affected.** E-01, E-05, E-07, F-02.
**What would close it.** Bare Parylene-N measurement; profilometry or cross-section of the Mg stack.

## Topic 4: Optical modelling

**What the paper does.** Beer-Lambert product of Henke transmissions; no interface reflection; fixed densities; Mg-derived thickness held at 200 nm.
**What standard practice requires.** Stated densities for every layer; measured film constants where available [C-005].
**Assessment.** Sound as a sensitivity study and reproducible (E-03). The Parylene-N density is not stated. Measured Mg constants [30] are cited but not used.
**Claims affected.** none change.
**What would close it.** State densities; compare a curve using the constants of [30].

## Topic 5: XPS

**What the paper does.** Three Gaussians plus linear background per region; C 1s at 284.8 eV; Mg 2p left unshifted.
**What standard practice requires.** A charge reference suited to the surface, or charging-independent parameters [C-002].
**Assessment.** Species identification and the order-of-magnitude thickness are reasonable and the limits are stated. The charge-referencing interpretation is a gap (D-03). A 3.95 eV wide Mg 2p component carrying 32% is not a single species, as the supplement acknowledges.
**Claims affected.** D-02, D-03, D-04.
**What would close it.** Auger parameter from the Mg KLL lines already in the survey.

## Topic 6: Availability

**What the paper does.** Data on reasonable request; fit parameters tabulated; no code.
**What standard practice requires.** Deposited spectra and analysis.
**Assessment.** Gap: the Fig. 5 question could be settled from the raw counts.
**Claims affected.** E-01, E-02.
**What would close it.** Deposit raw CCD spectra and the reduction script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties including systematics | departs | C-02, E-02 |
| P-3 | Energy calibration holds | departs | B-01; Topic 1 |
| P-4 | Controls | departs | Topic 3 |
| P-5 | Alternatives tested | departs | C-02, E-05 |
| P-6 | Processing steps stated | departs | Topic 2 |
| P-7 | Conclusions match results | departs | C-03, F-01, F-02 |
| P-8 | Internal consistency, recomputation | departs | A-04, E-01; D-05, E-03 comply |
| P-9 | Figures match text | departs | A-04, E-01; Fig. S1 caption |
| P-10 | Repeats and stability | departs | Topic 2 |
| P-11 | Residual structure | departs | C-02 |
| P-12 | Thickness vs offset degeneracy | departs | C-02 |
| P-13 | Constants checked against films | departs | Topic 4 |
| P-14 | Beam vs aperture, drift | not enough detail to tell | Topic 2 |
| P-15 | Charge reference suitability | departs | D-03 |

## Effect on verdicts

No verdict changed.
