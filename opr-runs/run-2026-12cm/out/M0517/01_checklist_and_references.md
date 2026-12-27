# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: resonant soft x-ray scattering (RSoXS) with structural modelling; polarised optical microscopy, birefringence and wedge cells; DSC and conventional XRD. Ad hoc items are written for RSoXS modelling (P-15 to P-18) and for phase identification (P-19).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the model or analysis code available or fully specified? | C-AVAILABILITY | SI section 2 |
| P-3 | Do peak positions, ε, γ and temperatures carry uncertainties? | C-UNCERTAINTY | Figs. 2, 3, S5; p. 12 |
| P-4 | Are RSoXS q and temperature calibrations described? | C-UNCERTAINTY | Methods |
| P-5 | Are the same samples and values given everywhere (text, figures, tables)? | C-CONSISTENCY | all |
| P-6 | Can derived numbers be recomputed? | C-CONSISTENCY | p. 4, 5, 12; SI |
| P-7 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1, 3, 5, 6, S7, S8 |
| P-8 | Are separate panels separate data? | C-CONSISTENCY | textures, maps |
| P-9 | Is there a comparison in which the effect is absent? | C-CONTROLS | SmCTB-mod vs neighbouring phases |
| P-10 | Are ordinary alternatives tested by measurement? | C-CONTROLS | SmCTB-mod, SmC4 |
| P-11 | Is the evidence proportionate to a new structure? | C-EVIDENCE | D, E claims |
| P-12 | Are conclusions matched to results? | C-EVIDENCE | abstract, conclusions |
| P-13 | Are processing steps of maps and peak extraction described? | C-PROCESSING | Figs. 2, 3, S5 |
| P-14 | Are sample and run numbers stated; is the phase reproducible on heating and cooling? | C-STATISTICS | Figs. 3, S5 |
| P-15 | Is every claimed reflection shown in an intensity profile above background? | ad hoc; benchmark: measured spectra and intensity ratios as in Salamończyk et al. 2019 | Fig. 3 |
| P-16 | Does the model reproduce positions, relative intensities and absences over the whole measured q window? | ad hoc; same benchmark | SI section 2 |
| P-17 | Are competing structures (other phase relations, chirality patterns, coexistence) searched and excluded? | ad hoc; same benchmark | p. 12–13, SI |
| P-18 | Are fitted molecular parameters (α, θ) constrained independently? | ad hoc; benchmark: Pearson et al. 2026, which takes θ from birefringence | SI Figs. S7, S8 |
| P-19 | Are phase assignments supported by at least two techniques? | ad hoc; unverified judgement | Figs. 1, 3, 4 |

No core card item was dropped. Effect-size/threshold and blinding items do not apply to this kind of study.

## Part B: Reference triage

Record check by `verify_citations.py` (all 25 main references and SI reference S3): every record matches as looked up by DOI. Notices: ref [12] carries an addendum (doi:10.1038/s41467-018-05334-x); no retraction or expression of concern found. The printed DOI link of [6] begins "0.1039" instead of "10.1039"; [21] gives volume "104".

| Ref | Role | Where cited | Priority |
|---|---|---|---|
| [13] Salamończyk 2019 | theoretical and modelling basis; DH structure | p. 5–10 | high |
| [14] Pearson 2026 | basis of the analysis; DH evolution | p. 3, 10 | high |
| [23] Pociecha 2021 | SH to DH continuity | p. 7 | medium |
| [20] Zhu 2016 | NTB pitch behaviour | p. 4 | low |
| [12] Abberley 2018 | SmCTB phases | p. 3 | low |
| [22] Cady 2001 | analogue SmCFI2 | p. 5 | low |
| [24], [25] | edge dislocations | p. 9 | low |

Background, low priority: [1]–[11], [15]–[19], [21].

Incomplete or placeholder citations: none in the text. The SI cites "Ref. S1" to "S3", which resolve. The Discussion's "As shown previously" (p. 13) has no citation number.

Relevant work not cited: none that I can name from a source opened in this run.
