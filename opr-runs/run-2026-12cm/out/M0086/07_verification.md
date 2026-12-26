# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had a result of error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

Valid: C-001 (abstract; record matches; quotation re-read on OpenAlex, tensile shear confirmed), C-002 (preprint full text; record matches; quotation and attributed values found) (2 sources). The full text of [16] was not reached; the Phase 4 search for an open copy was not repeated.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-2 bound | at most 31 J | 30.8 J | 2.8 kN x 11.0 mm | yes |
| D-02, I-2 table | 12.6/9.3/15.6; 12.9/13.3/15.9; 13.3/14.7/19.3 J | same | digitisation script rerun; colours checked against the printed labels | yes |
| D-02, I-2 wording | all three printed values match the first large drop | CT-1 does not: 12.9 J to 6.76 mm, printed 13.3 (total) | same run | no, corrected |
| B-02 | 1.95, 0.30, 0.72 mm/kA | 1.95, 0.30, 0.73 | 0.78/0.4, 0.12/0.4, 0.29/0.4, from the recorded diameters | yes |
| B-05, B-06 | total step about 100 uOhm at 8.0 kA | 100 | 30 + 70 | yes |
| A-04 | proof stress about 530 MPa; 1155 against 1180 MPa | consistent | Fig. 2a rerendered: knee 520-540 MPa; 2 x 590 = 1180 | yes |
| A-06 | 320 J cm^-2 | 320 | 256 J / 0.8 cm^2 | yes |
| D-05 | about 15 uOhm | 15 | 346 - 331 | yes |

## 3. Quotations

All 33 claim texts were matched mechanically: 29 exact. B-05, D-02, D-05 and D-06 were not matched (line, page or hyphenation breaks) and were checked by hand against the text: verbatim. A-03 is quoted with an ellipsis. Figures 6, 7, 9 and 10 were viewed for the findings that rest on them.

## 4. Consistency

No difference between blocks and synthesis table was found on entry. After the C-07 change the block, the table and `claims.json` (rebuilt) agree.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Critical) | [16] may hold comparable data, and only energies are compared | yes: its abstract states tensile shear tests | none | — |
| E-02 (Critical) | Sec. 4 hedges with "appears to perform favourably" | yes: the hedge does not supply a like-for-like comparison, and the abstract is unhedged | none | — |
| A-02 (Major) | [5] puts the austenite SFE in the TWIP+TRIP regime | yes, in I-3 | none | — |
| C-03 (Major) | Sec. 3.3 says the lath size is smaller than the base-metal grains | yes: that does not compare HAZ with fusion zone | none | — |
| C-07 (Major) | the conclusions claim only that the HAZ contains martensite | no | severity lowered to Minor | Sec. 4, "whilst the HAZ also contains martensite": no conclusion states full transformation, so all stand; the mechanism that might lean on it is C-09 |
| C-09 (Major) | Al and Mn diffusion shows heating of the HAZ | yes: substitutional redistribution is not a sign of tempering, and Sec. 4 states tempering outright | none | — |
| D-02 (Major) | a unit slip; the numbers are right in joules | yes: the limit also differs from the stated one (CT-2 to peak is 9.3 J); headline rule gives Major for a narrower form | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Said all printed energies are energies to the first large drop; CT-1's is its total | wording narrowed | 05, 06, group_D, group_E | D-02, E-01 | no |
| 2 | Figure used an embedded image layer with a legend that is hidden on the printed page and reverses the CT-2/CT-3 labels | replaced by a crop of the rendered page; caption updated | figures/fig9a.png, 06 | D-01, D-02 | no |
| 3 | Said the current for Fig. 7 was not stated; its caption refers to the Fig. 6 weld (5.2 kA) | corrected | 00, 05, 06, group_C | C-03 | no |
| 4 | Missed the Sec. 3.2 sentence placing expulsion at "6.0 kA and above", the authors' best support for B-05 and at odds with B-01 | added and answered | group_B, 06 | B-01, B-05 | no |
| 5 | C-07 rated Major | Minor (defence pass) | group_C, 06 | C-07 | severity only |
| 6 | Citation verification "partial" although both sources relied on are confirmed | "all", with the abstract-only limit stated | 06, run.json | — | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among those the review relies on. [16] was read at abstract level only; its thickness, DP energies and failure mode at 5.8 mm remain unchecked (E-03 is Cannot Evaluate for that reason). Other references of the paper were checked as records at most, and no verdict rests on their content.
