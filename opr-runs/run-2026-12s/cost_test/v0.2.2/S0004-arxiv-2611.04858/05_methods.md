# Phase 5: Methods deep-dive

Sources recorded as C-0nn are listed in `citations.json` with the access level reached. Most are bibliographic records only (metadata); in Phase 7 a few abstracts were read. No source was opened in full except the arXiv versions of [34] and [39]; practice standards are therefore stated as judgement where they rest on a source.

## Topic 1: Samples, composition and comparability

**What the paper does.** Three nominal compositions (12, 15, 18 wt.% Mo). Ti-12Mo and Ti-18Mo: arc-melted ≈250 g ingots, solution treated at 900 °C for 2 h, water quenched. Ti-15Mo: forged 10 mm rod from a supplier, solution treated at 810 °C for 20 min, water quenched (Sec. 2.1, p. 3). Fig. 4 shows mm-scale grains (cast) and fine grains (forged). One specimen per alloy per technique is implied (Sec. 2.2–2.6).

**What standard practice requires.** A composition series is normally made from a single route with measured composition and impurity content (O, N, Fe), since ω and α kinetics are sensitive to both (judgement; the abstract of C-012, read in Phase 7, does not address the effect of oxygen or processing route).

**Assessment.** Gap. Strength: Ti-12Mo and Ti-18Mo share route and treatment, so that pair isolates Mo cleanly, and the solution-treated state is documented by SEM and TEM (Fig. 4, 6). Gap: Ti-15Mo differs in route, treatment temperature (810 against 900 °C), time, grain size and deformation history; compositions are nominal; no chemical analysis; no replicates. The paper's departures from monotonic trends all involve Ti-15Mo (B-03, C-06, G-02).

**Claims affected.** A-02, G-02, G-03, G-04, G-05.

**What would close it.** Measured compositions (Mo, O, N) for all three, and a Ti-15Mo made by the same cast and solution-treatment route; or repeat runs on a second heat of each alloy.

## Topic 2: In-situ electrical resistance

**What the paper does.** Four-point measurement on S-shaped meander specimens (≈15 × 10 × 1 mm³ blanks) with a nanovoltmeter and a sourcemeter, 5 °C/min in Ar to 750 °C (Sec. 2.2). Curves are plotted as R/R_min, with each R_min at the alloy's own high-temperature minimum (545–572 °C), from 100 °C (Fig. 1). Interpretation rests on earlier Ti-15Mo work [15], [16], [32].

**What standard practice requires.** A defined phonon (non-transformational) baseline, temperature calibration and the full temperature range of the run; resistance features assigned by an independent measurement at the feature's temperature (C-008 for the measurement approach, metadata only; the rest judgement).

**Assessment.** Gap with sound elements. Sound: the technique and geometry are standard, the curves are smooth with no visible noise at 0.001 resolution, and the interpretation of the resistance minimum is cross-checked with DSC, dilatometry and TEM (B-07). Gaps: no baseline, R_min normalization at different temperatures, the first 75 K are not plotted (B-03), the Ti-18Mo curve has R/R_min < 1 up to ≈520 °C so the "minimum" is a dip of ≤0.001, no smoothing or temperature-lag statement, one run per alloy.

**Claims affected.** B-01–B-11, G-04, G-05.

**What would close it.** Plot from room temperature; define baselines; repeat runs; state temperature calibration and any smoothing.

## Topic 3: DSC

**What the paper does.** Heat-flux DSC, ≈40 mg, 5 °C/min, Ar, to 750 °C; exotherm up; "curves were shifted vertically for clarity" (Sec. 2.4, Fig. 2). Heat flow is labelled mW/mg.

**What standard practice requires.** Temperature and heat-flow calibration with reference materials, a stated baseline (empty-pan or second run), peak areas as enthalpies, and for overlapping events either deconvolution or a second heating rate (C-009 metadata only; C-010, abstract read in Phase 7, states that temperature calibration of the apparatus is needed for absolute transition temperatures; judgement on the rest).

**Assessment.** Gap. The units cannot be right as printed. Calculation: for c_p ≈ 3R/M = 3 × 8.314 / 47.87 = 0.52 J g⁻¹ K⁻¹ (Dulong–Petit estimate for Ti) and β = 5 K/min = 0.0833 K/s, the sample's own heat-capacity signal is 0.52 mJ mg⁻¹ K⁻¹ × 0.0833 K s⁻¹ = 0.043 mW/mg, or 1.7 mW for 40 mg. The plotted Ti-12Mo peak is 24.6 mW/mg, i.e. 24.6 × 40 mg = 0.98 W and 570 times the heat-capacity signal; the Ti-15Mo peak at 8.1 mW/mg is 190 times. Areas digitized from Fig. 2 (as plotted against zero, using β) are 18.9, 12.7 and 13.8 "J/mg" for 100–500 °C and 7.1, 2.2 and 4.8 for 560–740 °C (12Mo, 15Mo, 18Mo), i.e. thousands of J/g; the enthalpy of fusion of Ti is of order 0.3 J/mg (≈300 J/g, recalled, not verified in this run), and solid-state transformation enthalpies are far smaller. So the axis is not mW/mg (a signal in µV/mg, or an uncalibrated or rescaled axis, is the likely cause; this is a hypothesis). Relative comparisons within Fig. 2 are unaffected by units but still depend on an undefined baseline: all curves start at 0 at 100 °C and end near 0 at 740–750 °C, which looks like end-point baseline forcing, and Ti-18Mo never goes negative (C-03). No enthalpies are given. Sound: the same heating rate and atmosphere as the other techniques, and the endotherm assignment is cross-checked (C-04).

