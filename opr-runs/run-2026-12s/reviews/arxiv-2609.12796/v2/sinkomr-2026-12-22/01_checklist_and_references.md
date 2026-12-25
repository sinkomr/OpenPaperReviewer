# Phase 1: Checklist and reference triage

## A. Checklist

Core cards (all applied; none dropped):

- P-1 (C-AVAILABILITY): Are XRR curves, recipes and logs publicly available? (Data availability)
- P-2 (C-AVAILABILITY): Is the analysis described well enough to redo the fits? (Sec. 6-7)
- P-3 (C-UNCERTAINTY): Do periods, Γ, layer thicknesses and rates carry uncertainties? (Table 3, S2)
- P-4 (C-UNCERTAINTY): Are uncertainties carried into scores and rate corrections? (7.3)
- P-5 (C-UNCERTAINTY): Are the XRR and rate calibrations described? (Sec. 5-6)
- P-6 (C-CONTROLS): Is there a control separating agent failure from software or chamber change? (Sec. 6)
- P-7 (C-CONTROLS): Was the analysis protected against expectation (fixed metric, blind fits)? (Sec. 6, S6)
- P-8 (C-CONTROLS): Are ordinary alternatives to each interpretation tested by measurement? (7.3, 8)
- P-9 (C-PROCESSING): Is every step from raw XRR to period described and are raw data shown? (Fig. 5)
- P-10 (C-EVIDENCE): Is evidence in proportion to each claim, with independent lines? (throughout)
- P-11 (C-CONSISTENCY): Do numbers, counts and sample lists agree across sections and recompute? (Table 3, 7.4, S3)
- P-12 (C-STATISTICS): Is the number of independent specimens per recipe stated and enough for the differences drawn? (7.3)
- P-13 (C-STATISTICS): Were data exclusions and departures from the protocol disclosed? (Table 3, S4)

Ad hoc items (techniques: X-ray reflectivity of periodic multilayers; time-controlled magnetron sputtering):

- P-14: Are periods obtained from Bragg peaks with refraction correction, wavelength stated, and consistent with the fit? Benchmark: X-Ray Calc description [10] (model-based XRR fitting; doi:10.1107/S1600576724001031).
- P-15: Are fitted thickness, density and roughness of each layer reported, since they trade off in XRR? Benchmark: Penkov et al., X-Ray Calc [9] (fits thickness, roughness and density; doi:10.1016/j.softx.2020.100528).
- P-16: Is each deposition rate or dead time determined from at least as many independent dwell times as there are parameters? Unverified judgement (basic algebra; no benchmark source).
- P-17: Is the within-stack period variation compared with the stated tolerance? Unverified judgement (paper's own tolerance).

## B. Reference triage

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [10] | basis of fitting method | Sec. 6 | matches | none seen | medium |
| [9] | basis of fitting method | 1.1, Sec. 6 | matches (second lookup) | none seen | medium |
| [11] | comparison; safety-testing numbers | 1.2, 3 | matches | none seen | medium |
| [21] | comparison | 1.2 | matches | none seen | medium |
| [25] | comparison | 1.2, 8.5 | matches | none seen | medium |
| [23] | comparison; support for a related-work statement | 1.2 | matches | none seen | medium |
| [24] | comparison | 1.2, 8.5 | matches | none seen | low |
| [7] | comparison | 1.1, 1.2, 8.5 | matches | none seen | low |

Background, low priority (records checked by script and matching unless noted): [2]-[6], [8], [12]-[16], [18]-[20], [22], [26], [30]. Not checked by script (no identifier or not parsed): [1], [17], [27], [28], [29].

Incomplete or placeholder citations: none seen.

Relevant work not cited (found by search in this run): A. Yanguas-Gil's overview of LLM agents integrated with synthesis tools (arXiv:2608.29309, Aug 2026), which shows an ALD reactor interfaced to LLM tool use; a reader would expect it next to [21].
