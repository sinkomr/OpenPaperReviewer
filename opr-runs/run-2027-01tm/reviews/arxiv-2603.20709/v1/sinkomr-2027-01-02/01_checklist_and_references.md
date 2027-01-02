# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline claims: flux growth, single-crystal XRD, resistivity, field and angular magnetoresistance, Hall two-band analysis. Ad hoc items were written for each. Ad hoc items marked "unverified judgement" have no benchmark source opened in this run.

Dropped core-card items: protection against expectation (randomisation and blinding do not apply); image processing (no images carry a result).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Does the point scatter fit a measurement of this kind, and are the claimed differences larger than it? | C-STATISTICS | Figs. 2–5 |
| P-2 | Are the data behind the main results available, and is every listed measurement reported? | C-AVAILABILITY | Sec. II; whole paper |
| P-3 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Fits in Figs. 2–5 |
| P-4 | Do separate measurements of the same quantity agree? | C-CONSISTENCY | Figs. 2, 3, 4 |
| P-5 | Is the number of crystals stated and is each figure tied to one? | C-STATISTICS | Sec. II |
| P-6 | Is every processing step (symmetrisation, antisymmetrisation, geometry) described? | C-PROCESSING | Sec. II, III |
| P-7 | Can quoted numbers be recomputed from the figures and tables, with consistent units? | C-CONSISTENCY | whole paper |
| P-8 | Do reported values carry uncertainties, including model uncertainty? | C-UNCERTAINTY | fits |
| P-9 | Do fitted values survive a change of fit range or model? | C-PROCESSING | Figs. 2, 3, 4 |
| P-10 | Is an MR crossover shown by a derivative or separate low- and high-field fits? | ad hoc: magnetotransport [C-005] | Fig. 3(a) |
| P-11 | Are ordinary alternatives tested for each interpretation? | C-CONTROLS; C-EVIDENCE | Sec. III |
| P-12 | Does a claimed Kohler violation exceed the scatter, and are other causes considered? | ad hoc: magnetotransport [C-004] | Fig. 3(c,d,f) |
| P-13 | Are rotation geometry, angle zero and labels consistent? | ad hoc: angular MR (unverified judgement) | Fig. 4 |
| P-14 | Do cited works report what they are cited for? | C-EVIDENCE | Sec. I, III |
| P-15 | Is the two-band fit constrained by ρxx as well as ρxy, with parameter uncertainties? | ad hoc: Hall analysis [C-009] | Sec. III.D |
| P-16 | Do the quoted parameters regenerate ρ(T,0), the fit curves and the MR? | ad hoc: Hall analysis [C-009] | Fig. 5 |
| P-17 | Do derived structural numbers follow from the tables? | C-CONSISTENCY | Sec. III.A |
| P-18 | Is one lattice cell used throughout, with comparisons shown? | C-CONSISTENCY | Abstract, III.A, Table I |
| P-19 | Is the displacement model stated and the CIF deposited? | ad hoc: single-crystal XRD (unverified judgement) | Tables I, II |
| P-20 | Are phase purity and flux incorporation checked? | ad hoc: flux growth (unverified judgement) | Sec. II, Fig. 1 |
| P-21 | Is the evidence for the topological suggestion in proportion to it? | C-EVIDENCE | Sec. III, Conclusions |
| P-22 | Are sample dimensions, contacts and geometric factor given? | C-UNCERTAINTY | Sec. II |
| P-23 | Does any value lie beyond an established limit? | C-EVIDENCE | whole paper |

## Part B: Reference triage

Record check: all 28 references with a DOI match their records, and the lookup reported no correction or retraction notice (verify_citations.py, 2027-01-02). References [15] (APEX4) and [16] (SADABS) have no identifier and were not checked.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [10] | source of the quoted lattice parameters; comparison | Sec. I, III.A | matches | none found | high |
| [14] | support: no strong magnetic order | Sec. I | matches | none found | medium |
| [19] | comparison; basis for a square-net suggestion | Sec. III.C | matches | none found | medium |
| [20] | one of two supports: exponents and Fermi surface | Sec. III.C | matches | none found | medium |
| [21] | one of two supports: same | Sec. III.C | matches | none found | medium |
| [22] | theoretical basis for linear MR and Dirac states | Sec. III.C | matches | none found | high |
| [23] | same, second support | Sec. III.C | matches | none found | high |
| [24] | comparison; Kohler argument | Sec. III.C | matches | none found | medium |
| [25] | Kohler argument | Sec. III.C | matches | none found | medium |
| [26] | Kohler argument | Sec. III.C | matches | none found | low |
| [27] | comparison | Sec. III.C | matches | none found | medium |
| [29] | comparison: carrier densities | Sec. III.D | matches | none found | medium |
| [30] | comparison: carrier densities and nodal lines | Sec. III.D | matches | none found | medium |

Background, low priority, records match: [1]–[9], [11], [12], [13], [17], [18], [28].

Placeholder citations: "Fig. ??" appears three times (unresolved cross-references, not bibliography). No "[ref]" placeholders.

Uncited work a reader would expect: none named with a source opened in this run, except that disorder as a cause of linear MR (Parish and Littlewood, Nature 426, 162 (2003)) is a standard alternative [C-015].
