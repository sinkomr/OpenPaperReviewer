# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques central to the headline: DC magnetotransport (MR, angle scans), magnetometry (exchange bias), XRD/TEM. Ad hoc items written for the first two.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | all |
| P-2 | Do quoted values carry uncertainties and calibration? | C-UNCERTAINTY | Figs. 1–4 |
| P-3 | Is there a control where the effect should be absent? | C-CONTROLS | Figs. 3–4 |
| P-4 | Are alternatives tested by measurement? | C-CONTROLS | interpretation |
| P-5 | Is every processing step stated (normalization, offsets, averaging, loop normalization)? | C-PROCESSING | Figs. 2–4 |
| P-6 | Are conclusions no stronger than results, with evidence in proportion? | C-EVIDENCE | abstract, conclusions |
| P-7 | Same samples and values everywhere; panels consistent with each other and with the text? | C-CONSISTENCY | all |
| P-8 | Number of samples/devices and repeatability? | C-STATISTICS | all |
| P-9 | Do curves that share a geometry (field sweep vs angle scan) agree at common points? | ad hoc (logic; no outside benchmark) | Figs. 3–4 |
| P-10 | Is the measurement temperature and rotation plane stated, and drift/thermal offsets separated from MR? | ad hoc (unverified judgement) | Figs. 3–4 |
| P-11 | Is current shunting between layers accounted for when comparing stacks? | ad hoc; benchmark: current-sharing estimate in arXiv:1911.00943 | Au vs Py |
| P-12 | Are field offsets (magnet remanence) controlled for loop shifts of a few Oe? | ad hoc; benchmark: arXiv:1101.4737 | Fig. 2 |

No core card was dropped; C-STATISTICS applies only as device count and repeatability.

## Part B: Reference triage
Record check run once with verify_citations.py (32 entries with DOI).

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [33] Holanda 2020 PRL | source of lattice parameter; same materials system | p. 3 | matches | none reported | high |
| [2] Kohn 2013 | spin structure of IrMn3; "should not be generalized" | pp. 2, 5 | matches | none reported | high |
| [3] Zhang 2016 | IrMn3 structure/transport context | p. 2 | matches | none reported | medium |
| [4] Nogués 1999 | exchange bias | pp. 2, 5 | matches | none reported | medium |
| [5] McGuire & Potter 1975 | AMR as candidate mechanism | pp. 3, 6, 7 | matches | none reported | medium |
| [6] Chen 2013 | SMR | pp. 2, 6 | matches | none reported | medium |
| [7] Zhou 2015 | SMR vs proximity | pp. 3, 6, 7 | matches | none reported | medium |

Background, low priority (all others). Record problems: [13] DOI not found (the record is 10.1016/S0304-8853(99)00453-9); second-listed [26] (Avci) DOI resolves to a different paper (the work is Nature Physics, doi:10.1038/nphys3356); [31] DOI resolves to a different paper (10.1088/0022-3719/3/1S/310 is the work named); [38] DOI record matches (its author names are abbreviated differently, an indexing matter). No DOI, not checked: [16]–[20], first [21]–[23], [29].

Incomplete or duplicated citations: labels [21], [22], [23] are each used twice for different works; the first [21] and [32] are one work, as are the first [23] and [30]. No placeholders.

Relevant work not cited: measured AMR in metallic antiferromagnetic IrMn (R. Galceran et al., arXiv:1607.07999), which gives the scale a reader needs for the IrMn3/Au signal.
