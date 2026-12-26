# Phase 1: Checklist and reference triage

Done in the main agent (no sub-agent tool was available in this run).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards:

- `references/checklists/physics/condensed-matter/stm-sts.md` (T-STM-STS): tunnelling spectra, conductance maps, energy-gap claims.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): exponential regression of dI/dV(z) and the claims built on fitted κ.
- `references/checklists/physics/methods/cryogenics-thermometry.md` (T-CRYOGENICS-THERMOMETRY): measurements at 0.3 K and an electron temperature.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): claims rest on one film and a few locations.
- `references/checklists/physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): MBE growth of a monolayer.

Considered and not selected: `condensed-matter/superconductivity.md` (the paper does not claim superconductivity or a Tc of its own; it takes them from the literature); `condensed-matter/arpes.md` (ARPES appears only in missing Fig. S2 as characterization, and no claim of the paper rests on ARPES data shown); `methods/low-noise-electronics.md` (lock-in use is routine; the noise-floor claim rests on missing Fig. S5 and is covered by core items); `methods/vacuum-surfaces.md` (Se capping and decapping is covered by thin-film item P-24).

Techniques with no card: tip-height-dependent ("tunnelling Andreev reflection") decay-rate spectroscopy, and Pearson correlation of conductance maps. Neither has a headline-relevant card, so items were taken from the STM, fitting and statistics cards rather than written ad hoc; no `ad hoc` items were needed.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 2 and 3 available? | C-AVAILABILITY 1 | Figs. 2, 3 |
| P-2 | Is the κ extraction and correlation analysis described well enough to repeat? | C-AVAILABILITY 2 | p. 6, p. 9, Fig. S6 |
| P-3 | Do κ/κN and the 6/13 meV boundaries carry uncertainties? | C-UNCERTAINTY 1 | Fig. 2(b), abstract |
| P-4 | Are uncertainties carried into the gap bounds? | C-UNCERTAINTY 2 | abstract "between 6 and 13 meV" |
| P-5 | Is the electron temperature and z calibration described? | C-UNCERTAINTY 3 | Fig. S4, Fig. 2 |
| P-6 | Is there a control where Andreev reflection should be absent (normal state, metal reference) shown with the same analysis? | C-CONTROLS 1 | Fig. 2(b) |
| P-7 | Were analysis choices (boundaries, fit range) fixed independently of the expected answer? | C-CONTROLS 2 | Fig. 2(b), Fig. S7 |
| P-8 | Are ordinary alternatives to the Andreev reading and to the spectral-weight reading tested by measurement? | C-CONTROLS 3 | pp. 6–9 |
| P-9 | Is every processing step (averaging, fitting, normalization) described? | C-PROCESSING 1 | Figs. 1(b), 2(b), 3(d) |
| P-10 | Are unprocessed data shown next to processed results? | C-PROCESSING 2 | Fig. 2(a) vs 2(b) |
| P-11 | Do the features survive changes in processing (fit interval)? | C-PROCESSING 3 | Fig. S7 |
| P-12 | Is the evidence proportional to the claim? | C-EVIDENCE 1 | headline claims |
| P-13 | Is more than one independent line of evidence offered for the gap bounds? | C-EVIDENCE 2 | Figs. 2 and 3 |
| P-14 | Do abstract and summary match the body in scope? | C-EVIDENCE 3 | abstract, summary |
| P-15 | Does any value exceed an established limit (e.g. κ/κN > 2 in the tunnelling limit) without comment? | C-EVIDENCE 4 | Fig. 2(b) |
| P-16 | Are quantities consistent between abstract, text, captions and figures? | C-CONSISTENCY 1 | 13 vs 14 mV; Tc ratio |
| P-17 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | Tc ratio; G/G0 |
| P-18 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 1–3 |
| P-19 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Fig. 1(b), Fig. 3(b) |
| P-20 | Is the number of independent locations, tips and samples stated? | C-STATISTICS 1 | Fig. 2, Fig. S8 |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Pearson coefficients; κ/κN excess in region II |
| P-22 | Are choices of representative data disclosed? | C-STATISTICS 3 | Fig. 2 location |
| P-23 | Is the scatter consistent with the measurement noise? | C-STATISTICS 4 | Fig. 2(b) band; Fig. 3(c) |
| P-24 | Are growth and transfer conditions given in full (including decapping)? | T-THIN-FILM-GROWTH 1 | Methods |
| P-25 | Is the film thickness (monolayer coverage) determined on the measured film? | T-THIN-FILM-GROWTH 2 | Methods, Fig. S1 |
| P-26 | Is in situ RHEED shown and confirmed ex situ? | T-THIN-FILM-GROWTH 3 | Fig. S1 |
| P-27 | Is it shown that the signal comes from the film rather than substrate? | T-THIN-FILM-GROWTH 7 | general |
| P-28 | Are the assumptions linking dI/dV to the sample DOS stated? | T-STM-STS 1 | p. 4–6 |
| P-29 | Is tip condition controlled, with more than one tip and a reported barrier height? | T-STM-STS 2 | Methods; κN |
| P-30 | Is the measured surface identified? | T-STM-STS 3 | Fig. 1(a) |
| P-31 | Are acquisition mode and setpoint given for every spectrum and map, and are features shown not to depend on them? | T-STM-STS 4 | Figs. 1(b), 2, 3 |
| P-32 | Are temperature and modulation stated and features resolved? | T-STM-STS 5 | Methods |
| P-33 | Is the gap-extraction procedure defined, with uncertainty and spread over positions? | T-STM-STS 7 | 6 and 13 meV |
| P-34 | Are scanner calibration and processing of maps stated? | T-STM-STS 8 | Fig. 3 |
| P-35 | Is the exponential model justified over the fitting range? | T-MODEL-FITTING 1 | Fig. S6 |
| P-36 | Are residuals or goodness of fit shown? | T-MODEL-FITTING 4 | Fig. S6 |
| P-37 | Are fixed choices (normalization bias, fit range) varied and the effect shown? | T-MODEL-FITTING 6 | κN at −25 mV; Fig. S7 |
| P-38 | How were the uncertainties of κ obtained? | T-MODEL-FITTING 7 | Fig. 2(b) band |
| P-39 | Which thermometer and calibration give the 0.3 K? | T-CRYOGENICS 1 | Methods |
| P-40 | Is the electron temperature measured in the same setup? | T-CRYOGENICS 3 | Fig. S4 |
| P-41 | How many samples were made and measured, and is the shown location typical? | T-REPRODUCIBILITY 1 | Figs. 2, 3 |
| P-42 | Are replicate results from independent preparations? | T-REPRODUCIBILITY 2 | general |
| P-43 | Are differences from other laboratories' gap values discussed against their spread? | T-REPRODUCIBILITY 6 | p. 3 |

Dropped card items: T-THIN-FILM-GROWTH 4 (stoichiometry), 5 (strain), 6 (interface abruptness), 8 (ALD) — no claim rests on them. T-STM-STS 6 (band bending) — the sample is metallic. T-MODEL-FITTING 2, 3, 5, 8 — single-parameter exponential, no model comparison, resolution well below the features. T-CRYOGENICS 2, 4, 5, 6, 7 — covered by the electron-temperature item or not applicable (no field). T-REPRODUCIBILITY 3, 4, 5, 7 — no inter-sample comparison or round robin.

## Part B: Reference triage

Record checks were made with `scripts/verify_citations.py` on all 44 references (DOIs found through Crossref). All 44 records match; the "title not found" notes on refs 3, 9, 10, 11, 18, 19, 23, 25, 28, 38 come from MathML or subscript markup in the Crossref titles and were compared by hand: they match. One notice was found: ref. 38 carries a correction (erratum) on its record.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [29] Ko, Dumitrescu, Maksymovych, PRR 3, 033248 (2021) | basis of the method | p. 3, p. 6 | matches | none found | high |
| [30] Ko, Lado, Maksymovych, Nano Lett. 22, 4042 (2022) | basis of the method; κA/κN = 2 | p. 3, p. 6 | matches | none found | high |
| [31] Maksymovych et al., Small (2026) e75379 | basis of the method; mixed regime | p. 3, p. 6, p. 7 | matches | none found | high |
| [32] Ko et al., Nano Lett. 23, 8310 (2023) | basis of the method | p. 3, p. 6 | matches | none found | medium |
| [37] Sukhachov, von Oppen, Glazman, PRL 130, 216002 (2023) | theoretical basis (G_A ∝ G_N²) | p. 6 | matches | none found | high |
| [36] Blonder, Tinkham, Klapwijk, PRB 25, 4515 (1982) | theoretical basis | p. 6 | matches | none found | medium |
| [26] Zhang et al., PRL 117, 117001 (2016) | source of a number (ARPES 8–13 meV); comparison for the 13 meV bound | p. 3, p. 7, p. 10 | matches | none found | high |
| [20] Fan et al., Nat. Phys. 11, 946 (2015) | comparison (STM gap values, ±9/±16 mV) | pp. 3, 4 | matches | none found | medium |
| [22] Zhang et al., Commun. Phys. 3, 75 (2020) | comparison; defect in-gap states | pp. 3, 4, 7, 9 | matches | none found | medium |
| [28] Tanaka et al., PRB 98, 121410(R) (2018) | comparison (STM gap values) | pp. 3, 4 | matches | none found | medium |
| [2] Hsu et al., PNAS 105, 14262 (2008) | source of a number (bulk Tc) | p. 2 | matches | none found | medium |
| [33] Dynes et al., PRL 41, 1509 (1978) | basis of a method (electron-temperature fit) | p. 4 | matches | none found | low |
| [34], [35] Tersoff and Hamann (1983, 1985) | basis of a method (exponential z-dependence) | p. 6 | matches | none found | low |
| [43] Balatsky et al., RMP 78, 373 (2006); [44] Ohnmacht et al., PRR 5, 033176 (2023) | theoretical basis for defect in-gap states | pp. 7, 9 | matches | none found | low |

Background, low priority, all records match: [1], [3]–[19], [21], [23]–[25], [27], [38]–[42]. Ref. [38] (Eugenio and Vafek, PRB 98, 014503) carries a correction notice; it is cited only as one of three possible origins of the region-II peaks, so no claim leans on it.

Incomplete or placeholder citations: none. The Supporting Information is referred to ("The following file is available free of charge.") but no file is named.

Relevant work not cited: the set-point effect on conductance maps acquired with per-pixel feedback, e.g. A. J. Macdonald et al., Nanotechnology 27, 414004 (2016), arXiv:1606.07402. A reader would expect it because the correlation analysis of Fig. 3(d) compares maps that share a per-pixel stabilization condition.
