# Phase 5: Methods

## Topic 1: Detector selection

**What the paper does.** Removes saturated detectors per dataset and detectors with persistently poor I–V curves per campaign (Sec. 3.1, App. A).

**What standard practice requires.** A stated rule and the number removed (reviewer's judgement).

**Assessment.** Sound for saturation, with the selection effect stated. Gap: the I–V rule is not stated (Fig. A1 suggests "bad in all 10 sets"), and 2023 is not shown.

**Claims affected.** B-03, B-04.

**What would close it.** State the rule; show 2023.

## Topic 2: Detection and segmentation

**What the paper does.** Moving-median difference, threshold, DBSCAN, per-detector regression tree, duration and amplitude filters.

**What standard practice requires.** Precision and recall against labelled or simulated changes, and comparison with standard change-point algorithms [C-007].

**Assessment.** The chain is simple, cheap and visibly works on clean steps. Gaps: no miss or false-alarm rate; no parameter scan; the filter's lag and the amplitude formula are not written down; the boundary tolerance looks inconsistent with the noise. A depth-limited regression tree on the time index is a greedy recursive split, so its relation to binary segmentation should be stated (reviewer's derivation, with [C-007]).

**Claims affected.** C-01 to C-06, A-09.

**What would close it.** Inject steps of known size and time into jump-free timestreams; report hit rate, false alarms, amplitude error and boundary error, at fixed parameters.

## Topic 3: Amplitude scale and quantization

**What the paper does.** Compares measured steps with 4.36×10^5 ADU from nominal electronics; does not impose quantization.

**What standard practice requires.** An uncertainty on the expected value and on the measured one (reviewer's judgement; see P-16).

**Assessment.** The clusters at one, two and about three times a common step are a strong, independent sign that real flux jumps are being measured. Gaps: the step is 8–9 % above nominal with no tolerance; the loop-gain explanation has the wrong sign; many 2025 events are off the grid (17 % more than 0.2 quanta away, reviewer's extraction).

**Claims affected.** D-03, D-04, D-07, D-09, D-10.

**What would close it.** Fit a step per channel, then correct by integer multiples and compare residuals with the free-amplitude correction.

## Topic 4: Correction and its validation

**What the paper does.** Shifts later samples, fills transitions, scores nine jumps with z.

**What standard practice requires.** A test with known truth or a downstream metric over the whole sample (reviewer's judgement).

**Assessment.** Raw and corrected traces are shown side by side, which is good practice. Gaps: nine hand-shown jumps out of 648; z is a step divided by per-sample noise, computed on the same data the estimator used; the no-tree baseline is two single samples; no spectrum or map test; drifts enter a segment-mean estimator (estimate: TES 56 drifts about 40 ADU/s, so segment centres 300 s apart would give about 1.2×10^4 ADU if whole-segment means were used; the small z in Table 2 suggests local levels are used, but the paper does not say).

**Claims affected.** E-02, E-03, E-04, E-07, F-02, F-03.

**What would close it.** Distribution of |R_k|/σ_k for all events; injection test; noise spectra.

## Topic 5: Consistency of counts and figures

**What the paper does.** Reports events in Figs. 7, 8, 12 and averages in App. C.

**What standard practice requires.** The same events and counts throughout.

**Assessment.** Gap. The with-tree histograms of Fig. 12 hold exactly the Fig. 7 and 8 events between 0.3 and 1.0×10^6 (278 and 329); the without-tree ones hold 310 and 312. App. C implies 75 events per dataset against about 27.

**Claims affected.** E-03, F-06.

**What would close it.** A per-dataset table of detectors, candidates and accepted events for each pipeline variant.

## Topic 6: Availability

**What the paper does.** Gives a code URL; no data statement; datasets not identified.

**What standard practice requires.** Data and code identified so the analysis can be repeated (core card C-AVAILABILITY).

**Assessment.** Code stated as public, not inspected in this review. Gap for data and dataset identifiers.

**Claims affected.** F-07.

**What would close it.** List dataset identifiers and parameters, archive the event table, tag the code version.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Code and analysis detail | not enough detail to tell | Topic 6; claim F-07 |
| P-3 | Same values everywhere | departs | claim F-06; Topic 5 |
| P-4 | Derived numbers recomputable | complies | claim A-07; claim F-06 departs |
| P-5 | Figures match text | departs | claims D-07, D-10, E-03 |
| P-6 | Separate panels, separate data | complies | Figs. 4, 5, 9 are stated reuses of the same detectors |
| P-7 | Null or injection control | departs | Topic 4 |
| P-8 | Alternatives tested | departs | claims C-05, D-07 |
| P-9 | Evidence matches claims | departs | claims F-02, F-03 |
| P-10 | Values beyond limits | not applicable | amplitude offset in claim D-03 |
| P-11 | Processing described | departs | claims C-01, C-06; Topic 2 |
| P-12 | Raw beside processed | complies | Figs. 9, 10 |
| P-13 | Robust to parameters | departs | claims C-04, E-07 |
| P-14 | Sample and selection disclosed | departs | claim E-04; Topic 5 |
| P-15 | Scatter and uncertainties | departs | claim D-05; Topic 3 |
| P-16 | Uncertainty on amplitudes | departs | claim D-03 |
| P-17 | Flux-to-ADU calibration | not enough detail to tell | claim A-07 |
| P-18 | Detection performance | departs | Topic 2 |
| P-19 | Comparison with standard methods | departs | claim A-09 |
| P-20 | Consistency with loop physics | departs | Topic 3 |
| P-21 | Gap filling on spectrum | departs | claim E-02 |

## Effect on verdicts

No verdict changed.
