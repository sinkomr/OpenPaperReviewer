# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: (1) low-field magnetotransport on Hall bars (ad hoc items written); (2) interpretation of inhomogeneous-magnetization Hall/longitudinal voltages (ad hoc items written). No domain imaging was used.

| Item | Question | Source | Applies at |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Figs. 2(b), 4, Table 1 |
| P-3 | Are the same samples and values used everywhere? | C-CONSISTENCY | Figs. 1, 4, Table 1 |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY | Fig. 4, Table 1 |
| P-5 | Do figures have axes and show what the text says? | C-CONSISTENCY | Figs. 1, 2 |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 2, 4 |
| P-7 | Is there a control where the effect should be absent? | C-CONTROLS | Fig. 1 (high field), Fig. 2 (single domain) |
| P-8 | Are the ordinary alternatives tested by measurement? | C-CONTROLS | mechanism claims |
| P-9 | Is the evidence proportional to the claim; is there an independent line? | C-EVIDENCE | headline |
| P-10 | Are conclusions stated no more strongly than results? | C-EVIDENCE | abstract, summary |
| P-11 | Are processing steps described and correct? | C-PROCESSING | Fig. 4 caption |
| P-12 | Is the number of devices stated? | C-STATISTICS | whole paper |
| P-13 | Are uncertainties given and propagated? | C-UNCERTAINTY | Table 1, Fig. 2(b) |
| P-14 | Are field zero and calibration described at the few-Oe level? | C-UNCERTAINTY | Fig. 1 |
| P-15 | Are both longitudinal edges and both Hall pairs recorded, and is the part of R*AB, R*CD that the Kirchhoff identity does not fix tested? | ad hoc; benchmark: Cheng et al. PRL 94, 017203 (symmetry relations between edges), C-001 | Fig. 4 |
| P-16 | Is the domain configuration observed, not only inferred? | ad hoc; benchmark: Cheng et al. (simultaneous MOKE), C-001 | Figs. 3, 4 |
| P-17 | Are magnitudes compared between materials in a size-independent form? | ad hoc; benchmark: Fujiwara et al., Commun. Mater. 5, 239 (ρ_asym/ρ_xx), C-003 | Table 1 |

Dropped core items: protection against expectation (randomization, blinding) and effect sizes against significance thresholds, which do not apply to single-device transport loops.

## Part B: Reference triage

Record check by identifier lookup (`verify_citations.py`). Identifiers were found by a Crossref search on the reference text.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [1] Liu 2018 | intrinsic AHE of Co3Sn2S2; TC | pp. 2 | matches | none found | high |
| [9] Jiang 2021 | prior antisymmetric MR in Co3Sn2S2 | pp. 2, 4 | matches | none found | medium |
| [15] Zhao 2023 | prior bowtie MR | p. 4 | matches | none found | medium |
| [16-19] | reverse domains nucleate at same defects | p. 5 | [16], [18], [19] match; [17] record found by title and volume (doi:10.1063/1.5003719, Soldatov and Schäfer) | none found | medium |
| [20] Cheng 2005 | prior single-wall work; Table 1 value | pp. 6, 7 | matches | none found | high |
| [21] Bate 1961 | cited as Co/Pt work | p. 6 | matches | none found | high |
| [22] Niu 2021 | step-edge work; Table 1 value | pp. 6, 7 | matches | none found | high |
| [23] Hu 2024 | step-edge work; Table 1 value | pp. 6, 7 | matches (first author, year); volume is 36, printed as 10 | none found | high |
| [24] Su 2022 | tilted-wall work; Table 1 value | pp. 6, 7 | matches | none found | high |
| [25] Jia 2018 | wedge samples | p. 6 | matches | none found | medium |

Background, low priority: [2]-[7], [10]-[14]; all records match. [8] matches and carries a published author correction (doi:10.1038/s41467-018-06643-x, C-011); no claim leans on [8] alone.

Incomplete citations: none in the text. The "Fig. S3" reference has no supplement.

Relevant work not cited:

- K. Fujiwara et al., "Giant antisymmetric magnetoresistance arising across optically controlled domain walls in the magnetic Weyl semimetal Co3Sn2S2", Commun. Mater. 5, 239 (2024), doi:10.1038/s43246-024-00688-w (C-003). Same material, same mechanism, same size comparison.
