# Phase 1: Checklist and reference triage

Core cards used: all seven. Dropped items: C-CONTROLS 2 (blinding and randomisation do not apply to transport sweeps).

Techniques: dc transport and switching currents of SQUIDs; Shapiro spectroscopy under antenna-coupled microwaves; CPR extraction from driven critical currents; RSJ simulation. Ad hoc items are written for the last three.

## A. Checklist

| # | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | p. 14 |
| P-2 | Do headline quantities carry uncertainties, carried into derived values? | C-UNCERTAINTY | Figs. 1-4, Tables 1-2 |
| P-3 | Is the switching-current extraction and its resolution described? | C-PROCESSING | Figs. 2-3 |
| P-4 | Is the effect absent where symmetry says it must be (Φ = 0, 0.5 Φ0)? | C-CONTROLS | Figs. 1-3, S2, S4 |
| P-5 | Are ordinary alternatives (heating, inductance, nonequilibrium) tested? | C-CONTROLS | Secs. 2.2, S4 |
| P-6 | Do values agree between text, tables, figures and captions? | C-CONSISTENCY | throughout |
| P-7 | Do figures show what the text says? | C-CONSISTENCY | throughout |
| P-8 | Is the number of devices and repeats stated? | C-STATISTICS | Sec. 2 |
| P-9 | Does the scatter fit the measurement resolution? | C-STATISTICS | Figs. 3c, 3f |
| P-10 | Do conclusions match results in scope? | C-EVIDENCE | Abstract, Sec. 3 |
| P-11 | Is each headline claim supported by more than one line of evidence? | C-EVIDENCE | Sec. 2.2 |
| P-12 | Is the Bessel-function (fast-driving) CPR fit used only where hf ≫ 2eI_cR? Benchmark: Tjøtta et al., arXiv:2511.14313. | ad hoc | Sec. S3.1 |
| P-13 | Do the fitted CPRs reproduce the dc interference pattern independently? Benchmark: same, Appendix C. | ad hoc | Tables 1-2 |
| P-14 | Are power comparisons across frequencies made on a coupling-independent axis? Benchmark: Wu et al., arXiv:2502.13391 (antenna coupling is frequency dependent). | ad hoc | Sec. 2.2 |
| P-15 | Are the RSJ inputs (I_c, R_n, f_J, CPR) stated so the run can be repeated? Benchmark: Seoane Souto et al., PRR 6, L022002. | ad hoc | Fig. 4 |
| P-16 | Is loop screening negligible for this L and I_c? Benchmark: Cuozzo et al., PRR 6, 023011. | ad hoc | p. 13, S4 |

## B. References

Record checks were run with `verify_citations.py` on DOIs and arXiv identifiers. No correction or retraction was reported on any record checked.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [41] | basis of the CPR extraction method | pp. 9, 13, 31 | exists; title as cited is that of v1, current v2 is titled "Fast-driving spectroscopy of current-phase relationships of individual Josephson elements" (script also flags first-author spelling) | high |
| [23] | theoretical basis (adiabatic formula, high-frequency reversal) | pp. 3, 7, 31 | matches | high |
| [20] | marks the state of the field beyond adiabatic driving; second-harmonic comparison | pp. 3, 5, 11 | located as arXiv:2502.13391 (no DOI given) | high |
| [17] | microwave enhancement to near unity | p. 3, 4 | matches | medium |
| [18] | theory of polarity reversal | p. 3 | matches | medium |
| [13] | N-junction efficiency bound | p. 11 | matches | medium |
| [16] | second-harmonic comparison | p. 11 | matches | medium |
| [15] | second-harmonic comparison | p. 11 | DOI record matches by title, but the article number found in the repository file name is 042601, cited as 041601 | medium |
| [8] | microwave tuning of SDE | p. 3 | matches | low |
| [28] | adiabatic fit form | pp. 7 | matches; no open copy | medium |
| [38] | fractional steps at higher frequency | p. 8 | matches; repository copy blocked | low |

Background, low priority: [1]-[7], [9]-[12], [14], [19], [21], [22], [24]-[27], [29]-[37], [39], [40], [42]-[45]; records checked for [1], [2], [30]-[32], [37], [42] (all match); others not checked.

Incomplete citations: none found. Relevant uncited work: none added.
