# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply; no items dropped except as noted). C-AVAILABILITY 2 (code) is folded into P-2: there is no analysis code beyond peak fitting and line profiles.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data for the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis (peak fitting, ratios, strain) described well enough to repeat? | C-AVAILABILITY, C-PROCESSING 1 | Figs. 3, 4 |
| P-3 | Same samples and values everywhere? | C-CONSISTENCY 1 | all |
| P-4 | Do derived numbers recompute? | C-CONSISTENCY 2 | Eq. 1, 20 kV/cm, P1 fractions |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 1-5 |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY 4 | Figs. 1-5 |
| P-7 | Is there a control where the effect should be absent? | C-CONTROLS 1 | Figs. 4, 5 |
| P-8 | Selection, blinding or ordering stated? | C-CONTROLS 2 | all |
| P-9 | Is each ordinary alternative tested by measurement? | C-CONTROLS 3 | D, E, F groups |
| P-10 | Tier-3 claims: evidence strong enough? | C-EVIDENCE 1 | headlines |
| P-11 | Independent lines of evidence per headline? | C-EVIDENCE 2 | headlines |
| P-12 | Conclusions matched to results? | C-EVIDENCE 3 | abstract, Sec. 3 |
| P-13 | Values beyond established limits? | C-EVIDENCE 4 | 20 kV/cm, 92 nm bump |
| P-14 | Raw data shown; features robust to processing? | C-PROCESSING 2, 3 | maps, loops |
| P-15 | Number of independent samples stated? | C-STATISTICS 1 | all |
| P-16 | Effect sizes and scatter appropriate; selection of examples disclosed? | C-STATISTICS 2-4 | Fig. 3g, 5e |
| P-17 | Uncertainties stated and carried through; calibration described? | C-UNCERTAINTY 1-3 | P1 fractions, strain, field |
| P-18 | Is antipolar order shown structurally (diffraction, STEM), and is there a field-induced double hysteresis loop, as the definition of antiferroelectricity asks? | ad hoc (antiferroelectricity; benchmark: Catalan et al., Nat. Mater. 2026) | headlines |
| P-19 | Are SHG selection rules respected and the polarization geometry stated, and are other SHG-silent or SHG-weak states (paraelectric phase, antiparallel domains) excluded? | ad hoc (SHG; benchmark: point group 2 tensor, and Ye et al. 2023 on PE/AFE phases) | Figs. 1-4 |
| P-20 | Is field-induced SHG separated from EFISH, injected charge and ion migration (both polarities, current, sweep rate, electrode swap)? | ad hoc (electro-optic SHG; unverified judgement) | Fig. 5 |
| P-21 | Are Raman phase markers calibrated against a structurally identified reference, and degradation and heating excluded? | ad hoc (Raman; benchmark: Huang et al., APL 2024) | Fig. 3 |
| P-22 | Is strain measured (not only estimated) and checked against the sign and size needed for the transition? | ad hoc (strain engineering; benchmark: Chen et al., APL 2025) | Fig. 4 |

Techniques with ad hoc items: antiferroelectric identification, SHG microscopy, Raman phase identification, strain engineering, electric-field SHG switching.

## Part B: Reference triage

Record checks were run with verify_citations.py on identifiers found by bibliographic search (the paper prints none).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 17 Jia 2019 | theoretical basis of FE/AFE phases | Intro, p. 4-5 | matches | none found | medium |
| 28 Wang | ion-migration alternative | p. 12 | mismatch (year: online-early, cited without one) | none found | medium |
| 30 Catalan 2026 | background on AFE | p. 3 | matches | none found | high (definition of the headline claim) |
| 33 Pan 2024 | support for AFE actuation | p. 3 | matches | none found | medium |
| 39 Chen 2025 | strain basis; P1 assignment | p. 3, 8, 9 | matches | none found | high |
| 40 Mao 2026 | AFE and field switching predictions | p. 3, 11 | matches | none found | high |
| 41 Huang 2024 | P1L = AFE assignment | p. 3, 7 | matches | none found | high |
| 43 Ye 2023 | NbOCl2 stabilizes in FE and AFE | p. 4 | matches | none found | high |
| 45 Li 2019 | 156 cm-1 after air exposure; thin-film bending model | p. 7, 10 | matches | none found | high |

Background, low priority: refs 1-16, 18-27, 29, 31, 32, 34-38, 42, 44. Records match for all with identifiers except refs 3 and 20, which were not checked (no identifier was resolved by the script; a title search found doi:10.1021/acsnano.5c07236 [C-012] and doi:10.1021/acs.jpclett.4c01677 [C-013] with matching titles). Ref 37 carries a publisher correction (doi:10.1002/adfm.77390 [C-014], record only); it is cited only for the rarity of 2D antiferroelectricity, jointly with ref 38.

### Incomplete citations
None found. Ref 28 is listed as "n/a (n/a)".

### Relevant work not cited
None named: searches in this run found no other experimental report of antiferroelectric NbOCl2 at ambient pressure.
