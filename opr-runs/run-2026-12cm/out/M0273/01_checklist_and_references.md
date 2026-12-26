# Checklist and reference triage

## Part A: Checklist

Techniques: microwave impedance microscopy (MIM) with FEA inversion; thermodynamic (compressibility) analysis; linear-response theory of the QH state. Ad hoc items are written for the first two and for the edge modelling.

| # | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available with an identifier that resolves? | C-AVAILABILITY | p. 13 |
| P-2 | Do samples, values and conditions agree across main text and SM? | C-CONSISTENCY | all |
| P-3 | Can quoted derived numbers (gaps, μ, α2D) be recomputed? | C-CONSISTENCY | Fig. 2, 3 |
| P-4 | Is there a comparison in which each claimed effect should be absent (σxy=0 run, reference region for α)? | C-CONTROLS | Fig. 3, 6 |
| P-5 | Are ordinary alternatives (calibration, inhomogeneity, finite residual charging) tested? | C-CONTROLS | bulk, edge |
| P-6 | Do tier-3 and headline claims rest on more than one line of evidence? | C-EVIDENCE | abstract |
| P-7 | Does any value exceed established limits (μ, gaps, c_q)? | C-EVIDENCE | Fig. 2 |
| P-8 | Are inversion, background and normalization steps described and robust? | C-PROCESSING | S3, S4, Fig. 5 |
| P-9 | Are calibration and tip-geometry uncertainties carried into c_q, gaps and α2D? | C-UNCERTAINTY | Fig. 2, 3 |
| P-10 | How many devices carry each quantitative result? | C-STATISTICS | S1 |
| P-11 | Are the extracted gaps and μ(ν) consistent with capacitance, SET-type and transport measurements on graphene? Benchmarks: Yu et al. 2013; Yang et al. 2021; Young et al. 2012 | ad hoc (compressibility) | Fig. 2f,g |
| P-12 | Is the gap defined in a way that separates the incompressible gap from non-charging localized states? Benchmark: Yang et al. 2021 (static-limit measurement) | ad hoc (compressibility) | S4 |
| P-13 | Is the apparent edge width tested against probe geometry? Benchmark: Yan et al., arXiv:2602.17906 | ad hoc (MIM) | Fig. 5 |
| P-14 | Does the edge FEA reproduce the measurement mode (tapping demodulation) and is it compared with data on common axes? Benchmark: the paper's own S3.3 procedure | ad hoc (MIM) | Fig. 6 |
| P-15 | Is the EMP frequency estimate appropriate for a gated device? Benchmark: Kumada et al. 2014 | ad hoc (edge) | p. 10 |

No core card dropped entirely; the blinding/randomization item of C-CONTROLS and the p-value items of C-STATISTICS do not apply.

## Part B: Reference triage

Record checks were run with `verify_citations.py` on the DOIs found for the references. 52 matched. Ref. 8's year differs by the online/print convention (2021/2022). Two identifiers first tried were wrong guesses by the reviewer, not errors of the paper: Ref. 16 is doi:10.1038/s41586-024-08092-7 and Ref. 22 is doi:10.1063/5.0138831 (both match on Crossref). Ref. 27 carries an erratum (doi:10.1038/nature10186); only the background statement on fractional states leans on it. Ref. 59 (data DOI) does not resolve.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 31 Wang et al. 2023 | prior theory (Eq. 1); the EMP explanation argued against | p. 5, 9 | matches | high |
| 36 Young et al. 2012 | sole support (with 37) for gap agreement | p. 6 | matches | high |
| 37 Yang et al. 2021 | same | p. 6 | matches | high |
| 17 Yan et al. 2026 | prior result at ν=0; edge widths | p. 8, S7 | matches (Crossref) | high |
| 35 Yu et al. 2013 | background for capacitance; benchmark | p. 6 | matches | high |
| 45 Komissarov et al. 2024 | α2D–metric relation | p. 6, S16 | matches | medium |
| 34, 43 | capacitance and dielectric response | p. 6 | matches | medium |
| 3, 52 | EMP | p. 9, 10 | matches | low |
| 40–42, 46–49 | theory of polarization and metric bounds | p. 6 | match | low (textbook-level relations rederived in S6) |

Background, low priority: refs 1–7, 9–16, 18–30, 32, 33, 38, 39, 44, 50, 51, 53–58.

Incomplete or placeholder citations: none, apart from the SM URL placeholder in ref. 24.

Relevant work not cited: none that a claim depends on.
