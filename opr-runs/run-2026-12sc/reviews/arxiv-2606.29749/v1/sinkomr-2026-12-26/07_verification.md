# Verification log

Done in a fresh context: yes
Web access: yes (record lookup by script; source texts were the copies downloaded in this run)

## 1. Sources

No source had an error or could not be opened. The record lookup matched all 14 entries. For the 11 full-text sources the recorded quotation was found in the downloaded text by string match. The three abstract-only quotations (C-009, C-010, C-014) were not re-fetched.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001 to C-014 (14 sources).

Attributed absences re-searched in the source texts: no hybridisation, Sb 5p, Sb2 or disorder in C-003 (main text; supplement not read); no Cs/Sb termination study in C-002; no pressure data in C-005; growth of doped crystals only in C-007; no core levels in C-011 and C-012. C-001 does assign terminations by core levels; it also reports a Cs-only α-band splitting, now stated under A-04. [27] was not read, so the B-15 wording about "the cited set" was narrowed.

## 2. Numbers

Images were mapped to panels by pixel match against the PDF page positions. The mapping used by the review holds, except that the fine scans of Fig. 7(d) and 7(f) are images 31 and 28 (not 28 and 31); no number in the review files rested on the swapped pair.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-1 | 0.107 (120 K), 0.100 (60 K) | 0.107, 0.109 | 60 K box moved by the sample drift (+1 row, +2 columns) | 120 K yes; 60 K no, corrected |
| C-02 | noise fraction 0.70 (0.46-0.84) | 0.70 (0.46-0.84) | nearest-neighbour differences | yes |
| C-03, I-1 | 60 K − 120 K: −0.016 to +0.009 | −0.009 to +0.007 (median −0.002) | 75 registered boxes | no, corrected |
| C-04 | 0.089, 0.090; −0.031 to +0.007 | 0.089, 0.082; −0.019 to −0.004 | same | no, corrected; verdict changed |
| C-05, I-5 | Γ/A B/A 0.73→0.95; K/H 0.65→0.64 | 0.74→0.96; 0.68→0.64 | registered patches | yes within 0.03, updated |
| C-07, C-08, I-4 | E_F window Γ/A 0.079, K/H 0.040, M/L 0.02-0.04 | 0.079, 0.030, 0.032 | noise-subtracted, registered | partly, corrected |
| C-07, C-08 | Fig. 2-3 windows Γ/A 0.052-0.059, K/H 0.082 | 0.059-0.063, 0.075-0.082 | same | updated |
| C-10, I-4 | one flat Sb patch as uniform as box A at −0.5 eV | three flat patches as uniform; E_F patches 0.149-0.163 against 0.119 | patches in region B | corrected |
| figures/box_spread.png | 60 K boxes unregistered | redrawn with registered boxes | 75 boxes | corrected |

Not recomputed: digitised band positions from Fig. 6 (B-02, B-03), the Fig. 6(a,b) intensity ratio (B-09) and the Fig. 6(c) ratios (B-10).

## 3. Quotations

All 38 claim texts were matched by script: 35 exact, 1 as words only (B-15, a line break inside "[25–27]"), 2 not found (A-01, C-07). Both were checked by hand and are the paper's words; the text extraction lost the hyphen of "x-ray" and "Cs-terminated" at a line break. Line-break hyphens left inside earlier claim texts were removed in the registry and blocks.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The synthesis table was updated for C-02, C-04, C-07 and B-13. No other differences.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | [17] reports a Cs-only valence difference near the α band | no | answered with evidence; unchanged | — |
| B-02 | p. 4 says the spectral distribution differs while dispersion is similar, so "modified" means intensity | yes | none; the abstract says band structure | — |
| B-07 | the mechanism is hedged with "probably" | yes | none; it is carried into the conclusions | — |
| C-02 | the values are what the paper says they are, and only their comparison is interpreted | no | severity lowered to Minor | Sec. III p. 3: the values are used only for the temperature comparison, judged under C-03 |
| C-03 | the paper says only "slightly", and the fine scan gives 0.110 | yes | none; no 120 K fine scan, no uncertainty | — |
| C-05 | p. 3 already says the K/H change is much smaller | partly | noted in the block; unchanged, since the abstract does not restrict it | — |
| C-06 | coarse maps exist at both temperatures | yes | none | — |
| C-07 | at E_F (Fig. 7) K/H is clearly more uniform than Γ/A | partly | verdict raised to Partially Supported, severity lowered to Minor | Sec. III p. 6 and Fig. 7(a,c): the comparison holds there, so only the cited window needs correcting |
| C-08 | the ordering rests on the E_F maps of Fig. 7, where it is reproduced | partly | block and I-4 rewritten; Major kept, since it holds mainly in one window and K/H against M/L is weak | — |
| C-10 | Fig. 7(a) shows region B highly inhomogeneous at E_F | partly | block and I-4 corrected; Major kept, as it does not hold in every window and region B is not scanned finely | — |
| C-12 | "derived from" may mean an Sb admixture in V bands | yes | none | — |
| D-01 | the sentence is hedged, and Sb-terminated areas are uneven | yes | none | — |
| D-02 | Sec. IV states the association as known | yes | none; no folding or correlation is measured | — |
| E-01 | homogeneity is a reasonable criterion and the text says "suggest" | yes | none; no narrower form of the recommendation is tested | — |

Headline flags and Critical ratings (C-03, D-01, D-02, E-01) were checked against the abstract and Sec. IV; all four are stated there and no narrower form is established. Kept.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | 120 K and 60 K maps compared at the same pixels despite sample drift | registered; numbers and figure redone | 03 group C, 05, 06, figure | C-02 to C-05 | C-04 Unsupported → Partially Supported |
| 2 | K/H against Γ/A judged without the E_F maps | E_F comparison added | 03 group C, 06 | C-07, C-08 | C-07 Unsupported → Partially Supported, Major → Minor |
| 3 | Sb-region comparison omitted the E_F window | rewritten | 03 group C, 06 | C-10 | no |
| 4 | C-02 severity counted the same problem as C-03 | Major → Minor | 03 group C, 06 | C-02 | severity only |
| 5 | B-13 judged Unsupported although [65] was not readable | Cannot Evaluate | 03 group B, 06 | B-13 | yes |
| 6 | B-15 spoke for [27], which was not read | narrowed | 03 group B, 06 | B-15 | no |
| 7 | [17]'s α-band splitting omitted; D-03 wording of [68] | added; reworded | 03 groups A, D, 06 | A-04, D-03 | no |
| 8 | line-break hyphens in claim texts | removed | 02, 03 | several | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among those the review cites. [27] was not read and nothing is attributed to it; [65], [45] and the instrument paper [46] were read as abstracts only.
