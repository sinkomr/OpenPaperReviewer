# Phase 5: Methods deep-dive

## Topic 1: Absolute PLQY on 2D stacks

**What the paper does.** PL at 77 K with a 633 nm He-Ne, ×50 NA 0.6 objective, ≈ 1.2 µm spot (p. 8); PLQY "calculated" per Supplementary Note 2; collection efficiency of the home-built system measured (Author contributions, p. 11). Monolayer MoSe2 is measured in the same device region as the heterostructure (Fig. 2a).

**What standard practice requires.** Absorbed photons from a stated absorptance (including substrate/PEA interference at 633 nm), collection efficiency at the emission wavelength with its uncertainty, and a calibration against a reference emitter; an error bar on each PLQY (P-24; benchmark [21] unopened, C-010).

**Assessment.** Gap. No formula, absorptance, collection value or error bar is in the main text; the headline numbers rest on a correction of ×3.3 (2.5–4.6) between the raw integrated PL ratio (10.8) and the PLQY ratio (≈ 36) in Fig. 2a/2c (group C cross-check), and on the monolayer's own PLQY (0.6%). The consistency of the numbers across figures is otherwise good: mean 35.2% (Fig. 2f) against ≈ 33% at 1 µW (Fig. 2c), and 59–70 times the monolayer and WSe2/MoSe2 means.

**Claims affected.** C-03, C-06, C-07, C-08, D-04, F-01, F-02.

**What would close it.** Note 2 with absorptance, collection efficiency and uncertainty, and a reference emitter.

## Topic 2: IX identification (PL, PLE, TRPL, TA)

**What the paper does.** A broad band at ~1.45 eV, PL map, PLE (Fig. S2), power dependence (Fig. 2b, S3), TRPL (Fig. 1e) and TA at 77 K on a different stack (hBN/MoSe2/PEA on quartz) (pp. 3–4, 8).

**What standard practice requires.** Several independent criteria, including a test against localized or trap emission [C-001] (P-25).

**Assessment.** Sound for interlayer origin: long-lived, power-blueshifting emission present only in the overlap, with intralayer quenching of ≈ 4–6× (Fig. 2a), TRPL in the IX range [C-001, C-004]. Gap for the nature of the state: the only test against defect emission is a micrometre-scale map (B-05), and the TA bleach is not visible at the printed scale (B-08).

**Claims affected.** B-03 (Supported), B-04, B-05, B-06, B-08, B-09.

**What would close it.** Fig. S2 and S4, power saturation over four decades, and a bare-PEA TA control.

## Topic 3: Peak decomposition and the efficiency ratio (Fig. 2d, 2e)

**What the paper does.** Single-peak Voigt fits per IX (Fig. S9); the ratio of IX_T/P to IX_T/T built from bilayer-region intensities with absorption and charge-transfer corrections (Note 3) (pp. 4–5).

**What standard practice requires.** An intensity ratio divided by the ratio of absorbed power and of formation yields, with the uncertainty of each (P-3, P-4, P-9, P-11).

**Assessment.** Gap. The raw bilayer integrated ratio is ≈ 36; the plotted values (116–298) are ≈ 7 times that at 12.5 µW through a model not shown; in the trilayer region the 1.40 eV band is larger than the 1.47 eV shoulder (D-01).

**Claims affected.** D-01, D-02, D-03.

**What would close it.** Note 3 and the Voigt decomposition of the trilayer spectrum.

## Topic 4: Linewidth fit for the Huang–Rhys factor (Fig. 3e)

**What the paper does.** FWHM of IX bands against temperature (80–180 K for IX_T/P, 80–220 K for IX_T/T), fitted with FWHM = 2.36 √S ħω √coth(ħω/2k_BT) (p. 6), citing [29].

**What standard practice requires.** A temperature range reaching below ħω/2k_B to separate S from ħω, or an independent measure of the mode; a check of the method on a system with S known by another route [C-002]; stated uncertainty for both parameters (P-26).

**Assessment.** Fit reproduced from my digitization (S = 17.5 ± 2.4, ħω = 11.6 ± 1.4 meV, correlation −0.998). Gap: the 80 K lower limit leaves S and ħω degenerate (acceptable S = 13–27 for ħω = 8–15 meV); a straight line or an LO-phonon law fits the 11 points as well; the control S = 0.4 differs from the 1.6–3.1 of the nearest published value [C-002].

**Claims affected.** E-07, E-08, E-09, E-10, E-11.

**What would close it.** FWHM(T) from ≈ 4 K, a Raman measurement of the mode, and the control on a stack with S measured by phonon replicas.

## Topic 5: DFT and ROKS

**What the paper does.** VASP, PBE-GGA with D3, 500 eV, a 3×3×1 k-grid on a strained (3.6% mismatch) 19.853 × 8.738 Å supercell with one PEA sheet; ROKS for the excitonic polaron (p. 8; Note 4 not supplied).

**What standard practice requires.** The calculated emission and absorption energy compared with the measured ones, size convergence for a localized state, and a statement of spin–orbit treatment and layer number (P-27, P-29).

