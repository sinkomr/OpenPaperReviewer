# Checklist and reference triage

## Part A: Checklist
Techniques: broadband FMR, Fe L3 RIXS with DHO fitting, DFT with linear spin-wave theory. Ad hoc items written for FMR and RIXS; DFT handled by the core cards.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Data available, and where? | C-AVAILABILITY | p. 6 |
| P-2 | Analysis and calculation reproducible? | C-AVAILABILITY | Fits, DFT |
| P-3 | Uncertainties stated and obtained how? | C-UNCERTAINTY | αg, ε, γ |
| P-4 | Uncertainties carried into derived values? | C-UNCERTAINTY | γ, softening |
| P-5 | Instruments calibrated (resolution, energy zero)? | C-UNCERTAINTY | Fig. 4 |
| P-6 | Comparison where the claimed effect is absent, other factors matched? | C-CONTROLS | LFO vs LAFO |
| P-7 | Ordinary alternatives tested? | C-CONTROLS | Damping, assignments |
| P-8 | Processing steps described? | C-PROCESSING | Fits |
| P-9 | Unprocessed data shown? | C-PROCESSING | Figs. 2-4 |
| P-10 | Features robust to fit choices? | C-PROCESSING | Fig. 3 |
| P-11 | Independent lines of evidence? | C-EVIDENCE | Headlines |
| P-12 | Conclusions no stronger than results? | C-EVIDENCE | Abstract, conclusion |
| P-13 | Values beyond established limits? | C-EVIDENCE | αg, γ |
| P-14 | Same samples and values everywhere? | C-CONSISTENCY | Text vs figures |
| P-15 | Derived numbers recomputable? | C-CONSISTENCY | αg, r.l.u., γ |
| P-16 | Figures show what text says? | C-CONSISTENCY | Figs. 2-4 |
| P-17 | Separate measurements show separate data? | C-CONSISTENCY | Figs. 2-4 |
| P-18 | Number of independent samples? | C-STATISTICS | All |
| P-19 | Effect sizes with intervals? | C-STATISTICS | Comparisons |
| P-20 | Analysis choices disclosed? | C-STATISTICS | Fits |
| P-21 | Scatter consistent with quoted uncertainty? | C-STATISTICS | Fig. 1(c) |
| P-22 | Is the FMR width definition, g and linear-fit slope-to-αg conversion stated? Benchmark C-002 (abstract: linear width against frequency gives the damping; the convention itself is unverified judgement) | ad hoc | Fig. 1 |
| P-23 | Do DHO fits report ε, γ, regime and constraints per momentum? Benchmark C-006 | ad hoc | Figs. 3, 4 |
| P-24 | Are RIXS momentum and polarization stated for each spectrum? Benchmark C-005 | ad hoc | Figs. 2-4 |

Dropped: the randomization and blinding item of C-CONTROLS and the tier-3 item of C-EVIDENCE (no tier-3 claim).

## Part B: Reference triage
Records were looked up by DOI with verify_citations.py. Year "mismatches" it reported came from my truncated reference strings; I compared those with the list by eye and found no wrong record. Ref. [17] lookup was rate-limited (not checked). [32] is the supplement.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [22] | Al substitution keeps low damping; antisites | p. 1, 2, 5 | matches (10.1063/5.0163362) | none found | high |
| [24] | BLS linewidths in LAFO and LFO | p. 1, 5 | matches | none found | high |
| [25] | bulk LFO damping | p. 2 | matches | none found | high |
| [56], [57] | neutron linewidths | p. 5 | matches | none found | medium |
| [54], [55] | k^λ suppression | p. 5 | matches | none found | medium |
| [21] | LFO thin-film damping | p. 1 | matches | none found | medium |
| [30] | antisites (neutrons) | p. 2, 5 | matches | none found | medium |

Background, low priority: [1]-[16], [18]-[20], [23], [26]-[29], [31], [33]-[53], [58], [59]. Notices: [3] has a publisher's note (doi:10.1063/5.0231577, content not read, C-014); [23] and [26] are the same article, listed twice, with an author-affiliation and acknowledgement correction (C-013) that affects no claim.

Incomplete citations: none found apart from the unavailable [32]. Uncited work a reader would expect: none named.
