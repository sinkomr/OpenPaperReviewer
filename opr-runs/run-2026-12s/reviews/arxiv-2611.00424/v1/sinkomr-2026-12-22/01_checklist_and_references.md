# Phase 1: Checklist and reference triage

## Part A: Checklist
Core cards, all seven applied. Techniques with ad hoc items: R(T,B) transport, GI-XRD line analysis, XPS depth profiling.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data for the main results available? | C-AVAILABILITY | p. 10 |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | pp. 4-7 |
| P-3 | Do quantities carry uncertainties, propagated into derived values? | C-UNCERTAINTY | Figs. 1-3 |
| P-4 | Is calibration described (thermometry, XRD, XPS)? | C-UNCERTAINTY | Sec. 2 |
| P-5 | Is there an untreated or thermal-history control? | C-CONTROLS | Sec. 2 |
| P-6 | Are alternative explanations tested by measurement? | C-CONTROLS | Secs. 3.1-3.3 |
| P-7 | Do features survive processing choices (fits, sputtering)? | C-PROCESSING | Figs. 2, 3 |
| P-8 | Are conclusions no stronger than results? | C-EVIDENCE | abstract, Sec. 4 |
| P-9 | Are there independent lines of evidence? | C-EVIDENCE | all |
| P-10 | Do values agree across text, figures and conclusion? | C-CONSISTENCY | all |
| P-11 | Can derived numbers be recomputed? | C-CONSISTENCY | pp. 5-9 |
| P-12 | Is the number of independent films stated? | C-STATISTICS | Sec. 2 |
| P-13 | Is scatter in keeping with the measurement? | C-STATISTICS | Figs. 1, 2 |
| P-14 | Is the transition width compared with intrinsic fluctuation and thermometric broadening? | ad hoc, benchmark Baeva et al. [C-002] | p. 5 |
| P-15 | Is Hc2(0) or the slope dHc2/dT extracted before claiming better field tolerance? | ad hoc, benchmark WHH dirty-limit form as used in [C-011] | Fig. 1d |
| P-16 | Are instrumental width and size/strain separation handled, and all reflections indexed? | ad hoc, unverified judgement | Fig. 2 |
| P-17 | Is texture established by a geometry that can show it, against a powder intensity ratio? | ad hoc, unverified judgement | p. 7 |
| P-18 | Are XPS quantification, fitting and sputter-damage limits reported? | ad hoc, judgement; [C-012] (abstract) for XPS reporting in general | Fig. 3 |

No core item was dropped; blinding and randomization (in C-CONTROLS) do not materially apply to this materials series.

## Part B: Reference triage
Record check: `verify_citations.py` on all 35 entries: 34 match, [33] was submitted without an identifier because its DOI is split by a space in the PDF text (title confirmed separately by a Crossref lookup of 10.1016/S0955-2219(01)00444-7). No correction or retraction notice was reported.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [25] | number (4.240 Å) | 3.2 | matches | high |
| [26] | second source for 4.240 Å | 3.2 | matches | medium |
| [22] | support for disorder reading of width | 1, 3.1 | matches | high |
| [23] | same | 3.1 | matches | medium |
| [35] | theoretical basis of the first Tc step | 3.3 | matches | high |
| [21] | oxygen lowers Tc | 1, 3.3 | matches | medium |
| [14] | 5.7 K record | 1 | matches | medium |
| [33] | oxygen removal mechanism | 3.3 | matches (Crossref) | medium |
| [27] | lattice spacing and stacking faults | 3.2 | matches | medium |
| [10] | oxygen lowers Tc | 1, 3.3 | matches | medium |

Background, low priority (all records match): [1]-[8], [11]-[13], [15]-[20], [24], [28]-[32], [34]. [9] matches but is not cited in the text.

- Placeholder citations: none.
- Uncited relevant work: none asserted.
