# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Watanabe et al. 2026, arXiv:2604.14947 | full_text | error | misattributed | The v1 title was given for the v2 that was read. Title corrected; the statements resting on the source are unchanged. |

Valid: C-001, C-002, C-003, C-005, C-006, C-007, C-008, C-009, C-010, C-011 (10 sources).

Checks made: all 11 records match in `verify_citations.py` (the C-004 title difference was traced to the v1 to v2 retitling). The recorded quotations of C-002 to C-011 were found in the local copies. C-001 (ref. 25), which the Contradicted verdict on C-02 rests on, was reopened at PMC: 30 nm film, no 50 nm film, XMCD and spontaneous AHE absent at 250 K (Extended Data Fig. 2), Néel vector parallel to patterned edges.

## 2. Numbers

Figure 2 was measured again from the embedded image (`x-002.png`) with separate code.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05, I-1: correlation of bare texture, a, b, c | r = 0.4-0.8 | 0.37-0.84 high-passed; 0.28-0.82 unfiltered | Pearson r in three boxes, best registration within ±4 px (peak at 0 or -1 px) | yes |
| B-05, I-1: offset control | below 0.05 | up to 0.18 high-passed; up to 0.32 unfiltered, mostly below 0.1 | r at 9 px offsets, largest magnitude | no; corrected to 0.2 or less |
| D-07, I-2: Fig. 2f means | -0.05, -1.9, +4.1 % | -0.05, -1.9, +4.0 % (+3.6 % in a wider box for the third) | nearest colour on the ±8 % bar | yes, with a box dependence now stated |
| D-07, I-2: sum of three values | +2.1 % | +1.7 to +2.1 % | -0.05 - 1.9 + (3.6 to 4.1) | yes, range now stated |
| D-07: gain-corrected third value | 2.9 % against 1.9 % | 2.9 % | 4.1/1.40 and 3.6/1.24 | yes |
| D-03: Fig. 2e means | -1.04, -1.06, -1.48 % | -1.04, -1.06, -1.30 to -1.48 % | grey value on the ±3 % bar | yes, range now stated |
| B-02 | 3.7 % | 3.7 % | 2 × 0.092° / 5° | yes |
| B-06 | 0.49 µm | 0.49 µm | 0.61 × 0.56 / 0.7 | yes |
| D-02 | 98 × 121 µm | 98 × 121 µm | 170 × 210 px at 0.575 µm/px | yes |
| E-03 | slopes 0.045, 0.056 per K | 0.045, 0.056 | 2.5/55, 2.5/45 | yes |

Alternative explanations tested on the texture:

- **Shared above-TN reference.** It would reproduce the repeat, and the paper does not say whether one was used. It does not rescue the claim that a normalised image isolates magnetic contrast, because reference noise is not magnetic. It does mean the texture need not be a property of the sample. Now stated in B-05 and I-1.
- **Image processing.** The correlation appears with and without high-pass filtering, is registered to within one pixel and drops at a 9 px offset, so a smooth background or the filter does not produce it. Display processing of the published figure cannot be excluded without raw frames.
- **Cancellation in combined images.** The bare-region correlation between d and e is 0.04-0.18, so the field combinations largely remove the texture. The finding is about single normalised images and Fig. 1e, not Fig. 2d, e.

The Fig. 1e correlation length in C-01 was not measured again; the verdict does not rest on it.

## 3. Quotations

All 34 claim texts were compared with the paper by `build_claims.py`: 29 exact, 1 as words only (B-03, the µm symbol), 4 not matched (B-05, C-01, D-02, F-04). The four were checked by hand and are verbatim: they differ by a reference superscript, line-break hyphenation or a unit glyph. The wording and location of the p. 7 quotations were also checked on the page image.

## 4. Consistency

`claims.json` was rebuilt from the registry and the scrutiny blocks. No verdict, severity or confidence differed between the blocks, the synthesis table and `claims.json` beyond the D-04 change below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 (Major) | The magnetic images are the field combinations of Fig. 2d, e, where the repeating texture cancels; the paper concedes non-magnetic temperature effects. | partly | Answered with evidence: the claim concerns thermal normalisation itself, the texture in single images is comparable in spread to that in the gratings, and the concession is followed by "cleanly isolates". Stays Major. | — |
| C-01 (Major) | Fig. 1e may be a different, cleaner area; its texture differs from the broadband image and resembles PEEM domains. | yes | None. The broadband image uses a different formula (p. 12), no null is shown, and p. 7 puts the PEEM sizes near 500 nm. Stays Major. | — |
| B-07 (Major) | The abstract restricts the axis to "lithographic gratings", and three axes are imaged. | yes | None. Only imposed axes are shown, and their even signal is not yet shown to be magnetic. Stays Major. | — |
| D-05 (Major) | Zero for L parallel to p and opposite signs for ±60° are what a Voigt term gives; large Voigt angles are reported (refs. 24, 28). | yes | None. The magnitudes break the sum rule and no null or polarisation rotation is shown. Stays Major. | — |
| D-07 (Major) | The mismatch is uneven illumination or incomplete alignment of one grating. | partly | Alignment reply added to D-07 and I-2; the paper offers neither explanation. Stays Major. | — |
| F-01 (Major) | Wide-field capture is parallel by construction and needs no scanning (accepted in F-05). | yes | None. No time or noise figure supports "high-throughput". Stays Major. | — |
| C-02 (Contradicted, Minor) | "Identical" means the same growth recipe; micrometre scale is loose wording. | partly | Kept: ref. 25 films are 30 nm against 50 nm here, and p. 7 gives sizes comparable to 500 nm for the same PEEM work. | — |
| D-04 (Contradicted, Minor) | The 2 in "2a – (b + c)" is a coefficient, not part of a panel label. | no | The reply is correct: verdict changed to Supported (see below). | Fig. 2 caption, p. 7: plain "2", bold "a" |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 read the caption formula as a - (b + c) and called it wrong by a factor of 2. The caption reads 2a - (b + c), which removes the even part exactly. | Block rewritten; finding removed. | group_D.md, 05_methods.md, 06_synthesis.md, claims.json | D-04 | yes: Contradicted (Minor) to Supported |
| 2 | Offset-control correlation given as below 0.05. | 0.2 or less. | group_B.md, 06_synthesis.md, 00_extraction.md | B-05 | no |
| 3 | Fig. 2e, f values of the third grating given without their box dependence. | Ranges stated. | group_D.md, 06_synthesis.md | D-03, D-07 | no |
| 4 | Shared reference and unequal alignment not discussed. | Added. | group_B.md, group_D.md, 06_synthesis.md | B-05, D-07 | no |
| 5 | Kerr/Voigt separation said to need three thermal cycles. | Two field cools for Fig. 2e, f; a third for Fig. 2d. | group_F.md, 06_synthesis.md | F-01 | no |
| 6 | C-02 omitted the paper's own p. 7 size statement. | Added as further basis. | group_C.md, 06_synthesis.md | C-02 | no |
| 7 | C-004 carried the v1 title. | v2 title; status corrected. | citations.json, ref_27.md, 06_synthesis.md | A-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. The one source with an error (C-004) is used in its corrected form.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-011 was read at abstract and introduction level, which covers the one statement that uses it.
