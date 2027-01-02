# Methods deep-dive

## Topic 1: Separating static from thermal disorder under pressure

**What the paper does.** Each 295 K σ² is converted to an Einstein temperature (Sec. II, III D). A static term is fitted only for the ambient temperature series, on a foil outside the DAC.

**What standard practice requires.** The vibrational part is singled out by its temperature dependence [C-008]; at one temperature a static term must be assumed and stated.

**Assessment.** Gap. This is the main limit of the study: softening, a flat ω stiffness and the bond Grüneisen parameters all assume the static part does not change with pressure, while the paper proposes static-like nanoscale regions.

**Claims affected.** D-02, D-03, D-04, D-05, F-01.

**What would close it.** σ²(T) at two or more temperatures at fixed pressure, or decompression and reload points.

## Topic 2: Fit model near the transition

**What the paper does.** Phase-specific FEFF models, fixed c/a, one mean-distance variant ("local-R"), linear combination of end members.

**What standard practice requires.** Where the distribution is non-Gaussian, higher cumulants (the cumulant approach of [C-007]) or a split-shell model, and the spread between models quoted.

**Assessment.** Gap for 9.7-17.6 GPa; sound elsewhere, where the EOS-fixed and local-R variants agree (D-08) and the ratio method tracks the fits (B-02, D-07).

**Claims affected.** A-04, C-04, F-01.

**What would close it.** Ratio-method first cumulant, two-distance fits, synthetic-mixture detection limit.

## Topic 3: Sample, loading and replication

**What the paper does.** One foil, one DAC loading, 13 pressures in neon; ruby gauge.

**What standard practice requires.** Purity stated where the property depends on it; pressure uncertainty; replication for an anomaly carried by one point.

**Assessment.** Gap: purity is not stated although Sec. IV says the precursor should depend on it; the 2.3% value is a single spectrum.

**Claims affected.** F-01, C-04, A-04, F-02.

**What would close it.** Purity analysis, pressure spread, a second loading.

## Topic 4: Temperature series and calibration

**What the paper does.** Eleven temperatures, simultaneous fit and independent ratio method.

**Assessment.** Sound. Two analyses agree for the second shell and to within 6 K for the first; the data lie on the Einstein curves. The quoted 1-2 K errors omit that spread.

**Claims affected.** B-01, B-02.

**What would close it.** Systematic uncertainty on θE.

## Topic 5: Simulations and their corrections

**What the paper does.** EAM Monte Carlo; MACE-MPA-0 harmonic phonons and 2-ps MD; σ² factors 1/1.93 and 0.71.

**What standard practice requires.** Validation against phase boundaries and phonons; statistical errors; corrections that act on the physical quantity in error [C-006].

**Assessment.** Gap: a factor on σ² cannot correct a frequency error at both low and high temperature; no MD errors or cell size in the main text; transition pressures do not match experiment.

**Claims affected.** E-02, E-04, E-06, E-10.

**What would close it.** Frequency rescaling or fine-tuning, block-averaged errors, free-energy boundaries.

## Topic 6: Availability

**What the paper does.** Points to Supplemental Material with a placeholder URL; no data or code statement.

**Assessment.** Gap: fitted parameters, EAM phonons, enthalpies and Tables S1-S3 cannot be seen.

**Claims affected.** B-03, E-03, E-09, F-03.

**What would close it.** Post the supplement as an ancillary file and deposit spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and supplement available | departs | Topic 6 |
| P-2 | uncertainties and origin | departs | D-06, C-01, B-02 |
| P-3 | controls and alternatives | departs | F-01, Topic 1 |
| P-4 | processing described and robust | not enough detail to tell | A-04, Topic 2 |
| P-5 | internal consistency | departs | E-02, E-10, F-12, C-05 |
| P-6 | evidence matches conclusions | departs | F-01, D-02 |
| P-7 | replication and scatter | departs | Topic 3 |
| P-8 | static against thermal disorder | departs | Topic 1 |
| P-9 | non-Gaussian distribution handling | departs | Topic 2 |
| P-10 | EXAFS-XRD distance difference | departs | C-03 |
| P-11 | simulation validation | departs | Topic 5 |
| P-12 | prior vibrational work | departs | F-07 |

## Effect on verdicts

No verdict changed.
