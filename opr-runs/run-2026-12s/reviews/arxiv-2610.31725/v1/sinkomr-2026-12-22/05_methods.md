# Phase 5: Methods deep-dive

## Topic 1: Magnetometry

**What the paper does.** ZFC and FC M(T), loops; cubic background (§3.3, Figs. 4, 5).

**What standard practice requires.** Repeat runs, FC reproduction and holder background (reviewer judgement, unverified).

**Assessment.** Gap. Loops and multiple fields are shown, which is a strength; the anomaly is absent on FC, has no replicate and no holder run.

**Claims affected.** B-02, B-03, B-04, E-03.

**What would close it.** ZFC/FC repeats on fresh aliquots, two sweep rates, empty holder.

## Topic 2: Raman acquisition

**What the paper does.** 830 nm, 0.8 mW, warming only, 3 × 60 s (§3.4).

**What standard practice requires.** Reference line, temperature calibration, heating check, cooling run (reviewer judgement, unverified).

**Assessment.** Gap. Nonresonant low-power excitation is a sensible choice; no calibration or repeat is reported.

**Claims affected.** C-06, E-09.

**What would close it.** Neon or silicon line at each temperature; Stokes/anti-Stokes temperature; cooling run.

## Topic 3: Peak decomposition and mode selection

**What the paper does.** 25 pseudo-Voigt components, 12 used (Fig. 6, Table 2).

**What standard practice requires.** Stated constraints and stability test.

**Assessment.** Gap for overlapped bands; the explicit A/B/C classification and comparison with DFT-assigned modes [C-002] is sound.

**Claims affected.** C-02, C-06, C-09.

**What would close it.** Publish per-peak errors, constraints and correlations; polarized spectra.

## Topic 4: Baseline and window

**What the paper does.** Two-parameter anharmonic fit outside windows fixed from χ (App. A.1).

**What standard practice requires.** Baseline independent of the signal region, or joint fit.

**Assessment.** Gap. Choosing windows from χ avoids tuning on Raman data, but the windows are narrower than the fitted anomaly and fitting both sides absorbs steps.

**Claims affected.** C-04, C-05, E-02, E-04, E-08.

**What would close it.** Joint fit of baseline and response; wider temperature range.

## Topic 5: Multivariate analysis

**What the paper does.** PCA, global Gaussian fit, Raman index (App. A.1).

**What standard practice requires.** Eigenvalue spectrum, residuals, null including systematics.

**Assessment.** Partly sound: the simulated null and the agreement of I(T) with PC1 are good practice; PC2 and residuals are missing, and both use the same shifts.

**Claims affected.** C-07, C-10, C-11.

**What would close it.** Show PC2, scree plot, χ².

## Topic 6: Model and model selection

**What the paper does.** Landau theory, three scenarios (§3.5, App. A).

**What standard practice requires.** Fit all candidates and compare; test against a direct probe.

**Assessment.** Derivation sound; selection by exclusion with no fitted comparison, and no check against measured LaFeO3 anisotropy [C-001].

**Claims affected.** D-05, E-01, E-02, E-03, E-07, E-11.

**What would close it.** Compare fits; neutron or Mössbauer.

## Topic 7: Availability

**What the paper does.** Data on request; no code (p. 11).

**What standard practice requires.** Deposited data and code.

**Assessment.** Gap: spectra and fit tables are needed to check the headline.

**Claims affected.** all Raman claims.

**What would close it.** Deposit spectra, peak positions with errors, M(T) files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 7 |
| P-2 | code and analysis detail | not enough detail to tell | Topic 7 |
| P-3 | internal consistency | departs | A-03, A-04, C-09, E-08 |
| P-4 | controls | departs | Topic 1; E-09 |
| P-5 | alternatives tested | departs | E-01 |
| P-6 | processing described and robust | departs | C-04; Topic 4 |
| P-7 | replication and null | departs | C-07; Topics 1, 5 |
| P-8 | model comparison | departs | E-04, E-08; Topic 6 |
| P-9 | uncertainty and calibration | departs | Topic 2 |
| P-10 | Raman calibration and repeat | departs | Topic 2 |
| P-11 | peak-fit stability | departs | Topic 3 |
| P-12 | direct spin probe | departs | E-01; D-05 |
| P-13 | magnetometry repeats and background | departs | B-02, B-03; Topic 1 |

## Effect on verdicts

No verdict changed.
