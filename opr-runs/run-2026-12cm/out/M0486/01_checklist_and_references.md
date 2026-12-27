# Checklist and reference triage

## Part A: Checklist

Techniques: total X-ray scattering/PDF with double differencing (items written); atomistic PDF modelling and fitting (items written); SAXS sizing (none written).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | whole paper |
| P-2 | Do reported quantities (period, distance, tilt, PCC) carry uncertainties? | C-UNCERTAINTY | pp. 2-3 |
| P-3 | Is there a control in which the signal should be absent (ligand-free or powder NCs)? | C-CONTROLS | p. 2 |
| P-4 | Are alternative origins of the oscillation tested by measurement? | C-CONTROLS | pp. 4-5 |
| P-5 | Is every processing step stated, with parameters? | C-PROCESSING | SI pp. 3-4 |
| P-6 | Do features survive other processing choices (Qmax, subtraction parameters)? | C-PROCESSING | Fig. 1 |
| P-7 | Is evidence proportionate and each conclusion tied to a result? | C-EVIDENCE | abstract, p. 5 |
| P-8 | Are sample lists and values consistent everywhere? | C-CONSISTENCY | main text, SI |
| P-9 | Do separate measurements show separate data? | C-CONSISTENCY | Fig. S3 |
| P-10 | Is replication stated? | C-STATISTICS | SI p. 2 |
| P-11 | Are Qmin, Qmax and instrument damping reported? | ad hoc (unverified judgement; standard PDF practice) | SI p. 3 |
| P-12 | Are trace species and subtraction residuals excluded as sources of the ddPDF? | ad hoc; benchmark: retraction note doi:10.1038/s41467-024-50636-y | pp. 2-3 |
| P-13 | Is the nanoparticle contribution checked against measured NP powder? | ad hoc; benchmark: arXiv:1503.01887 | p. 2 |
| P-14 | Is model-data agreement compared with a null or competing model and outside the fit window? | ad hoc (unverified judgement) | pp. 3-4 |
| P-15 | Are fitted parameters inside, not at the edge of, their search range? | ad hoc (unverified judgement) | Fig. S4a |

No core card was dropped.

## Part B: Reference triage

Record check by `verify_citations.py` (DOI and arXiv lookups). Ref. 14 carries a retraction notice (doi:10.1038/s41467-024-50636-y). Ref. 7: arXiv record dated 2024, cited as 2025; otherwise matches.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 3 | sole support: rigidity and bidentate binding | p. 2 | matches | high |
| 9 | phase behaviour; CdSe superlattice failure | pp. 2, 5 | matches | high |
| 11 | support: layering simulations | pp. 2, 4 | matches | medium |
| 12 | support: layering simulations | p. 2 | matches | medium |
| 14 | prior ddPDF questioned | p. 2 | matches; retracted | high |
| 15 | prior ddPDF re-evaluated | p. 2 | matches | medium |
| 16 | oscillations attributed to molecular size | pp. 2, 5 | matches | medium |
| 17 | same | pp. 2, 5 | matches | medium |
| 18 | basis of subtraction method | p. 3 | matches | medium |
| 8 | NC solution background (p. 7 list); not cited for grafting density | intro | matches | high (bears on claims D-07, E-05) |
| 21 | source of grafting density 0.75 /nm² (thesis) | p. 3 | not checked | medium |
| 23, 24 | Pb-S bond length | p. 3 | matches | low |

Background, low priority: 1, 2 (match); 4-6, 13, 19, 20, 22, 25-29 (not checked, no identifier given in the paper); 7, 10 (ref 10 matches).

No placeholder citations. Relevant work not cited: none that a specific reader expectation requires beyond those above.
