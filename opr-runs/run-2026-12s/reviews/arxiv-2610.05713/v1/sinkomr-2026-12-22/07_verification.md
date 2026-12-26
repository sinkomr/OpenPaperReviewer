# Verification log

Done in a fresh context: yes (a separate agent with the phase files, not the reasoning that produced them)
Web access: yes (Crossref rate-limited several lookups)

## 1. Sources

No source was found misattributed, unsupported or nonexistent. Not read (record only):

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 to C-015 | Refs. 15, 17, 18, 25, 27, 32 of the paper | metadata | could not open (not read) | none | added to the table as unverified; statements stay marked as unread |

Valid: C-001 to C-009 (9 sources). The arXiv full texts of C-001 to C-004, C-006 and C-007 were searched at the passages the review relies on, including He et al. Fig. 4a; the publisher abstracts of C-005, C-008 and C-009 were re-fetched. The "year" mismatches from the record script are arXiv year against journal year; the journal records of C-001 to C-004, C-006 and C-007 agree with the references. Title differences for C-014 and C-015 are hyphenation only. F-01 was spot-checked with one web search: no experimental report in a nonmagnetic strong TI appeared.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 | Vxy/Vxx ≈ 9 %; 30 and 10 times harmonics | 9 %; 32 and 11 | 0.6/6.5; 600/19; 600/55 | yes |
| B-01, I-2 | self-gating 76 µV (2ω), 0.7 µV (3ω) | 76; 0.68 | 5e-6·1.8e3·0.012/√2; 5e-6·3.8e3·0.012²/4 | yes; inputs are assumed. At fraction 0.09 it is 7 µV, now stated |
| B-01 | 3ω explained if U "several times larger" | tens of times | 40 µV/(0.09·0.7 µV) ≈ 600, U ∝ √ → about 25 | no; corrected |
| B-05 | 10–25 % of peaks | 6–25 % | 16/150, 25/110, 10/40, 6/40 (Fig. 2e,f) | yes |
| C-07 | 23 mV, 4.6 kΩ, 4.9 V⁻² | same | √(155 µV/0.29 V⁻¹); /5 µA; 60 µV/(23 mV)³ | yes; the formula lacked the square root |
| C-05 | 0.14 µV | 0.14 | 0.07·(12.7 mV)³ | yes |
| C-08 | about 10³ above Bi2Se3 | 1.3×10³ to 8.6×10³ | (0.9 to 6 µm/V)/(0.7×10⁻³ µm/V) | yes, widened to 10³–10⁴ |
| D-02 | high-T points 0.8–1.2 V⁻² above the line; one line from 10 to 150 K | 0.8–1.2; 10 K point about 0.7 V⁻² below | line through the Fig. 3f dashes | first yes; second corrected |
| D-04 | 0.5 % of 3.5 mV | 0.46 % | 16 µV/3.45 mV | yes |
| E-01, I-6 | even-part sums −16 to −26 µV | −16 to −31 on re-reading Fig. 5b | points at θ and θ+180° | yes within reading error |

## 3. Quotations

45 claim texts matched mechanically: 41 exact; A-06, A-09, B-03 and B-08 are broken by symbols and line breaks in the extraction and were confirmed by eye. Source quotations in citations.json were compared with the sources as in section 1.

## 4. Consistency

Before correction no difference between blocks and synthesis table was found. claims.json was built from the registry and blocks with build_claims.py after the corrections.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 | the statement is only "consistent with"; slopes are said to evolve; Cs would allow a BCD | partly | verdict lowered (Unsupported to Partially Supported), severity Critical to Major | Abstract and p. 10 ("consistent with", "term compatible with either"), p. 9 (slope variation), Fig. 3c (10–80 K follows one line), p. 11 (Cs). Compatibility with a skew plus constant term survives; identification does not |
| B-06 | surface states dominate near neutrality in this compound; the sentence says "suggest" | no | severity Major to Minor (verdict kept) | p. 5 (Fig. 1b) and p. 6 (surface states dominate near the CNP); Conclusions do not rest on the gate-suppression argument |
| E-05 | fits follow Fig. 5a, 5c and the leading 2ω term; "phenomenologically" claims no more | partly | verdict lowered (Contradicted to Partially Supported), severity Major kept: the even part of V2ω is large | Fig. 5a,c fitted curves; p. 11 |
| E-01 | a dominant onefold term is visible | yes | none | — |
| A-05 | frequency series and S13–S16 exclude artefacts | yes | none | — |
| A-08 | S13–S16 contain the checks | yes: Cannot Evaluate | none | — |
| B-01 | lead swap, frequency series, supplement; self-gating is small at the measured mixing fraction | partly | answered with evidence: size now stated; thermal, contact and mixing terms remain open | — |
| B-08 | Ref. 56 contains a 1/\|E\| limit | no | answered with evidence: limit added; it is for magnetoresistance, and the limiting argument still fails | — |
| C-01 | a smooth 300 K signal is plotted | yes | none | — |
| C-08, C-09 | Table S2 gives the comparison | yes | none | — |
| C-10 | Table S2 may hold third-order values | yes: Cannot Evaluate | none | — |
| D-01 | the three windows are shown openly | yes; conclusions do not address the sign change of the intercept | none | — |
| D-02 | one line captures the trend | yes | none | — |
| D-04 | wording is "consistent with"; BPT allows cos 2θ | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-03 rated as not standing in any form; block said the paper does not say how BCD would be allowed, although p. 11 proposes Cs | rewritten | group_D, synthesis | D-03 | yes: Partially Supported, Major; no Critical finding remains |
| 2 | B-06 severity above the rubric test | Minor; I-8 moved to minor points | group_B, synthesis | B-06 | severity only |
| 3 | E-05 Contradicted although part of the claim holds | Partially Supported; offset in the plotted 2ω fit noted | group_E, synthesis | E-05 | yes |
| 4 | self-gating size not compared with the 2ω signal; "several times" for 3ω | stated; fixed | group_B, synthesis, 05_methods | B-01 | no |
| 5 | B-08 omitted the 1/\|E\| limit in Ref. 56 | added | group_B, ref_56, synthesis | B-08 | no |
| 6 | D-02 "10 to 150 K" | 10 K point noted | group_D, synthesis | D-02 | no |
| 7 | C-07 formula; C-08 factor range | fixed | group_C, synthesis | C-07, C-08 | no |
| 8 | unread references not in the citations table | C-010 to C-015 added | citations.json, synthesis | C-09, F-02 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 to C-015 (Refs. 15, 17, 18, 25, 27, 32): the comparison values in Fig. 4 (C-09) and the weak-gating statement (F-02). No Critical or Contradicted result rests on them. The supplement and the published version were not read.
