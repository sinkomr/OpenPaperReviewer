# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: STM topography with moiré-site extraction; gate-tuned dI/dV spectroscopy and maps; atomically resolved sublattice contrast; continuum-model calculation. Ad hoc items were written for the first three and for the model comparison. Items benchmarked "unverified judgement" rest on no opened source.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main figures available? | C-AVAILABILITY | all figures |
| P-2 | Is analysis code or a re-implementable description given? | C-AVAILABILITY | Fig. 1, Fig. 4, S3 |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY | gap, twist, strain, LDOS ratios |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY | S3 strain solution |
| P-5 | Is the calibration of scanner and conductance described? | C-UNCERTAINTY | Methods, S3, S4 |
| P-6 | Is there a comparison where the effect should be absent? | C-CONTROLS | domain walls, sublattice contrast |
| P-7 | Is each ordinary alternative to the headline interpretation tested? | C-CONTROLS | Fig. 3, Fig. 4 |
| P-8 | Is every processing step described? | C-PROCESSING | Fig. 1c,g; Fig. 4 registration |
| P-9 | Are headline features robust to processing choices and visible in raw data? | C-PROCESSING | Fig. 4d,f; Fig. 1h |
| P-10 | Is the evidence strong enough for the tier-3 claims, from more than one independent method? | C-EVIDENCE | topological origin |
| P-11 | Do abstract and conclusions match specific results? | C-EVIDENCE | abstract, title |
| P-12 | Are values and samples the same everywhere and recomputable? | C-CONSISTENCY | twist angles, energies, gaps |
| P-13 | Do figures show what the text says, and do separate panels show separate data? | C-CONSISTENCY | Figs. 2-4 |
| P-14 | Is the number of independent domains, walls, spectra and devices stated? | C-STATISTICS | Figs. 3, 4 |
| P-15 | How were shown examples chosen, and does the scatter fit the noise? | C-STATISTICS | Fig. 3e inset, Fig. 4 |
| P-16 | Are in-gap wall states distinguished from non-topological boundary states (strain, confinement, electrostatics)? | ad hoc (benchmark: refs. 45, 46 of the paper, C-009, C-010) | Fig. 3 |
| P-17 | Is the gap defined and extracted by a stated criterion, with the tip-gating and gate calibration considered? | ad hoc (unverified judgement) | Figs. 2, 3 |
| P-18 | Is sublattice contrast referenced to a registered lattice with tip-asymmetry controls? | ad hoc (unverified judgement) | Fig. 4 |
| P-19 | Does the comparison model use the measured geometry and gate condition, with free parameters stated? | ad hoc (unverified judgement) | Fig. 3c,g |

No core card was dropped. Protection against expectation (C-CONTROLS 2) is not a meaningful item for a single-device imaging study and is not listed separately.

## Part B: Reference triage

All 48 main-text references were checked by identifier (verify_citations.py): 47 of the identifiers first supplied matched; ref. 34's first identifier was wrong in this review's input, and the Crossref record found by bibliographic search (doi:10.1038/s41563-025-02423-3) matches the reference as printed. Notices: ref. 32 carries a correction (doi:10.1073/pnas.2102335118); its content could not be retrieved. No retraction or expression of concern on any record. Supplementary references 1-8 overlap the main list or are standard; supplementary-only refs. 2, 4, 6-8 were not checked.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 25 Devakul 2023 | theoretical basis | p. 2, 4, 5; S1.1 | matches | none | high |
| 26 Guerci 2024 | theoretical basis | p. 2, 3, 4 | matches | none | high |
| 27 Nakatsuji 2023 | predicted domain-wall modes | p. 2, 3, 4 | matches | none | high |
| 33 Xia 2025 | transport evidence; model | p. 2, 5 | matches | none | high |
| 34 Hoke 2026 | prior supermoiré imaging; strain degeneracy | p. 2 | matches | none | high |
| 28 Yang 2024 | relaxation prediction | p. 2, 3 | matches | none | medium |
| 38 Nakatsuji and Koshino 2022 | strain effect on bands | p. 3 | matches | none | medium |
| 39 Bi 2019 | strain effect on bands | p. 3 | matches | none | medium |
| 37 Huder 2018 | isotropic strain has small effect | p. 3 | matches | none | medium |
| 45 Nichele 2016, 46 Shtanko 2018, 44 Ouyang 2026 | cited by the paper for non-topological wall states (44 not opened) | p. 4 | matches | none | medium |
| 31 Yin 2016, 32 Kerelsky 2021 | domain-wall edge modes | p. 2 | matches | 32: correction | medium |
| 40 Zhu 2020 | local commensuration | p. 3 | matches | none | low |

Background, low priority, records match: 1-24, 29, 30, 35, 36, 41-43, 47, 48.

Incomplete or placeholder citations: none found.

Relevant work not cited: S. Jiang et al., "Atomic-Scale Imaging of Lattice Relaxation and Topological Flat Bands in Helical Trilayer Graphene", arXiv:2609.39986 (v1, 30 Sep 2026): an STM study of HTG supermoiré domains, flat bands and domain-wall states, posted five weeks before this version (C-001).
