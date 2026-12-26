# Checklist and reference triage

## Part A: Checklist

Core cards: all apply. Techniques given ad hoc items: (i) stress and modulus from string eigenfrequencies, (ii) dissipation-dilution analysis of Q. X-ray reflectometry got one item marked as unverified judgement. Dropped: C-CONTROLS item 2 (blinding/randomization) does not plainly apply to a materials characterization.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data and analysis detail available? | C-AVAILABILITY | whole paper |
| P-2 | Are the same samples and values used everywhere? | C-CONSISTENCY | text, Figs. 2–4, S2 |
| P-3 | Can quoted numbers be recomputed? | C-CONSISTENCY | σ, E, α, Qintr, Q range |
| P-4 | Do figures show what the text says? | C-CONSISTENCY | Fig. 4b, Fig. S2b |
| P-5 | Is there a control or cross-check for each extraction? | C-CONTROLS | stress, Q |
| P-6 | Are ordinary alternatives tested? | C-CONTROLS | loss mechanism, normal state |
| P-7 | Is the evidence in proportion and independent? | C-EVIDENCE | headline claims |
| P-8 | Are conclusions no stronger than results? | C-EVIDENCE | abstract, conclusion |
| P-9 | Is each processing step described? | C-PROCESSING | fits of Figs. 2b, 4c |
| P-10 | Do results survive other processing choices? | C-PROCESSING | intercept, weighting, σ(l) |
| P-11 | Is the number of independent samples stated? | C-STATISTICS | all averages |
| P-12 | Does the scatter fit the uncertainties? | C-STATISTICS | Figs. 2c, 4b |
| P-13 | Does each quantity carry an uncertainty that includes model and systematic terms? | C-UNCERTAINTY | σ, E, α, Qintr |
| P-14 | Is calibration (temperature, lengths, thickness) described? | C-UNCERTAINTY | cryostat, l, h |
| P-15 | Is σ determined per length, or with a model that allows σ(l)? | ad hoc; benchmark Bückle et al., Ref. 59 | B claims |
| P-16 | Does the E uncertainty include length, thickness and density? | ad hoc; benchmark Klaß et al., Ref. 60 | C-01, C-02 |
| P-17 | Does the measured Q(l) follow the dilution formula before Qintr is taken from it? | ad hoc; benchmark Villanueva and Schmid, Ref. 29 | D claims |
| P-18 | Does the XRR model reproduce the fringes well enough for the quoted errors? | ad hoc; unverified judgement | A-02 |

## Part B: Reference triage

Record check: 85 references with a DOI or arXiv id were run through `verify_citations.py` (arXiv/Crossref records). 84 match; Ref. 54 differs in year only (2026 cited, preprint record 2025, later version dated 2026). No correction or retraction notice was reported. Refs. 63, 68 (books without DOI) not checked; Ref. 87 is the paper's own Zenodo archive (opened).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 54 Xu et al. | comparison, α, Qintr, fabrication | p. 1–6, S4 | year differs | high |
| 59 Bückle et al. | basis for σ(l) | p. 3, S2 | matches | high |
| 60 Klaß et al. | basis of E method | p. 2–3 | matches | high |
| 51 Müller et al. | same film, Tc, microwave Q | p. 1–2, 6 | matches | high |
| 69 Swenson | αSi values | p. 4 | matches | medium (not reachable) |
| 72 Schmid et al. (book) | Eq. (5), S2 | p. 4, S4 | matches | medium (not opened) |
| 29 Villanueva and Schmid | surface loss | p. 5 | matches | medium |
| 67 Strohauer et al. | normal state | p. 3 | matches | medium |
| 85, 86 | insulating NbTiN | p. 6 | match | medium |
| 43, 73 | superconducting benchmarks | p. 5, Table I | match | medium |
| 61, 62, 66, 74, 75, 76 | Table I values | Table I | match | medium |
| 68, 70, 71 | textbook values | p. 4 | 70, 71 match | low |

Background, low priority (records match): 1–28, 30–42, 44–50, 52, 53, 55–58, 64, 65, 77–84, 88.

Placeholder citations: none found. Uncited work: none that a specific source could be named for after one web search.
