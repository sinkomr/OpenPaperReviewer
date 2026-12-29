# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: cryogenic two-port microwave Q measurement; COMSOL geometric factors and participation-model surface resistance; in-field superconducting-cavity testing. Ad hoc items were written for all three.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are the numbers of samples, cooldowns and ramps stated? | C-STATISTICS | whole paper |
| P-2 | Do temperatures, names and values agree across sections? | C-CONSISTENCY | whole paper |
| P-3 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Secs. V, VI |
| P-4 | Is there a control in which the claimed effect is absent (for example a copper rod)? | C-CONTROLS | Secs. V, VI |
| P-5 | Do interpretations survive an order-of-magnitude check? | C-EVIDENCE | Sec. V |
| P-6 | Do quoted numbers recompute from the paper's inputs? | C-CONSISTENCY | Secs. IV-VI |
| P-7 | Are uncertainties given on derived resistances and carried through? | C-UNCERTAINTY | Secs. IV-V |
| P-8 | Is the thermometry adequate for the sample whose temperature is claimed? | C-UNCERTAINTY | Sec. V A |
| P-9 | Are processing and extraction rules described well enough to repeat? | C-PROCESSING | Sec. III, V, App. A |
| P-10 | Is the participation model tested (mesh convergence, all modes, normal state) and is the inversion conditioned? | ad hoc: Braine et al. (ref. 27), arXiv:2208.11799 [C-006] | Sec. IV C |
| P-11 | Are reference surface resistances scaled with the skin-effect law that fits the material, and verifiable in the source? | ad hoc: Alimenti et al. (ref. 65), arXiv:2008.11656 [C-002] | Sec. IV A |
| P-12 | Is each surface resistance isolated by a measurement that changes only that surface? | ad hoc: Braine et al. (ref. 27) [C-006] | Sec. V |
| P-13 | Does the coupling correction use complex S-parameter data with baseline and mismatch handled? | ad hoc: Probst et al. 2015, arXiv:1410.3365 [C-008] | Sec. III, App. A |

Core cards: availability is addressed in the methods deep-dive (data on request, no code). No core card was dropped whole; image-duplication (separate data) has nothing to act on beyond the spectra examples.

## Part B: Reference triage

| Ref | Role | Where | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 61 Esmenda 2025 (NJP) | source of 10.3 mΩ and 12.2 µΩ | Sec. IV | matches (arXiv:2503.22637; title and authors compared by hand) | none seen | high |
| 65 Alimenti 2020 (SuST) | source of Nb3Sn normal resistance | Sec. IV A | matches | none seen | high |
| 64 Webb 1969 | source of Nb resistivity | Sec. IV A | matches | none seen | medium (no open copy) |
| 72 Godeke 2006 | critical values | Table IV, VI | not checked (report as cited has no identifier) | none seen | medium |
| 71 Caplan and Chanin 1965 | Al critical values | Table IV, VI | matches | none seen | low |
| 66 Keckert 2019 | Nb3Sn depinning frequency | Sec. IV B | matches | none seen | medium |
| 67 Aull and Knobloch 2015 | Nb depinning frequency | Sec. IV B, VI | matches | none seen | medium |
| 27 Braine 2023 | method: decomposition | Sec. IV A, C | matches | none seen | medium |
| 30 Posen 2022, 73 Posen 2023 | in-field Nb3Sn | Sec. I, V B | matches | none seen | medium |
| 50 Posen and Hall 2017 | coating process | Sec. II A | matches | none seen | low |

Background, low priority, record matching where checked: 17, 26, 31, 32, 42, 47. All others are background and were not checked.

Record not found by the identifier tried in this run: none for the works as cited; two DOIs guessed by the reviewer for refs. 52 and 61 did not resolve and are not evidence of any fault in the paper.

Incomplete citations in the text: none found. Ref. 41 and 35 are textbooks cited for critical fields.

Relevant work not cited: none that the review can name from a source it opened.