**Claims affected.** C-01–C-06, E-01, E-04, G-02, G-03, G-05.

**What would close it.** A correct unit, a baseline procedure, temperature and heat-flow calibration, integrated enthalpies and a second heating rate.

## Topic 4: Dilatometry

**What the paper does.** Linseis L75 PT vertical dilatometer, 3 × 3 × 40 mm³ prisms, 5 °C/min, Ar; "baselines" for "a microstructurally stable material" drawn as straight lines (Sec. 2.3, 3.3, Fig. 3).

**What standard practice requires.** Length calibration with a reference material and the expansion reference derived independently of the transformed state, for example from a cooling curve or a reference run (C-011: abstract read in Phase 7, silent on calibration and baselines; judgement).

**Assessment.** Gap. In Fig. 3 each baseline starts at the measured length change at 100 °C and ends at that at 750 °C, so it is a chord, and the implied slopes (0.246, 0.180, 0.197 µm/K; expansion coefficients ≈6.2, 4.5, 4.9 × 10⁻⁶ K⁻¹ for 40 mm) differ by up to 37 % between alloys: (178 − 18)/650 = 0.246 µm/K, (130 − 13)/650 = 0.180 µm/K, (141 − 13)/650 = 0.197 µm/K, each divided by 40 000 µm. The chord absorbs the net transformation, so onsets and returns depend on it (D-01; the Ti-15Mo and Ti-18Mo onsets cannot be placed to better than about ±40 K from the figure). Features are read by eye; no derivative. Sound: the deviations at 400 °C fall monotonically with Mo (D-05), the measurement is well suited to the sign of the ω effect, and the authors state that α is weakly visible.

**Claims affected.** D-01–D-06, E-01, G-04, G-05.

**What would close it.** A cooling-curve baseline, the derivative d(dl)/dT with stated onset criteria, and repeat runs.

## Topic 5: Ex-situ electron microscopy

**What the paper does.** Specimens heated to selected temperatures and "immediately" water quenched; SEM (BSE) at the solution-treated state and 600 °C; DF and BF TEM at the solution-treated state, 400, 500, 540 and 600 °C, one image per alloy and state shown (Sec. 2.5–2.6, 3.4–3.5, Fig. 4–10).

**What standard practice requires.** Quantified size and number density from counted particles over several fields, with foil thickness, imaging vector and variant stated; a method to tell quench-formed ω from retained ω_iso; unshown diffraction included (judgement; C-012 for ω imaging practice: abstract read in Phase 7, silent on imaging practice, so judgement).

**Assessment.** Gap with sound elements. Sound: five heat-treatment states spanning the whole sequence, all three alloys imaged at each state, and the explicit recognition that ω formed on quenching from 600 °C is athermal (F-07). Gaps: no counts, thickness or fractions; scale bars differ between Fig. 6 and Fig. 7 and between panels of Fig. 10 (500 nm for Ti-12Mo, 200 nm for the others); the heating device, heating rate and quench delay for the ex-situ specimens are not stated; ω_ath re-formed on quenching is not distinguished from retained ω_iso at 400–540 °C; the Ti-18Mo diffraction at 540 °C is not shown; no sample between 540 and 600 °C, and none above 600 °C. SEM at 600 °C resolves α only in Ti-12Mo and near a boundary in Ti-15Mo; Ti-18Mo is not resolved (Fig. 5).

**Claims affected.** F-01–F-07, G-01, G-02, G-03.

**What would close it.** Counted DF-TEM (with thickness) over several fields, the diffraction patterns, specimens at 560, 580 and 650–750 °C, and a statement of the ex-situ heating procedure.

## Topic 6: Calibration, uncertainty and replication

**What the paper does.** Gives temperatures to the nearest 5–10 °C and no uncertainties; no calibration of any temperature scale; no repeat measurements; no statistics.

**What standard practice requires.** An uncertainty and its sources for each headline quantity (the method references C-009 metadata only, C-010 and C-011 abstracts) and replicate runs for any claim of a trend across three conditions.

