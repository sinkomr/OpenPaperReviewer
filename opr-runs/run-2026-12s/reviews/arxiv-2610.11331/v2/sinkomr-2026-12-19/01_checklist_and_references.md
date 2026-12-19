# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: PYS (photoelectron yield spectroscopy) with a power-law threshold fit; model selection by a MAE-based AIC and Akaike weights; Durbin–Watson residual diagnostics; Kelvin-probe CPD; XPS binding-energy comparison; a two-component power-law fit; simulation of noise (shot noise) for criteria. Ad hoc items were written for AIC/Akaike weights, Durbin–Watson, Kane/Gobeli–Allen exponents and XPS referencing. No ad hoc items for the Kelvin probe or the shot-noise simulation (covered by P-5, P-17, P-18).

Items (card id in brackets; "applies to" in brackets after):

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the raw spectra behind the main results available, with an identifier or a stated reason? | C-AVAILABILITY 1 | Data statement p. 10 |
| P-2 | Is the analysis code available, or described well enough to repeat (scan, initial values, local-minimum handling, DW window)? | C-AVAILABILITY 2 | Sec. 2, p. 10 |
| P-3 | Does each reported quantity (n, Ith, Φ, two-component thresholds 4.70/5.28 eV) carry an uncertainty with its derivation? | C-UNCERTAINTY 1 | Abstract; Sec. 4.2–4.4 |
| P-4 | Are uncertainties carried into derived quantities (Ith − Φ, threshold orders, band diagrams)? | C-UNCERTAINTY 2 | Sec. 4.4; S2, S4 |
| P-5 | Is each calibration described (CPD probe against Au, assigned Au value, XPS C 1s referencing, PYS energy and yield scale)? | C-UNCERTAINTY 3 | S1, S2 |
| P-6 | Is there a control in which the effect should be absent (a single-component reference; a known-answer test of the diagnostic) and is it shown? | C-CONTROLS 1 | Sec. 4.1; S3, S6 |
| P-7 | Were criteria, the choice of spectrum 30 and the window length fixed before the Si data were seen? | C-CONTROLS 2 | Sec. 2.4, 4.1, 4.3 |
| P-8 | For each headline interpretation, is each ordinary alternative tested (drift or surface change during a scan, gap states, band bending, scattering, instrument response)? | C-CONTROLS 3 | Sec. 4.2–4.4; S4, S5 |
| P-9 | Is every processing step described and repeatable (initial values, fit range, local minima, k count)? | C-PROCESSING 1 | Sec. 2.1, 2.3 |
| P-10 | Are raw and processed data shown side by side for the key results? | C-PROCESSING 2 | Figs. 2–4 |
| P-11 | Do the flags survive reasonable changes of processing choices (step width, fit range, window, k counting, N)? | C-PROCESSING 3 | Sec. 2.2–2.4; S6 |
| P-12 | (C-EVIDENCE 1, tier-3 claims) Dropped: the paper makes no tier-3 claim. | C-EVIDENCE 1 | — |
| P-13 | Does more than one independent line of evidence support each headline claim? | C-EVIDENCE 2 | Sec. 4.2–4.3 |
| P-14 | Does each conclusion match a result stated no more strongly? | C-EVIDENCE 3 | Abstract; Sec. 6 |
| P-15 | Is any value beyond an established limit (for example Ith below the measured Φ)? | C-EVIDENCE 4 | Sec. 4.4; Table S4 |
| P-16 | Are the same samples and values used everywhere (abstract, text, tables, SM)? | C-CONSISTENCY 1 | Throughout |
| P-17 | Can the quoted statistics be recomputed from the values given? | C-CONSISTENCY 2 | Sec. 4; S6 |
| P-18 | Do the figures show what the text says? | C-CONSISTENCY 3 | Figs. 2–4, S3–S5 |
| P-19 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 3, S3, S5 |
| P-20 | Is the number of independent samples stated, and what is the unit of replication? | C-STATISTICS 1 | Sec. 3; S1 |
| P-21 | Are conclusions based on effect sizes with uncertainties and not on thresholds alone? | C-STATISTICS 2 | Sec. 4.2–4.3 |
| P-22 | Are choices that affect the result (exclusions, representative spectrum, windows) disclosed? | C-STATISTICS 3 | Sec. 4.2, 4.3 |
| P-23 | Is the scatter what the measurement should give? | C-STATISTICS 4 | Figs. 3, S3 |
| P-24 | (ad hoc, AIC and Akaike weights) Do Akaike weights from a likelihood with independent Laplace errors measure the reproducibility of n when residuals are serially correlated or heteroscedastic, and does the Δ AIC > 10 rule apply as cited? Benchmark: Burnham and Anderson 2004 (doi:10.1177/0049124104268644). | ad hoc | Sec. 2.2, 4.3 |
| P-25 | (ad hoc, Durbin–Watson) Are the dL value and the one-sided test valid for a nonlinear MAE fit with a threshold parameter, heteroscedastic residuals and N = 49 of which many are baseline? Benchmarks: Durbin and Watson 1951 (doi:10.1093/biomet/38.1-2.159); Savin and White 1977 (doi:10.2307/1914122). | ad hoc | Sec. 2.3, S6 |
| P-26 | (ad hoc, PYS theory) Are the exponents and the two-component model (n = 1 direct, n = 5/2 indirect, thresholds 0.3 eV apart) used as in the cited theory and experiment? Benchmarks: Kane 1962 (doi:10.1103/PhysRev.127.131); Gobeli and Allen 1962 (doi:10.1103/PhysRev.127.141). | ad hoc | Sec. 1, 4.3; S5, S7 |
| P-27 | (ad hoc, XPS) Is a Si 2p binding energy referenced to adventitious C 1s a valid measure of the relative surface Fermi-level position between samples whose work functions differ? Benchmark: Greczynski and Hultman 2020 (doi:10.1016/j.pmatsci.2019.100591); this source was reached at metadata level only, so the item is an unverified judgement. | ad hoc | Sec. 4.4; S2 |

