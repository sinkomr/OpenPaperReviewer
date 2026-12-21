# Phase 5: Methods deep-dive

## Topic 1: Heavy-ion ToF-ERDA as used

**What the paper does.** 45 MeV I from a 6 MV tandem, 40.6° scattering angle, 20.3° incidence and exit, ≈ 5 mm² beam (pp. 4, 7); profiles plotted in at.% vs 10^15 at./cm² (Figs. 2–3). Fig. 2 gives nine elements; Fig. 3 gives Li only.

**What standard practice requires.** A stated depth resolution at the depth of interest, the analysis code and stopping powers, and a beam-damage check, because ToF-ERDA damages battery films more than other ion-beam methods [C-002]; the paper's facility references [15], [16] were not opened [C-009].

**Assessment.** Sound: heavy-ion ToF-ERDA is the right tool for multi-element light-element profiling, the geometry is stated, and Fig. 2 resolves the stack (B-01) with Li/Co ≈ 1 in the cathode, a sign that quantification is consistent. Gap: no resolution value (Fig. 2 transitions are 500–750 × 10^15 at./cm² wide); no code, stopping-power or background statement; no fluence, beam current or spot information; Fig. 3's ≈ 2 at.% Li floor down to 6250 is not explained.

**Claims affected.** A-04, B-03, C-01, C-02, E-02, E-04.

**What would close it.** Resolution at the LCO/LAGP depth; per-measurement fluence and spot; a 0 V fluence series; the analysis code and parameters.

## Topic 2: NDP as used, and consistency between NDP and ERDA

**What the paper does.** NDP at LVR-15 HK3, 6 × 10^7 n cm−2 s−1, calibrated against NIST SRM 2137, once before biasing, giving 2.21 ± 0.08 × 10^16 Li/cm² (p. 4). The value is used to convert the ERDA fraction to absolute numbers (p. 5) and to "link" the profiles to the inventory (p. 8).

**What standard practice requires.** State the analysis (6Li or total, isotopic abundance, area) and show the spectrum [C-008, unverified]; cross-check the inventory against the other technique.

**Assessment.** Gap. The NDP value is 15–23 times below the ERDA Li integral of the same paper (A-03). NDP was not repeated after biasing, so it cannot support conservation (E-01). The calibration reference is stated, which is sound practice.

**Claims affected.** A-03, D-01, D-02, E-01, C-04.

**What would close it.** NDP spectrum and analysis, NDP after the bias sequence, and an explicit NDP–ERDA comparison for the same sample.

## Topic 3: Sample preparation and characterization

**What the paper does.** Ion-beam sputtering at LEIF onto polished polycrystalline Al2O3 at room temperature; total ≈ 450 nm; "amorphous" (p. 3).

**What standard practice requires.** Layer thicknesses, measured compositions and a structural check for a claimed amorphous state (P-30, unverified judgement).

**Assessment.** Sound: the stack sequence is confirmed by Fig. 2 and its total areal density is consistent with 450 nm (A-02). Gap: no individual thicknesses, no structural data (A-01), no statement of how many samples were made.

**Claims affected.** A-01, E-06.

**What would close it.** XRD or electron diffraction and cross-sectional microscopy of a companion sample.

## Topic 4: Biasing protocol and electrical controls

**What the paper does.** "+1 V to the anode", removal, "−1 V" (pp. 4–6); Fig. 3 title "during biasing".

**What standard practice requires.** Contacts, polarity convention, step duration, the current or charge passed, open-circuit voltage before and after, impedance [C-010, unverified]; and, for a space-charge interpretation, a check that the displaced charge is compatible with electrostatics (P-29).

