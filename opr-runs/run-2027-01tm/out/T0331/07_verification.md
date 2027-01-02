# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

`verify_citations.py`: 13 records match, 1 entry (C-008) has no identifier. The titles it could not match in C-006, C-009 and C-013 agree on comparison by hand (markup in the records). No source cited in phases 1 to 6 lacks an entry. Of the sources a Critical or Major finding rests on (C-001, C-002), the copies Phase 4 read were searched again; the statement on band convergence and hole effective mass is there. C-004 and C-005: recorded quotations found in the arXiv copies.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Zhou et al. 2014 | metadata | could not open | none | stays unverified; no Critical or Major finding rests on it |
| C-006, C-007 | Nadolny 1998; Orlowski 2002 | metadata | could not open | none | stays unverified; A-07 is Cannot Evaluate |
| C-008 | Ueda et al. 1994 | none | could not open | none | stays unverified; D-06 to D-08 marked accordingly |
| C-009 to C-013 | Davis; Yeh and Lindau; Kemeny and Cardona; Fano; Ley et al. | metadata | could not open or not opened | none | stays unverified; no Critical or Major finding rests on them |
| C-014 | JCGM 100:2008 | metadata | not opened | none | stays unverified; checklist and methods only |

Valid: C-001, C-002, C-004, C-005 (4 sources). No source was found in error.

## 2. Numbers

Figure values were re-digitized from the embedded Fig. 4 (917 × 515 pixels), zero taken beyond the Fermi edge.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, I-2 | Fig. 4a maxima equal within about 5 % | 3.9 and 7.3 eV, ratio 1.03 | 141.3 / 137.7 pixels | yes |
| E-01 | Fig. 4b minimum at 6.3 eV, about 0.15 of the 4 eV value | 6.2 eV, 0.14 | curve / 4 eV maximum | yes |
| E-01 | plateau 0.5 to 0.65 from 7.5 to 11 eV | 0.53 to 0.63; 0.35 at 7.0 eV | same | yes |
| E-07 | Te 5s move of 1.4 eV | 1.4 eV | 12.7 − 11.3; the paper gives 12.5 for SnTe | yes; block now states both |
| E-07, E-08 | no alloy maximum matching the SnTe peak near 12.7 eV | alloy maximum 11.2 to 11.4 eV, falling at 12.5 eV | Fig. 4c | yes |
| C-07, I-3 | minima 47.9, 46.4, 46.5 eV; residual about 3 % | 47.9, 46.4, 46.4 eV; 0.02 %, 3.3 %, 2.9 % | Eres − qΓ/2; F(48) / (1 + q²) | yes (3 % is for the deeper states) |
| C-10 | shift 0.45 eV | 0.45 eV | 50.15 − 49.7 | yes |
| D-02 | 0.35 of maximum at 0.4 eV, 0.5 at 1 eV | 0.34, 0.50 | Fig. 4a | yes |
| B-03, methods | ΔEDC = EDC51 − 0.97 EDC48 | 1.00 and −0.97 | least-squares fit of the three Fig. 4a curves | yes |
| E-06 | edge 0.55 (alloy), 0.4 (SnTe) of the 6 to 7 eV peak | about 0.55 and 0.4 | read by eye from an enlargement of Fig. 4c | yes |

## 3. Quotations

All 41 claim texts were matched against the paper's text with `build_claims.py --paper`: 39 exact, D-06 matches as words only (symbols in the cluster formula), C-03 not matched (line-break hyphenation in "cross-sections"). Neither belongs to a Critical or Major finding. The quotations behind the Critical and Major findings ("certainly influences", "a dominant maximum at 4 eV", "can be expected to influence") were found on the pages given.

## 4. Consistency

Before the corrections below, no claim differed between its block, the synthesis table and `claims.json`. `claims.json` was rebuilt from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-10 (Critical) | The body only says an influence "can be expected", and references 6 and 7 report Mn-induced convergence and heavier holes | no (the hedge was not mentioned) | answered with evidence; verdict and severity kept | — |
| E-11 (Major) | References 6 and 7 calculate band changes on Mn alloying | partly | answered: they concern L and Σ convergence and are not tied to the deep Mn 3d features | — |
| D-03 (Major) | "Dominant" means within the screened top 6 eV; the 7.3 eV peak belongs to the wide satellite structure | no | answered; verdict kept, confidence High to Medium; severity fixed by the headline rule | — |
| E-01 (was Major, Contradicted) | The paper's description of Fig. 4b lists the edge, 4 eV and a broad 7 to 11 eV structure; "at 7 eV" is shorthand for it | no | verdict lowered to Partially Supported (edge and 4 eV hold); severity lowered to Minor | Sec. 3, pp. 9-10 and Fig. 4a: the abstract's Mn 3d statements rest on Fig. 4a and on the edge, 4 eV and broad weight that both curves share, so only the Summary's "at 7 eV" needs correcting |
| E-07 (was Major) | A change at 10 to 12 eV is plainly measured; the Te 5s label is a side remark | partly | severity lowered to Minor; verdict kept | Abstract (names only Sn5p and Te5p) and Sec. 4, p. 11 (no Te 5s statement); Fig. 4c shows the change whatever its origin, so E-08 and the abstract do not move |
| E-05, E-09 (Major) | 48 eV is the antiresonance, so Mn emission is negligible (p. 9) and the differences are the host's | partly | answered: true for the resonant 4 eV component; surface, phases, alignment and direct Mn weight remain; synthesis no longer leans on the residual at 7.5 and 9 eV | — |
| E-08 (Major) | Same reply; the host was measured alike | partly | answered in the block; kept, as it is also a Summary conclusion | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-01 called Contradicted and Major although part of the claim holds | Partially Supported, Minor; moved from main problems to minor points | group_E.md, 06_synthesis.md, claims.json | E-01 | yes |
| 2 | E-07 rated Major although no conclusion in the abstract or Summary uses it | Minor; moved to minor points | group_E.md, 06_synthesis.md, claims.json | E-07 | no (severity only) |
| 3 | D-03 confidence High for a judgement on wording | Medium; reply added | group_D.md, 06_synthesis.md, claims.json | D-03 | no |
| 4 | I-4 (now I-3) used the residual Mn emission at 7.5 and 9 eV against a statement about Sn5p and Te5p states | Rewritten around the reply and the untested causes | 06_synthesis.md, group_E.md | E-05, E-08, E-09 | no |
| 5 | The body's hedge "can be expected" was not reported | Added | group_E.md, 06_synthesis.md | E-10 | no |
| 6 | Quotations recorded for C-001 and C-002 concerned ZT, not the mass statement used in the Critical finding | Replaced with the sentences on hole effective mass | citations.json | E-10 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 (A-03 numbers, also found in C-001); C-006 and C-007 (A-07, Cannot Evaluate); C-008 (D-06 to D-08); C-009 (C-09); C-010 (C-03); C-011 (C-04 background); C-012 (Fano form); C-013 (D-07); C-014 (checklist). No Critical or Major finding rests on any of them.
