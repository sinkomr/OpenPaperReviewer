# Checklist and reference triage

## Part A: Checklist

Core cards (C-STATISTICS item 2, significance thresholds, dropped: no statistical tests are made).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data available, and where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described enough to redo? | C-AVAILABILITY 2 | models, phase, peak positions |
| P-3 | Same samples and values everywhere? | C-CONSISTENCY 1 | text, captions, SI |
| P-4 | Can quoted numbers and model curves be recomputed? | C-CONSISTENCY 2 | Fig. 2f, Table S2 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | all figures |
| P-6 | Do separate measurements show different data? | C-CONSISTENCY 4 | Figs. 3, 4, 5, S |
| P-7 | Is there a control where the effect should be absent? | C-CONTROLS 1 | SP-STS |
| P-8 | Blinding or pre-set analysis? | C-CONTROLS 2 | whole paper |
| P-9 | Is each alternative tested by measurement? | C-CONTROLS 3 | interpretations |
| P-10 | Is tier-3 evidence strong enough? | C-EVIDENCE 1 | F-02, D-07, E-09 |
| P-11 | Independent lines of evidence? | C-EVIDENCE 2 | headline claims |
| P-12 | Conclusions no stronger than results? | C-EVIDENCE 3 | abstract, discussion |
| P-13 | Any value beyond established limits? | C-EVIDENCE 4 | widths, splittings |
| P-14 | Number of independent objects stated? | C-STATISTICS 1 | all |
| P-15 | Selection of shown examples disclosed? | C-STATISTICS 3 | all |
| P-16 | Scatter consistent with the noise? | C-STATISTICS 4 | Figs. 4f, 5k,l |
| P-17 | Every processing step described? | C-PROCESSING 1 | Figs. 2e, 4c,d, 5j |
| P-18 | Raw data and robustness for key features? | C-PROCESSING 2, 3 | Fig. 2d,f |
| P-19 | Was tip-height dependence checked where states may be tip-gated? | ad hoc (STS), [C-004] | Fig. 5 |
| P-20 | Are tip and sample magnetization set independently? | ad hoc (SP-STM), [C-003] | Figs. 4f, 5k,l |
| P-21 | Is zero-energy spin contrast read by a stated criterion for trivial and Majorana states? | ad hoc (SP-STM), [C-001] | Fig. 5k,l |
| P-22 | Is tip polarization calibrated, and at what energy? | ad hoc (SP-STM), [C-003] | Figs. S7, S8 |
| P-23 | Is energy resolution adequate for the claimed splittings? | ad hoc (STS), [C-007] | Fig. 2 |
| P-24 | Is the lattice phase shift quantified with its method? | ad hoc (phase analysis), [C-005] | Fig. 4a-d |
| P-25 | Are uncertainties stated and propagated, and instruments calibrated? | C-UNCERTAINTY 1-3 | Figs. 4c,d, 5j,k,l |

Techniques: STM/STS (P-19, P-23), spin-polarized STM (P-20 to P-22), FFT lattice-phase analysis (P-24). YSR modelling is covered by the core consistency items.

## Part B: Reference triage

Records checked by identifier with verify_citations.py; notices: none reported for those looked up.

| Ref. | Role | Where | Record | Priority |
|---|---|---|---|---|
| [36] | YSR spin signature; prior spin test of zero-bias peaks | pp. 5, 8 | matches | high |
| [38] | tip-gated dispersing sub-surface states | pp. 3, 10 | matches | high |
| [41] | line defects trivial; phase method | pp. 3, 7, 8 | matches | high |
| [55] | basis for excluding topological edge states | p. 6 | matches | high |
| [57] | Majorana domain-wall proposal | p. 7 | matches | high |
| [58] | vortex zero-bias width | p. 9 | matches | medium |
| [59] | Majorana is spin-polarized | p. 10 | matches | high |
| [51] | YSR-like edge states | p. 6 | matches | medium |
| [56] | multiple packed peaks | p. 6 | matches | medium |
| [35] | spin-resolved Majorana test | p. 3 | matches | high |
| [49] | sign-changing s-wave order (used in B-10) | p. 5 | checked in Phase 7 | medium |

Background, low priority: [1]-[34], [37], [39], [40], [42]-[48], [50], [52]-[54]. Those looked up ([13], [30], [31], [33], [34], [37], [39], [40], [47], [48], [52]-[54]) match; [32] was not resolved to an identifier and not checked; the others were not checked.

Incomplete citations: the supplementary-information link reads "URL…". No "[ref]" placeholders.

Relevant work not cited: Sun et al., Phys. Rev. Lett. 116, 257003 (2016) [C-011], spin-selective Andreev reflection at a vortex zero-bias peak; a reader would expect it where spin-resolved tests of Majorana states are discussed.
