# Checklist and reference triage

## Part A: Checklist

Core cards used: all seven. Dropped items: protection against expectation (no allocation or scoring step) is kept only as selection disclosure under P-10; image duplication applies only to the traces and is covered by P-4.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code or detail available? | C-AVAILABILITY | all |
| P-2 | Are values and ranges the same in abstract, text, figures and conclusion? | C-CONSISTENCY | all |
| P-3 | Can quoted factors be recomputed from the plots and tables? | C-CONSISTENCY | Figs. 2-4, Table I |
| P-4 | Do figures show what the text says, including repeated or separate measurements? | C-CONSISTENCY | Figs. 2-6 |
| P-5 | Is there a null comparison for each effect (empty cell, no neon)? | C-CONTROLS | tuning, Q |
| P-6 | Is each ordinary alternative (temperature, power, nonuniformity) tested by measurement? | C-CONTROLS | headline interpretations |
| P-7 | Is evidence in proportion, and are conclusions no stronger than results? | C-EVIDENCE | abstract, VI |
| P-8 | Are all processing steps (baseline, binning, fits, inversion) described? | C-PROCESSING | frequency to thickness, Q |
| P-9 | Do quantities carry uncertainties, carried into derived values, with calibration? | C-UNCERTAINTY | thickness, α, Q |
| P-10 | Are numbers of trials, exclusions and spread measures stated? | C-STATISTICS | Figs. 2c, 3b |
| P-11 | Is the temperature dependence of the bare resonator removed before shift is read as thickness? [C-001] | ad hoc: resonator film gauge | Figs. 2-4 |
| P-12 | Is the microwave drive power stated and its heating of the film checked? [C-001] | ad hoc: resonator film gauge | all |
| P-13 | Is the thickness inversion restricted to where the frequency resolves thickness? | ad hoc: resonator film gauge (unverified judgement) | Fig. 3b |
| P-14 | Are resonance fit model, background handling and coupling Q reported for loss data? [C-002] | ad hoc: resonator loss | Fig. 4 |
| P-15 | Are participation ratios used to test all dielectric channels? [C-003] | ad hoc: resonator loss | Eq. 1 |

Techniques with ad hoc items: resonator dielectric gauging of a film; resonator loss and participation analysis. Electrostatic tuning is compared with [17] in Phase 3.

## Part B: Reference triage

Records of all references with an identifier were checked with `verify_citations.py`: authors, year and title match.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [4] | spins on neon; quench films control thickness | I, VI | matches | none found | medium |
| [5] | 0.1 ms coherence | I | matches | none found | medium |
| [6] | helium linewidth limited by ripplons | I | matches | none found | medium |
| [7] | qubit films; surface disorder | I, VI | matches | none found | medium |
| [8] | triple-point wetting thickness | I | matches | none found | high |
| [9], [10] | qubit growth method | I | matches | none found | medium |
| [11] | high-Tc circumvents limit; freezing statistics agree | I, IV, VI | matches | none found | high |
| [12] | stripline formulas, cell, manifold | II, III, App. B | thesis, no identifier: not checked | - | medium |
| [13] | neon permittivities | II, App. B | matches | none found | high |
| [16] | oscillating films above a heat flux | III | matches | none found | medium |
| [17] | electric tuning of a cryogenic film | III | matches | none found | high |
| [18], [19] | YBCO limited by conductor loss | V | matches ([19]: DOI 10.1038/s41598-023-41472-z, found by search) | [19] Author Correction 10.1038/s41598-023-44720-4 (spelling of an author's name) | medium |
| [20], [21] | films can lower loss | V | matches | none found | medium |
| [22] | participation method | App. C | matches | none found | medium |

Background, low priority: [1], [2], [3], [14], [15] (records match).

Incomplete citations: [6] and [10] print page "1" (advance-publication form); no placeholders.

Relevant work not cited: none that would change a conclusion.
