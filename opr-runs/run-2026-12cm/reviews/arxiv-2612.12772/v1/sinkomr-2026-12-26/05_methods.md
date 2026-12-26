# Phase 5: Methods deep-dive

## Topic 1: Design of the parameter series

**What the paper does.** One deposition per condition, 15 films; a 3 × 3 grid of O2 flow and bias with the source, and rate and flow series without it (§2.1, Table 1).

**What standard practice requires.** Replicate runs or a stated reproducibility before small differences are read as trends or as their absence, and separation of co-varying variables.

**Assessment.** The grid is sound in design and every film has XPS, FTIR, ellipsometry and loss data. Gaps: no replicate; discharge voltage, and so power at 50 A, is set by the source and rises with bias; Ar flow and pressure change between assisted and unassisted runs; all four substrate types are coated together, which is good for consistency between techniques.

**Claims affected.** B-03, B-04, E-03, E-04, E-06, G-01, G-02.

**What would close it.** Three repeats at a few grid points; bias varied at fixed discharge power and measured ion current density.

## Topic 2: XPS quantification

**What the paper does.** Monochromated XPS, cluster etching, constrained C 1s and O 1s fits, Gd from the 4d area, quantification referenced to the evaporation powder (§2.2).

**What standard practice requires.** Stated constraints, reference materials and uncertainties [C-004].

**Assessment.** Sound: cluster rather than monatomic etching, a stated exclusion of the satellite, and an explicit statement that O/Gd cannot give stoichiometry. Gaps: constraints and spectra only in a supplement that is not available; the powder reference is carbonated (38–53 at.% C); no uncertainty on fractions.

**Claims affected.** A-07, B-02, B-06, B-07, B-08, B-09.

**What would close it.** The supplement with spectra, constraints, sensitivity factors and the calibration procedure.

## Topic 3: FTIR

**What the paper does.** Ratio to the mean of two bare wafers, local linear baselines, areas per thickness (§2.2, Fig. 2).

**Assessment.** Sound, and the strongest evidence in the paper: the contrast between porous and dense films is visible in the unintegrated spectra. Gaps: no detection limit, no O–H areas, time after venting not stated.

**Claims affected.** C-01 to C-04.

**What would close it.** Detection limit, O–H areas, measurement times.

## Topic 4: Optical model and losses

**What the paper does.** Cody–Lorentz plus UV pole with several parameters fixed, EMA roughness; L = 1 − R − T on fused silica (§2.3).

**Assessment.** Sound: the common fixed parameters make films comparable, and the paper does not use ellipsometric k below the gap. Gaps: the announced transmittance check is not reported; no uncertainties on n or E04; the loss noise floor (about ±0.4 %, Fig. 7a) is near the porous-film values; error bars in Fig. 7b are undefined.

**Claims affected.** A-04, A-05, A-06, F-01 to F-07.

**What would close it.** A joint ellipsometry and transmittance fit with Urbach parameters, and measured versus calculated spectra.

## Topic 5: Film stress

**What the paper does.** Curvature before and after on two Si stripes per film, Stoney equation (§2.4).

**What standard practice requires.** Stoney within its conditions, stated uncertainty, and the measurement time and environment [C-021, not opened].

**Assessment.** Sound: measured substrate thickness, both directions, plate-like condition checked. Gaps: no table of values, one run per condition, single time point, Si only although the application substrate is fused silica.

**Claims affected.** A-08, E-02 to E-07, G-03.

**What would close it.** Stress table with times; curvature on fused silica and a Gd2O3/SiO2 stack.

## Topic 6: XRD and AFM

**What the paper does.** Grazing-incidence scans of six films; 500 nm AFM of all films (§2.4).

**Assessment.** XRD: sound substrate control; phase assignment without overlaid reference patterns, and peak positions 0.4–0.5° from the calculated (-402) line (D-02). AFM: tip sharpness monitored, which is good; number of scans per film not stated.

**Claims affected.** D-01 to D-06.

**What would close it.** Reference overlays or profile fit; scan counts and spread.

## Topic 7: Availability

**What the paper does.** Names a supplement and promises a repository on publication (p. 12).

**Assessment.** The supplement is not with v1 (no ancillary files); no code.

**Claims affected.** A-04, A-07, B-06, B-08, B-09.

**What would close it.** Upload the supplement and data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | departs | Topic 7 |
| P-2 | Uncertainties on headline quantities | departs | Topics 2, 4, 5 |
| P-3 | Calibrations and references | not enough detail to tell | A-07 |
| P-4 | Isolation of claimed causes | departs | Topic 1; G-01 |
| P-5 | Processing described and robust | not enough detail to tell | A-04, A-05 |
| P-6 | Evidence matches conclusions | departs | G-03, E-07 |
| P-7 | Agreement with literature values | departs | A-02 |
| P-8 | Internal consistency of numbers | departs | A-03, B-03, B-07, D-01, D-05 |
| P-9 | Independent depositions per result | departs | Topic 1 |
| P-10 | XPS constraints and quantification | not enough detail to tell | Topic 2 |
| P-11 | Ellipsometry validated independently | not enough detail to tell | A-06 |
| P-12 | Stoney conditions and substrate transfer | departs | Topic 5; E-03 |
| P-13 | Phase assignment against references | departs | D-02 |

## Effect on verdicts

No verdict changed.
