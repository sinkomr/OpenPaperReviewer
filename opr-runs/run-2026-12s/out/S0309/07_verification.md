# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error. All six records in `citations.json` match the registry lookup (`verify_citations.py`: 6 matches), and each recorded quotation was found in the downloaded source text.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Pankratova et al., Multiterminal Josephson effect | full text of arXiv v1; published version not reachable | could not open (published version) | — | keep as unverified; no Major finding or Contradicted verdict rests on it |

Valid: C-001, C-002, C-004, C-005, C-006 (5 sources). For B-09 the passage of C-005 on vanishing Ic was reread in the source; for E-07 the parameter table and tuning statement of C-002 were reread.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, I-1 | 800 µT = 0.97 Φ0 for 2.5 µm² | 0.97 | 800e-6 × 2.5e-12 / 2.07e-15 | yes |
| D-03, I-1 | period 1.6 mT ↔ 1.3 µm² | 1.29 µm² | 2.07e-15 / 1.6e-3 | yes |
| D-07 | model maximum at 400 µT | 414 µT | 2.07e-15 / (2 × 2.5e-12) | yes |
| D-07, I-1 | junction A ≈ 1.2 µA in Fig. S6 | ≈ 1.2 µA | reread panels (b)–(e); Table S1 gives 650 (A), 1300 (B) | yes; label caveat added |
| B-09 | ridge 0.36 → about 0.21 µA | minimum/maximum ≈ 0.6 | 0.21 / 0.36 | yes ("about half" survives at minima) |
| E-05 | B 12 → 36 Ω, C 20 → 42 Ω (0 → +38 V) | 12 → 36, 20 → 41 Ω | colour-bar inversion of embedded panels | yes |
| E-05 | width below 60 Ω 0.33 → 0.18, 0.29 → 0.17 µA | 0.33 → 0.18, 0.30 → 0.17 µA | same; also shrinks at 80 Ω (0.37 → 0.25, 0.35 → 0.25) | yes |
| B-02 | 5.2 mT | 5.18 mT | 2.07e-15 / (5e-7 × 8e-7) | yes |
| B-03 | z0 = 2.9 nm | 2.8 nm | (46−2z)(140−2z) = Φ0 / 0.38 T = 5440 nm² | no; corrected |
| B-04 | about 262 and 88 nA | 262, 88 nA | (350 ± 175) / 2 | yes |
| D-02 | 0.89; about 0.6 | 0.89; 0.59 | sin x / x, x = π × 0.8/3 and π × 1.6/3 | yes |
| A-08 | zero-line slope −1.85 from labels | −1.85 | −(170/200 + 1), with I1 vertical in Fig. S3(a) | yes |

## 3. Quotations

All 42 claim texts were matched mechanically: 32 exact, 3 as words only (B-03, B-07, D-05; numbers checked by hand and correct), 7 not found because of column, page or hyphenation breaks (A-04, A-08, B-01, D-04, D-08, E-02, E-09). The seven were read against the extracted paper text and are verbatim apart from symbol layout. Short quotations used in the defence notes were seen in the paper text.

## 4. Consistency

No mismatch was found between scrutiny blocks, synthesis table and `claims.json` after the changes below; `claims.json` was rebuilt with `build_claims.py --write`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-09 (Major) | The body says "predominantly", and [29] excluded bulk in a related device | partly | answered in the block; kept: conclusion and Sec. VI drop the qualifier | — |
| D-03 (Major) | Table S1 area gives one Φ0; "approximately"; the mismatch with the model is stated, with a loop ensemble as explanation | yes, in I-1 | kept: the area has no stated origin and the data sequence disagrees with it; D-07 rests on it | — |
| D-06 (Major) | The claim is qualitative; the cyclic, inversion-symmetric sequence is the signature of loop flux; the scale mismatch is stated | no | verdict raised to Supported (severity none) | Sec. IV, pp. 5–6, Figs. 4 and 5; mismatch stated p. 6. The mechanism follows from the shape sequence, and no claim of scale is made in D-06 |
| D-07 (Major) | The paper says "qualitatively" (Sec. VI) and states the mismatch and device 1's difference | yes, in the block | kept: the abstract's "sufficient to explain" carries none of these limits | — |
| E-09 (Major) | The paper presents it as speculation and says other explanations are not excluded | no | severity lowered to Minor; verdict stays Unsupported | Sec. VI, p. 8: "In the following we speculate about its possible origin" and "other explanations cannot be fully excluded from the data alone". No headline claim rests on it |
| E-05 (Contradicted, Minor) | The change is smaller than on the negative side | no | answered in the block; kept | — |

Severity changes: D-06 Major → none (verdict change), E-09 Major → Minor. Both reasons and passages are in the table.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-06 lowered for reasons that concern D-03 and D-07 | Supported, block rewritten | group_D, synthesis, claims.json | D-06 | yes |
| 2 | E-09 rated Major despite the paper's stated caveat | Minor; I-3 moved to minor points | group_E, synthesis, claims.json | E-09 | no |
| 3 | z0 recomputation 2.9 nm | 2.8 nm | group_B | B-03 | no |
| 4 | Device-2 junction A current mismatch stated without noting that Table S1 labels may be permuted | caveat added | group_D, synthesis, methods | D-07 | no |
| 5 | I-1 cited the 800 µT offset of an in-plane sweep against Fig. 4, whose 0 µT contour is undeformed | removed from I-1; note in F-03 adjusted | synthesis, group_F | D-03, F-03 | no |
| 6 | D-07 dependence on D-03 not recorded | added | registry, claims.json | D-07 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 ([12], published version), used for the comparison of typical features under A-03 and for the pairwise-versus-coherent remark under E-09.
