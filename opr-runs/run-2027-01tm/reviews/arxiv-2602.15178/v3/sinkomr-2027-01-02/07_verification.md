# Verification log

Done in a fresh context: yes
Web access: yes

Phase 7 had the phase files, the paper, the downloaded source texts and the skill, not the reasoning that produced the review.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001 to C-011 (11 sources). The record lookup (`verify_citations.py`) matched all 11 on first author, year and title; it shows the correction notice on C-003. Quotations for C-001 to C-010 were matched against the downloaded texts (C-002 and C-010 against a plain-text extraction, because the layout text breaks the sentence). C-011 had been left as metadata only and unverified while the review relied on it for an author order, which did not fit a verification line of `all`; its publisher page was opened in this phase and it is now confirmed at abstract level. C-001 to C-009 were read as arXiv versions.

Not entered as citations: the correction notices for reference [9] (C-003) and reference [28], which were seen in record lookups and not opened. No verdict rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01, section 2 | 0.74 meV | 0.736 meV | 1.8² / 4.4 | yes |
| A-05 | 12 μeV | 12.1 μeV | 3.5 × 86.17 × 0.040 | yes |
| A-07, section 4 | 26 nm, 9.8 nm, factor 2.6 | 25.9 nm, 9.8 nm, 2.64 | 293 / 56.5 × 5; 293 / 11.35 × 0.38 | yes |
| D-02, I-5 | 1 in 21 | 1/21 | C(7,2) = 21, one assignment puts the two red farthest | yes |
| C-02, section 2 | red 0.69, 0.59; blue 0.25 to 0.46 | red 0.72, 0.61; blue 0.25 to 0.50 | own decoding of Fig. 4e,f at 300 dpi against both colour bars, mean in a 6 nm disc | yes within ±0.1; the margin between groups is only about 0.1 |
| D-02, section 2 | red 30.4, 19.8 nm; blue 0.8 to 12.7 nm | red 30.5, 19.2 nm; blue 1.2 to 12.7 nm | circle centres to circle centres in Fig. 4h, 20 nm bar | ordering yes; single values differ by up to 2.6 nm, so the stated uncertainty was widened to ±3 nm |
| D-02 | random-point median 13.4 nm | 13.0 nm | 100 000 random points, same nine spots | yes |
| B-03, I-4 | maximum −0.08 mV; components 0.00 and −0.15 mV; edge bins tallest in C1, C2 | same | Fig. 3b and 3c viewed | yes; the histograms have no tick labels, now said in I-4 |

## 3. Quotations

All 35 claim texts were matched mechanically: 34 exact. B-05 did not match because of a hyphen at a line break and was checked by hand; it is verbatim. Page locations of all claim texts were checked against per-page text; E-05 and the data and code statements are on p. 10, not p. 11. The phrase quoted in I-1 as from "p. 9; abstract" is on p. 9 only; the abstract says "of trivial origin".

## 4. Consistency

No claim differed between block, synthesis table and `claims.json` after the changes below. `claims.json` was built with `build_claims.py --write`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-06 (I-1), Critical | Vortex 2 has off-centre features near ±0.3 mV (Fig. 1d), near the first half-odd-integer level; C-04 shows off-centre weight in raw cores; p. 4 disclaims a complete classification; SI 7 may hold more | partly; Fig. 1d and p. 4 were not addressed | answered with evidence; verdict and severity kept; confidence High → Medium because SI 7 is unread and the reply rests on a judgement | — |
| C-05 (I-2), Major | The wording is only "consistent with"; Fig. 1c is unsplit; extrinsic origins are said to be excluded in SI 1 | partly | answered in the block; kept | — |
| C-03 (I-3), Major | The difference is visible; the right-hand blue core is two-lobed even in Fig. 4e | no | answered in the block and synthesis; kept | — |
| B-03 (I-4), Major | Narrow window is deliberate (p. 7); edge components are mostly in C1/C2 and are discarded; the example sum follows the data | no | answered; kept, because the components are fitted jointly and C0 has edge entries | — |
| B-07 (I-4), Major | Three separated clusters; positions excluded yet C0 sits on vortices; SI 5, 6 | yes (block, Topic 3) | none | — |
| B-08 (I-4), Major | Position-independent C0 maps onto cores, so near-zero weight is isolated | yes: what is isolated is near-zero fit components, accuracy untested | none | — |
| D-03 (I-5), Major | p. 9 hedges ("tend to", "suggests an association"); the earlier null used a different vortex criterion | no | answered in the block; kept, since the abstract and the next sentence on p. 9 drop the hedge | — |
| D-04 (I-5), Major | The sentence says shifts "can modify", supported as a possibility by [17] | no | answered in the block; kept, since it says the correlation "confirms" it | — |
| E-04 (I-6), Major | "Objective" refers to the clustering (p. 4) and the code is linked; data are public in the published version | yes | none | — |

Each was re-rated on the rubric's tests; no severity of a Critical or Major finding changed. For C-06 the alternative rating, Major, would need a narrower form of "attributed to trivial in-gap states"; dropping "trivial" leaves only the C-02 observation, so Critical stands.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-07 was Partially Supported although the review found the captioned size correct and only the scale bar wrong | Supported, no severity; the scale-bar error stays in section 4 | group_A, synthesis, claims.json | A-07 | yes: Partially Supported/Cosmetic → Supported |
| 2 | C-06 confidence High with its cited supplement unread and one reply not addressed | Medium; reply on Fig. 1d and p. 4 added | group_C, synthesis, claims.json | C-06 | no (confidence only) |
| 3 | C-02 margin described as "clearly larger"; panels said to have different colour scales without saying how; the claim text includes "circular-shaped", which is judged elsewhere | Margin stated as about 0.1; colour-bar ranges given; verdict limited to the intensity contrast; second decoding recorded | group_C, synthesis, 00_extraction | C-02 | no |
| 4 | Fig. 4h distance uncertainty too small | ±3 nm | group_D, synthesis, 00_extraction | D-02 | no |
| 5 | Replies not addressed for C-03, C-05, B-03, D-03, D-04 | Added | group_B, group_C, group_D, synthesis | as listed | no |
| 6 | Window-limit reading of Fig. 3c did not say the histograms lack tick labels; the review figure cut off the C2 baseline | Said so; figure re-cropped from the same image | synthesis, figures | B-03 | no |
| 7 | Wrong page for data and code statements; quotation location; "simulate exactly this" | Corrected | registry, group_E, 00_extraction, synthesis | E-04, E-05, C-06 | no |
| 8 | C-011 unverified under a line saying `all`; limits said every outside paper was read on arXiv | C-011 opened and confirmed; limits reworded; A-05 added to the uses of C-003 | citations.json, synthesis | none | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none.
