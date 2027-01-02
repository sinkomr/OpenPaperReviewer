# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: THz time-domain transmission spectroscopy of a thin film, THz Faraday polarimetry, and a two-band Kubo model. Ad hoc items were written for all three. All seven core cards apply; items about expectation bias (C-CONTROLS 2) are dropped as not applicable to a single-instrument physics measurement.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data and the analysis or code available or reproducible from the description? | C-AVAILABILITY | whole paper |
| P-2 | Do measured and derived quantities carry uncertainties and a stated calibration? | C-UNCERTAINTY | Figs. 3a, 5a; model parameters |
| P-3 | Is there a null measurement where the effect should be absent? | C-CONTROLS | Fig. 5a |
| P-4 | Are processing steps described and the results robust to them? | C-PROCESSING | time-trace cut, Eqs. 7, B |
| P-5 | Is the evidence in proportion to the claims, and do conclusions match results? | C-EVIDENCE | abstract, conclusions |
| P-6 | Do values and statements agree between text, captions, figures and equations? | C-CONSISTENCY | µ, g, temperature |
| P-7 | Number of samples and repeats; scatter consistent with noise? | C-STATISTICS | Figs. 3a, 5a |
| P-8 | Is the Faraday rotation antisymmetrized in magnetization (field cooling with both signs)? | ad hoc; benchmark Okamura et al. (C-002) | Fig. 5a |
| P-9 | Are the sample (growth, thickness, substrate, Tc, magnetization) and substrate index stated and correct? | ad hoc; benchmarks C-002, C-005 | Eq. 7, Fig. 3a |
| P-10 | Does the model's dc Hall conductivity obey the node-separation result for non-degenerate Weyl nodes? | ad hoc; benchmarks C-001, C-003 | Eqs. 1, 5; Fig. 4 |
| P-11 | Are fitted parameters obtained by a stated procedure, with correlations between them examined? | ad hoc; unverified judgement | Figs. 3–6 |
| P-12 | Can the plotted model curves be reproduced from the stated equations and parameters? | ad hoc; unverified judgement | Figs. 3b, 4, 5b, 6 |

## Part B: Reference triage

Record checks were made with `verify_citations.py` on all references that carry a DOI or arXiv link (all but 7 and 9).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 3 | theoretical basis of the dc Hall formula | p. 1 | matches | none | high |
| 22 | comparison; source of Eq. 7, of the arctan procedure and of µ | pp. 2, 3, 4, 7 | matches | none | high |
| 14 | source of µ and node energy; three node pairs | pp. 1–3 | matches | none | high |
| 21 | source of the 0.3 Å−1 separation | pp. 2, 3 | matches | correction (affiliation only) | medium |
| 24 | basis of Eq. 1 | p. 2 | matches | none | low (the Hamiltonian is a textbook form, checked directly) |
| 30, 31 | µ(T) | p. 3 | matches | none | low (Eq. A19 checked directly) |
| 32 | setup description | p. 7 | matches | none | low |
| 33, 34, 35 | polarimetry and Tinkham method | p. 7 | matches | none | low |

Background, low priority: 1, 2, 4, 5, 6 (the record has an erratum), 7 (not checked), 8, 9 (not checked), 10–13, 15–20, 23, 25–29.

- Incomplete or placeholder citations: none found.
- Relevant uncited work: none named.
