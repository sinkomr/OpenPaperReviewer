# Checklist and reference triage

## Part A: Checklist

Techniques: dual-gate magnetotransport (Rxx, Ryx maps and loops), Hall quantization, Středa/Landau-fan analysis, activation analysis, gate- and field-driven switching, sample fabrication and stacking identification, continuum-model and Hartree-Fock calculations. Ad hoc items were written for quantization, Středa analysis, activation gaps and switching (P-10 to P-13, P-16).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data and analysis code available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties? | C-UNCERTAINTY | Table 1, Středa slopes, gaps |
| P-3 | Are uncertainties carried into derived values? | C-UNCERTAINTY | slopes, gaps, twist angles |
| P-4 | Is density calibration described? | C-UNCERTAINTY | Methods F |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | quantization, mechanism |
| P-6 | Is each processing step described, and raw data shown? | C-PROCESSING | Methods G, H |
| P-7 | Do figures show what the text says, and conclusions match results? | C-CONSISTENCY, C-EVIDENCE | all figures |
| P-8 | How many independent devices support each result? | C-STATISTICS | Table 1 |
| P-9 | Are samples listed consistently and characterised? | C-CONSISTENCY | Table 1, ED 1-3 |
| P-10 | Is "quantized" backed by Rxy = h/Ce² with Rxx → 0, over a range of gate and temperature? | ad hoc; benchmark Serlin et al. 2020 [C-013] | Figs. 3, ED 4-9 |
| P-11 | Do independent observables agree on each headline value? | C-EVIDENCE | C = n |
| P-12 | Are Středa extrema, fit window and errors shown? | ad hoc; benchmark Polshyn et al. 2020 [C-002] (fan analysis of a Chern insulator) | Fig. 4, ED 4, 6-8 |
| P-13 | Are activation gaps fit in a temperature range well below magnetic ordering, and models specified? | ad hoc; benchmark [C-013] | ED 9; theory |
| P-14 | Is cited supplementary material available? | C-AVAILABILITY | Supplementary Information |
| P-15 | Do citations support the statements attached to them? | C-EVIDENCE | introduction, discussion |
| P-16 | Is switching shown with a hysteresis test and is the mechanism separated from alternatives? | ad hoc; benchmark [C-002] | Fig. 4f, ED 4, 8 |
| P-17 | Are priority statements set against prior work? | C-EVIDENCE | abstract, conclusion |

Dropped: blinding and randomisation (C-CONTROLS 2) and null-hypothesis test reporting (C-STATISTICS 2-3), which do not apply to this transport study. Card benchmarks are those listed in the cards and are not re-cited.

## Part B: Reference triage

Record check: all 42 references with a DOI or arXiv identifier were looked up with `verify_citations.py`; all matched, none carried a notice. [2] has no identifier in the sources used and was not checked.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [16], [17] | theoretical precedent for layer-set Chern numbers | Introduction | matches | medium |
| [18] | theory and mean-field method | Introduction | matches | medium |
| [19], [20] | recent experimental realizations | Introduction, Sec. IV | matches | medium |
| [22] | resemblance claim | Sec. II | matches | medium |
| [26]-[29] | basis of the switching mechanism | Sec. III | matches | high |
| [30] | closest related (1+5) report | Sec. IV, note | matches | high |

Background, low priority: [1], [3]-[15], [21], [23]-[25], [31]-[43] (all match).

Incomplete or placeholder citations: none found. The hBN-alignment statement in Sec. IV has no citation.

Relevant work not cited: Chen et al., Nature 579, 56 (2020), a C = 2 Chern insulator in ABC trilayer graphene on hBN [C-001], which bears on the comparison in Sec. IV.
