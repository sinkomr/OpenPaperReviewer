# Verification log

Done in a fresh context: yes (a separate agent with the phase files, not the reasoning that produced them)
Web access: yes (record lookup run; sources checked in the copies downloaded in this run)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Huber et al. 2025, IEEE TASC (reference 11) | metadata | could not open | none | stays unverified; no finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). The record lookup matched all six identifiers. One description was tightened, not counted as a source error: the more-than-30% trimming result in C-001 was obtained on an Al array, which E-03 and F-06 did not say.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01 | 99.7% | 99.72% | 11,576/11,608 | yes |
| C-01, I-2 | 91.4% | 91.41% | 11,576/(11,608+1,056) | yes |
| D-01, I-3 | 3.43 ± 0.92; 3.16 ± 0.31 without network 6 | 3.44 ± 0.92; 3.16 ± 0.31 | mean and population sd of Table 1 | yes |
| D-01, I-3 | −6% to −16% | −6.5, −7.3, −6.4, −10.7, −16.4% | (made − designed)/designed; Fig. 7 looked at again | yes |
| E-01 | 11.2 ± 2.4 | 11.21 ± 2.39 (2.51 with n−1) | Table 1 | yes |
| C-03 | 1052.4; sd 3.5 or 3.7 | 1052.36; 3.55, 3.72 | 11,576/11 | yes |
| A-04 | 1.5 octaves; x = 1.00131 | 1.52; 1.00131 | 1.001^1055 = 2.87; 4^(1/1055) | yes |
| A-10 | 0.15 mm | 0.152 mm | 46×1.4×√3 = 111.5 mm; ×1.36e-3 | yes |
| E-03 | 8×10^-4 | 8.3×10^-4 | 5/6000 | yes |
| D-02 | about 25 spacings | 23 to 26 | 3/0.13; 3.4/0.13 | yes |
| A-03 | 2.6 and 2.0 octaves | 2.58, 1.97 | log2(1.2/0.2); log2(0.90/0.23) | yes |

## 3. Quotations

All 38 claim texts were matched against the paper text by `build_claims.py`: 36 exact. D-02 and E-04 were not matched because a table and a line-end hyphen break the text; both were checked by hand and are verbatim. Other quoted strings in phases 0 to 6 were searched mechanically against the paper and C-005; the misses are ellipses, symbols, figure lettering and quote pairing, and none concerns a Critical or Major finding.

## 4. Consistency

The synthesis appendix listed A-12 twice; the duplicate row was removed. No verdict, severity or confidence differed between blocks and `claims.json` before the changes below. `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-04 (Critical) | Sec. 5.4 describes the pattern and gives its cause | yes: words only, no Qc value, figure or table | none | — |
| C-01 (Major) | The abstract says "11 active networks"; Sec. 5.1 explains the exclusion | partly | answered in the block; severity kept, resting on untested assignment | — |
| C-02 (Major) | Secs. 4.3-4.4 openly describe manual curation | yes: the abstract says "automated" and gives no automatic share | none | — |
| C-05 (Major) | Sec. 5.3 explains the dead-LED procedure and Fig. 8 is coherent | partly | answered in the block | — |
| D-01 (Major) | Sec. 5.2 and the Table 1 caption define scatter | yes: the definition does not match Fig. 7 | none | — |
| F-06 (Major) | Trimming is called "subsequent"; the sentence states a purpose | yes: "eliminate" and "ensuring the mitigation" go beyond it | none | — |
| D-05 (was Major) | The profiles align with network layouts and offset varies with design frequency | no | verdict Unsupported to Partially Supported; severity lowered to Minor | Sec. 5.2, p. 11 ("physically aligning with the network layouts") and Fig. 7, designed-versus-made panel: they support a design-linked dependence. The finger-and-gap cause appears in neither abstract nor conclusion, so those stand. |
| E-01 (was Major) | Sec. 5.3 states the rule used "for this analysis" | partly | severity lowered to Minor | Sec. 5.3, p. 11: an explicit one-sided definition. The rate is in neither abstract nor conclusion; the caption wording and the 11.1 versus 11.2 are corrections. |
| F-02 (was Major) | No conclusion relies on the announced content | no | severity lowered to Minor (verdict kept) | Abstract and Sec. 6, pp. 12-13: neither claims a signal model, confidence framework or uniformity measurement, so both stand once the Sec. 1 sentences are removed. |
| F-03 (was Major) | Trimming is presented as future work where it matters | no | severity lowered to Minor (verdict kept) | Sec. 6, p. 13 ("subsequent post-fabrication lithographic capacitor trimming pipeline"): the conclusion already treats trimming as not done. |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-05 block did not answer the network-aligned pattern or the Fig. 7 trend | block rewritten; Partially Supported, Minor | group_D, synthesis | D-05 | yes |
| 2 | E-01 rated Major although the text defines the rule | Minor | group_E, synthesis | E-01 | no (severity) |
| 3 | F-02, F-03 rated Major although no conclusion depends on them | Minor | group_F, synthesis | F-02, F-03 | no (severity) |
| 4 | Issues I-4, I-5, I-6 no longer Major | removed; points listed under Minor | synthesis | D-05, E-01, F-02, F-03 | no |
| 5 | C-01 and C-05 did not give the authors' reply; C-01 omitted the companion abstract's 99% | added; "chosen networks" replaced by "working networks" | group_C, synthesis | C-01, C-05 | no |
| 6 | Al array not named for the trimming result | named | group_E, group_F | E-03, F-06 | no |
| 7 | Duplicate A-12 row | removed | synthesis | A-12 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (reference 11); no verdict or finding rests on it.
