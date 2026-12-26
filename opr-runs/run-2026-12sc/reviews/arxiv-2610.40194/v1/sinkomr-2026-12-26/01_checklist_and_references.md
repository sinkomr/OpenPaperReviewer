# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: optical photon-number-resolved TES calibration; optimal filtering with drift correction; constrained multi-Gaussian spectrum fitting; power-meter photon-flux calibration; FDM multiplexed readout. Ad hoc items were written for the first, third, fourth and fifth.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | p. 12 |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | §2.2 |
| P-3 | Do headline quantities carry uncertainties with stated components? | C-UNCERTAINTY | µ_sent, µ_meas, η, ΔE |
| P-4 | Are calibrations (power meter, wavelength) described and propagated? | C-UNCERTAINTY | §2.1.2, §3 |
| P-5 | Is there a comparison where the effect should be absent (dark pulses, off-target pixel)? | C-CONTROLS | §3 |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | linearity, crosstalk |
| P-7 | Is every processing step stated with its parameters? | C-PROCESSING | §2.2 |
| P-8 | Do results survive reasonable changes of processing and fit choices? | C-PROCESSING | template, spacing constraint |
| P-9 | Do conclusions correspond to results, no more strongly? | C-EVIDENCE | abstract, §4 |
| P-10 | Is there more than one independent line of evidence? | C-EVIDENCE | linearity, resolution |
| P-11 | Same samples (pixels) and values everywhere; figures show what the text says? | C-CONSISTENCY | pixels, ΔE, captions |
| P-12 | Can quoted numbers be recomputed? | C-CONSISTENCY | η, fidelity, background |
| P-13 | Are event numbers and data-selection rules stated? | C-STATISTICS | all spectra |
| P-14 | Is the scatter in keeping with counting statistics? | C-STATISTICS | χ², Fig. 6c |
| P-15 | Is the energy-response linearity test independent of the constraint and calibration used to build the energy axis (for example a free nonlinear map fitted to peak centroids)? | ad hoc; benchmark: Jaeckel et al. 2019, doi:10.1109/TASC.2019.2899856 | Fig. 6d |
| P-16 | Is the figure of merit (fidelity) able to discriminate the departures of interest? | ad hoc; benchmark: Brida et al. 2012, doi:10.1088/1367-2630/14/8/085001 (uses fidelity); the sensitivity estimate is this review's own calculation | Fig. 6c |
| P-17 | Are stray-light, crosstalk and absorbed-energy spread onto neighbouring pixels quantified? | ad hoc; benchmark: Jaeckel et al. 2021, doi:10.1109/TASC.2021.3053506 | Fig. 8 |

No core card was dropped. No user concerns (standard review).

## Part B: Reference triage

Record check: all 24 references resolved and matched (first author, year, title) with `verify_citations.py`; no correction or retraction notice was reported for any.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 15 Jaeckel 2019 | prior optical-photon work; support for comb technique, valley filling, smaller absorbers | pp. 2, 8 | matches | none | high |
| 16 Jaeckel 2021 | prior work; support for cross-validation statement | p. 2 | matches | none | high |
| 17 Roy 2026 | prior work; cross-validation statement; smaller absorbers | p. 2 | matches | none | high |
| 21 Vaccaro 2022 | source of crosstalk number | p. 8 | matches | none | high |
| 22 Vaccaro 2023 | source of background limit | p. 8 | matches | none | high |
| 20 D'Andrea 2021 | second source for crosstalk number | p. 8 | matches | none | medium |
| 10 Kurmaev 2001, 11 Guo 2000 | support for sub-keV line widths | p. 2 | matches | none | medium |
| 23 Lolli 2012 | valley filling | p. 8 | matches | none | medium |
| 24 Brida 2012 | POVM comparison | p. 8 | matches | none | medium |
| 18, 19 | array fabrication and geometry | pp. 2-3 | matches | none | low |

Background, low priority, records all match: [1]-[9], [12]-[14].

Incomplete citations: none found. The expected resolution "1.6 to 2.1 eV at 6 keV" (p. 3) and the splice-loss explanation (p. 9) carry no citation or measurement.

Uncited work: none that this review can name from a source opened in this run.
