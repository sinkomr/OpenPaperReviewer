# Phase 5: Methods deep-dive

## Topic 1: dose determination

**What the paper does.** Eq. 2 with a nominal flux of 1e11 s^-1, attenuation as 0.7^N, A = 1e-4 cm², μ/ρ = 8.245 cm²/g (p3).

**What standard practice requires.** Measured flux at the sample, the true footprint, and absorbed energy. The cited source of the formula was not opened [C-004].

**Assessment.** Gap. Wrong photon energy (1.13e-15 J for 1.29e-15 J), area four times below the stated 200×200 µm beam, and inputs that give 1523 rather than 1704 Gy/s. The relative scale is sound.

**Claims affected.** A-02, A-03, and every statement quoting Gy/s.

**What would close it.** Diode measurement, beam profile, corrected table.

## Topic 2: WAXS processing

**What the paper does.** 100-frame averages, Lorentzian fit of the maximum, linear fit of shift against time.

**What standard practice requires.** Empty-cell and solvent subtraction, normalization by transmitted flux, stated fit model and range.

**Assessment.** Sound: the averaging and the difference between stable (24, 98 Gy/s) and changing series is very clear. Gap: no background, normalization or transmission data; the 409 Gy/s shift is visibly curved, not linear; widths depend on background.

**Claims affected.** B-03, B-04, B-05, B-06, C-07.

**What would close it.** Transmission against time and background-subtracted difference curves.

## Topic 3: controls

**What the paper does.** A fresh spot for each series and low-flux series as internal controls (sound).

**What standard practice requires.** Controls that lack the claimed ingredient.

**Assessment.** Gap: no water, empty-cell, uncrosslinked-polymer or scavenger series; the 98 Gy/s SAXS control itself drifts upward by 37-78 %.

**Claims affected.** C-02, C-05, C-06, C-07, C-08.

**What would close it.** The four control series at the same fluxes.

## Topic 4: radiolysis and gas

**What the paper does.** Considers heating and drying (p5-6).

**What standard practice requires.** For aqueous samples, solvent radiolysis. Yields were not verified in this run [C-011].

**Assessment.** Gap. A recalled H2 yield of about 4.7e-8 mol/J and the nominal 0.4-1.7 MGy give 0.02-0.08 mol/L H2, above solubility; bubbles would lower the water peak and move material. This is a hypothesis: it is falsified if the spot transmission stays constant and inspection shows no gas.

**Claims affected.** C-07, C-08, D-06, E-05.

**What would close it.** Transmission trace and microscopy.

## Topic 5: XPCS two-time analysis and fits

**What the paper does.** Two-time maps at one q for four rates (sound display of non-stationarity), cuts and double-exponential fits for 1704 Gy/s.

**What standard practice requires.** Intensity drift and static background treated, baseline and contrast stated, times within the delay window, q dependence.

**Assessment.** Gap. Delay window 350-700 s against τ of 3360-4390 s; baseline and β not given; missing minus sign in the two-component formula; one q only; 835 Gy/s colour scale saturates below 0.12.

**Claims affected.** D-02, D-04, D-05, D-06, E-01 to E-05.

**What would close it.** A full fit table, τ(q), and a common delay window.

## Topic 6: statistics and availability

**What the paper does.** One series per rate; dose-rate errors of 15 %; fit error bars.

**What standard practice requires.** Replicate spots and shared data.

**Assessment.** Gap: no replicates, the 15 % is unexplained, data link is a placeholder, SI missing.

**Claims affected.** B-07, D-07, E-02, F-02.

**What would close it.** Repeats, a deposit and the SI.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code | departs | F-02 |
| P-2 | Calibration and uncertainty | departs | A-03, B-04 |
| P-3 | Control for the effect | departs | C-02, Topic 3 |
| P-4 | Alternatives tested | departs | C-05 to C-08 |
| P-5 | Processing stated | not enough detail to tell | Topics 2, 5 |
| P-6 | Values agree and recompute | departs | A-03, B-06, D-05 |
| P-7 | Figures match text | departs | B-06, D-02; Fig. 4 caption |
| P-8 | Conclusions matched to results | departs | C-06, D-05 |
| P-9 | Replicates and scatter | departs | Topic 6 |
| P-10 | Dose area and absorption | departs | Topic 1 |
| P-11 | Solvent radiolysis | departs | Topic 4 |
| P-12 | Drift and artefacts before XPCS | not enough detail to tell | D-06, E-05 |
| P-13 | Times within delay window | departs | E-03 |
| P-14 | Heterodyne test | departs | D-03, D-06 |

## Effect on verdicts

No verdict changed.
