# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error or could not be opened.

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). Records matched by `verify_citations.py`, with no notices. Quotations and the statements attached to them were checked against the copies of the full texts saved in the run's work folder (preprints for C-001, C-002, C-004, C-005; publisher PDF for C-003). The count of 22 reference identifiers in Phase 1 matches the list looked up.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, cell 936 (5 / 119 / 34 / 15 / 1) | as stated | same | each marker decoded from the embedded image of Fig. 7 by position and repeating colour | yes |
| C-04, cell 3276 (5 / 133 / 26 / 9 / 1) | as stated | same | same, Fig. 8 | yes |
| C-02, C-03 counts | 174; 169; 35, 50, 49; 27, 36, 35 | same | same decoding; also equal to the paper's text | yes |
| A-09 | 5.6% | 5.6% | 36×0.5 / (40×8) | yes |
| A-09, chip basis | 1.9% | 1.95% | 8.7 mm² × 5.6% / 25 mm² | yes |
| A-08 | 8 µm row pitch in Fig. 3 | 8.0 µm | band spacing against the 12 µm arrow | yes |
| B-06 | 10.4% | 10.4% | (4.42−3.96)/4.42, readings as recorded in Phase 0 | yes |
| C-01 | 4198 | 4198 | 1 µT × 2.8 mm × 3.1 mm / Φ0 | yes |
| D-01 | about 150 flux quanta | 152 | 3276 × 96 µm² × 1 µT / Φ0 | yes |
| C-05 | 5.5×10⁻⁵ | 5.45×10⁻⁵ | 2×10⁶ random placements | yes |
| C-07, C-08 | 1.7%; 1.2–7.1% | 1.71%; 1.23–7.11% | exact binomial | yes |

## 3. Quotations

All 31 claim texts were matched by `build_claims.py`: 28 exact. A-06, B-07 and C-08 were not matched because of a line-break hyphen or a column or page break; each was checked by hand and is verbatim.

## 4. Consistency

No differences between the scrutiny blocks and the synthesis table before this pass. `claims.json` was built from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 | Sec. IV.C itself says operation at 4.5 mA and above depended on the cooldown and gives the counts; ±0.25 mA describes the usual first failing step. | partly | none: 49 of 174 cooldowns work at 5.0 mA, and the conclusion repeats ±0.25 mA without that caveat | — |
| D-01 | The sentence says only "indicate"; slit-moat efficiency rests on earlier electrical and imaging work; the conclusion claims non-compromise only. | partly | severity lowered, Major to Minor | Sec. II.B (earlier evidence, refs [16], [27]) and Sec. V: no conclusion asserts that this experiment located the flux, so all stand with a caveat on the Sec. IV.C sentence |
| D-04 | Five failures cluster, which points away from random trapping, and Sec. IV.C also gives the rate with all six counted. | yes | none: Sec. V drops that alternative and names the cryocooler without an observed fault | — |
| D-05 | The claim is hedged "within the resolution of these measurements" and higher fields are named as the next step. | yes | none: it still depends on setting aside six cooldowns | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-01 rated Major although no headline claim or conclusion needs narrowing | severity Minor; moved from main problems to minor points | 03_scrutiny/group_D.md, 06_synthesis.md | D-01 | no (severity only) |
| 2 | "often not a single threshold" overstated 15 of 174 cooldowns | wording gives the count | 03_scrutiny/group_C.md | C-04 | no |
| 3 | verification status pending | set to all and confirmed | 06_synthesis.md, run.json | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none.
