# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): 10 of 10 identifiers match. No source was found in error.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Hikami, Larkin and Nagaoka 1980 | metadata | could not open | none | kept as unverified; no finding rests on it |

Valid: C-001 to C-009 (9 sources). Quotations for C-003 to C-006 and C-009 were matched against the downloaded arXiv copies (two-column extraction interleaves lines; each was read in place). C-001, C-002, C-007 and C-008 were matched against the abstract re-fetched from OpenAlex (C-001 differs only in maths markup). The quarter-period derivative offset attributed to C-003 was found in the caption of its Fig. 17; the σxx/ρxx warning is in its Sec. on the fan diagram. Supplementary figures were not supplied.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02 | 1/B = 0.1314 + 0.01264 N; N intercept −10.4 ± 0.2 | 0.13141 + 0.012642 N; −10.39, s.e. 0.24 | least squares on ten points read from Fig. 2f | yes |
| C-02 | printed formula gives 0.74π | 0.738π | 2π(0.5 − 0.1308) | yes |
| C-01 | mobility 10 cm²/Vs, μB 0.007 at 7 T | 10, 0.0071 | 1/(neρ) with n = 5×10²⁰, ρ = 1.23 mΩ·cm | yes |
| D-05 | 0.011 mΩ·cm; 1.2×10¹⁸ cm⁻³; factor about 400 | 0.0112; 1.22×10¹⁸; 410 | ρxy = B/(ne) | yes |
| D-02 | 23 times ρxx; 6 times ρxy(9 T) | 22.8; 6.1 | 28/1.23; 28/4.6 | yes |
| E-01, E-02 | 118 times ρ(0); ratio 34 | 118; 34 | 145/1.23; 145/4.25 | yes |
| B-07 | correction −3.9×10⁻⁵ S; thickness 0.1–0.2 mm | −3.9×10⁻⁵; 0.16 mm | HLN at 1 T with Bφ = 5.1 mT | yes |
| B-09 | 0.69 ± 0.07; 0.60 ± 0.11 | 0.693 ± 0.067; 0.601 ± 0.109 | log–log least squares | yes |
| B-05 | factor 7.7 | 7.7 | 56 ÷ (9/1.23) | yes |
| E-03 | slope 1.15; offset about 0.12 | 1.155; 0.125 | from plotted points | yes |
| E-04 | 0.46 at 10 K | 0.46 | 4.05 × 5^−1.35 | yes |
| G-01 | slope 2.0 | 1.8 | pixel reading of Fig. 2c: 0.086 at 20, 0.56 at 55 | no: corrected |
| B-06 | misfit 0.5–1 mS/cm at 2 and 5 K | up to about 0.5, mainly at 2 K | Fig. 2b re-rendered at 600 dpi | no: corrected |

Figures 2b, 2c, 2f, 3 and 4 were looked at again from renders of 350–600 dpi.

## 3. Quotations

All 46 claim texts were matched against the paper's text: build_claims found 38 exact and 1 as words only. The 7 it did not find (A-03, B-07, B-11, D-04, E-04, E-05, F-04) and G-05 were checked: each is verbatim, the differences being hyphenation, a page break (B-07) and the marked ellipsis (A-03). One location was wrong (A-05, Introduction is p. 1, not p. 2).

## 4. Consistency

No disagreement between blocks, synthesis table and `claims.json` before this phase's changes; `claims.json` was rebuilt from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | Cleavage between a septuple layer and a bilayer makes a Te surface natural | yes | none | — |
| B-06 | The fits follow the data at most fields and temperatures | partly | severity kept (headline rule); wording and confidence narrowed | — |
| B-07 | The paper says HLN does not identify the channels | yes: the count of two still needs α per sheet | none | — |
| B-08 | Lφ comes from the cusp width, not the normalisation | no | answered in the block | — |
| B-09 | 0.62 is within the reviewer's own error bars | no | text rewritten; confidence Medium | — |
| B-10 | The wording is only "consistent with" | yes | none | — |
| B-11 | The topology is established by the calculations | yes: the sentence infers it from the cusp | none | — |
| C-01 | Structure recurs between temperatures; high mobility if Fig. 3a is right | partly | caveat added to the block | — |
| C-02, C-03, C-04 | c is meant as the phase from the fan | yes: the plotted ordinate is 1/B | C-03 verdict Contradicted → Unsupported, as the data neither show nor exclude π | Fig. 2f |
| D-02 | A unit error leaves the feature | yes | none | — |
| D-03 | The peak moves the wrong way for two carriers | no | added to the block; verdict kept, no fit shown | — |
| D-04 | The mechanism is worded as possible | no | answered in the block; kept, since Sec. 2.4 states a topological Hall signal results | — |
| D-05 | Unit typo; shallow trace may be 10 K | partly | answered in the block | — |
| E-01, E-02 | Fig. 4a is offset-subtracted; MR has other contributions | yes | Fig. 4c range added | — |
| E-05 | Berry curvature gives B² | yes: so does orbital MR | none | — |
| F-04 | Double crossings on [100] and ref. [16] | yes | none | — |
| G-01 | An aside that no conclusion uses | no | severity Major → Minor | Abstract and Sec. 5 (p. 13) rest on WAL, SdH, Hall and anisotropy, not on linear MR, so they stand once the sentence is corrected |
| G-02 | The offset is only suggested ("most likely") | yes | none | — |
| G-03 | Ordered crystals support intrinsic behaviour | yes | none | — |
| G-05 | The paper says "suggests" | yes: no comparison exists | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-03 judged Contradicted while its block says π is neither shown nor excluded | Unsupported (severity stays Critical) | group_C, synthesis, claims.json | C-03 | yes |
| 2 | High-field MR slope overstated | 1.8; severity Minor; issue I-9 removed, I-10 renumbered I-9, moved to minor points | group_G, synthesis, claims.json | G-01 | no |
| 3 | 2 K/5 K misfit overstated | narrowed; confidence Medium | group_B, synthesis, 05_methods, claims.json | B-06 | no |
| 4 | B-09 did not say 0.62 lies within its refits' errors | rewritten; confidence Medium | group_B, synthesis, claims.json | B-09 | no |
| 5 | Wrong page for Introduction | p. 1 | group_A | A-05 | no |
| 6 | Replies not addressed | added to blocks | groups B, C, D, E, G, synthesis | B-08, C-01, D-03, D-04, D-05, E-01, G-01 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (the original HLN paper), cited only in the reference assessment as not checked; no verdict rests on it. C-001, C-002, C-007 and C-008 were read as abstracts only.
