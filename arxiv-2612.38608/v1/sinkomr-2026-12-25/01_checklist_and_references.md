# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: dc switching-current transport on a two-junction interferometer; Shapiro-step spectroscopy under microwaves; two-harmonic CPR modelling. Ad hoc items are written for all three.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | p. 6 |
| P-2 | Do headline quantities carry uncertainties and a stated extraction rule? | C-UNCERTAINTY | Figs. 1, 2, 4, 5 |
| P-3 | Is field offset and flux axis calibrated? | C-UNCERTAINTY | Figs. 2, 4, 5 |
| P-4 | Is there a control in which the diode effect should be absent? | C-CONTROLS | symmetric device, single junction |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Secs. II.A, II.B |
| P-6 | Are processing steps (V from dV/dI, Ic extraction) described? | C-PROCESSING | Figs. 4, 5 |
| P-7 | Is the number of devices and switching events stated, and replication shown? | C-STATISTICS | Sec. II |
| P-8 | Do the same quantities agree between figures? | C-CONSISTENCY | Figs. 2, 4, 5 |
| P-9 | Can derived numbers be recomputed? | C-CONSISTENCY | power, inductance, fit, frequency |
| P-10 | Do abstract and conclusions match the results? | C-EVIDENCE | abstract, Sec. III |
| P-11 | Is any value beyond an established limit? | C-EVIDENCE | alpha2 |
| P-12 | Are non-equilibrium or heating origins of half-integer steps excluded (temperature, frequency dependence)? | ad hoc; benchmark Iorio et al. 2023 [C-004], Zhang et al. [C-011] | Figs. 3, 4 |
| P-13 | Are loop-inductance or fluxoid mechanisms of half-integer steps excluded? | ad hoc; benchmark Vanneste et al. 1988 [C-009] | Fig. 4 |
| P-14 | Is the junction current asymmetry measured or tied to geometry, with non-equal harmonic content? | ad hoc; benchmark Souto et al. 2022 [C-002] | Sec. II.A |

No core card was dropped. The randomisation and blinding item does not apply to this kind of measurement.

## Part B: Reference triage

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 29 | theoretical basis, model, comparison (edge-state SQUID) | pp. 1–5 | matches | none found | high |
| 30 | theoretical basis (three conditions) | pp. 1, 3, 4 | matches | none found | high |
| 49 | theory of half-integer behaviour and JDE | p. 4 | matches | none found | medium |
| 46 | basis for reduced-frequency argument | p. 4 | matches | none found | medium |
| 43 | support for harmonic suppression with T | p. 2 | matches | none found | medium |
| 47, 48 | support for the boundary-weakening explanation | p. 4 | matches | none found | medium |
| 8 | comparison (gate-tuned SQUID) | pp. 1, 5 | matches | none found | medium |

Background, low priority (record checked through Crossref or arXiv): 1–7, 9–28, 31–38, 40–42, 45, 50, 51. All match as cited except: ref. 3 matches and carries a published correction (doi:10.1038/s41563-022-01340-z), which no claim here depends on; ref. 37's arXiv record lists a garbled first-author name that does not match the printed list order (record-side formatting, not a finding). Refs. 39 (supplement placeholder "at [URL]") and 44 (a book, Grover 1962) were not checked.

**Incomplete citations:** ref. [39] is a placeholder for supplementary material ("at [URL]").

**Relevant work not cited:** C. Vanneste et al., "Shapiro steps on current-voltage curves of dc SQUIDs", J. Appl. Phys. (1988), doi:10.1063/1.341471 [C-009]: half-integer steps near half flux in SQUIDs from a mechanism other than a second CPR harmonic. A. Iorio et al., half-integer steps of non-equilibrium origin in InSb junctions, arXiv:2303.05951 [C-004].
