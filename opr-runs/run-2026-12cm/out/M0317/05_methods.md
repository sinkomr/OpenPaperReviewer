# Phase 5: Methods deep-dive

## Topic 1: Reporting of methods and data

**What the paper does.** No experimental section; recipes, composition, device area, scan conditions, simulator calibration, temperature measurement and device counts are absent. Supplementary figures and tables are referred to but not supplied; the data DOI did not resolve (p. 20).

**What standard practice requires.** The ISOS consensus identifies procedural information to report for reproducibility [C-014].

**Assessment.** Gap: the work cannot be repeated or checked.

**Claims affected.** F-01, F-03, F-08, F-11.

**What would close it.** A methods section, the supplementary file and a resolving data record.

## Topic 2: J-V metrology and illumination

**What the paper does.** Box plots for both spectra, forward and reverse scans, champion tables, EQE (Fig. 3, 4h-j). Scanning both directions and showing distributions is good practice, and the AM1.5G champion tables are arithmetically consistent with 100 mW/cm².

**What standard practice requires.** Stated spectrum, irradiance and calibration.

**Assessment.** Gap: "AM0" efficiencies are normalised to about 85 mW/cm² against 1367 W/m² for AM0 [C-004]. EQE-integrated JSC (about 20 mA/cm² for control) and J-V JSC (18.8) agree to about 6 %.

**Claims affected.** C-05, C-06, F-01.

**What would close it.** Measured source spectrum at the sample, Pin, mismatch factor.

## Topic 3: In-situ thermal cycling

**What the paper does.** Tracks PCE in situ under light and vacuum over one ramp per device type and then remeasures (Fig. 4). Measuring in situ, not only before and after, is the strongest part of the work.

**What standard practice requires.** Replicates, device temperature, stated bias and history; the ISOS consensus sets out procedures and reporting for stability tests [C-014].

**Assessment.** Gap: one trace per group; no control for time under light in vacuum at RT; temperature coefficients are two-point values; Post bars disagree with trace end points.

**Claims affected.** D-02, D-06, D-07, F-02, F-03, F-04.

**What would close it.** Several devices per group in one run, an isothermal light-soak control, reversible-range fits.

## Topic 4: XRD strain analysis

**What the paper does.** Compares (100) positions between separate films.

**What standard practice requires.** An internal reference and several reflections; in-plane strain from tilt-dependent measurements [C-006].

**Assessment.** Gap: the shifts are rigid offsets (claim B-02).

**Claims affected.** B-02, E-02, E-05, F-06.

**What would close it.** sin²ψ measurement with a standard.

## Topic 5: PL, dark J-V and transient analysis

**What the paper does.** Steady-state PL, fitted dark J-V, TPC, VOC against intensity.

**What standard practice requires.** Lifetime or quasi-Fermi-level splitting to separate extraction from recombination [C-003]; stated fit models and windows.

**Assessment.** Gap: PL read in opposite ways at p. 7 and p. 18; 9.4 µs time constant (a Minor point) inconsistent with the plotted decay; control Post dark curve incompatible with its retained FF.

**Claims affected.** B-03, E-06, E-07, E-08, E-10.

**What would close it.** TRPL/PLQY, raw transients, identified devices measured at all stages.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | claim F-11; Topic 1 |
| P-2 | Uncertainties and calibration | departs | Topics 1, 2 |
| P-3 | Controls under same conditions | departs | claim F-08; Topic 3 |
| P-4 | Alternatives tested | departs | claims D-05, F-05 |
| P-5 | Processing described and robust | departs | claims D-06, E-08 |
| P-6 | Evidence proportionate to headlines | departs | claims F-02 to F-07 |
| P-7 | Internal consistency | departs | claims C-02, C-06, D-02, D-04 |
| P-8 | Separate panels, separate data | complies | Fig. 2 and Fig. 5 images and traces differ on inspection |
| P-9 | Device numbers stated | departs | Topics 1, 3 |
| P-10 | Irradiance for each PCE | departs | claim C-05; Topic 2 |
| P-11 | Strain geometry and sign | departs | claim B-02; Topic 4 |
| P-12 | PL separation of processes | departs | claim B-03; Topic 5 |
| P-13 | Stability procedure reporting | departs | Topic 3 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are logged in `07_verification.md`.
