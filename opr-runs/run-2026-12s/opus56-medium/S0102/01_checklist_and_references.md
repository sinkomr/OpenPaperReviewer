# Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: ZF and LF muSR with multi-component fits; Redfield analysis; muon-site and dipolar-field calculation. Ad hoc items are written for all three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the batches measured characterized, and is their number given? | C-STATISTICS 1 | Sec. II |
| P-2 | Does each quantity have the same value wherever it appears (figures, table, text)? | C-CONSISTENCY 1, 2 | Figs. 3, 4, 7, 8; Table I |
| P-3 | Is there a like-for-like control in which the claimed effect should be absent? | C-CONTROLS 1, 3 | Gd against Ho |
| P-4 | Do derived quantities carry uncertainties, and can they be recomputed? | C-UNCERTAINTY 1, 2 | Table I |
| P-5 | Is each field scale consistent with the relaxation rate or width it is said to explain? | ad hoc; Blundell review [C-011] | Figs. 3, 7; Sec. III, p. 9 |
| P-6 | Do features survive other fit functions, backgrounds and parameter sharing? | C-PROCESSING 1, 3; C-STATISTICS 3 | Figs. 3, 4, 6-8 |
| P-7 | Are the expected precession frequencies within the source bandwidth? | ad hoc; Giblin et al. [C-002] | Fig. 2; Sec. III, p. 9 |
| P-8 | Is a static Gaussian distribution identified by its line shape or by LF decoupling? | ad hoc; Blundell review [C-011] | Fig. 2b |
| P-9 | Is the Redfield relation used where fluctuations are fast, and is a uniform dynamic state excluded? | ad hoc; Arh et al. [C-004] | Fig. 7, Table I |
| P-10 | Is the link between component amplitudes and site multiplicities derived? | C-CONTROLS 3 | Fig. 4 |
| P-11 | Are the calculated sites validated by DFT+mu or a measured frequency, with correct magnetic inputs? | ad hoc; Pandey et al. [C-003] | Sec. III, p. 9 |
| P-12 | Are data, code and analysis detail available? | C-AVAILABILITY 1, 2 | whole paper |
| P-13 | Is each conclusion stated no more strongly than its result? | C-EVIDENCE 1-3 | Abstract, Sec. IV |
| P-14 | Do any values exceed established limits? | C-EVIDENCE 4 | Gd moment |

Dropped: C-CONTROLS 2 (blinding and randomization; not customary in this field), C-STATISTICS 2 (no significance thresholds used).

## Part B: Reference triage

| Ref. | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [18] | source of K1, K2, moments, TN1; basis of the calculation | pp. 2, 3, 5, 8, 9 | matches | none found | high |
| [35] | method for sites and fields | pp. 3, 9 | matches (v2 now current) | none found | high |
| [36] | Redfield relation | p. 7 | not checked (book) | not checked | high |
| [31] | EMU instrument; source bandwidth | p. 2 | matches | none found | medium |
| [21] | synthesis; bulk transitions | pp. 1, 2, 5 | matches | none found | medium |
| [22] | similar magnetocaloric response | pp. 2, 10 | matches (arXiv 2512.24758; journal version not checked) | none found | medium |
| [20] | ferroelectricity, uniqueness of Ho | pp. 2, 10 | matches | none found | medium |
| [41] | conceptual precedent | p. 11 | matches | none found | medium |
| [42-46] | support for the novelty statement | p. 11 | [42], [43], [44], [46] match; [45] not checked | none found | medium |
| [37] | covariance of amplitudes | p. 8 | matches | none found | medium |
| [38] | covariance of amplitudes | p. 8 | not checked | not checked | medium |

Background, low priority: [1-17, 19, 23-30, 32-34, 39, 40, 47, 48]. Of these [15], [16], [24], [25] and [28] were looked up and match; the others were not checked. [47] and [48] are beam-time proposals with no identifier.

Placeholders or incomplete citations: none in the text. [9] concerns gadolinium 4d-4f X-ray excitation, not 4d-4f magnetic exchange, and [10-12] are molecular compounds; these are background.

Relevant work not cited:

- D. S. Andrievskii et al., JETP Letters 106, 295 (2017), muSR on TbMnO3 with a two-phase state [C-005]. A reader would expect it beside the statement that nothing similar is reported in d-f oxides.
- T. Arh et al., arXiv:2201.01057, or any similar use of the Redfield relation stating its range of validity [C-004].