**Assessment.** Gap, and the one with the largest effect on interpretation. No electrical quantity is reported. The polarity convention is not defined, and as written ("+1 V to the anode") the observed Li motion is opposite to simple Li+ electromigration (C-01). The displaced charge (330 µC/cm² on the paper's numbers, ≈ 7000 µC/cm² on the ERDA inventory) exceeds the electrostatic capacity at 1 V over d ≥ 10 nm by ≥ 37× (E-03), so the process must be electron-compensated, which the current would show.

**Claims affected.** C-01, D-02, E-03, F-01, F-03, F-04.

**What would close it.** Chronoamperometry for each bias step, with the integrated charge compared with the ERDA-measured displacement; a stated polarity convention.

## Topic 5: Data processing — the 9.3% and the conservation integral

**What the paper does.** "Integration of the lithium signal across the LCO and LAGP layers" (p. 5); "approximately 9.3%" (p. 5).

**What standard practice requires.** The integration window, the reference curve, the definition of "redistributed", and uncertainties (P-2, P-11, P-22).

**Assessment.** Gap. Neither computation is described. The reviewer's digitization reproduces 9.3% as the Li lost from the LCO range relative to "0V, 1st" (8.5–9.9% depending on reference and smoothing), and conservation to ≈ 1–4% when the window extends to ≈ 5000 × 10^15 at./cm² or beyond; a window ending at the bottom of the LAGP gives a 3–8% deficit at +1 V, depending on where that layer lies on Fig. 3's axis (C-04, C-06). The same "redistribution" metric gives 3–6% between nominally equivalent states, so the effect is 1.5–3 times the scatter.

**Claims affected.** C-04, C-06, C-10.

**What would close it.** The integrals, windows and reference curves, with counting and systematic uncertainties; the result for several windows.

## Topic 6: Replication, statistics and uncertainty

**What the paper does.** One sample, one sequence of four measurements; no error bars; uncertainty given only for the NDP value.

**What standard practice requires.** Number of independent samples and spots, repeated cycles, effect sizes with uncertainties (C-STATISTICS-1, -2, -4; C-UNCERTAINTY-1).

**Assessment.** Gap. Fig. 3's three unbiased-like curves agree within ≈ ±2 at.%, an internal reproducibility check that is to the paper's credit, but Fig. 2 and Fig. 3's unbiased profiles differ by more than the bias effect (B-03), and nothing says whether the four Fig. 3 curves were taken on one spot.

**Claims affected.** B-03, C-01, C-06, C-07, F-04.

**What would close it.** Repeated cycles on one spot and on fresh spots, and a second sample.

## Topic 7: Availability

**What the paper does.** No data or code statement; no supplementary material.

**What standard practice requires.** Data behind the figures and the analysis code or a full description (C-AVAILABILITY).

**Assessment.** Gap. The numbers in this review had to be digitized from the figures.

**Claims affected.** C-04, C-06 (and every quantitative claim).

**What would close it.** Deposit the ERDA spectra, depth profiles and NDP spectrum.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis repeatable or code | departs | Topic 5; C-06 |
| P-3 | Uncertainties on quantities | departs | C-04, C-06; Topic 6 |
| P-4 | Uncertainty propagated | departs | D-01, D-02 |
| P-5 | Calibrations described | complies (NDP reference stated); not enough detail to tell for ERDA | Topics 1–2; A-03 |
| P-6 | Control where effect absent | complies in part (two 0 V curves); no spot or beam control | C-01; Topic 6 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 5 |
| P-8 | Alternatives tested by measurement | departs | C-01, E-02, E-03 |
| P-9 | Processing steps described | departs | Topic 1 |
| P-10 | Raw spectra shown | departs | Topics 1–2 |
| P-11 | Robustness to processing choices | departs (not shown; window-dependent) | C-04; Topic 5 |
| P-12 | Tier-3 evidence strength | departs | E-03, F-01, F-04 |
| P-13 | Independent lines of evidence | departs (bias result is ERDA only) | E-01, F-04 |
| P-14 | Conclusions match results | departs | C-09, C-10, F-03 |
| P-15 | Values beyond established limits | departs (displaced charge vs 1 V electrostatics, not discussed) | E-03, D-02 |
| P-16 | Same values everywhere | departs (9.3% denominator; NDP vs ERDA) | C-10, A-03 |
| P-17 | Derived numbers recomputable | complies (arithmetic reproduces) | D-01, D-02 |
| P-18 | Figures show what text says | departs | B-02, C-02, C-08 |
| P-19 | Separate measurements distinct and consistent | departs (Fig. 2 vs Fig. 3 unbiased) | B-03 |
| P-20 | Sample size stated | departs | Topic 6 |
| P-21 | Effect size with uncertainty | departs | C-06 |
| P-22 | Analysis choices disclosed | departs | Topic 5 |
| P-23 | Scatter vs effect | complies in part (Fig. 3 scatter visible and smaller than effect); no counting-statistics estimate | C-01, C-06 |
| P-24 | ERDA resolution at interface depth | departs | A-04, E-04 |
| P-25 | Beam-damage control measured | departs | E-02 |
| P-26 | ERDA code, stopping, background | departs | Topic 1 |
| P-27 | NDP 6Li/total, repeated, cross-check | departs | A-03, E-01 |
| P-28 | Current during bias; polarity defined | departs | Topic 4; E-03 |
| P-29 | Displaced charge vs electrostatics | departs | E-03 |
| P-30 | Amorphous state verified | departs | A-01 |

## Effect on verdicts

No verdict changed.
