# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

The record lookup matched all 11 entries (authors, year, title, identifier; the C-001 reference gives its title, compared by hand).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Qureshi et al. 2026 | abstract | error | unsupported | The review's description of it (not a weak ferromagnet case) was incomplete: the source uses a field-induced weak ferromagnetic moment and the DM energy. F-01 reworded; verdict unchanged. |
| C-009 | Krotov et al. 2001 | none | could not open | none | Kept as unverified. No Critical, Major or Contradicted finding rests on it; the Phase 4 search for an open copy is logged. |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-010, C-011 (9 sources). Re-opened in this phase: C-001 (abstract), C-002, C-007, C-011 (saved copies). For the others the recorded quotation was checked against the statement it supports. No Critical or Major finding and no Contradicted verdict rests on an outside source.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03 | cA about 0.09 at 3.6 T | 0.083-0.086 | S/D = 13.4877/-6.1171 = -2.205; I101, I011 = 1.33, 0.60; cA = (1 - 2.205 × 0.73/1.93)/2 | yes |
| C-03 | 0.26 against 0.21 at 2 T | 0.258 against 0.21 | same formula with 1.215, 0.778 | yes |
| C-04 | dM/dH maxima 3.2 T (4 K), 3.7 T (6 K) | about 3.2, 3.6 | read again from Fig. 2d | yes |
| C-04 | half conversion 1.9 T | about 1.9 T | Fig. S5, cA = 0.25 between 1.8 and 2.0 T | yes |
| D-05 | about 89 % of saturation at H = 2 | 89 % | minimisation of the stated Hamiltonian: M = 1.79 of 2 | yes |
| D-05 | sample about 40 % at 9 T | 41 % | 1.43 / (2.3 × 1.5) | yes |
| D-02 | jump at H = 0.8, saturation at 2.4 | same | Fig. 4 and the minimisation | yes |
| E-01 | step about 0.45-0.5 % at 2 K | 0.48 % (Fig. 5b), 0.45 % (Fig. S4b) | read from both figures | yes; the 6 K value (0.26 %) was added to the summary |
| E-08, E-09 | 4.8, 6.7, 7.1 and 7.0 ps/m | same | μ0 P/H | yes |
| E-08 | about 7 ps/m from Jc(H) | 7.4 ps/m | 0.085 μA/m² / 0.0145 T/s × μ0 | yes |
| A-04 | 127 and 119 at 300 K | 127.3, 118.8 | (300 - TCW)/(μeff²/7.997) | yes; the plot shows about 108 (a), 128 (c) |

## 3. Quotations

All 51 claim texts were compared by machine with the paper's text: 46 exact; B-03, D-03 and F-03 match as words only; B-05 and C-03 were not found because of superscripts and subscripts and were checked by hand (p. 6 and p. 8): both are verbatim and correctly located.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` after `claims.json` was built from the registry and the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | Measured repopulation into the higher-susceptibility domains must raise dM/dH; in the model dM/dH rises only with repopulation | no | severity lowered (Major to Minor) | Results c, p. 8, Fig. 3c and Fig. S5; Fig. 4b against 4c; Introduction, p. 2 (anisotropic susceptibility). The attribution to switching stands; only the share of the feature needs a caveat |
| C-04 | 1.9 T is on the rising flank of a broad anomaly; a field distribution can put the maximum above the median | no | answered with evidence; confidence lowered to Medium | — (the paper does not argue it and says the two coincide) |
| C-05 | Demagnetizing fields, strain and defects distribute the switching field (p. 10) | partly | answered with evidence | — |
| D-01 | Repopulation is stated as phenomenological; smearing of the jump is explained (p. 10-11) | partly | answered with evidence | — (explained, not modelled) |
| D-03 | The necessity is claimed only within a minimal model, where it holds (Fig. S7) | no | verdict lowered (Unsupported to Partially Supported) | Results d, p. 9-11, and Fig. S7c: within the model the statement holds. Severity stays Major: the need for the term in the material is still not shown |
| D-05 | Parameters are unfitted and the shaded range is indicative | no | answered with evidence | — |
| E-01 | The step follows the field scale of the neutron repopulation and vanishes above TN | partly | answered with evidence | — (no null test) |
| E-03 | The plateau shrinks steadily toward TN; at 8 K a positive background may mask it | partly | verdict lowered (Unsupported to Partially Supported), confidence Medium | Figs. S4b and Results e, p. 12-13: no plateau above TN, a weak dip at 8 K, so the tie to magnetic order holds. Severity stays Major: domain origin is not singled out |
| E-07 | Without E the two time-reversal states would be equally populated; cooling used H∥[110] and E∥[001] (p. 13) | yes (built-in bias, no reversal) | none | — |
| F-05 | The strategy follows from symmetry (Introduction, p. 2) | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-03 and E-01 said the plateau is absent at 8 K with no step; Fig. S4b shows a dip under 0.1 % on a rising background | reworded; E-03 re-judged | group_E, synthesis | E-01, E-03 | E-03: yes |
| 2 | B-05 did not weigh that measured repopulation must contribute to dM/dH | reply added, severity Minor, I-3 rewritten around C-04 and C-05 | group_B, synthesis | B-05 | severity only |
| 3 | D-03 rated Unsupported although the statement holds within the model | Partially Supported | group_D, synthesis | D-03 | yes |
| 4 | E-01 summary gave 0.45 % for 2-6 K | 0.5 % at 2 K, 0.26 % at 6 K | group_E | E-01 | no |
| 5 | Description of ref. 9 | reworded; C-008 marked corrected | group_F, 04_references/ref_9.md, citations.json, synthesis | F-01 | no |
| 6 | Authors' replies from the paper were missing from C-04, C-05, D-01, D-05 | added; C-04 confidence Medium | group_C, group_D, synthesis | C-04, C-05, D-01, D-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the superseded statements.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (ref. 45, Krotov et al.). The paper's comparison with the maximum Cr2O3 coefficient (E-10) was judged against a secondary source (C-007), not against ref. 45.
