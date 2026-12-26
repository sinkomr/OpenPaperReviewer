# Group E: Resolution, stability and threshold

### E-01: stable operation for up to three weeks

**Claim (verbatim).** "Stable operation was demonstrated for all detectors over measurement periods of up to 21 days. Stability at the 10 %-level or better across all detectors was observed using test pulses that monitored the TES response." (p. 19)

**Internal evidence.** The paper says the 10 % level was observed with test pulses that monitored the TES response. It shows no time series, run list or per-detector duration, and does not say which statistic of the test-pulse response the 10 % refers to; nothing addresses the stability of the resolution. The up-to-three-weeks statement is repeated in the conclusion and used for readiness (P-7).

**Literature.** Ref. [8] shows response stability plots and reports better than 1 % in its run [C-001], which is what such a claim normally comes with.

**Alternatives.** Drifts of operating point could change resolution by more than the quoted statistical errors; nothing shown limits this.

**Standard practice.** A stability plot per detector over the run.

**Strongest reading.** The authors report test-pulse response stable to 10 % or better; no data are shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 19
- **Would settle it:** Heater- or test-pulse amplitude and baseline resolution against time for A, B, C and E.
- **Summary:** Test pulses are named, but no stability data are shown.

### E-02: single-TES resolutions

**Claim (verbatim).** "all individual TESs exhibit excellent and homogeneous baseline resolutions, comparable to or better than those previously reported for Nucleus detectors" (p. 19)

**Internal evidence.** Table 1 single-channel values run from 2.38 to 6.02 eV, a factor of 2.5; TES 7 (6.02), TES 4 (5.05) and two channels of one further detector (4.21, 4.32) exceed the 4 eV goal (P-6).

**Literature.** Ref. [8] reports 6.2 ± 0.3 eV for a smaller CaWO4 detector on a copper-X-ray scale [C-001], so "comparable or better" holds.

**Alternatives.** Different calibration methods between the two works limit the comparison.

**Standard practice.** None further.

**Strongest reading.** All single channels are comparable to or better than Ref. [8]; they are not homogeneous.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1; C-001
- **Would settle it:** A spread statement for the single-channel values.
- **Summary:** Better than Ref. [8], but a 2.5-fold spread.

### E-03: Figure 10 as a plot of Table 1

**Claim (verbatim).** "Fig. 10: Baseline resolution σBL and corresponding energy-threshold estimate … for the best-performing configuration of each CaWO4 detector A–F." (p. 20)

**Internal evidence.** Reading Fig. 10 from a 600 dpi crop (± 0.03 eV): E has square 4.21, diamond 4.32, circle 3.29 eV and F has 3.64, 3.86, 3.13 eV. Table 1 gives 3.64, 3.86, 3.13 for E and 4.21, 4.32, 3.29 for F. The two detectors are swapped between figure and table. A to D agree. The mean and spread are unaffected; the value for E, one of the four deployed detectors, is 3.13 or 3.29 eV.

**Literature.** Not applicable.

**Alternatives.** Either the figure or the table has the labels exchanged; the paper does not allow a choice.

**Standard practice.** Figure and table must agree (P-6).

**Strongest reading.** The data set of six values is consistent; the assignment to E and F is not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1 and Fig. 10, p. 20
- **Would settle it:** The correct assignment from the analysis output.
- **Summary:** Detectors E and F are exchanged between Fig. 10 and Table 1.

### E-04: average gain of the 2D filter

