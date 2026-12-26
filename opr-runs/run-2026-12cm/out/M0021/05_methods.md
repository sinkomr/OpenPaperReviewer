# Phase 5: Methods deep-dive

## Topic 1: Calibration of the reference potential

**What the paper does.** One OCP value against an RHE in 1 M HCl at 25 °C, corrected with a Henderson junction potential (p10-11), compared with a Nernst estimate. Temperature behaviour is probed only through ferri/ferrocyanide CV.

**What standard practice requires.** Potential against an independent standard at each temperature used, several electrodes, an uncertainty (unverified judgement).

**Assessment.** Gap. Sound parts: the sign and size of the 25 °C junction correction reproduce. The theoretical value is mis-derived (Eq. 6), the pH 1 data give a different corrected value, and no temperature calibration exists.

**Claims affected.** A-05, D-01, D-02, D-03, F-01, F-02, F-03.

**What would close it.** E(T) from −40 to 80 °C against a thermostatted standard through a characterised bridge, plus a corrected theoretical value with a stated activity.

## Topic 2: Voltammetric stability and drift

**What the paper does.** 500 cycles per temperature; peak potentials to 0.01 mV; six-month drift extrapolated (Table S3).

**What standard practice requires.** Drift measured over times comparable with the claim; peak-location method and iR treatment stated (unverified judgement).

**Assessment.** Sound: all temperatures shown, cycles overlaid, full table of peak positions. Gap: one run per temperature, extrapolation method unstated and about 1500-fold, no iR correction reported, electrode identity ambiguous (p4-5).

**Claims affected.** B-01, B-04, B-06, B-07, B-08.

**What would close it.** Weeks-long records on several electrodes; a methods statement identifying the electrode in each experiment.

## Topic 3: Junction-potential calculations

**What the paper does.** Henderson with limiting conductivities, at 25 °C for HCl series and over temperature with linear α (p24-27).

**What standard practice requires.** A model with its conditions stated; [40] calls Henderson less accurate than Nernst-Planck [C-001].

**Assessment.** Sound: Tables S2 and S5 reproduce from their inputs. Gaps: printed Eq. S1 has a sum in the denominator where a difference is needed; Table S1 prints 5.29 M Cl for 5.49 M LiCl; "Figure S4" (p24) is Fig. S2; α treatment is inconsistent below 25 °C; 1 M HCl is frozen at the lower temperatures.

**Claims affected.** D-02, D-04, D-05, D-08.

**What would close it.** Correct the printed equation and table; model only liquid systems; test one low-temperature value experimentally.

## Topic 4: Electrolyte freezing and conductivity

**What the paper does.** Freezing curve (Fig. 1a, source unstated), photographs, two-plate EIS conductivity (p23).

**What standard practice requires.** Stated data source; conductivity cell calibrated with a standard (unverified judgement).

**Assessment.** Sound: three readings per temperature with spread given; liquid at −40 °C is consistent with the reported eutectic [C-003]. Gap: cell constant uncalibrated; standard deviations are the population form (0.065 Ω at 80 °C against 0.079 Ω sample); units printed as S.cm and S cm-2 mol-1.

**Claims affected.** A-02, A-03, A-04, D-09.

**What would close it.** Calibrated cell, DSC or visual freezing test, source for Fig. 1a.

## Topic 5: Surface characterisation

**What the paper does.** SEM and EDS maps and spectra on four sections of one wire.

**What standard practice requires.** Control before immersion; all peaks assigned; Li needs a sensitive method [C-005].

**Assessment.** Gap: the top-section control contains Cl; O-, Al- and Si-energy peaks are unassigned; no uncertainty on at%.

**Claims affected.** C-01 to C-04.

**What would close it.** Before/after XRD or XPS.

## Topic 6: pH series

**What the paper does.** Four solutions, 24 h each, linear fit without junction correction.

**Assessment.** Sound: long records shown, raw traces visible, correction status stated. Gap: pH 0 to 1 step departs; pH 4 excursions; no replicate; no saturated-KCl comparison although p5 announces one.

**Claims affected.** E-01, E-02, E-03.

**What would close it.** Replicated, junction-corrected series with both reference types.

## Topic 7: Availability

No data or code statement. Summary tables are in the SI; raw voltammograms, OCP records and impedance spectra are not supplied.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | departs | Topic 7 |
| P-2 | Uncertainties on headline values | departs | D-02, D-03, B-06 |
| P-3 | Calibration described | departs | D-09, Topic 4 |
| P-4 | Controls and side-by-side tests | departs | C-03, B-07, E-03 |
| P-5 | Alternatives tested | departs | C-02, C-03 |
| P-6 | Processing described and robust | departs | B-06 |
| P-7 | Conclusions match evidence | departs | F-01 to F-04 |
| P-8 | Independent lines of support | departs | D-02, C-04 |
| P-9 | Consistent electrodes, values, scales | departs | A-05, Topic 2; SHE and RHE labels |
| P-10 | Numbers recompute | departs | D-01, D-02, E-01; Tables S2, S5 comply |
| P-11 | Figures show what text says | departs | A-02, C-02, C-03, E-02 |
| P-12 | Replication | departs | B-01, D-02 |
| P-13 | Plausible scatter | not enough detail to tell | B-01 (peak location unstated) |
| P-14 | E(T) against independent standard | departs | A-05, F-02 |
| P-15 | Peak separation and iR | departs | B-04 |
| P-16 | Junction model valid and solutions liquid | departs | D-08, D-04 |
| P-17 | EDS detectability and peak assignment | departs | C-02 |
| P-18 | Conductivity cell calibration | departs | D-09 |

## Effect on verdicts

No verdict changed.
