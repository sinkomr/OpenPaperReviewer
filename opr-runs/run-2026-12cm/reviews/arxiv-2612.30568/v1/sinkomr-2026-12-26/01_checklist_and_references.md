# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques: inelastic neutron scattering (INS), linear spin-wave fitting, magnetometry, ab initio anisotropy estimate. Ad hoc items are written for the first three.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data available, with identifiers that resolve? | C-AVAILABILITY | p. 5 |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | methods, SM |
| P-3 | Do headline quantities carry uncertainties with a stated origin? | C-UNCERTAINTY | Table I, H_SF, gap |
| P-4 | Are uncertainties and model assumptions carried into derived statements? | C-UNCERTAINTY | p. 4 |
| P-5 | Is a comparison shown where an effect should be absent? | C-CONTROLS | splitting, J11 |
| P-6 | Are ordinary alternatives tested for each interpretation? | C-CONTROLS | splitting, gap discrepancy |
| P-7 | Are processing steps (integration, peak fits) described? | C-PROCESSING | Figs. 1, 2 |
| P-8 | Is evidence in proportion to each claim; do conclusions match results? | C-EVIDENCE | discussion |
| P-9 | Do values agree across text, figures, captions, SM? | C-CONSISTENCY | all |
| P-10 | Can derived numbers be recomputed? | C-CONSISTENCY | all |
| P-11 | Is scatter consistent with error bars? | C-STATISTICS | Fig. 2d, S8 |
| P-12 | Is instrumental energy resolution quantified and included in the model comparison? | ad hoc (INS) [resolution statement as in Sears et al., C-005] | Figs. 1, 2, S9 |
| P-13 | Is the single-ion anisotropy term included or bounded by its effect on gap and spin-flop, not only its size? | ad hoc (LSWT) [Toth and Lake, C-002; Boventer, C-001] | p. 4 |
| P-14 | Are parameter degeneracies identified and resolved using intensities? | ad hoc (LSWT fitting) [Toth and Lake, C-002] | SM |
| P-15 | Is the spin-flop field compared with the gap (H_SF ≈ Δ/gμB)? | ad hoc (magnetometry) [Boventer, C-001] | Fig. 4 |

C-STATISTICS sample-size and threshold items do not apply beyond P-11 (single-sample physics measurement); C-CONTROLS blinding does not apply.

## Part B: Reference triage
| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [9] Liang 2012 | source of canting, µeff, TN, DMI argument | pp. 1, 4, 11 | matches | high |
| [3] Rousse 2002 | magnetic structure, distances | pp. 1, 3, Table I | matches | medium |
| [15] Whangbo 2004 | exchange paths, antiferromagnetic signs, J3/J4 agreement | pp. 2, 4, SM | matches | medium |
| [10] Guo 2023, [11] Bai 2024 | altermagnet candidacy | pp. 1, 5 | match | medium |
| [20] Sears 2026 | FeF2 comparison numbers | p. 5 | matches | high |
| [19] Gitgeatpong 2017 | nonreciprocity observable by INS | p. 4 | matches | high |
| [32] Boventer 2021 | DMI gap formula | SM p. 11 | matches | medium |
| [13], [14] Sunny | basis of calculation | p. 2 | match | low |
| [21], [22] data DOIs | availability | p. 5 | no registry record found by the script (DataCite-type DOIs) | low |

Background, low priority: [1, 2, 4-8, 12, 17, 18, 23-31]. Record notes: [2] the script reports a first-author mismatch (the PDF's text layer garbles diacritics, so this is taken as an extraction artefact); [27] reports a year mismatch (the text prints the year after "214117"; the parser read it wrongly, the record is 2020 as cited). No notices reported.

Incomplete citations: [16] has a placeholder URL. Uncited relevant work: none that the review relies on as missing.