**Assessment.** Gap. The CC diagram implies emission at ≈ 0.98 eV for the relaxed state and absorption at 1.47 eV, against a measured band at 1.45 eV; the paper does not compare. The fitted ħω (11.3 meV) differs from the calculation's ground-state curvature (≈ 18 meV); the localization is at most supercell-sized and the hole density repeats along the periodic direction (E-04).

**Claims affected.** B-01 (Supported), E-01 to E-06.

**What would close it.** Note 4, the calculated oscillator strength and momentum content of the relaxed state, and a larger-cell calculation.

## Topic 6: Statistics, replication and selection

**What the paper does.** 34 MoSe2/PEA devices, 27 WSe2/MoSe2 (9 with detectable IX), an unstated number of monolayer MoSe2 (≈ 15 points in Fig. 2f); one device per combination in Fig. 4; two trilayer devices; means without standard deviations (pp. 4–5, 7).

**What standard practice requires.** The number of independent samples, the inclusion rule, and spreads (P-20, P-22, P-23).

**Assessment.** Partly sound: the 34-device statistics with a stated unit and stated selection of the nine WSe2/MoSe2 devices is good practice for the headline comparison. Gap: no standard deviations, no count for the monolayer, one device each in Fig. 4, and a reproducibility argument on a log-spread (C-09).

**Claims affected.** C-06, C-09, D-03, D-04, F-01, F-02.

**What would close it.** A device table with PLQY per device, and counts in Fig. 4b.

## Topic 7: Availability of data and supplementary material

**What the paper does.** "available within the paper and the Supplementary Materials", "additional data … upon reasonable request" (p. 11). The supplement (Figs. S1–S12, Notes 1–4) holds the PLQY method, the efficiency model, the calculation details, PLE, TA controls and the temperature series.

**What standard practice requires.** Data in a repository and a described analysis (P-1, P-2).

**Assessment.** Gap for this review: the method of each headline quantity is in material that was not available (no ancillary files on arXiv); no repository or code is named.

**Claims affected.** B-04, B-08, C-03, C-06 to C-08, D-02, E-05, E-06, E-10, F-02.

**What would close it.** The supplement, per-device data and the fitting code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis detail | departs | Topics 1, 3, 5, 7 |
| P-3 | Uncertainty on headline quantities | departs | C-06, D-02, E-07; Topics 1, 3 |
| P-4 | Uncertainty carried into derived values | not enough detail to tell | C-06, D-02; Topics 1, 3 |
| P-5 | Calibration described | not enough detail to tell | C-06; Topic 1 |
| P-6 | Control comparison | departs | B-08, B-09; Topic 2 |
| P-7 | Protection against expectation | not enough detail to tell | C-09; Topic 6 |
| P-8 | Alternatives tested | departs | B-05, B-06, E-01, E-11 |
| P-9 | Processing steps described | departs | D-01, D-02; Topic 3 |
| P-10 | Unprocessed data available | not enough detail to tell | Topic 7 |
| P-11 | Robustness to processing choices | departs | E-07, D-02; Topics 3, 4 |
| P-12 | Evidence proportionate to tier-3 claims | departs | C-06, C-08, D-03 |
| P-13 | Independent lines of evidence | departs | E-01, F-03 |
| P-14 | Conclusions matched to results | departs | A-05, E-01, F-04, G-02 |
| P-15 | Values beyond established limits | complies | C-06 (a PLQY of 35–65% is below the 100% limit; no benchmark opened) |
| P-16 | Same samples and values everywhere | departs | A-02 (two vs "two to three" orders), C-01 (150 vs 121 vs 139 meV), Topic 6 |
| P-17 | Numbers recomputable | complies | C-07 (35.2/0.6 = 58.7), D-04 (70, 59), E-07 (fit reproduced); the S·ħω against E_d question is E-06 |
| P-18 | Figures show what the text says | departs | B-08 (bleach not visible), D-01, D-05, F (hidden traces in Fig. 4a) |
| P-19 | Separate measurements show separate data | complies | Figs. 1d, 2a, 2d show different spectra; no duplicate panels found |
| P-20 | Independent samples stated | departs | C-09, F-01, F-04; Topic 6 |
| P-21 | Effect sizes with intervals | departs | C-06, C-07; Topic 6 |
| P-22 | Selection and inclusion disclosed | departs | Fig. 4 shows one representative device per stack; D-03/D-04 do state the nine of 27 |
| P-23 | Scatter fits the measurement | complies | Fig. 3e points scatter ≈ 2 meV about the fit, in line with digitizing noise; Fig. 2f scatter is broad, as expected for devices |
| P-24 | Absolute PLQY method | departs | C-03, C-06; Topic 1 |
| P-25 | IX identification criteria | departs | B-05 (nature of the state); interlayer origin is supported, B-03 |
| P-26 | FWHM(T) fit separates S and ħω | departs | E-07, E-09, E-10 |
| P-27 | STE identification and energy consistency | departs | E-01 |
| P-28 | TA hole transfer controls | departs | B-08, B-09 |
| P-29 | DFT/ROKS compared with measurement | departs | E-04, E-05, E-06 |

## Effect on verdicts

No verdict changed after this phase. The topics confirm the claim-by-claim findings and group them: the missing supplement (Topics 1, 3, 5, 7), untested alternatives to a self-trapped IX (Topics 2, 4, 5), and selection and statistics (Topic 6).
