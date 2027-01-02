# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

`verify_citations.py` on C-001 to C-035: 35 matches after the reference text of three added entries (C-024, C-028, C-029) was completed from the record.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-019 | Persky et al., author correction, Nature 618, E14 | metadata | could not open (Phase 4: HTTP 503) | — | kept unverified; synthesis now says its content comes from a summary |

C-020 to C-035 were added: paper references that Phase 1 and the synthesis name by number only. Records checked, sources not opened, unverified; no statement rests on them.

Valid: C-001 to C-018 (18 sources). Quotations of C-001 to C-004, C-011, C-013, C-014 and C-017 were matched against the copies read; the parts of C-001, C-002, C-003 and C-014 that Major findings use were searched and read there. For C-005 to C-010, C-012, C-015 and C-016 the recorded abstract quotation was judged against the statement; the abstracts were not reopened. C-018's abstract was reopened because its quotation did not show the scattering part of the statement.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 | 957 expected; 12.3% | 957; 12.3% | 0.96 × 20640 / 20.7; 121/983 | yes |
| B-06 | 0.15% | 0.154% | (19.5/26.6) / (630/1.33) | yes |
| B-07, Fig. 1g, i, k counts | 4, 4, 3 | 6, 4, 4 | recounted on the embedded image | no, corrected |
| B-07 | limit about 0.3% | about 0.3% | (9.15 − 5) / 1261 = 0.33% | yes |
| B-08, I-2 | 1.8 expected | 1.84 | 0.00146 × 0.69 × 37830 / 20.7 | yes |
| B-05 | at least 40 times weaker | 39 to 43 | 12.3/0.317; 13.7/0.317 | reworded to about 40 or more |
| B-08 | 5% crystal 0.5 or fewer up to 3.3 G | true for positive fields only | Fig. S3c: −1 at −2.2 G, −2 at −3.3 G | no, corrected |
| C-02, I-1, Fig. S4b | 11, 9, 5.5, 6, 3.5, 3.5, 4, 4, 2.5, 2, 2, 2, 0 | same | read at 300 dpi | yes |
| C-02 | background about 1.5 | 1.45 | 3 mG × 1e4 µm² / 20.7 | yes |
| A-02 | 6.6% | 6.6% | (2.87 − 2.68) / 2.87 | yes |
| A-03 | 4.7 standard errors | 4.7 | 1.00 / √(0.188² + 0.103²) | yes |
| D-04, D-10 | about 90-fold | 84 to 94 | 12.3/0.146; 13.7/0.146 | yes |

## 3. Quotations

Claim texts in the registry and in `claims.json` were matched against `paper.txt` by `build_claims.py`: 38 exact, 1 as words only, 0 not found. The one (A-06) was compared by hand with the Fig. S2 caption and is verbatim. One source quotation (C-004) had lost two square-root signs in text extraction and was restored.

## 4. Consistency

`claims.json` was rebuilt from the registry and the scrutiny blocks; `validate_review.py` compares them with the synthesis table.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 (I-1) | T* is the midpoint; counts of 2-4 are near background; p. 7 says the value is inaccurate | partly | answered with evidence (p. 7 erasure criterion, 6 of 11 at 3.95 K); confidence High to Medium; wording on survival above 5 K softened | — |
| C-03 (I-1) | p. 10 says "where it can be determined" | no | answered; confidence High to Medium | — |
| D-03 (I-1) | Tc against memory strength is a clear contrast | partly | answered; confidence High to Medium, as it depends on C-03 | — |
| D-06 (I-1) | the sentence says "suggests" | no | answered | — |
| B-08 (I-2) | "detectable" means in this protocol; Fig. 2 draws zero from about 6% | no | answered; severity stays Major | — |
| A-05, D-04 (I-3) | "disorder" means the structural and electronic landscape, with STM [14] | no | answered | — |
| D-02 (I-4) | the text says "consistent with" and "compatible" | no | answered (abstract says "show") | — |

Re-rating on the rubric's tests left every severity unchanged. B-08 is the closest call: the 5% threshold is not repeated in the abstract or conclusions, but it is a result of its own on p. 7 that would have to be withdrawn.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 1g, k vortex counts | 6, 4, 4 | 00_extraction, group_B, synthesis | B-05, B-07, B-08 | no |
| 2 | 5% counts at low field ignored negative fields | stated by sign | group_B | B-08 | no |
| 3 | Survival above 5 K stated too firmly | softened | group_C, synthesis | C-02 | no |
| 4 | Confidence of C-02, C-03, D-03 | High to Medium | group_C, group_D, synthesis, claims | C-02, C-03, D-03 | no |
| 5 | "At least 40 times" | about 40 or more | group_B, claims | B-05 | no |
| 6 | Defences not addressed | added to blocks and I-1 | group_A to group_D, synthesis | the Major findings | no |
| 7 | Sources named without entries; C-018 and C-004 quotations; C-014 note | added or fixed | citations, synthesis, ref_17 | E-09, A-05 | no |

No source is marked as an error, so no sweep for removed sources was needed.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-019 (what the author correction to ref. [8] changed, synthesis section 6); C-020 to C-035 (nothing rests on them).
