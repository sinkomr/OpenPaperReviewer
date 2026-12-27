# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found misattributed, unsupported or nonexistent.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Read and Altman 1965 | metadata | could not open | — | stays unverified |
| C-013 | Roberts 1976 | metadata | could not open | — | stays unverified |
| C-014 | Kuz'menko et al. 1975 | none | could not open | — | stays unverified |
| C-015 | Massalski et al. 1990 | none | could not open | — | stays unverified |
| C-016 | d'Heurle and Gas 1986; Nicolet and Lau 1983 | metadata | could not open | — | stays unverified; record of the first work confirmed, DOI added |

Valid: C-001 to C-011 and C-017 (12 sources). C-001 to C-004: recorded quotations matched mechanically against the downloaded texts (C-001 in its arXiv version). C-005 to C-011: abstracts re-read at OpenAlex. C-017 (added): arXiv abstract.

Record lookup: C-004 is flagged for the year only, because the arXiv record is 2025 and the reference gives the 2026 journal year. C-009 and C-010 titles contain markup the lookup cannot match; authors, year and DOI agree. C-010 supports bulk superconductivity of NbGe2 only, which is all the review takes from it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01, barrier left above the well, Fig. 1d | about 18 nm (25 nm with the zone) | 18 nm; 25 nm | 74 − 56 = 18; 18 + 7 = 25 (values re-read on the figure) | yes |
| A-01, well width | about 16 nm | 15 nm | 89 − 74 | yes, within reading error |
| A-01, well depth in Fig. 2d | about 69 nm | 69 to 72 nm | 112 − 43; 112 − 40 | yes |
| C-02, D-01, Tc of continuous V | 4.0 against 4.15 K | 4.0, 4.15 K | Table I | yes |
| A-05, Ta/Ge equivalent thickness | about 14 nm | 13.8 nm | 12.1 × 63 / 55.4 | yes |
| A-05, density of Ta3Ge2 | about 63 atoms/nm³ | 63.0 | 14.39 / 688.1 × 6.022e23 × 5 | yes |
| C-07, extrapolated field at 0.80 K | about 0.34 T | 0.345 T | 0.264 + 0.050 × (0.264 − 0.175) / 0.055 | yes |
| C-11, oxygen suppression of Nb | about 4.6 K | 4.65 K; Tc 4.55 K | 5 × 0.93; 9.2 − 4.65 | yes |
| D-09, barrier ratio | 2.5 | 2.5 | 55 / 22 | yes |

## 3. Quotations

All 55 claim texts were matched mechanically: 51 exact, 1 as words only (A-05), 3 not found (B-09, B-13, B-18). The four were checked by hand against the text: B-09 is split by a page break and figure captions, B-13 by the hyphenation of "Step-wise", B-18 is a row of the transposed Table I, and A-05 differs only in symbols and line breaks. None carries a Major or Critical finding. The paper quotations in the synthesis for I-1 are verbatim.

## 4. Consistency

`claims.json` is built from the registry and the blocks. After the corrections, the synthesis table, blocks and `claims.json` agree. The group verdict counts in groups B and C were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 (was Major, Contradicted) | The barrier thickness is a sample description; every depth is measured from the metal interface, and Sec. IV only says it "may compound" the difference | no | severity lowered to Minor; verdict kept | Sec. V and Abstract ("approximately 5–12 nm thick near the metal–SiGe interface") rest on Figs. 1d, 2d, 3d, not on the barrier thickness; Sec. III B "far above the quantum well" concerns Ta, whose well is about 69 nm deep. No conclusion changes; the description needs correcting |
| C-02 (Major, Contradicted) | "Corresponding Ge sample" is the reacted V/Ge sample; and the continuous V/Ge twin was not imaged, so no data show V behaving alike on both | no | verdict lowered to Partially Supported; severity kept Major | Sec. III B: "this sample was not examined by TEM, so we cannot distinguish an essentially unreacted V film from a different reaction product". The paper's data do not contradict the claim; they do not establish it for V. Sec. IV ("the same processes") goes on to ignore this, so Major stands |
| D-01 (Major) | No oxygen peak appears at the metal–SiGe interfaces (Figs. 1d, 2d, 3d), Ge with surface oxygen reacted (Fig. 1b), and Sec. V claims no unique microscopic cause | no | answered in block and synthesis; confidence High to Medium; severity kept | Sec. V's caveat does not cover Sec. IV "it is the kinetics of reaction with the alloy barrier" or "the same processes" for V |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-01 rated Major although no conclusion depends on the barrier thickness | Severity Minor; moved from the Major findings to the minor points | group_A, synthesis | A-01 | no |
| 2 | C-02 rated Contradicted although the V/Ge twin was not imaged and Ta and Nb hold | Partially Supported | group_C, synthesis | C-02 | yes: Contradicted to Partially Supported |
| 3 | D-01 did not address the absence of an interfacial oxygen peak | Reply added; confidence Medium | group_D, synthesis | D-01 | no |
| 4 | B-12 rated Contradicted although ref. [50] does describe interrupted deposition | Partially Supported | group_B, ref_50, synthesis | B-12 | yes: Contradicted to Partially Supported |
| 5 | The NbGe2 Tc behind headline claim B-15 was unverified | Independent abstract added (C-017) | citations, group_B, synthesis | B-15 | no |
| 6 | B-01 said reaction at 390 °C depends on the incremental recipe, which was not shown | Now says the thermal histories differ | group_B | B-01 | no |
| 7 | Synthesis said in-plane data were "described as available" | Now says an in-plane magnet is described and no data are shown | synthesis | — | no |
| 8 | Unverified phase-diagram and Kirkendall references were not marked in the synthesis | Marked | synthesis, citations | B-03, B-05, B-07, B-14 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was).

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-012 and C-013 (β-Ta and α-Ta Tc, C-08); C-014 (ref. [62] on V, C-04); C-015 (equilibrium phases, B-03, B-07, B-14); C-016 (Kirkendall references, B-05). No Contradicted verdict or Critical or Major finding rests on any of them.
