# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Li and Yang, Physica E 145, 115521 (2023) | metadata | could not open | — | stays unverified; D-07 rests on C-003, not on it |
| C-011 | Kulovits et al., Thin Solid Films 517, 3629 (2009) | metadata | could not open | — | stays unverified; F-01 is Cannot Evaluate |
| C-012 | Ding et al., Mater. Today Commun. 37, 107449 (2023) | metadata | could not open | — | stays unverified; only its title is used (B-05) |
| C-014 | Selestina et al., J. Mater. Sci. Mater. Electron. 34, 255 (2023) | metadata | could not open | — | stays unverified; only the lack of access is used (C-02) |

Valid: C-001 to C-008, C-010, C-013, C-015, C-016 (12 sources).

C-002, C-003 and C-004 were reopened as full text from arXiv, and the quotations and the attributed numbers found in them. The abstracts behind the other confirmed entries were reopened through OpenAlex and each quotation matches. The record lookup on `citations.json` gave 15 matches and 1 mismatch: C-015, first author, which is only the family-name order (Peng Wen-Bo). The [16] correction notice and the year differences for [6] and [7] agree with Crossref.

## 2. Numbers

Figure values were re-read from the images embedded in the PDF.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01, I-4 scale bars | 105, 156, 535, 825 nm | 106, 158, 550, 830 nm | arrow/bar x 100: 63.5/60, 95/60, 168/30.5, 165.5/20 (bar end-cap centres) | close; corrected |
| A-01 labels against bars | 15-30% | -23%, +26%, +12%, -2% | 82/106, 199/158, 616/550, 813/830 | no; now 10-25% |
| A-01 panels (a), (b) | factor 1.6 | 1.63 | (199.2/95)/(81.96/63.5) | yes |
| E-05, I-2: 82 nm ZT over curve | 2-16% | 2-16% | film / He interpolated | yes |
| E-05, I-2: 82 nm PF below curve | 14-26% | 14-26% | same | yes |
| E-05: 616 and 813 nm ZT | 10-53% | 10-53% | same | yes |
| E-05: 616 and 813 nm PF | not stated | about +9 to +47% | 27.7/25.5 (616, 400 K) to 27.7/18.9 (616, 550 K) | added |
| I-2: 199 nm ZT | "only 616 and 813 nm clearly above" | 199 nm is +15 to +33% at 300-500 K | 0.357/0.31, 0.613/0.46, 0.78/0.608 | no; corrected |
| C-09: 199 nm PF | -5, -13, -4% at 300, 550, 600 K | same | 29.6/31, 16.4/18.9, 15.3/16 | yes |
| E-06 | ZT 1.016; 1.5-fold | 1.016; 1.52 | 27.7e-4 x 550 / 1.5; 1.013/0.667 | yes |
| B-08 increments | 4,5,5,4,6,13 | same | 266, 270, 275, 280, 284, 290, 303 | yes |
| B-10 S rise | bulk 109, 82 nm 37 uV/K | same | 320-211; 303-266 | yes |
| E-01 wavelength | 4-10 nm | 4.3-9.6 nm | h/sqrt(2 pi m* kB 300 K), m* = 1.0 and 0.2 m0 | yes |
| D-02 electronic share | 6-14% | about 6-14% | L from C-005 x sigma T / kappa | yes |
| Methods, ZT uncertainty | 10-17% for 2-7% inputs | 10-18% | sqrt((2a)^2 + a^2 + 9^2) | no; corrected |
| B-09 | 23 kB T | 23.2 | 1.2 / 0.0517 | yes |

## 3. Quotations

All 53 claim texts were matched against the paper's text: 52 exact. E-11 was not matched because a page-break footnote splits it; checked by hand, verbatim. The source quotations in `citations.json` match the sources reopened here.

## 4. Consistency

After rebuilding `claims.json` from the blocks, scrutiny blocks, the synthesis appendix and `claims.json` agree.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-06 (I-1) | Columnar grains would lower in-plane kappa, so ZT would be underestimated | no | stays Critical (no directional or texture data either way); the unknown sign added | — |
| E-05 (I-2) | The thick films are clearly above the bulk curve | only as a "strongest reading" | verdict Unsupported to Partially Supported; severity Critical to Major | Fig. 5, 616 and 813 nm series: PF above the curve at all seven temperatures, from in-plane data alone. The narrower statement holds against the hole-doped crystal curve; it does not cover all four films or a ZT value |
| E-07 (I-2) | The thick films beat bulk | yes | none: no matched reference, and the thickness series gives no gain from thinning | — |
| E-01 (I-3) | Grains or boundary states could confine carriers | yes (F-03, grain reading) | none | — |
| E-02, B-10 (I-3) | Columnar boundaries are natural barriers | yes | stays Critical; an unmeasured premise ("fewest boundaries per length" in thick films) removed | — |
| A-01 (I-4) | Labels are the instrument's measurements and agree within each panel; the bars are misdrawn | no | stays Major (headline claim established only in part); reply added | — |
| A-03 (I-4) | Sputtering from SnS gives SnS | yes | none | — |
| D-01 (I-6) | Curves follow the data | yes | none | — |
| D-03, D-04, D-08, E-03 | Thinner films do have lower kappa | yes | none | — |
| D-07 | [56] may report longer paths | yes, confidence Medium | none | — |
| B-03 | "Undoped" meant not Se-alloyed | yes | none | — |
| B-05, C-02, C-10 | "Can be explained" is hedged; the mechanism is standard | yes | none: these are the paper's only account of its thickness and conductivity trends | — |
| B-08 | The slip is in the description of one temperature range | no | severity Major to Minor | Sec. 4, finding 2 states only that S rises with temperature, which Fig. 3 shows |
| B-09 | A side explanation | no | severity Major to Minor | Sec. 4 does not use the bipolar effect; dropping it leaves every conclusion |
| F-03 | Offered only as a possibility ("can induce") | no | severity Major to Minor | Sec. 4 does not rely on quantum-dot states; the confinement conclusion is judged as E-01 |
| E-10 | The plotted values are correct arithmetic | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-05 rated as not standing in any form | narrower form stated | group_E, 06 | E-05 | yes: Partially Supported, Major |
| 2 | Synthesis said only the thick films are clearly above bulk | 199 nm figures corrected | group_E, 06 | E-05 | no |
| 3 | Over-rated side explanations | severity lowered; B-08, B-09 moved to the minor list | group_B, group_F, 06 | B-08, B-09, F-03 | severity only |
| 4 | Scale-bar estimates and percentage | re-measured | group_A, 06, 05 | A-01 | no |
| 5 | "Fewest boundaries per length" assumed | removed | group_E, 06 | E-02 | no |
| 6 | [8] described as polycrystalline, which its abstract does not say, and used to argue the comparator is unrepresentative | argument removed | group_B, ref_8 | B-03 | no |
| 7 | "Typical accuracy near 8% at best" attributed to C-004 | restated as agreement of its benchmark samples with literature | 05 | — | no |
| 8 | Sign of the direction bias shown one way only; "cross-plane" ambiguous for a crystal | both stated | group_E, 06 | E-06 | no |
| 9 | Uncertainty range | 10-18% | 05, 06 | — | no |

Final sweep: no source is marked as an error; the unverified sources carry no verdict of Contradicted and no Critical severity.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (what [56] reports; D-07 is judged against C-003), C-011 (F-01), C-012 (B-05, title only), C-014 (C-02, not read).
