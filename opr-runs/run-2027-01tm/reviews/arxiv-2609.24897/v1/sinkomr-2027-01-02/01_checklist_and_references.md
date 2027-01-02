# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: magnetotransport and Hall analysis; resonant and temperature-dependent ARPES; DFT Berry-curvature calculation. Ad hoc items were written for all three. Thermodynamic and magnetization measurements are routine and covered by the core items. Core card items dropped: expectation protection (randomization, blinding; not practised for this kind of measurement), effect-size/threshold tests (no significance tests), separate-measurement duplication is kept.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data available, and where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to repeat; is the supplement available? | C-AVAILABILITY 2 | methods |
| P-3 | Do reported quantities carry uncertainties? | C-UNCERTAINTY 1 | Figs. 3, 8, values |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | σA, W, fits |
| P-5 | Is calibration (energy, temperature, resolution, geometry) described? | C-UNCERTAINTY 3 | ARPES, Hall |
| P-6 | Is there a comparison where the claimed effect should be absent (e.g. a region or quantity that should not change)? | C-CONTROLS 1 | Fig. 8 |
| P-7 | Is each ordinary alternative tested for headline interpretations? | C-CONTROLS 3 | Hall, ARPES |
| P-8 | Is every processing step described? | C-PROCESSING 1 | Eq. 1, EDCs, Fig. 9 |
| P-9 | Are unprocessed data shown for headline results? | C-PROCESSING 2 | Fig. 8 |
| P-10 | Do features survive reasonable processing choices? | C-PROCESSING 3 | fit window, normalization |
| P-11 | Is the evidence proportionate to tier-3 claims? | C-EVIDENCE 1 | H9-H11 |
| P-12 | Is each headline claim supported by independent methods? | C-EVIDENCE 2 | H4-H11 |
| P-13 | Is each conclusion stated no more strongly than its result? | C-EVIDENCE 3 | abstract, conclusions |
| P-14 | Do values exceed established limits or best reports without comment? | C-EVIDENCE 4 | σA, moments, γ |
| P-15 | Same samples and values everywhere? | C-CONSISTENCY 1 | whole paper |
| P-16 | Do derived numbers recompute? | C-CONSISTENCY 2 | CW fit, Cp, σA |
| P-17 | Do figures show what the text says? | C-CONSISTENCY 3 | all figures |
| P-18 | Do panels presented as separate measurements differ? | C-CONSISTENCY 4 | Figs. 4-8 |
| P-19 | Is the number of independent samples/cleaves stated? | C-STATISTICS 1 | all |
| P-20 | Are analysis choices (fit ranges, windows) disclosed and justified? | C-STATISTICS 3 | Eq. 1, 3, Fig. 8 |
| P-21 | Is the scatter consistent with the measurement? | C-STATISTICS 4 | Figs. 3, 8 |
| P-22 | Is the AHE separated from the ordinary term in a way valid in the temperature range quoted, and compared as σxy against M and σxx? | ad hoc, transport; Nagaosa et al. 2010 [C-001] | Eqs. 1, 2 |
| P-23 | Are mechanisms separated by a scaling that can discriminate ρ and ρ^2 terms? | ad hoc, transport; C-001 and Siddiquee et al. 2023 [C-002] | Eq. 3 |
| P-24 | Is the Fermi-Dirac division done with a resolution-convolved function? | ad hoc, ARPES; Chen et al. 2019 [C-003] | Fig. 8 |
| P-25 | Is reversibility on temperature cycling (surface aging) shown? | ad hoc, ARPES; unverified judgement | Figs. 7-9 |
| P-26 | Is the calculated AHC decomposed to show which states produce it, and its sensitivity to E_F and correlation treatment shown? | ad hoc, DFT; Wang et al. 2006 (method) unverified judgement on the sensitivity requirement | Fig. 5 |

## Part B: Reference triage

Record check by `verify_citations.py` on 16 references with DOIs (1-3, 5, 6, 11-15, 30, 35-38, 49): all match on first author and year. Ref. 29 also matches and carries an author correction (doi:10.1038/s41467-024-55351-2) that changes only an acknowledgement sentence (read in this run).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 1 | theory basis of AHE | intro, p.6 | matches | none found | medium |
| 29 | comparison (USbTe); motivates | intro, p.5, p.9 | matches | correction (acknowledgements) | high |
| 30 | comparison (UBiTe) | intro, p.5, p.9 | matches | none found | high |
| 35 | basis of Fert-Levy analysis | p.5 | matches | none found | high |
| 36 | basis of skew scattering | p.5 | matches | none found | medium |
| 37, 38 | evolution within ordered phases (USb2, UAs2) | p.10 | matches | none found | medium |
| 15 | family background (photoemission) | intro | matches | none found | low |
| 34 | ThPS phonon reference, source of ρmag | Fig. 1 | not checked (no DOI) | not checked | medium |
| 18 | structure, T_C | Methods, p.3 | not checked | not checked | low |
| 31 | supplement; placeholder "***" | throughout | not found | not checked | high (missing) |

Background, low priority: 2-9, 11-17, 19-28, 32, 33, 39-49. Records of those with DOIs listed above match; the rest were not checked. Ref. 10 is listed as "in press (2026)" (not checked).

Placeholder citations: Ref. 31 "at ***".

Relevant work not cited: none named; a search in this run found no specific source a reader would clearly require.
