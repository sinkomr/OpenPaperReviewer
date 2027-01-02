# Phase 5: Methods

## Topic 1: c-axis compression and strain calibration

**What the paper does.** A 90 µm platelet between sapphire plates, bonded on one side; force from the FC100 sensor, displacement of the plates by image correlation (Fig. 1(e-h), Sec. III).

**What standard practice requires.** A stated correction for series compliance, a reversibility check, and an uncertainty on the strain. No outside benchmark was opened for this item; it is judgement.

**Assessment.** Sound: the force zero is well defined, and strain is measured, not inferred from stack voltage. Gap: the correction from a raw slope near 26 GPa to 35 GPa is only in the missing supplement; whether the ε values of Figs. 2-4 are corrected is not stated; the stress-strain loop is wide; Fig. 1(h) is labelled 70 K and captioned 100 K; no strain-release data are shown.

**Claims affected.** A-03, C-10, C-11.

**What would close it.** The correction with its inputs, and Tc and TCDW plotted against stress as well as strain, loading and unloading.

## Topic 2: Extraction of Tc and TCDW

**What the paper does.** 50% resistance for Tc (six strains); dρ/dT peak for TCDW (two strains), lower feature at high strain.

**What standard practice requires.** A consistent marker and several strains for a slope, as in the a-axis study of Qian et al., which fits a series of strains [C-002].

**Assessment.** Sound for Tc: large, monotonic, two current directions. Gap for TCDW: one loaded state, inhomogeneous response, peak at 87 K against a quoted TCDW of 94 K.

**Claims affected.** B-05, C-04, C-09.

**What would close it.** A strain series through the CDW transition.

## Topic 3: Symmetry decomposition

**What the paper does.** Solves two linear combinations (platform in-plane strain, c-axis compression) using DFT Poisson ratios (Eqs. 1-5).

**What standard practice requires.** Strain components consistent with the mounting boundary conditions, and error propagation [C-001], [C-003].

**Assessment.** Sound in design: the two geometries have very different εzz/εA1g,1, so the system is well conditioned. Gap: εzz on the platform should be -(c13/c33)(εxx+εyy) = -0.34 εxx with the cited constants, not -0.28 εxx; no uncertainties; in-plane slopes not printed; Table I pressure derivatives not reproducible from the stated numbers.

Sensitivity of Table I (K/%) to the in-plane out-of-plane ratio ν in εzz = -ν εxx, by the review's calculation a1 = (ka + ν kc)/(0.34 - 0.10 ν), a2 = kc + 0.10 a1, with ka, kc back-solved from Table I (x row):

| ν | a1 (Tc) | a2 (Tc) | a1 (TCDW) | a2 (TCDW) |
|---|---|---|---|---|
| 0.20 | +1.06 | -3.79 | -35.5 | 13.3 |
| 0.28 | +0.09 | -3.89 | -32.1 | 13.6 |
| 0.34 | -0.67 | -3.97 | -29.5 | 13.9 |
| 0.40 | -1.47 | -4.05 | -26.7 | 14.1 |

The TCDW columns depend strongly on the in-plane slope, which is not printed.

**Claims affected.** A-04, A-05, C-07, C-09.

**What would close it.** Measured strain components, printed slopes, conversion formulas, propagated errors.

## Topic 4: Elastoresistivity extraction and rho0 subtraction

**What the paper does.** Montgomery ρxx, ρyy; linear slopes; division by ρ - ρ0 with ρ0 from ρ0 + AT^2 (Fig. 4(c)).

**What standard practice requires.** Raw sweeps and extracted coefficients that agree; ρ0 treatment shown [C-001].

**Assessment.** Sound: in-plane sweeps of Fig. 3(a,b) reproduce Fig. 4(a) (by the review's reading: 27, 34, 9 against about 28, 34, 9 at 80, 90, 96 K); single-crystal ρxx and ρyy remove the two-bar transmission problem. Gap: c-axis sweeps of Fig. 3(c,d) give -m' of about 10.5, 4.6, 1.0 at the same temperatures against 9.7, 2.7, -0.3 in Fig. 4(b,d); the symmetry-forbidden xx - yy channel is about -1, not 0; Fig. 2(a,b) indicates a strain-dependent ρ0; legend and text disagree on the sign convention of m'.

**Claims affected.** D-03, D-04, D-05, D-06, D-08.

**What would close it.** Raw coefficients, ρ0 at each strain, fitted slopes overlaid on Fig. 3 at 88-96 K.

## Topic 5: Power-law analysis

**What the paper does.** Four-parameter fits of -m'(T) and -m13(T) (Fig. 4(d,f)).

**What standard practice requires.** A transition temperature fixed or tested independently, a stated window and uncertainties.

**Assessment.** Gap. Fitted temperatures 92.11 and 90.06 K against 94 K; review refit gives β of 0.64-0.70 at TCDW = 94 K; the transition is first order [C-001], [C-007].

**Claims affected.** D-09.

**What would close it.** Fits with TCDW from the same crystal and a model for the measured quantity.

## Topic 6: Samples, statistics and availability

**What the paper does.** Describes crystal shapes; no count of crystals, no error bars on Table I or on most points of Fig. 4, no data statement, supplement referred to but not supplied.

**What standard practice requires.** Number of independent samples, uncertainties, data access.

**Assessment.** Gap. In-plane and c-axis results come from different crystals by construction.

**Claims affected.** A-05, C-09, D-08, D-09.

**What would close it.** The supplement, sample count, data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability statement | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | C-09; Topic 3 |
| P-3 | Uncertainties stated | departs | Topic 6 |
| P-4 | Uncertainties carried through | departs | Topic 3 |
| P-5 | Force and strain calibration | not enough detail to tell | Topic 1 |
| P-6 | Controls, release, forbidden channel | departs | Topics 1, 4 |
| P-7 | Alternatives tested | departs | B-06, D-04 |
| P-8 | Processing steps described | not enough detail to tell | Topic 4 |
| P-9 | Robust to analysis choices | departs | C-07, D-09 |
| P-10 | Independent lines of evidence | not enough detail to tell | B-01, D-08 |
| P-11 | Conclusions match results | departs | C-06, D-09 |
| P-12 | Agreement with pressure data | departs | C-08 |
| P-13 | Internal consistency | departs | Topics 1, 4; C-10 |
| P-14 | Derived numbers recompute | departs | C-09, C-10 |
| P-15 | Figures show what text says | departs | D-05 |
| P-16 | Sample number | departs | Topic 6 |
| P-17 | Points enough for fits | departs | B-05, D-09 |
| P-18 | Strain measured and homogeneous | not enough detail to tell | Topic 1 |
| P-19 | TCDW marker and strain series | departs | Topic 2 |
| P-20 | Forbidden channel zero | departs | Topic 4 |
| P-21 | Out-of-plane strain condition | departs | Topic 3 |

## Effect on verdicts

No verdict changed.
