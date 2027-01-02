# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

No source was found in error or unopenable. Valid: C-001 to C-010 (10 sources). C-011 (JCGM 100), named in Phase 5 without being opened, was removed; nothing rested on it.

Records of C-001 to C-010 match (identifier lookup). Full texts behind Critical and Major findings and Contradicted verdicts (C-001 to C-005) were searched again in the saved copies and support the attached statements; so do C-006, C-008 and C-010. Abstracts of C-007 and C-009 were fetched again from Crossref. The record for the [22] DOI was looked up again and matches what the review says of it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, I-3: Eq. (1) printed, STO | 82 / 35 Ω at 5 / 300 K | 81.7 / 35.1 | Table 3 in Eq. (1) | yes |
| C-01: other films, printed and ln(T/T3) | table in 05, Topic 3 | same to 1 Ω | same | yes |
| C-05 | q, p terms 5–15 Ω at 300 K; small at low T | 6.5, 12.7, -4.1, 14.5, 4.9; below 0.1 Ω at 20 K | q(T/T1)², p(T/T2)⁵ | yes |
| A-05 | coherent c 0.405–0.411 nm | 0.4045, 0.4106 | 0.396 × (1 + 2ν/(1−ν) × 0.043) | yes |
| A-06 | V = a²c | 61.3, 59.6, 60.2, 57.0, 64.0 | Table 1 a, c (PMN-PT printed as 63.9) | yes |
| C-09 | 5–16 times | 4.8, 16.7 | 1325/275, 1000/60 | yes |
| D-08 | 63 Ω, +9 µV | 63, +9.3 | parallel sheets; (G_S²V_S + G_L²V_L)/(G_S+G_L)² | yes |
| A-09 | kurtosis ≥ 122 | 122 | 11² + 1 | yes |
| B-05 | r ≈ −0.4, 0.2 | −0.44, 0.22 | Pearson, four points | yes |
| D-04 | I ≈ 99, 88, 100 µA | 99, 88, 100 | n e V d / B | yes |

Figure values behind Major findings (Figs. 2b, 4a, 6, 7, 5S, and Fig. 3b,c) were viewed again at 300 dpi and agree. Fig. 6a gives a single-film to bilayer ratio near 1.8, against 1.57 from Fig. 6c; D-08 holds with either.

## 3. Quotations

All 46 claim texts were matched against the paper's text: 42 exactly and 2 as words only (A-11, C-03). A-08 and E-05 were not matched because of line-end hyphenation; both were checked by hand and are verbatim. E-03 and E-04 use ellipses that omit words without changing the sense.

## 4. Consistency

No claim differed between block, synthesis table and claims.json before the corrections. claims.json was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | c is expanded on compressive substrates | yes | none | — |
| A-06 | V is labelled "effective" and defined as a²cf | partly | answered with evidence | — |
| B-03, B-09 | Wording is hedged and cites [25] | yes | none | — |
| C-01 | Eq. (1) has an inverted logarithm; the text writes ln(T/T0) | partly | answered with evidence: LSAT still fails | — |
| C-02, C-03, C-04 | Fits follow the curves and differ between substrates | yes | none | — |
| C-05 | "Negligible" refers to low temperature | no | verdict lowered to Partially Supported; severity Major to Minor | p.10, next sentence ("Thus the low-temperature resistivity..."), and Sec. 4, p.14 ("At low temperatures... comparatively small"). Below 20 K both terms are under 0.1 Ω, and the conclusions use only that range |
| C-06 | Eq. (1) as printed does give a rising disorder term | yes | none (the text's own ln(T/T0) added) | — |
| C-09 | Figs. 4 and 6 are different samples and methods | no | verdict Contradicted to Unsupported; severity stays Major | Sec. 3.2, p.10–11 (patterned Hall bars, 35 nm) and Sec. 2.1 (10–50 nm): the two sets need not be the same films, though the thickness range does not explain the gap |
| D-07 | Bilayer differs in Hall sign and MR | yes | none | — |
| D-08 | Shunting acts together with changed defect chemistry, which the estimate holds fixed | no | verdict Contradicted to Unsupported; severity stays Major | Sec. 4, p.14 (the claim names both) and p.11 (shunting by the manganite layer only): a fixed-resistivity estimate does not refute the combined statement, which remains unshown |
| E-01 | The compound is an established semimetal | yes | none | — |
| E-02 | Core-level splitting and literature show strong SOC | yes | none | — |
| E-03 | Fig. 4 shows substrate dependence | yes | none | — |
| E-04 | Fig. 6b compares two substrates | partly | answered with evidence: zero field only | — |
| E-05, E-06, E-07 | Outlook statements drawn from all data | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-05 ignored the paper's low-temperature scope | verdict, severity, blocked-by, text | group_C, synthesis, claims.json | C-05 | yes |
| 2 | C-09 treated possibly different samples as a contradiction | verdict and text; within- against between-substrate spread added | group_C, synthesis, claims.json | C-09 | yes |
| 3 | D-08 "Contradicted" rested on fixed layer resistivities | verdict and text | group_D, synthesis, methods, claims.json | D-08 | yes |
| 4 | D-05 read the ratio as for SrIrO3 alone; p.14 names two materials | verdict, text, reference report | group_D, ref_47, synthesis, claims.json | D-05 | yes |
| 5 | C-01 and C-06 did not mention that the text writes ln(T/T0) | added | group_C, synthesis | C-01, C-06 | no |
| 6 | Replies on "effective" volume and Fig. 6b not addressed | added | group_A, group_E | A-06, E-04 | no |
| 7 | Unopened JCGM 100 named | removed (C-011) | methods, citations.json | none | no |
| 8 | Citation verification said "partial" with every relied-on source confirmed | set to "all" | synthesis, run.json | none | no |

Final sweep: no source was marked as an error. A search of the phase files found no remaining use of the removed source.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources cited. Two were read as abstract only (C-007, C-009). The B-02 remark that metallic Ir shows a similar splitting is marked as recollection and carries no verdict on its own.
