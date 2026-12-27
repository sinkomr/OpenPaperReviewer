# Checklist and reference triage

## Part A: Checklist

Core cards: availability, consistency, controls, evidence, processing, statistics, uncertainty. Dropped: C-CONTROLS 2 as a blinding/randomization item is kept only as "sweep order" (P-4).

Techniques: (i) planar vdW tunnelling spectroscopy; (ii) four-probe transport; (iii) angle-resolved in-plane field with a vector magnet; (iv) Dynes-model phenomenology. Ad hoc items written for (i), (iii), (iv).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Values and figures agree with text? Numbers recomputable? | C-CONSISTENCY | Figs. 2–4 |
| P-3 | Is there a control where the anisotropy should be absent, and is it absent? | C-CONTROLS | normal state |
| P-4 | Are sweep order, repeats and drift addressed? | C-CONTROLS | Figs. 2–4 |
| P-5 | Are ordinary alternatives (strain, D field, tilt, inhomogeneity) tested? | C-CONTROLS | p. 11–12 |
| P-6 | Evidence proportionate to tier-3 claims; independent lines? | C-EVIDENCE | abstract |
| P-7 | Every processing step (normalization, ellipse fit, linear fit) described and robust? | C-PROCESSING | Figs. 2, 4 |
| P-8 | Number of devices and junctions stated; replication? | C-STATISTICS | whole paper |
| P-9 | Uncertainties and noise floor on η and θN? | C-UNCERTAINTY, C-STATISTICS | Figs. 2–4 |
| P-10 | Field alignment calibration shown? | C-UNCERTAINTY | p. 6 |
| P-11 | Displacement field stated, so that mirror symmetry can be judged (benchmark: Qin & MacDonald, arXiv:2104.14026) | ad hoc (iii) | p. 12–13 |
| P-12 | Tunnelling gap shown to close with the superconductivity used to interpret it (benchmark: Park et al., arXiv:2503.16410) | ad hoc (i) | Figs. 1, 3 |
| P-13 | In-plane critical field defined and compared with known MATTG values (benchmark: Cao et al., arXiv:2103.12083) | ad hoc (iii) | p. 6 |
| P-14 | Is the model's conclusion robust to the couplings it omits (benchmark: Lake & Senthil, arXiv:2104.13920) | ad hoc (iv) | p. 12–15 |

## Part B: Reference triage

Record check: 52 references with an identifier were run through verify_citations.py (Crossref/arXiv); all matched on first author and year. Refs 3, 38, 43, 44 were not in that run: ref 3 book matches in Crossref (title); ref 38's page "457–461" is the Russian-journal pagination (JETP Lett. 58, 469), given under the English journal name; refs 43 and 44 were confirmed by DOI lookup (10.1103/PhysRevB.38.5102; 10.1038/s41467-017-02016-y).

Notice: ref 47 carries a PNAS correction (10.1073/pnas.2507349122), on two expressions; the authors of that work say conclusions are unaffected.

| Ref | Role | Cited | Priority |
|---|---|---|---|
| 36 | basis of nodal-gap interpretation; earlier platform | p. 2, 3, 5 | high |
| 40 | comparison (rotation across dome); orbital-Zeeman claim | p. 11, 13 | high |
| 46 | basis for excluding inhomogeneity | p. 12 | high |
| 47 | strain background | p. 12 | medium |
| 6 | comparison (cuprate rotation) | p. 11 | medium |
| 31 | not cited for critical field; benchmark for it | p. 3 | high |
| 38, 39 | Volovik effect | p. 2 | medium |
| 49, 50 | Dynes model | p. 12 | low |

Background, low priority: refs 1–5, 7–30, 32–35, 37, 41–45, 48, 51–56 (ref 38 record note above).

Placeholder citations: none.

Relevant work not cited: Qin & MacDonald, arXiv:2104.14026, and Lake & Senthil, arXiv:2104.13920, both on how a displacement field lets an in-plane field act orbitally on MATTG.
