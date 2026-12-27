# Checklist and reference triage

## A. Checklist

Techniques: angle-dependent magnetotransport (AHE, PHE, AMR), OOP Hall loops, macrospin modelling. Ad hoc items cover the first and last.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data or a repository available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis/model described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | p. 4 |
| P-3 | Are samples, values and units consistent throughout? | C-CONSISTENCY | all |
| P-4 | Do recomputed numbers agree with quoted ones? | C-CONSISTENCY | pp. 4–5 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–3 |
| P-6 | Do separately presented sweeps agree where they share a condition? | C-CONSISTENCY, ad hoc | Figs. 2, 3 |
| P-7 | Is there a control where the effect should be absent? | C-CONTROLS | p. 4 |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS | p. 4 |
| P-9 | Is evidence proportionate, with independent lines? | C-EVIDENCE | abstract |
| P-10 | Do conclusions match results? | C-EVIDENCE | p. 5 |
| P-11 | Are processing steps (offset subtraction) described? | C-PROCESSING | p. 3 |
| P-12 | Are replicates and devices stated? | C-STATISTICS | p. 2 |
| P-13 | Do fitted quantities carry uncertainties? | C-UNCERTAINTY | p. 4 |
| P-14 | Is field-angle calibration described? | C-UNCERTAINTY | p. 2 |
| P-15 | Is field misalignment out of the rotation plane bounded, e.g. from the field dependence of the 2π Hall component? | ad hoc; benchmarks C-005, C-008 | Fig. 3c,d |
| P-16 | Are magnetization and anisotropy inputs measured by magnetometry on the film? | ad hoc; benchmark C-001 | p. 4 |

Dropped: blinding and randomization (not applicable); image-duplication benchmarks (no images).

## B. Reference triage

Records were checked with verify_citations.py (19 matched; lookups of three failed on rate limits). No notices were seen on the records opened.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [10] | growth, S-W model, tilt, θK | pp. 1–5 | matches | high (C-001) |
| [22] | MS value | p. 4 | matches | high (C-002) |
| [23] | MS value | p. 4 | matches | medium (C-010) |
| [17] | prior SRT in Tb/Co | p. 2 | matches | high (C-003) |
| [11] | tilt value | pp. 1, 4 | matches | medium (C-004) |
| [12] | contrast with Fe3Sn | p. 2 | lookup rate-limited; record seen in OpenAlex | medium (C-005) |
| [7] | SOT background | p. 1 | DOI found separately | medium (C-006) |
| [8] | SOT background | p. 1 | matches Crossref search | medium (C-007) |
| [19] | OHE small; resistivity | pp. 2–3 | matches | low (C-009) |

Background, low priority: [1]–[6], [9], [13]–[16], [20], [21]; [18] is a footnote. None with a mismatch among those looked up.

- Incomplete citations: [20] is given without chapter title; no placeholders.
- Uncited relevant work: You et al., PNAS 112, 10310 (2015), on tilted anisotropy, AHE under in-plane field and the current direction needed for field-free switching (C-008).
