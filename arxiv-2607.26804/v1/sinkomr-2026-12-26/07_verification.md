# Verification log

Done in a fresh context: yes
Web access: yes

Record lookups were run with verify_citations.py (Crossref, arXiv). Quotations from sources were matched against the copies downloaded in this run.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Jiang et al. 2020 | abstract | could not open (full text) | none | stays unverified; only the hν surface/bulk identification is used (E-01), which the abstract states |
| C-010 | Tusche et al. 2016 | abstract | could not open (full text) | none | stays unverified; B-09 does not rest on it |
| C-014 | Mæland et al. erratum | metadata | could not open | none | stays unverified; only its existence is stated |
| C-015 | Correction to Vocaturo et al. | metadata | could not open | none | stays unverified; reference text given a year after a record-lookup mismatch |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-011, C-012, C-013 (11 sources). Quotations for C-006, C-007 and C-011 did not match the layout-preserving text and were matched in a plain extraction. C-007 was also read at its KL passage (steep arc, kF about 0.45 Å⁻¹).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Methods topic 4, B-12 | kz(56 eV) = 0.04 | 0.044 | 0.5123·√(56−4.5+10.5) = 4.034 Å⁻¹; /1.0197 = 3.956 | yes |
| Methods topic 4 | kz(26 eV) = 0.16 | 0.158 | 0.5123·√32 = 2.898; /1.0197 = 2.842 | yes |
| Methods topic 4 | kz(22 eV) = 0.34 | 0.342 | 0.5123·√28 = 2.711; /1.0197 = 2.658 | yes |
| Methods topic 4 | kz(18 eV) = 0.46 | 0.461 | 0.5123·√24 = 2.510; /1.0197 = 2.461 | yes |
| D-10, synthesis | in-plane excitation 2.4 times weaker in p | 2.42 | 1 / sin²40° = 1/0.413 | yes |
| C-04, synthesis | offset 0.2 eV | 0.2 | −0.9 − (−0.7) | yes |

The grey levels in D-06 were not re-measured; D-06 no longer rests on them.

## 3. Quotations

All 53 claim texts were matched with build_claims.py: 44 exact, 6 as words only (B-02, D-06, D-07, D-13, D-14, E-01), 3 not found (C-05, D-08, D-10). The three were compared by hand: line breaks and mathematical symbols account for the differences. None of them is Critical or Major.

## 4. Consistency

claims.json was rebuilt from the registry and blocks; build_claims.py reports no problem. The synthesis appendix was updated for B-09, C-10, D-06 and D-12.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-09 (Major) | The dips are slight, the attribution is hedged, and no result depends on it | partly | severity lowered to Minor; verdict kept | p. 4 ("slight local reductions", "suggests", "can lead to"); the abstract omits it and the bulk conclusion on p. 4 ("Overall") does not use it |
| C-10 (Major) | State (1) is a band at the same momentum at several photon energies, as in Ref. [23]; the difficulty is stated | no | finding softened from Unsupported to Partially Supported; severity kept, since the abstract omits the caveat and (3) remains unshown | Fig. 4(b–d): band near 0.45 Å⁻¹ at 22 and 18 eV, weaker at 26 eV, which answers the objection for (1) only |
| D-12 (Major) | The claim is only that orbital data help interpret; qualitative insight is what is offered, and the missing systematic dependence is reported | partly | verdict raised to Supported; severity removed | p. 7 ("qualitative insight"), Fig. 6(b–e), p. 8; flaws in the two attributions remain in D-09 and D-10 |
| E-01 (Major) | DH states recur at the same (E, k) across photon energies and polarizations in the paper's own panels | no | reasoning rewritten; verdict and severity kept | Fig. 3(b, c), Fig. 6(b, c) answer it for DH; on KL p. 4 itself concedes (1) and (3) are close to bulk states, so the abstract still needs narrowing |
| E-02 (Major) | p. 4 states which KL states are weak or absent | yes, in part | text updated for (1); unchanged otherwise: the abstract drops the caveat | — |
| E-03 (Major) | A coherent picture is given by calculation and data on both faces | yes | marked blocked by E-01 and E-02 | — |

Minor finding also re-checked: D-06 (Partially Supported) quoted a sentence about the 26 eV panels and faulted it on 32 eV data. It is now Supported (p. 7, comparison of Fig. 6(b) and (d)).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Severity of the hybridization finding too high | Major to Minor | group_B, synthesis, claims.json | B-09 | severity only |
| 2 | Recurrence of KL state (1) across photon energies overlooked | Partially Supported, text rewritten | group_C, group_E, synthesis, claims.json | C-10, E-02 | yes (C-10) |
| 3 | "hν independence not shown for any state" overlooked recurrence in Figs. 3 and 6 | E-01 reasoning and synthesis rewritten | group_E, synthesis, claims.json | E-01 | no |
| 4 | D-12 judged more strictly than its modest wording | Supported | group_D, synthesis, claims.json | D-12 | yes |
| 5 | D-06 judged outside the data the sentence refers to | Supported | group_D, synthesis, claims.json | D-06 | yes |
| 6 | E-03 narrowing is inherited, not recorded as such | Blocked by E-01, E-02 | group_E, claims.json | E-03 | no |
| 7 | C-015 reference lacked a year | year added | citations.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (abstract; earlier hν-based surface/bulk separation, E-01, and the references note), C-010 (abstract; what Ref. [34] studies, B-09), C-014 and C-015 (records only; that an erratum and a correction exist).
