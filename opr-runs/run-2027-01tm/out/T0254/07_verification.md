# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Guo et al., 5.0° tWSe2 (arXiv:2406.03418v1) | full_text | error in one use: E-06 said it calls Tc/TF ≈ 0.0008 "moderately correlated"; it calls that weak pairing, BCS-like | unsupported | E-06 rewritten; "moderate correlation" now attributed to C-005, which says it. Other uses of C-003 hold |

Valid: C-001, C-002, C-004 to C-017 (16 sources). C-003 holds after the correction. Quotations were matched mechanically against the opened files in the work folder, except C-005 and C-003, matched in a re-extraction without column layout. Records: `verify_citations.py` gives 17 matches. C-017 (the published version's record and abstract) was added; the review cited it without an entry.

Also corrected, not a source the review relies on: Phase 1 said two references had no identifier the script could match. The DOIs tried for the paper's refs. 45 and 48 have no record; a Crossref title search finds both works.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 | 15 table rows consistent | yes | aM = a/(2 sin θ/2), n = 2/(√3 aM²), a = 0.352 nm; all within 0.01 nm and 0.03×10¹² cm⁻² | yes |
| E-05 | ξ ≈ 43 nm | 42.8 nm | (Φ0/2π·0.18 T)^1/2 | yes |
| E-07 | ℓ ≈ 120 nm | 120 nm | h/(e² kF ρ), kF = 0.754 nm⁻¹, ρ = 285 Ω | yes |
| E-06 | Tc/TF ≈ 6×10⁻⁴; about 13 spacings | 5.6×10⁻⁴; 13.2 | EF = πħ²n/m*, m* = 0.62 me, n = 9.0×10¹² cm⁻²; ξ√n | yes |
| E-08 | about 3 meV | 2.9 meV | 2·kB·17 K | yes |
| D-05 | about 2.3 meV | 2.2 meV | 2·kB·13 K | yes |

Slopes read from figures by eye were not re-read: no Critical or Major finding rests on them. ED Fig. 4c,d and ED Fig. 5 were viewed again for C-04.

## 3. Quotations

All 53 claim texts were matched by `build_claims.py`: 46 exact, 3 as words only (B-01, C-07, F-04), 4 not found (A-03, B-06, E-06, E-07). The seven were compared by eye with the extracted text; the differences are math symbols and hyphenation. None belongs to a Critical or Major finding.

## 4. Consistency

Scrutiny blocks, synthesis table and `claims.json` agree after the changes below; `claims.json` was built from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 (was Partially Supported, Major) | The claim says "integer Chern insulating states", not zero-field or anomalous Hall states; the field is stated; the data show C = 1 by Středa slope and hysteresis | no | verdict lowered to Supported; severity Major to none (a headline claim cannot be Partially Supported and Minor) | ED Fig. 4 caption: zero-field quantization "is not achieved" and B ≈ 0.2 T "is required to stabilize the SBCI state"; Fig. 2 caption: panel e at 0.3 T; p. 5 and Discussion call these states SBCI and reserve IQAH for filling one. The conclusion (symmetry-breaking Chern states with magnetic order) does not depend on zero field |

No other finding was Critical or Major.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A limitation the paper states in a caption was rated Major | Verdict and severity lowered; zero-field evidence in C-012 added; kept as a note | group_C.md, 05_methods.md, 06_synthesis.md, claims.json | C-04 | yes: Partially Supported/Major to Supported/none |
| 2 | C-003 misdescribed in E-06 | Rewritten; C-005 added | group_E.md, citations.json | E-06 | no |
| 3 | C-07 block paraphrased C-001 as states "pinned by disorder and interactions" | Reworded to what the source says | group_C.md | C-07 | no |
| 4 | Published version cited without a citation entry | C-017 added | citations.json, 06_synthesis.md | none | no |
| 5 | Refs. 45 and 48 described as carrying no identifier | Reworded | 01_checklist_and_references.md, 06_synthesis.md | none | no |
| 6 | ref_75 summary omitted the source's near-zero-field result | Added | ref_75.md | C-04 | see row 1 |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the review's citations. Statements the paper takes from references the review did not open remain unverified (Appendix C of the synthesis).
