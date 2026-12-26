# Checklist and reference triage

## Part A: Checklist

Core cards (benchmarks as listed on the cards). Dropped: C-CONTROLS 2 is kept but only as shot ordering and analysis choices (no human-subject blinding applies); C-CONSISTENCY 4 (no duplicated-panel concern beyond Fig. 2b/c, which the caption declares as the same data) is kept.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is code or analysis detail sufficient? | C-AVAILABILITY 2 | model, dip maps |
| P-3 | Uncertainty on each quantity? | C-UNCERTAINTY 1 | g, α, balance points, thresholds |
| P-4 | Uncertainty propagated? | C-UNCERTAINTY 2 | derived values |
| P-5 | Calibration described? | C-UNCERTAINTY 3 | polarimeter, pump ellipticity |
| P-6 | Control where effect should be absent? | C-CONTROLS 1 | B = 0, field reversal |
| P-7 | Protection against drift or selection? | C-CONTROLS 2 | field and power sweeps |
| P-8 | Alternatives tested by measurement? | C-CONTROLS 3 | mechanism, depolarization |
| P-9 | Processing steps described? | C-PROCESSING 1 | maps, ⟨ρ0⟩ |
| P-10 | Unprocessed data shown? | C-PROCESSING 2 | Fig. 3 |
| P-11 | Robust to processing choices? | C-PROCESSING 3 | dip statistic |
| P-12 | Evidence proportional to claim? | C-EVIDENCE 1 | mechanism |
| P-13 | Independent lines of evidence? | C-EVIDENCE 2 | headline claims |
| P-14 | Conclusions matched to results? | C-EVIDENCE 3 | abstract, summary |
| P-15 | Values beyond established limits? | C-EVIDENCE 4 | ρ0, ρc, g, thresholds |
| P-16 | Same values everywhere? | C-CONSISTENCY 1 | power window, field range |
| P-17 | Numbers recomputable? | C-CONSISTENCY 2 | g, α, ξ |
| P-18 | Figures show what text says? | C-CONSISTENCY 3 | all figures |
| P-19 | Separate measurements, separate data? | C-CONSISTENCY 4 | Figs. 1–3 |
| P-20 | Sample size and unit stated? | C-STATISTICS 1 | shots per point |
| P-21 | Effect sizes, not thresholds? | C-STATISTICS 2 | dip values |
| P-22 | Analysis choices disclosed? | C-STATISTICS 3 | power normalisation, windows |
| P-23 | Scatter consistent with noise? | C-STATISTICS 4 | maps, histograms |

Ad hoc items. Techniques: single-shot polarization statistics of a condensate, dip-test bimodality, two-mode Langevin modelling.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-24 | Is the dip statistic compared with its null value for the sample size? | ad hoc; Hartigan & Hartigan 1985, doi:10.1214/aos/1176346577 (unverified judgement unless the source is opened; null quantiles recomputed here by Monte Carlo) | Figs. 1e, 3a |
| P-25 | Is the spin-flip time compared with the integration window? | ad hoc; del Valle-Inclan Redondo et al., NJP 20, 075008 (2018) | single-shot claims, model |
| P-26 | Is the response to pump ellipticity compared with the response to field (equilibrium reservoir imbalance estimate)? | ad hoc; Ohadi et al., PRX 5, 031002 (2015) | mechanism |
| P-27 | Is the polariton (not only exciton) Zeeman splitting of the condensate measured? | ad hoc; Sawicki et al., PRB 109, 125307 (2024) | mechanism |
| P-28 | Are model parameters fixed independently of the data they reproduce? | ad hoc; unverified judgement | Figs. 3d–f, 4b |

## Part B: Reference triage

Record checks by `scripts/verify_citations.py` using the DOIs linked in the PDF (refs 13 and 11 supplied separately).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [12] Ohadi 2015 | theory basis, pump-ellipticity bias, model | Intro, Model | matches | none found | high |
| [13] Redondo 2018 | bistability background; model-related | Intro | matches (author name printed "Y. d. V.-I. Redondo") | correction (doi:10.1088/1367-2630/aad934) | high (spin-flip time) |
| [15] Dreismann 2016 | "strong fields" statement | Intro | matches | none found | medium |
| [20] Bochin 2024 | weak-field bias prediction; mechanism of formation bias | Intro, Results | matches | none found | high |
| [28] Sawicki 2024 | Zeeman can vanish/reverse | Intro | matches | none found | medium |
| [14] Balas 2022 | bistability, model | Intro, Model | matches | correction on record (Crossref lists doi:10.1103/physrevlett.128.117401) | medium |
| [18] Hartigan 1985 | method | Results | matches (volume 13 missing as printed) | none found | medium |
| [29] Ryzhov 2020 | model | Model | matches | none found | low |

Background, low priority, records match unless named: [1]–[10], [16], [17], [19], [21]–[25], [27]. Named: [9] carries a correction (doi:10.1038/ncomms6625), background use only. [11] the DOI linked in the PDF (10.1126/science.1074481) resolves to a different paper (Raviv and Klein, "Fluidity of Bound Hydration Layers", C-009); the intended Deng et al. paper is 10.1126/science.1074464. [26] the linked DOI (10.1038/s41598-018-20592-w) returns no Crossref record.

Incomplete citations: [18] has no volume ("Ann. Stat. , 70").

Possibly relevant uncited work: Y. del Valle-Inclan Redondo et al., Phys. Rev. B 99, 165311 (2019), on spin inversion, hysteresis and collapse with elliptical pumping of trapped condensates. PDF hosts were refused by the network policy; the abstract was later read through OpenAlex (C-006). No finding rests on it.
