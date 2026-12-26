# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques: resistive Tc (ad hoc items), Hc2-based thickness (ad hoc), Hall density, STEM-EELS valence (ad hoc), thin-film growth series.

| Id | Question | Source | Applies |
|---|---|---|---|
| P-1 | Data available? | C-AVAILABILITY | whole paper |
| P-2 | Analysis described well enough to repeat? | C-AVAILABILITY / C-PROCESSING | Figs 2–4 |
| P-3 | Uncertainties stated and carried through? | C-UNCERTAINTY | Tc, ns, dsc, L3/L2 |
| P-4 | Calibration described (thickness, thermometry, field)? | C-UNCERTAINTY | Figs 3a, 4 |
| P-5 | Control where effect should be absent? | C-CONTROLS | buffered vs unbuffered |
| P-6 | Alternatives to the headline interpretation tested by measurement? | C-CONTROLS | mechanism |
| P-7 | Independent lines of evidence for headline claims? | C-EVIDENCE | mechanism, dsc |
| P-8 | Conclusions no stronger than results? | C-EVIDENCE | abstract, conclusion |
| P-9 | Values beyond established limits acknowledged? | C-EVIDENCE | Bc2 extrapolation |
| P-10 | Same samples and values everywhere? | C-CONSISTENCY | text vs figures |
| P-11 | Separate measurements show separate data? | C-CONSISTENCY | Fig 2 |
| P-12 | Number of samples per condition stated; scatter shown? | C-STATISTICS | series |
| P-13 | Selection of representative samples disclosed? | C-STATISTICS | Figs 2b, 2c, 4b |
| P-14 | Is Rn defined and the Tc criterion robust for broad transitions? | ad hoc; benchmark: ref 6 practice (C-006) | Tc |
| P-15 | Do in-plane Hc2 data cover enough range for dsc; are paramagnetic/SOC effects considered? | ad hoc; benchmark: ref 4 analysis (C-004) | dsc |
| P-16 | Is Mn valence from L3/L2 calibrated on standards measured under the same conditions? | ad hoc; benchmark: ref 40 (C-040) | Fig 3d |

Dropped: C-CONTROLS item on blinding and randomization (not customary for this kind of work).

## Part B: Reference triage
Record checks were run with verify_citations.py on all 62 references (DOIs located via Crossref; arXiv ids as printed): 57 match, 3 flagged (20 and 51 year differs from the record, online vs volume year; 50 first author written "T. Vu Thanh" vs record "Tra"), 2 lookups failed (23, 38; 23 opened directly on arXiv). Ref 1 carries an erratum (doi:10.1038/nature04773); background only. No retraction found.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 4 | (001) normal state; (111) Tc baseline | pp. 2, 4 | matches | high |
| 5 | (110) Tc baseline | p. 2 | matches | high |
| 6 | (111) baseline; spatial distribution of carriers | pp. 2, 4 | matches | high |
| 23 | (001) prior Tc | p. 2 | opened | high |
| 24 | Tc scales with ns | p. 4 | matches | medium |
| 25 | best prior (111) Tc | p. 2, Fig 2c | matches | high |
| 30 | Ta diffusion; manganite on KTO | pp. 3, Fig 2c | matches | high |
| 39 | LAO is electron reservoir | pp. 4, 6 | matches | medium |
| 40, 42 | Mn valence references | Fig 3d | matches | high |
| 45 | strain-related enhancement in STO | p. 6 | matches | medium |
| 48 | non-monotonic magnetism of LSxMO | p. 6 | matches | high |
| 51 | field-dependent permittivity narrows well | p. 6 | matches (year) | medium |
| 55 | band alignment favours transfer with x | p. 6 | matches | high |

Background, low priority: refs 1–3, 7–22, 26–29, 31–38, 41, 43, 44, 46, 47, 49, 50, 52–54, 56–62.

Incomplete citations: ref 49 has no author list (record: He et al.); ref 7 lists only the first author without "et al.".

Relevant work not cited: A. H. Al-Tawhid et al., "Enhanced Critical Field of Superconductivity at an Oxide Interface", arXiv:2304.14426 (LaMnO3/KTaO3(111), a manganite layer directly on KTO with superconductivity up to about 1.9 K at a 10 % Rn criterion) (C-063).
