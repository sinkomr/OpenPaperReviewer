# Phase 5: Methods deep-dive

## Topic 1: Coincidence background subtraction
**What the paper does.** Same-pulse histogram minus the mean of offsets ±1 (Eqs. 1-5); checks in Figs. S3, S5.
**What standard practice requires.** Offset-pulse accidentals, as in [C-001].
**Assessment.** Sound for the accidentals. The signed excess and M0 are not shown (gap).
**Claims affected.** A-04, A-05, A-07.
**What would close it.** Publish M0, offset mean and difference, per temperature.

## Topic 2: The P(2) statistic
**What the paper does.** Squares the excess and divides by total counts; fits Lorentzians to it.
**What standard practice requires.** Line shapes are fitted to a quantity linear in the signal, with its errors.
**Assessment.** Gap: noise floor near 0.75, sign lost, widths depend on signal-to-noise.
**Claims affected.** A-06, B-01, C-01, C-02.
**What would close it.** Fit the signed excess with counting errors, unsmoothed.

## Topic 3: Energy resolution and energy zero
**What the paper does.** States better than 15 meV; calibrates on single-electron nodal edges.
**What standard practice requires.** A measured resolution and zero in the configuration used.
**Assessment.** Gap: neither is shown for two-electron kinetic energies. Note that the photon bandwidth enters E+ in full and cancels in E- (calculation), so E+ and E- resolutions can differ and both need stating.
**Claims affected.** A-02, A-03, B-01, C-01, D-01.
**What would close it.** Edge fits at about 7 eV on both analyzers, with the work function.

## Topic 4: Counting statistics, controls and replication
**What the paper does.** One map per temperature; bootstrap bands in Fig. 3c only; 200 K as off-state.
**What standard practice requires.** Stated counts and exposure, matched controls, repeats, errors on fitted points.
**Assessment.** Gap.
**Claims affected.** B-01, B-03, B-05, C-01, C-02.
**What would close it.** A table of exposure, coincidences and excess per temperature, and a repeat cleave.

## Topic 5: Single-electron characterization
**What the paper does.** Fermi-surface maps and a gap fit at 33 K.
**Assessment.** Sound for orientation and d-wave anisotropy; the fitted Gaussian width of Eq. (7) should be reported.
**Claims affected.** A-01, A-02.
**What would close it.** Report sigma and its uncertainty.

## Topic 6: Availability
**What the paper does.** Data on request (p.6); SI III.D says source data files accompany the SI, but none are attached to the arXiv record.
**Assessment.** Gap.
**Claims affected.** all.
**What would close it.** Deposit event-level coincidence data and analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code | departs | Topic 6 |
| P-2 | uncertainties | departs | Topics 4; C-01, C-02 |
| P-3 | energy zero | departs | A-03 |
| P-4 | matched control | not enough detail to tell | B-05 |
| P-5 | alternatives tested | departs | D-01 |
| P-6 | processing described | departs | A-06; binning, smoothing, epsilon unstated |
| P-7 | robustness to processing | departs | C-01 |
| P-8 | evidence for tier 3 | departs | B-06 |
| P-9 | text and figures agree | departs | B-02, C-03 |
| P-10 | counts and choices stated | departs | Topic 4 |
| P-11 | scatter against noise | complies for S5; not enough detail for Figs. 3, 4 | A-04, C-01 |
| P-12 | excess in counts | departs | A-07 |
| P-13 | resolution measured | departs | A-02 |
| P-14 | momentum reference | departs | B-03 |
| P-15 | other predicted features | departs | B-06 |
| P-16 | Fermi edge for resolution and zero | not enough detail to tell | A-02, A-03 |

## Effect on verdicts

No verdict changed.
