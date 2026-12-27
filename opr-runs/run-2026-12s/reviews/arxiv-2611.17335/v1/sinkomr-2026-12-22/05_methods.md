# Methods deep-dive

## Topic 1: trRIXS acquisition and drift

**What the paper does.** Run-by-run references, standard errors across 35 runs, phase-cavity timing correction and selection (p12–13).
**What standard practice requires.** Protection against drift (unverified judgement, P-7, P-21).
**Assessment.** Sound: run-matched differences, disclosed exclusions (16 of 240), stated time-resolution budget. Gap: delays are stepped in a fixed order with the reference first; the −10 ps control only tests the shortest lag.
**Claims affected.** C-01, C-02, C-06.
**What would close it.** Randomised delay order or interleaved references; intensity stability trace.

## Topic 2: separation of signal from background and elastic changes

**What the paper does.** Fixed-window integrals of difference spectra (p13).
**What standard practice requires.** Separation of overlapping contributions (unverified judgement, P-19).
**Assessment.** Gap: the pump-induced change is positive over about +0.75 to −0.3 eV (Fig. S2); the windows include whatever tails this carries. No background or elastic subtraction on the gain side.
**Claims affected.** C-01, C-02, C-03, B-01, B-04, E-01.
**What would close it.** A global fit with elastic, resolution-tail, background, 1M and 2M terms; show raw and decomposed.

## Topic 3: absolute size of the signal

**What the paper does.** Estimates n_mag (Note 2) but does not compare it with the gain-side weight.
**What standard practice requires.** A consistency check of excitation density (unverified judgement, P-18).
**Assessment.** Gap: see C-01; the estimate suggests the weight exceeds what 1.2×10⁻³ magnons per Ni would give, unless concentrated near Q0.
**Claims affected.** C-01, E-01.
**What would close it.** A calculated cross-section for the estimated population, with a measured absorbed fluence.

## Topic 4: fluence, pump-energy and temperature controls

**What the paper does.** One fluence per pump energy; 1.20 eV as comparison; one temperature.
**What standard practice requires.** Fluence dependence (unverified judgement, P-17).
**Assessment.** Gap. The 1.20 eV comparison is useful but differs in spot, duration and angle.
**Claims affected.** A-02, B-02, C-07, E-01.
**What would close it.** Fluence series; off-resonant mid-infrared pump; static temperature series.

## Topic 5: fitting and statistics

**What the paper does.** Run-level standard errors and bootstrap; single-exponential fit (p14).
**What standard practice requires.** Model dependence reported (unverified judgement, P-4, P-15).
**Assessment.** Sound for the 1M width. Gap for the 4 ps maximum and τ (refit in C-02, C-03).
**Claims affected.** C-02, C-03, C-10.
**What would close it.** Denser delays; offset fitted; alternative models reported.

## Topic 6: calibration, characterisation and availability

**What the paper does.** Resolution from carbon tape, time zero from InGaAs, XRD and Raman at room temperature, data deposit DOI.
**What standard practice requires.** Calibration and data access (P-1, P-5).
**Assessment.** Sound in description; the deposit was not opened here; no analysis code stated.
**Claims affected.** C-12, E-06.
**What would close it.** Deposited raw spectra with analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data deposited | not enough detail to tell | E-06 |
| P-2 | Analysis reproducible | complies | Topic 6 |
| P-3 | Uncertainties stated | departs | C-09; Topic 5 |
| P-4 | Model uncertainty propagated | departs | C-03 |
| P-5 | Calibrations described | complies | C-12 |
| P-6 | Null comparison | departs | B-01, C-07 |
| P-7 | Drift protection | departs | Topic 1 |
| P-8 | Alternatives measured | departs | B-05, E-01 |
| P-9 | Processing and robustness | departs | Topic 2 |
| P-10 | Evidence proportionate | departs | E-01 |
| P-11 | Conclusions match results | departs | C-04, E-04 |
| P-12 | Consistency | departs | C-05, C-09 |
| P-13 | Panels independent | complies | Fig. 3a reuses the same −15 ps data as stated |
| P-14 | Replication unit | complies | Methods p12 |
| P-15 | Effects versus error | departs | C-02, C-10 |
| P-16 | Exclusions disclosed | complies | Methods p13 |
| P-17 | Fluence dependence | departs | Topic 4 |
| P-18 | Weight versus density | departs | Topic 3 |
| P-19 | Signal separation | departs | Topic 2 |
| P-20 | Window isolates feature | departs | B-04 |
| P-21 | Time zero and drift | complies | C-12 |

## Effect on verdicts

No verdict changed.
