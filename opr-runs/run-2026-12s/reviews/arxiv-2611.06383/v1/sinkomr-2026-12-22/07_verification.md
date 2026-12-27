# Verification log

Done in a fresh context: yes
Web access: yes (limited: some hosts are not allowed by the session's network settings)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Inamura et al., Acta Mater. 2017 | metadata | could not open (publisher had refused automated access; not retried) | none | stays unverified; E-09 stays Cannot Evaluate |
| C-004 | Müller and Šverák, JEMS 1999 | metadata | could not open (hosts not allowed by network settings) | none | stays unverified; marked in synthesis section 2 |
| C-005 | Ball and James, in preparation | none | could not open (unpublished) | none | stays unverified |
| C-006 | ISO 24173 | none | could not open (not attempted) | none | stays unverified; named as a benchmark only |

Valid: C-001 (abstract re-read, quotation verbatim), C-003 (abstract, introduction and proof of Theorem 4.1) (2 sources). Record lookup: C-001 to C-004 match; C-005 and C-006 have no identifier.

## 2. Numbers

Own scripts, outside the output folder. The area fractions use the grain mask stored in the PDF, not the hand-traced outline.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03, fit at 408 K | α 0.9697, β 1.0291, γ 0.9995 | 0.96969, 1.02913, 0.99947 | least squares on five rows of Table 3 | yes; also no subset of 2 or more rows gives the stated values |
| A-03, αβγ | 0.9974 | 0.99741 | product of fitted values | yes |
| A-03, angles | ordering unaffected | 0.47/0.55° become 0.52/0.61°; order unchanged | rank-one connections between the variant pairs | yes |
| B-02 | 36.2, 38.1, 11.4, 14.3 %; total 5253 | 36.19, 38.11, 11.42, 14.28 %; 5253 | all 66 entries of Fig. 4 (composited with its mask), classed by recomputed θ | yes |
| B-03 | 74 % against 36 % | 74.3 %; 24/66 = 36.4 %; area-weighted 36.2 % | as above | yes |
| E-03, fractions and D | 4.9 to 12.6 %; D 0.0052 | 4.8 to 12.6 %; D 0.0052 (0.0049 to 0.0063 by threshold) | nearest-colour count inside the mask | yes at the middle threshold; threshold dependence now stated |
| E-03, random reassignment | median 0.0045; about 85 % at or below | median 0.0044 to 0.0049; 57 to 99 % at or below; 86 % at the middle threshold | 20,000 permutations | median yes; the 85 % is threshold-dependent, now stated as a range |
| E-01 (old), eq. (39) | 21 % against 11 % | 20 to 23 % against 10 to 12 % | sums of fractions | yes |
| E-03, single variant | 0.058 | 0.0584 | norm of a⊗n | yes |
| E-05 | equal fractions: 3e-5; 0.0012 with refit | 3.0e-5; 0.00119 | mean of Vi minus identity | yes |
| B-04, C-06 | 23°, 25°, 84°; 15° to 18° | 23.0°, 25.2°, 83.7°; 15.4°, 18.3° | angles between vectors | yes |

## 3. Quotations

All 40 claim texts were matched by `build_claims.py`: 30 exact, 8 as words only, 2 not found. The two not found (B-01, split by a hyphenated line break in the Fig. 3 caption and repeated on p. 11; D-01, split by a footnote in the abstract) were checked by hand and are verbatim. The numbers in the 8 words-only texts were checked by eye. The paper phrases quoted in E-01 and the synthesis were found on the pages given.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` after rebuilding.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Major) | The claim is only that the microstructure "seems" to be an "approximate" realization of finitely many incompatible gradients; it does not assert the T12 construction, and the paper says the gradients are approximate and the material is stressed | no | verdict lowered to Supported, severity none | Abstract (the hedges); Sec. 2.1, p. 9 ("belonging approximately"); Sec. 1, p. 6 ("not in fact stress-free"); Prop. 3.1 (incompatibility). The missing discriminating test concerns E-03, where it is kept |
| E-03 (Major) | D = 0.0046 is far below the single-variant 0.058; ten discs converge; the abstract's "everywhere" is qualified on p. 11 to discs that are not too small | partly | kept Major; answered with evidence; the argument from small-disc values of 0.03 removed | — |
| A-03 (Major) | The differences are inside the stated ±0.003; γ = 1 and αβ = 1 are modelling assumptions; pair ordering is unchanged | partly | severity lowered to Minor (verdict stays Contradicted) | Table 3 caption, p. 46 (±0.003); Sec. 3.1, p. 14 (γ = 1, αβ = 1 assumed). No conclusion changes |
| B-06 (Major) | A closing remark in the discussion; nothing rests on it | no | severity lowered to Minor | Sec. 6.4, p. 45: last sentences of the section, not used in the abstract, results or any later argument, so every conclusion stands without it |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-01 judged against a T12 realization the claim does not assert | Supported, none | group_E, synthesis, claims.json | E-01 | yes: Partially Supported / Major to Supported / none |
| 2 | B-06 rated Major although no conclusion rests on it | Minor | group_B, synthesis, claims.json | B-06 | severity only |
| 3 | A-03 rated Major although no conclusion changes | Minor | group_A, synthesis, claims.json | A-03 | severity only |
| 4 | E-05 said reason (ii) cannot change D; differences between actual gradients and Vi can make the measured fractions miss the relation for Vi | Block rewritten; confidence Medium | group_E, synthesis, claims.json | E-05 | confidence only |
| 5 | E-03 and Topic 4 gave single values that depend on the colour threshold; E-03 relied on small discs the paper excludes | Ranges stated; small-disc argument removed | group_E, 05_methods, synthesis | E-03 | no |
| 6 | C-004 relied on without saying it was not opened | Marked in synthesis; note added | synthesis, citations.json | D-06 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 (E-09, Cannot Evaluate); C-004 (the quoted theorem behind D-06); C-005 (B-07, that ref. [8] is unpublished, taken from the paper's reference list); C-006 (EBSD reporting benchmark in methods and checklist). No Critical or Major finding rests on an unverified source.
