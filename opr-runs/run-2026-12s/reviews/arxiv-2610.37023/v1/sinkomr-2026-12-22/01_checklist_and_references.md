# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: potentiostatic electrodeposition, SEM/EDS, XPS, Raman, (S)TEM with FFT, EELS and EDS. Ad hoc items are written for electrodeposition, XPS, and EDS.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data available, and where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (fits, quantification) described well enough to repeat? | C-AVAILABILITY 2, C-PROCESSING 1 | Figs. 3, 4, Table 1 |
| P-3 | Does each headline quantity carry an uncertainty with its origin? | C-UNCERTAINTY 1 | Table 1, Table 2, lattice values |
| P-4 | Are uncertainties propagated into derived quantities? | C-UNCERTAINTY 2 | Table 1, lattice values |
| P-5 | Are calibrations described (SCE, BE scale, magnification)? | C-UNCERTAINTY 3 | Secs. 2, 3 |
| P-6 | Is there a comparison in which the claimed difference should be absent? | C-CONTROLS 1 | XPS, Raman, TEM |
| P-7 | Are ordinary alternatives for each headline interpretation tested by measurement? | C-CONTROLS 3 | Fe 2p, thickness, morphology |
| P-8 | Are unprocessed data for headline results shown or available? | C-PROCESSING 2 | Figs. 3–5 |
| P-9 | Does the evidence match the size of each claim, and are conclusions matched to results? | C-EVIDENCE 1–3 | abstract, Sec. 5, title |
| P-10 | Does any value exceed an established limit (Faraday, framework stoichiometry)? | C-EVIDENCE 4 | thickness, EDS N/Fe |
| P-11 | Same samples and values everywhere? | C-CONSISTENCY 1 | abstract, text, Table 1, supplement |
| P-12 | Can derived numbers be recomputed from given values? | C-CONSISTENCY 2 | Table 1, Table 2, Fig. 3h |
| P-13 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 2–9 |
| P-14 | Do separate panels show separate data? | C-CONSISTENCY 4 | Figs. 5–9 |
| P-15 | Number of independent samples stated per result? | C-STATISTICS 1 | all |
| P-16 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Table 1, 2 |
| P-17 | Are analysis and selection choices disclosed? | C-STATISTICS 3 | TEM regions, XPS analyses |
| P-18 | Is the scatter consistent with the measurement? | C-STATISTICS 4 | Table 1 |
| P-19 | Is the deposited amount checked against charge (thickness or mass versus Faraday's law)? | ad hoc (electrodeposition; benchmark: Baggio et al., ref. 35, C-001, which reports thickness at fixed charge) | p. 3, p. 8 |
| P-20 | Are XPS component areas, background and constraints reported when oxidation states are assigned? | ad hoc (XPS; benchmark: Major et al. 2020, unverified judgement: not opened) | Fig. 4 |
| P-21 | Is standardless light-element EDS quantification checked against a known composition? | ad hoc (EDS; unverified judgement) | Fig. 3 |

Dropped card items: C-CONTROLS 2 (blinding/randomization) does not apply to a materials characterization series.

## Part B: Reference triage

Record checks by scripts/verify_citations.py (DOIs found through Crossref search).

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 35 | source of lattice values; same bath | p. 9 | matches | none found | high |
| 4 | limiting PW composition; electrodeposited PW; morphology | pp. 1, 2, 4 | matches | none found | high |
| 51 | C-AFM switching and mechanism | p. 12 | record via arXiv preprint; DOI search returned only a supplement DOI | not checked | high |
| 55 | switching benchmark | p. 12 | matches | none found | high |
| 25 | Fe 2p binding energies | pp. 5, 6 | matches | none found | high |
| 30, 31 | literature Raman band positions | p. 6 | matches | none found | high |
| 6 | prior morphology, related XPS | pp. 2, 5 | matches | none found | medium |
| 17 | resistive switching in Au/PB/Ag | p. 11 | matches | none found | medium |
| 32 | 2121 cm⁻¹ shoulder | p. 6 | matches | none found | medium |
| 34 | in situ XRD lattice change | p. 9 | matches | none found | medium |
| 2 | framework structure | p. 1 | matches | none found | low |
| 10 | tailoring defects (biomedical) | p. 2 | matches | none found | low |
| 12 | carbon dots | p. 2 | lookup failed (rate limit); record seen via OpenAlex | not checked | low |

Background, low priority, not checked unless listed above: 1, 3, 5, 7–9, 11, 13–16, 18–24, 26–29, 33, 36–50, 52–54, 56–59, S1, S2.

Incomplete citations: none found as placeholders; the main text's "[vol.]" and "Journal Name" are template fields. The supplement header names a journal while the main pages keep the unfilled template.

Uncited work: none that a claim depends on.
