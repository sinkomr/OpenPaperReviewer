# Phase 1: Checklist and references

## Part A: Checklist
Techniques with ad hoc items: THz-TDS magneto-spectroscopy with time windowing; multi-oscillator lineshape fitting; CR-phonon coupled-mode analysis.

| Id | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and analysis code available or described to re-do? | C-AVAILABILITY | p.6 |
| P-2 | Do headline quantities carry uncertainties including systematics? | C-UNCERTAINTY | Figs. 3–4 |
| P-3 | Are uncertainties carried into derived quantities (g*, Λ, 59%)? | C-UNCERTAINTY | p.4–5, S4 |
| P-4 | Is polarization and time-domain calibration described? | C-UNCERTAINTY | S1 |
| P-5 | Is there a control where the effect should be absent? | C-CONTROLS | whole paper |
| P-6 | Is every ordinary alternative tested by measurement or analysis? | C-CONTROLS | p.2–3 |
| P-7 | Is each processing step described and tested for robustness? | C-PROCESSING | S1, S2 |
| P-8 | Are raw data shown or available? | C-PROCESSING | S1 |
| P-9 | Is evidence in proportion to each claim; independent lines? | C-EVIDENCE | headline |
| P-10 | Do abstract and conclusions match results? | C-EVIDENCE | p.1, p.6 |
| P-11 | Do values exceed established limits? | C-EVIDENCE | g* |
| P-12 | Same samples and values everywhere; numbers recomputable? | C-CONSISTENCY | whole paper |
| P-13 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2–4 |
| P-14 | Sample size and unit of replication stated? | C-STATISTICS | one film |
| P-15 | Fit choices (ranges, models, exclusions) disclosed? | C-STATISTICS | S2, S7 |
| P-16 | Is the apparent linewidth independent of the time window (window much longer than the ringing, or window included in the fit model)? | ad hoc; benchmark C-001 (windowing) | S1 |
| P-17 | Are both real and imaginary parts fitted (Kramers–Kronig consistency)? | ad hoc; benchmark C-003 (Cheng et al. fit both) | S2 |
| P-18 | Is polarization mixing between circular channels bounded? | ad hoc; unverified judgement | S1 |
| P-19 | Is the fitted carrier weight consistent with the stated carrier density (sum rule)? | ad hoc; unverified judgement (textbook f-sum rule) | S1, S5 |
| P-20 | Are mode positions robust to the lineshape parametrization? | ad hoc; unverified judgement | S6 |

Dropped: protection against expectation (blinding) from C-CONTROLS; image-duplication item: all panels are line plots.

## Part B: References

Record checks were run with `verify_citations.py` on the 92 references carrying a DOI or arXiv identifier (90 match, 1 mismatch, 1 not found). [51] is the Supplemental Material note, not an outside work.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [32] Baydin 2022 | comparison value 0.043; premise that CR was irrelevant | abstract, p.1–4 | matches | high |
| [34] Cheng 2020 | benchmark λ ≈ 0.09; comparison | p.2, 5, S7D | matches | high |
| [84] Marulanda 2025 (windowing) | basis of the processing | S1 | matches | high |
| [16] Juraschek & Spaldin 2019 | ionic estimate 0.02 µN | p.1, S9 | matches | medium |
| [33] Hernandez 2023 | g* of Pb1−xSnxTe | p.1, S9 | matches | medium |
| [55] Kawahala 2023 | film density and growth | S1 | matches | medium |
| [59] Pena 2021 | mass agreement | p.2 | matches | medium |
| [47, 48, 56, 57] | K = 13, valley geometry | p.2, S3 | matches | medium |
| [60–62], [63, 64] | self-energy form; decay interpretation | p.4 | matches | low |

Background, low: all remaining references [1]–[93]. Record problems: [86] first author differs from the registry record (the registry gives "Xian-Ting" as family name, so this is probably a name-order artefact of the record); [22] DOI 10.1080/00107514.2026.2756790 is not in the registry but resolves to the publisher (too new to be indexed, or an error; not judged). [5] carries a correction (doi:10.1038/s41567-022-01915-2); no claim leans on it.

Incomplete or placeholder citations: none found.

Relevant work not cited: none that could be verified in this run.
