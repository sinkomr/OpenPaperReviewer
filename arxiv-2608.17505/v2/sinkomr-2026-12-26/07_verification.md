# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Devereaux et al., PRL 72, 396 (reference [41]) | metadata | could not open (not opened) | other | the remark resting on its title alone was dropped from the synthesis |

Valid: C-001 to C-013 (13 sources). Each recorded quotation was matched against the copy read. The passages behind the Critical and Major findings (C-001, C-003, C-005, C-006, C-007, C-010, C-011) were reread in those copies. C-008 and C-009 were reported by the record lookup as year mismatches only because their reference strings give no year; authors and titles agree.

## 2. Numbers

Values were extracted again from the PDF vector graphics (v2 pages 3 and 4, v1 page 2) with a separate parser and fit.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, C-02 TSDW values | 157.6, 141.8, 138.7, 158.8 K; 8 of 12 steps down | same (13.51 GPa: 158.9) | cap midpoints, 250 K = 194.63 units | yes |
| I-1, C-02 slopes | 0.1 ± 0.6; 1.4 ± 1.3; −0.2 ± 1.1 K/GPa; χ² = 20 (12 dof) | 0.11 ± 0.63; 1.43 ± 1.31; −0.18 ± 1.10; 20.0 | least squares, weights 1 or 1/bar² | yes |
| I-1, C-02 allowed rise | "up to about 1–2 K/GPa" | 95%: 1.5 (equal), 4.3 (weighted) | slope + 2.2 × standard error | no, corrected |
| B-01 Δ slope | 0.71 ± 0.08 meV/GPa; χ² = 75 | 0.710 ± 0.083; 75.3 | as above | yes |
| B-02 gap | 41.3 to 49.6 meV, ratio 1.202 | 41.28, 49.63, 1.202 | 49.63/41.28 | yes |
| C-05 | 1.57%/GPa; 3.5σ | 1.55%/GPa; 3.3σ | 0.715/46.19; (1.55 − 0.07)/√(0.11² + 0.43²) | no, corrected |
| C-06, C-07 | 0.11 ± 0.04 per GPa; mean 7.23 (7.33) | 0.112 ± 0.043; 7.23 (7.33); constant: χ² = 14 (12 dof) | as above | yes; constancy wording corrected |
| C-08 | inverted ratios match v1 TSDW, not v2 | inverted 158.6…155.9 K; v1 158.6, 149.6, 150.8, 142.9, 145.4, 146.0, 146.8, 156.0 K (1.23, 4.62, 7.72–13.51 GPa) | TSDW = 2Δ/(kB × ratio); v1 250 K = 197.26 units | yes, within 0.2 K |
| C-08 at 9.71 GPa | 8.24 against 7.86 | 8.24 against 7.86 | 2 × 49.27/(0.08617 × 138.7) | yes |
| I-5 | 1.4–2.8 meV against 21 meV | 1.43–2.86; 21.4 | 2 × 0.715 × (1–2); 34.5 − 13.1 | yes |

## 3. Quotations

All 28 claim texts were matched against the paper's text: 23 exactly, 4 as words only (A-01, A-05, A-06, E-01) and 1 not found (D-01). The five were checked by hand and are verbatim; D-01 spans a hyphenated line break. The quoted phrases from the paper behind the Major findings (discussion, p. 4–5; introduction; Results) were found as quoted. No mislocation found.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` after rebuilding it. Confidence of C-06 and E-02 changed in both places (below).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 (Critical) | the hatched linear fit and the weighted slope are positive, and NMR/µSR rise at low pressure | yes | wording on the allowed rise widened; verdict and severity kept | — |
| C-01 | the procedure is in the Supplemental Material and the Fig. 1 caption | yes | none | — |
| C-03, C-05 | large bars allow a parallel rise | yes | numbers corrected | — |
| C-04 | the paper hedges ("likely") and states the weaker dependence | partly | stated that the slope difference is weak with bar weights; kept Major because the value is then used as TSDW in the headline ratio | — |
| C-06 | "approximately"; a constant fits within the bars | no | answered (constant not rejected, independence weakly constrained); confidence High to Medium | — |
| C-09, B-02, D-01 | the paper calls the gap reading a working interpretation and does not exclude a magnetic contribution | yes: abstract and summary go on to ignore the caveat | none | — |
| D-02, D-03, E-04 | the Discussion says "and/or"; the introduction says "spectral coherence" | yes: the abstract speaks of the SDW state | none | — |
| A-06 | [23] is cited, and the spectrum is still poorly understood | partly | kept: the conflicting gap trend needs to be confronted | — |
| E-01, E-03 | a flat TSDW with rising Δ still contrasts with suppression | yes | none | — |
| E-02 | data reach 13.51 GPa, about 0.5 GPa below the onset | no | answered in the block; confidence High to Medium | — |

No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | allowed TSDW rise understated | 95% ranges given | 03_scrutiny/group_C.md, 06_synthesis.md | C-02 | no |
| 2 | µSR difference stated as large under both weightings | stated as clear only with equal weights | group_C, synthesis | C-04 | no |
| 3 | 1.57%/GPa and 3.5σ | 1.55%/GPa and 3.3σ | group_C | C-05 | no |
| 4 | ratio said consistent with a constant only from 2.98 GPa | constant not rejected over all points | group_C, synthesis | C-06 | no (confidence Medium) |
| 5 | E-02 did not meet the closeness of the last data to the onset | added; confidence Medium | group_E, synthesis | E-02 | no |
| 6 | argon limit described as the source's own ruby test | described as earlier literature it quotes | group_A | A-01 | no |
| 7 | remark on an unopened reference | dropped | synthesis, citations.json | none | no |
| 8 | later preprint's different replot of TSDW not mentioned | noted; no verdict rests on it | group_C, synthesis, citations.json | C-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. Reference [41] remains only in the reference triage table as a record check.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Sources were read as preprints, in the relevant parts.
