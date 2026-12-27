# Phase 5: Methods deep-dive

## Topic 1: Availability and description of methods
**What the paper does.** Section 4 only points to Supplemental Information, which is not on arXiv; data "on request" (p.15).
**What standard practice requires.** Fabrication, electrical protocol and calculation settings stated, device area and read conditions given (reviewer's judgement; [C-009] abstract only, which names no items).
**Assessment.** Gap: recipe, layer thicknesses of PMMA and SnO2, electrode area, sweep rate and step, read voltage, pulse timing, EIS amplitude and frequencies, device counts, DFT settings are all absent.
**Claims affected.** A-02, B-01, B-02, B-11, C-02, D-06, E-03.
**What would close it.** Post the SI and data.

## Topic 2: I-V switching metrics and statistics
**What the paper does.** Cycle histograms for three conditions (Fig. 2c,d,f); Gaussian fits; no device counts.
**What standard practice requires.** Per-cycle data combined over several devices [C-008], with state resistances at a stated read voltage (reviewer's judgement).
**Assessment.** Mixed. Cycle numbers above 1000 are a strength. Gaps: no device-to-device statistics; a fit that omits a populated bin (B-04); ON/OFF never extracted (B-11); variation comparison contradicted (B-07).
**Claims affected.** B-04 to B-11.
**What would close it.** Cumulative distributions over several devices with extraction rules.

## Topic 3: Compliance, series resistance and area
**What the paper does.** CC 100 and 50 mA; no area, no series resistance.
**What standard practice requires.** Compliance that actually limits current, and area given (reviewer's judgement).
**Assessment.** Gap. In Fig. 2a the current stays below 100 mA; in Fig. 2e the 100 mA trace seems to pass it (read +/-20 mA). LRS resistance of about 12 ohm (0.1 V / 8 mA, Fig. 5) means contact and lead resistance could be a large part of the measured voltage (hypothesis; lead resistance is not given). If so, V_RESET shifts with current as well as with filament state.
**Claims affected.** C-01, C-06, E-02.
**What would close it.** Measured series resistance, four-terminal or shorted-device reference, current-time record.

## Topic 4: Impedance spectroscopy
**What the paper does.** Dark spectra at 0-0.5 V (Fig. 5c,d).
**What standard practice requires.** A system that stays stationary during the sweep, tested [C-007].
**Assessment.** Gap: bias at or above V_SET, no Kramers-Kronig test or DC-current log. Capacitance normalisation area is not stated.
**Claims affected.** E-05, E-06.
**What would close it.** See E-05.

## Topic 5: Mechanism controls
**What the paper does.** PMMA and SnO2 stacks; compliance; thickness.
**What standard practice requires.** A control that removes the proposed species or changes area.
**Assessment.** Gap: no inert electrode, area scaling, temperature dependence, imaging of filaments, or unswitched aged control. The PMMA-free failure is a useful observation but its data are missing.
**Claims affected.** C-05, C-07, C-08, D-02, F-04.
**What would close it.** Au/Pt top electrode; area series; aged unswitched electrode.

## Topic 6: DFT defect and migration calculations
**What the paper does.** 64-atom SQS, 16 V_Ag, 3 Ag_i sites, 33 Ag and 3 Bi paths (p.4, Fig. 1).
**What standard practice requires.** Stated chemical potentials, corrections and reference cell [C-014].
**Assessment.** Sound in sampling many local environments; the disorder spread is reported. Gaps: negative formation energies imply a negative Frenkel energy (A-03); other defects absent (A-04).
**Claims affected.** A-02 to A-04, A-08.
**What would close it.** Frenkel energy check, full defect set, settings.

## Topic 7: Internal consistency
**What the paper does.** V_SET quoted as ~0.08 V (abstract), ~0.10 V (p.6), 0.21 and 0.176 V (Fig. 2), 0.08-0.10 V for thin (p.11); SnO2 V_SET 0.54 V in text vs 0.588 V in Fig. 2d, V_RESET -0.76 vs -0.649 V.
**What standard practice requires.** One value per quantity and condition, or an explanation.
**Assessment.** Gap. Also "Figure 5F" for 5d, a Fig. 6(e) caption with no panel (e), "LHS" for LRS, "chrematistics", duplicate refs [38]/[44].
**Claims affected.** B-10, B-03.
**What would close it.** Correction of the values and labels.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 1 |
| P-2 | Methods repeatable | departs | Topic 1 |
| P-3 | Uncertainties stated | departs | B-11, A-07; sigma only for voltages |
| P-4 | Controls present | departs | Topic 5 |
| P-5 | Alternatives measured | departs | Topic 5; C-06, E-05 |
| P-6 | Processing described | not enough detail to tell | Topic 1; B-04 |
| P-7 | Evidence in proportion | departs | D-04, G-05 |
| P-8 | Conclusions match results | departs | B-10, B-11, F-04 |
| P-9 | Consistent values | departs | Topic 7 |
| P-10 | Figures match text | departs | B-06, E-04, F-03 |
| P-11 | Device numbers stated | departs | B-05 |
| P-12 | Distributions consistent | departs | B-04, B-07 |
| P-13 | Endurance and device statistics | departs | F-01 |
| P-14 | Read voltage, compliance, area | departs | B-11, F-02 |
| P-15 | EIS stationarity | departs | E-05 |
| P-16 | DFT reference and chemical potentials | not enough detail to tell | A-02, A-03 |
| P-17 | Nanobattery considered | departs | D-02 |

## Effect on verdicts

No verdict changed.
