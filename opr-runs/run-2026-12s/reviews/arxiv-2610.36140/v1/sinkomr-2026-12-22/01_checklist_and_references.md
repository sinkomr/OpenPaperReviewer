# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques with ad hoc items: single-crystal XRD (superstructure refinement), magnetometry of small crystals, heat capacity. PXRD, EDS and transport are covered by core cards.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY | all |
| P-2 | Do measured and derived quantities carry uncertainties? | C-UNCERTAINTY | Table S1, Figs. 3, 4, S1 |
| P-3 | Is calibration and background subtraction described? | C-UNCERTAINTY, C-PROCESSING | Methods |
| P-4 | Is there a control or background measurement in which the 50 K feature should be absent? | C-CONTROLS | Fig. 4a |
| P-5 | Are ordinary alternatives to the headline interpretation tested by measurement? | C-CONTROLS | p. 10 |
| P-6 | Are processing steps described, and do features survive them? | C-PROCESSING | Fig. 4 |
| P-7 | Is the evidence proportionate, with independent lines? | C-EVIDENCE | all |
| P-8 | Do conclusions match results? | C-EVIDENCE | abstract, conclusion |
| P-9 | Are names, values and units consistent everywhere? | C-CONSISTENCY | all |
| P-10 | Do derived numbers recompute? | C-CONSISTENCY | Table S1, S2, Fig. 3b, S1 |
| P-11 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2-4, S2 |
| P-12 | How many specimens were measured, and is reproducibility shown? | C-STATISTICS | magnetometry |
| P-13 | Superstructure: are centrosymmetric and other models excluded, and is absolute structure reported? | ad hoc (benchmark: Flack 1983, doi:10.1107/S0108767383001762, record only, unverified judgement) | p. 6-7 |
| P-14 | Superstructure: are the displacements that produce it identified by atom? | ad hoc (unverified judgement) | Table S2 |
| P-15 | Magnetometry: does the orientation dependence obey the crystal's tensor symmetry? | ad hoc (tetragonal second-rank susceptibility; textbook symmetry, unverified judgement) | Fig. 4a |
| P-16 | Magnetometry: are trapped oxygen and holder signals excluded near 40-55 K? | ad hoc (benchmark: Cooper et al., arXiv:2303.00090; Sasaki et al., arXiv:cond-mat/0402355) | Fig. 4a |
| P-17 | Heat capacity: is the sensitivity to a small broad anomaly quantified? | ad hoc (unverified judgement) | Fig. 4d |

No core card was dropped whole. The blinding and randomisation item of C-CONTROLS does not apply.

## Part B: Reference triage

Record checks by `verify_citations.py` (Crossref or DataCite) on the references with a DOI.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 30 (Xu et al., UIr4Al15) | Comparison compound: distances, ADPs, 310 K anomaly | pp. 2, 11 | no identifier given; found as arXiv:2610.01551 | none seen on its listing | high |
| 31 (Tobash et al.) | Structure of UIr4Al15 | p. 2 | matches | none reported | medium |
| 32-34 | Support for CEF or short-range correlations | pp. 2 | 32, 33 match; 34 lookup failed (HTTP 429), title read from OpenAlex | none reported | medium |
| 37, 38 | Basis of absorption corrections | p. 3 | match | none reported | low |
| 7-10 | Example of RT2Al20 cage compounds | p. 1 | match | none reported | low |

Background, low priority: refs 1-6, 11-29, 39-42. Ref 28's DOI was run together with ref 29 by text extraction, so its lookup failed (not checked). Ref 41 lookup failed (HTTP 429). Refs 35 and 36 have no identifier and were not checked.

**Incomplete citations:** ref 30 has only a year, no venue or identifier; ref 35 has no venue.

**Relevant work not cited:** none that can be named with a specific source opened in this run.