**Check.** Gains over the better single channel from Table 1: 8.4, 12.8, 9.5, 14.6, 14.0, 21.9 %; mean 13.5 %. Ref. [44] reports a gain of about 20 % on one detector [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed: 13.5 %.

### E-05: mean baseline resolution of six detectors

**Claim (verbatim).** "Across six characterized detectors, a mean baseline resolution of σBL = (2.79 ± 0.60) eV was achieved." (Abstract)

**Internal evidence.** Recomputed from Table 1: mean 16.74/6 = 2.79 eV, sample s.d. 0.60 eV. The values are each detector's best configuration (number tried not stated; P-4) and rest on the 55Fe scale alone; the ± 0.60 is spread between detectors and carries no scale uncertainty (P-2). The abstract does not mention the calibration systematic that Sec. 5.5 reports.

**Literature.** For detector D the companion analysis gives 2.94 eV (LED) against 2.16 eV here; its ± 0.74(syst) is a ~25 % LED systematic that it takes from the LED–55Fe comparison in the present paper, so it is not an independent estimate [C-002]. Ref. [8] applies 25 % to its own eV values [C-001].

**Alternatives.** A scale bias common to all detectors would move the mean. If the D ratio (1.36) applied to all, the mean would be about 3.8 eV; this is an assumption, since only D has both calibrations.

**Standard practice.** Quote the scale uncertainty with the mean and state the configuration selection.

**Strongest reading.** A mean of 2.79 eV (s.d. 0.60) over best configurations on the 55Fe linear scale; the absolute value is uncertain at the tens-of-percent level.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1, Sec. 5.5; C-002
- **Would settle it:** LED and 55Fe (or a low-energy line) calibration of all six detectors.
- **Summary:** Correct on the 55Fe scale only; the headline omits a roughly 30 % scale ambiguity.

### E-06: best resolution, 2.16 eV

**Claim (verbatim).** "The best-performing detector reached σBL = (2.16 ± 0.02stat) eV" (Abstract)

**Internal evidence.** Table 1 gives 2.16 ± 0.02 eV for D with the 2D filter. Sec. 5.5 reports 2.94 ± 0.05 eV for the same data with LED calibration and calls the difference the present systematic. The abstract quotes only the statistical error (P-2, P-10). The filter templates for D are described inconsistently (C-01).

**Literature.** Ref. [44], cited for this optimisation, reports 2.94 ± 0.05(stat) ± 0.74(syst) eV and did not use 55Fe because the pulses are saturated. Its systematic (~25 %) is said to come from a direct LED–55Fe comparison in another work, its Ref. [38], which is the present paper; with it, 2.20–3.68 eV, which reaches down to about 2.16 eV [C-002].

**Authors' reply considered.** The abstract labels the error "stat", and Secs 5.4–5.5 disclose the 55Fe scale and the difference. The abstract and conclusion still draw the factor of two and the state-of-the-art statements from 2.16 eV without that systematic, so the severity stays.

**Alternatives.** The LED scale could be biased high; the paper does not decide.

**Standard practice.** A headline value carries its total uncertainty.

**Strongest reading.** 2.16 ± 0.02(stat) eV on the 55Fe scale; between about 2.2 and 2.9 eV depending on calibration.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 5.5; C-002
- **Would settle it:** A calibration with a line inside the linear range.
- **Summary:** Total uncertainty is dominated by a calibration ambiguity the headline leaves out.

### E-07: optimisation gave the best result

**Claim (verbatim).** "Detector D was instead subjected to the dedicated working-point optimization procedure described in Ref. [44]. This resulted in the best performance obtained in this study" (p. 21)

**Internal evidence.** D (optimised) is 2.16 ± 0.02 eV; A (selected by hand) is 2.18 ± 0.02 eV, a difference within the errors, and A's TES 1 (2.38 eV) is better than either single channel of D (3.51, 2.53 eV) (P-3). No before-and-after comparison on D is shown here.

**Literature.** Ref. [44] shows that higher signal-to-noise operating points give better resolution within detector D [C-002], which supports the procedure, not the ranking across detectors.

**Alternatives.** Detector-to-detector variation alone spans 2.16 to 3.52 eV.

**Standard practice.** Compare optimised and hand-chosen points on the same detectors.

**Strongest reading.** D was optimised and has the lowest value, tied with A within errors.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1; C-002
- **Would settle it:** The D resolution at a hand-chosen point in the same run.
- **Summary:** The best value is not distinguishable from a non-optimised detector.

### E-08: factor of two over the goal

**Claim (verbatim).** "surpassing the design goal by a factor of two" (Abstract)

**Internal evidence.** Goal: σ = 20 eV/5 = 4 eV. 4/2.16 = 1.85 (the conclusion says "nearly a factor of two"). On the LED value of the same data, 4/2.94 = 1.36 (P-6, P-10).

**Literature.** Ref. [44] gives 2.94 eV on the LED scale, with a systematic derived from the comparison with this paper's 55Fe value [C-002].

**Alternatives.** Calibration choice, as for E-06.

**Standard practice.** State the factor with its uncertainty.

**Strongest reading.** The goal is met on either calibration, by a factor between about 1.4 and 1.85.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 5.5; C-002
- **Would settle it:** As for E-06.
- **Summary:** The factor is 1.85 at most and 1.36 on the LED scale.

### E-09: state-of-the-art result

**Claim (verbatim).** "representing a state-of-the-art result for a cryogenic CaWO4 detector." (Abstract)

**Internal evidence.** The paper compares only with NUCLEUS work [7], [8].

**Literature.** The CaWO4 values found in this review are higher: 4.6 eV for a 23.6 g CRESST-III detector [C-007] and 6.2 eV for a 0.76 g NUCLEUS detector [C-001]. The LED value here, 2.94 eV, is also below both. A web search found no lower published CaWO4 value; it was not exhaustive.

**Alternatives.** The comparison detectors differ in mass and site.

**Standard practice.** A short comparison table of published CaWO4 resolutions.

**Strongest reading.** Among the best reported CaWO4 baseline resolutions on either calibration.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; C-007
- **Summary:** Lower than the published CaWO4 values checked, on either scale.

### E-10: best reported CaWO4 performance

**Claim (verbatim).** "and represents the best reported performance of a cryogenic CaWO4 detector." (Sec. 6)

**Internal evidence.** No survey or comparison is given for "best" (P-7). The number it rests on has a calibration ambiguity of about 30 % (E-06).

**Literature.** Values found here are all higher [C-007, C-001]; the search was not exhaustive.

**Alternatives.** An unpublished or unfound lower value cannot be excluded.

**Standard practice.** A comparison table with calibration method and mass for each entry.

**Strongest reading.** Lower than the CaWO4 values compared; "best reported" is not demonstrated by the paper.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 6; C-007; C-001
- **Would settle it:** A literature comparison of CaWO4 baseline resolutions.
- **Summary:** A superlative with no comparison in the paper.

### E-11: 29 % improvement over Ref. [7]

**Claim (verbatim).** "It improves upon the performance previously reported for a smaller cryogenic Nucleus detector in Ref. [7] by 29 %, whose results are also based on iron calibration." (p. 21)

**Internal evidence.** A 29 % improvement over 2.16 eV implies a previous value of 3.04 eV. The paper does not state it.

**Literature.** The preprint of Ref. [7] (v2) reports one measured prototype, a 0.5 g Al2O3 detector with threshold 19.7 eV (σ ≈ 3.9 eV, a 45 % difference), and no CaWO4 measurement near 3 eV [C-003]; its companion paper gives 3.74 eV for that Al2O3 device (42 %) [C-009]. The published version of [7] could not be opened.

**Alternatives.** The intended reference may be a different paper.

**Standard practice.** Give the earlier value, material and source.

**Strongest reading.** D is better than the early NUCLEUS prototype; the 29 % and the implied CaWO4 comparison are not traceable.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-009
- **Would settle it:** The earlier value and the paper that reports it.
- **Summary:** Ref. [7] does not contain a CaWO4 value that gives 29 %.

### E-12: mean threshold below 20 eV

**Claim (verbatim).** "this corresponds to a mean threshold below the Nucleus performance goal of 20 eV [7], and demonstrates that the threshold scale required for reactor-CEνNS studies with Nucleus is achievable." (Sec. 6)

**Internal evidence.** 5 × 2.79 = 14 eV, below 20 eV. No trigger-efficiency curve or noise-trigger rate is shown; the threshold is an estimate under the stated 5σ definition (P-9).

**Literature.** Ref. [8] measured trigger efficiency and found 50 % at 5σ with a matched filter [C-001]. Ref. [44] states that the present trigger uses the single-channel filter and that a 2D-filter trigger has not been studied [C-002], so 2D resolutions do not yet translate into thresholds. The single-channel best values average about 3.2 eV (16 eV).

**Alternatives.** On the LED scale the threshold would be higher (about 19 eV from the 2D mean if the D ratio held).

**Standard practice.** A trigger-efficiency curve per deployed detector.

**Strongest reading.** 5σ estimates on the 55Fe scale are below 20 eV; the scale of the goal appears accessible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 6; C-001; C-002
- **Would settle it:** Measured trigger efficiency against energy for A, B, C, E.
- **Summary:** The threshold is computed, not measured.

### E-13: competitive searches with the achieved thresholds

**Check.** Ref. [6] (preprint v3) projects competitive sensitivity for the Technical Run adopting a 35 eV analysis threshold [C-004]; the estimates here are lower. "Achieved thresholds" are 5σ estimates (E-12).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The cited projection uses a more conservative threshold.

## Group E summary

- Verdicts: 3 Supported, 7 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05, E-06
- Registry changes made in this phase: none
