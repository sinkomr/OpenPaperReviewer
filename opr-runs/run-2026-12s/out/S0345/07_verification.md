# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Munafò et al. 2017 | full text | error | unsupported | Kept for data availability, with a quotation; removed as support for reporting the number of devices (now marked judgement) |

Valid: C-001 to C-011 (11 sources). Records of all 12 match the registry lookup. Quotations for C-002, C-005 to C-008 and C-010 were matched in the fetched text, C-004 in its two-column text, and C-001, C-003, C-009 and C-011 in the OpenAlex abstract.

## 2. Numbers

Fig. 4, Fig. S3a and Fig. S3c were re-extracted from the PDF's vector data with a script written for this phase.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, C-04, C-05 slopes (10⁻³ %/mT) | +0.09, +0.320, −0.18, −0.404 | +0.088, +0.319, −0.179, −0.404 | least squares, 41 points per panel | yes |
| C-05 dashed references | 0.461, 0.341 | 0.459, 0.341 | fit to dash vertices | yes |
| C-05 percentages | 69 %, 119 % | 69.4 %, 118.6 % | 0.319/0.459; 0.404/0.3406 | yes |
| C-05 crossed ratios | 94 %, 88 % "exactly" | 93.6 %, 87.9 % | 0.319/0.3406; 0.404/0.459 | to rounding only; reworded |
| C-05 net of pre-pulse | 50 %, 66 % | 50 %, 66 % | 0.231/0.459; 0.225/0.341 | yes |
| C-05 (new) | — | 0.460 | slope of Fig. S3c (M↑), matches the 4b dashed line | added |
| C-03, C-04 correlated errors | 0.04 to 0.13 | 0.045 to 0.18 | OLS error × √((1+r1)/(1−r1)) | 4d larger; updated |
| C-03, C-04 within ±0.5 mT | −0.12; −0.18; −0.10 | −0.10 to −0.11; −0.14 to −0.18; −0.08 to −0.10 | with and without endpoints | reworded |
| A-05 PHE coefficient | fΔρ/√2 | fΔρ/√2 | S1, S2 give δ = h/√2; arm terms cancel; S4 = (Δρ/2) f sin(√2h) | yes |
| B-11 f values | 0.16, 0.26, 0.17; corrected 0.12, 0.19 | 0.160, 0.259, 0.173; 0.122, 0.189 | 0.020/0.125; 1 − 1.8e-3·6.4·√2/0.022; 0.46e-3·6.4/(k·Δρ) | yes |
| B-09 (was B-10) zero-field levels | 0.91, 0.76 | 0.914, 0.754 | line positions in Fig. S3a | yes (0.75) |
| B-10 Fig. 2a ratios | 0.93, 0.75 of 0.022 % | readings right, ratio not valid | Hx at 5 mT is 0.025 %, above the 0.022 % range | no; removed |
| A-02 demagnetising | 4.9, 9.8, 14.6 mT | 4.9, 9.8, 14.6 mT | Osborn integral, semi-axes 4000, 250, t/2 nm | yes |
| C-02 fluence | 11.0 mJ/cm²; 24 nJ | 11.0; 24.5 nJ | 15·exp(−4 ln2/9); F·π·w²/(4 ln2) | yes |
| B-08 Py conductance share | 0.11, 0.31 | 0.106, 0.31 | parallel sheets | yes |

## 3. Quotations

All 39 claim texts were matched against paper_raw.txt by build_claims.py: 39 exact. Other quotations from the paper were not separately matched.

## 4. Consistency

build_claims.py reports no problem after the corrections; claims.json was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | The √2 slip changes no conclusion: with one Δρ the f values still agree | no | severity lowered Major → Minor | Supp. Sec. 2, Eqs. S3–S4 use one Δρ; p. 3 gives 0.022 %. Corrected f = 0.16, 0.26, 0.19 |
| B-11 | Same; "approximate value" | partly | severity lowered Major → Minor | Same passage; mean 0.20. The PHE Δρ choice and errors remain caveats |
| B-10 | The claim is about shape, and the shape matches | no | verdict Contradicted → Supported; level finding moved to B-09 | Supp. Sec. 2 wording; Figs. S2b and 2a share branches, jumps and curvature |
| B-08 | Current shunting dilutes the signal, so Py alone is much larger | partly | verdict Unsupported → Partially Supported; severity kept | p. 3 and Supp. Sec. 4 (shunting through Ta); the match with the film still rests on assumed values |
| B-09 | "Basic assumptions" are stated | yes: the conclusion goes on to say "quantitatively" | none; zero-field evidence added | — |
| C-10 | Opposite slope signs show the ellipses switch unequally | partly | verdict Unsupported → Partially Supported; severity kept | Sec. III.B, Fig. 4b, 4d; "fully" is still unshown |
| C-05 | The dashed lines, not the arithmetic, could be swapped | no | answered with evidence: Fig. S3c M↑ slope equals the 4b line | — |
| C-03 | The traces are flat within noise | yes (errors given) | confidence High → Medium; severity kept, 4c slope is half the signals | — |
| B-03 | A drift would not give paired signs matching the saturated reference | partly | answered in the block; verdict kept | — |
| C-06 | 69 % and 119 % average near full switching; the text says "suggest" | yes: the spread leaves it undetermined | none | — |
| C-07, C-09 | Single-pulse toggling is established in these materials | yes, I-1 | none | — |
| C-08 | The model implies loss of y sensitivity once x appears | yes: no Hy data across a pulse | none | — |
| D-01 | The paper calls itself a proof of principle with low signal-to-noise | yes: that caveat does not cover the missing vector or Hy measurement | none | — |
| D-02 | The arms cancel in a uniform field | yes, D-02 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-10 judged against levels the claim does not assert; Fig. 2a cited as confirming them | Supported; level mismatch now under B-09; Fig. 2a ratios removed; issue I-4 merged into the model and film issue | group_B, 05, 06 | B-09, B-10, B-11 | yes |
| 2 | f agreement said not to survive the √2 correction | A-05 and B-11 Minor; single-Δρ values stated | group_A, group_B, 06 | A-05, B-11 | severity |
| 3 | B-08 and C-10 judged Unsupported although a narrower form holds | Partially Supported | group_B, group_C, 06 | B-08, C-10 | yes |
| 4 | "Exactly" for the crossed percentages | "To within rounding"; S3c check added | group_C, 06 | C-05 | no |
| 5 | Error and fit-window figures for Fig. 4 | Updated | group_C | C-03, C-04, C-05 | confidence of C-03 |
| 6 | C-012 cited for device count | Removed; source now opened | 05, citations.json | methods | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none.