**Assessment.** Gap. Characteristic temperatures are compared across alloys and techniques within 10–30 K, the same order as plausible inter-instrument offsets (G-04, G-06, E-04). Trend statements ("progressively", "systematically") rest on three points from one run each. The size of several effects is large (dilatometry, TEM Ti-18Mo against the others), which is why those claims survive in narrower form.

**Claims affected.** A-03, B-01, B-02, D-01, E-04, G-04, G-06, G-09.

**What would close it.** Calibration statements for each instrument, repeat runs on a second specimen per alloy, and temperatures with uncertainties.

## Topic 7: Consistency between techniques

**What the paper does.** Compares characteristic temperatures and features across resistance, DSC, dilatometry and TEM (Sec. 4.1, 4.3).

**What standard practice requires.** A table or overlay on a common temperature axis, with uncertainties (judgement).

**Assessment.** Sound at the level of the sequence and of the end of ω dissolution (agreement within ≈20 K among resistance, DSC endotherm, dilatometry and TEM at 540 °C), and cautiously worded in places ("most likely", "plausible", "cannot be unequivocally identified"). Gap: signal sizes do not scale in the same way across techniques (B-03, C-06 against D-05), the stage mapping between DSC and dilatometry flips between alloys (E-01), and the text asserts "excellent agreement" without a quantitative comparison (E-04).

**Claims affected.** E-01, E-02, E-04, G-05, H-01.

**What would close it.** A single table of characteristic temperatures from each technique and alloy, with uncertainties.

## Topic 8: Data and code availability

**What the paper does.** States that the data are on Zenodo, doi:10.5281/zenodo.23367020, CC-BY 4.0 (p. 18). No code statement. The DOI returned HTTP 404 at review time.

**What standard practice requires.** A resolvable repository record with raw and processed data, and the analysis steps (judgement).

**Assessment.** Gap in this run: the statement is the right kind, but the record could not be reached, so none of the plotted curves could be checked against raw data. It may be an embargo or a pending release; that is not known.

**Claims affected.** All figure-based claims, by limiting what could be checked.

**What would close it.** A resolving DOI with the raw resistance, DSC and dilatometry files and the baseline-construction script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available with identifier | not enough detail to tell | Topic 8 |
| P-2 | Analysis repeatable | departs | Topic 2, 3, 4 |
| P-3 | Uncertainty on headline quantities | departs | Topic 6; G-04 |
| P-4 | Uncertainty carried into derived values | departs | Topic 6; G-04, B-08 |
| P-5 | Calibration described | departs | Topic 6; A-03 |
| P-6 | Control where effect should be absent | departs | Topic 4; D-01 |
| P-7 | Protection against expectation | departs | Topic 5; F-02 |
| P-8 | Alternatives tested by measurement | departs | B-05, B-10, D-02, E-02 |
| P-9 | Processing steps described | departs | Topic 2, 3 |
| P-10 | Unprocessed data shown or available | not enough detail to tell | Topic 3, 8 |
| P-11 | Robustness to processing choices | departs | Topic 2; B-06 |
| P-12 | Tier-3 claims need strong evidence | not applicable | no tier-3 claim |
| P-13 | More than one independent line | complies | G-01, H-01; departs for B-10, B-11 |
| P-14 | Conclusions match results | departs | E-04, G-05, H-04 |
| P-15 | Values beyond established limits | departs | Topic 3 (DSC units) |
| P-16 | Same samples and values throughout | departs | C-02; Sec. 3.4 cross-reference; Topic 7 |
| P-17 | Numbers recomputable | departs | Topic 3 (units), G-04 |
| P-18 | Figures show what the text says | departs | B-03, C-06, E-03 |
| P-19 | Separate panels, separate data | complies | no repeated trace or image seen |
| P-20 | Sample size and unit of replication | departs | Topic 1, 6 |
| P-21 | Effect sizes with uncertainties | departs | G-02, G-04, G-05 |
| P-22 | Analysis choices disclosed | departs | Topic 4, 5; F-06 |
| P-23 | Scatter fits the measurement | complies | curves smooth at the plotted resolution; DSC noise ≈0.2 mW/mg |
| P-24 | Resistance phonon baseline and temperature scale | departs | Topic 2; B-09 |
| P-25 | R/R_min normalization valid for comparing alloys | departs | Topic 2; B-03 |
| P-26 | DSC units, baseline, calibration | departs | Topic 3 |
| P-27 | Overlapping DSC exotherms deconvolved or rate-resolved | departs | C-01, E-01 |
| P-28 | Dilatometric baseline independent of the transformed state | departs | Topic 4; D-01 |
| P-29 | Dilatometric onsets from derivative | departs | D-03 |
| P-30 | TEM quantified over fields | departs | Topic 5; F-02, F-06 |
| P-31 | Quench-formed ω distinguished | departs | Topic 5; F-02, F-04, F-07 (done for 600 °C only) |
| P-32 | Alloys comparable except Mo | departs | Topic 1; A-02 |

## Effect on verdicts

No verdict changed.