## Part B: Reference triage

Record check by `verify_citations.py` (Crossref) on all 15 numbered references and S1, run 2026-12-19; Crossref gives no notices (corrections or retractions) for any of them. Reference [5] shows a year "mismatch" only because the reference line has no year ("In press"); its record is dated 2026-11-30, so "In press" is now out of date.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [1] Kane 1962 | Theoretical basis of the exponents, the 0.5 spacing and Table S6 | p. 1; Sec. 2.2; S7 | matches | none found | high |
| [2] Gobeli and Allen 1962 | Basis of the two-component model and of the 0.3 eV threshold order | p. 1–2; Sec. 4.2–4.3; S5 | matches | none found | high |
| [3] Miyazaki et al. 1999 (= S2) | Support for n = 3 in Si PYS and for gap-state emission in H-terminated n+ Si | p. 2; Sec. 4.2; S4.2, S5 | matches | none found | high |
| [5] Yagyu et al. 2026 | Basis of the method: Laplace AIC, MAE, RMR, previous criteria | p. 2–5 | matches (year absent in the paper's line) | none found | high |
| [8] Savin and White 1977 | Source of dL = 1.46 | p. 4 | matches | none found | high |
| [10] Burnham and Anderson 2004 | Source of the ΔAIC > 10 rule | p. 7 | matches | none found | medium |
| [4] Yagyu et al. 2025 | Basis of the first method (exReLU) | p. 2–3 | matches | none found | medium |
| [7] Durbin and Watson 1951 | Basis of the DW statistic | p. 4 | matches | none found | medium |
| [9] Fowler 1931 | Benchmark for n = 2 in Au | p. 6 | matches | none found | medium |
| [S1] Sze and Irvin 1968 | Source of the doping estimates | S1 | matches | none found | medium |
| [15] Yagyu 2022 | Source of "Ybg at a few counts per second" | p. 8 | matches | none found | medium |
| Background: [6], [11], [12], [13], [14] | Motivation, textbook, organic exponents | pp. 2, 7, 8 | all match | none found | low |

Incomplete or placeholder citations: ref. [5] is "In press" (record now dated 2026-11-30). "Table S6 of the Supplementary Material" is cited to "[S4]" in the SM and "[1]" in the main text for the same table (Kane's Table I); not an error. No "[ref]" placeholders.

Relevant work not cited: Greczynski and Hultman, "X-ray photoelectron spectroscopy: Towards reliable binding energy referencing", Progress in Materials Science 107, 100591 (2020), because the paper compares C 1s-referenced Si 2p binding energies across samples of different work function (S2) and a reader would expect the referencing problem to be discussed. Record confirmed (Crossref); full text not reached.
