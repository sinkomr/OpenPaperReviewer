# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: field- and temperature-dependent Raman spectroscopy (ad hoc items P-14 to P-16); coupled-oscillator model fitting (P-17 to P-19).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | pp. 3–5 |
| P-3 | Do headline quantities carry uncertainties with components? | C-UNCERTAINTY | Fig. 5 |
| P-4 | Are uncertainties propagated to derived quantities? | C-UNCERTAINTY | crossing field, Eq. 3 |
| P-5 | Are calibrations (spectrometer, field, temperature) described? | C-UNCERTAINTY | methods |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS | above TN, maps |
| P-7 | Are ordinary alternatives for the λ trend tested? | C-CONTROLS | p. 6 |
| P-8 | Is processing (peak extraction) described? | C-PROCESSING | Figs. 4, 5 |
| P-9 | Is evidence in proportion to each claim? | C-EVIDENCE | abstract |
| P-10 | Do conclusions match results? | C-EVIDENCE | Sec. IV |
| P-11 | Are values consistent across text, figures, SI? | C-CONSISTENCY | whole paper |
| P-12 | Can derived numbers be recomputed? | C-CONSISTENCY | fields, Eq. 3, Δ1, Δ2 |
| P-13 | Is the number of samples/spots stated; is there replication? | C-STATISTICS | methods |
| P-14 | Is laser heating bounded by a method sensitive at the temperatures used? | ad hoc (unverified judgement) | p. 2 |
| P-15 | Are linewidths reported and compared with the coupling? | ad hoc; benchmark Törmä and Barnes, Rep. Prog. Phys. 78, 013901 (2015) [C-010] | Fig. 3 |
| P-16 | Is the crossing observed within the measured range, not extrapolated? | ad hoc (unverified judgement) | abstract |
| P-17 | Are other phonons that couple to the magnon accounted for? | ad hoc; benchmark Vaclavkova et al. [C-001] | Eq. 1 |
| P-18 | Are fit-parameter correlations and model dependence examined? | ad hoc (unverified judgement) | Fig. 5 |
| P-19 | Are fitted values compared with independent determinations? | ad hoc; benchmark [C-001], [C-002] | p. 5 |

No core card was dropped. Blinding and randomisation (C-CONTROLS item 2) do not apply.

## Part B: Reference triage

Record checks were run with verify_citations.py on the identifiers in the PDF links.

| Ref | Role | Record | Notices | Priority |
|---|---|---|---|---|
| [14] Vaclavkova PRB 2021 | basis of the model; 13.5 T; zero-field splitting | matches | none found | high |
| [13] Liu PRL 2021 | prior low-T crossing | matches | none found | high |
| [36] Panda PRB 2026 | source of Eq. 3 | matches | none found | high |
| [12] McCreary PRB 2020 | magnon identification | matches (Crossref, hand check) | none found | medium |
| [21] Pawbake ACS Nano 2022 | model; low-T coupling | matches | none found | medium |
| [20] Zhang arXiv:2108.11619 [C-011] | low-T studies | lookup timed out; opened on arXiv | none found | medium |
| [26] Lee Nano Lett 2016 | zone folding, TN | matches | none found | low |
| [37] Carrington, Manzano 2003 | BCS form | not checked | — | low |
| [5], [24], [25] | coupling depends on ordered moment | [5] matches, [24] matches, [25] lookup failed | none found | low |

Background, record matches or not checked, low priority: [1]–[4], [6]–[11], [15]–[19], [22], [23], [27]–[35]. Lookups for [17] and [25] failed (HTTP 429). No mismatch or notice was found among the paper's references checked. Wildes et al., added by the review, has a 2026 erratum [C-009], not opened.

Incomplete citations: none seen. Relevant work not cited: Wildes et al., high-field magnetisation of FePS3, PRB 101, 024415 (2020) [C-004], which bears directly on the 124 T spin-flop estimate. A later preprint on the same question (arXiv:2611.04229 [C-005]) was posted after this version and could not have been cited.
