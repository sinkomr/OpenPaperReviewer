# Verification log

Done in a fresh context: yes
Web access: yes (partial: several hosts are blocked by network policy)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | CMB-S4 Technology Book | full_text | error | misattributed | author given only as the collaboration; reference amended to "Abitbol et al. (CMB-S4 Collaboration)"; status corrected |
| C-009 | Battistelli et al. 2008 | metadata | could not open | — | stays unverified; A-01 rests on C-001 |
| C-010 | Sakai et al. 2022 | metadata | could not open | — | stays unverified; B-06 stays Cannot Evaluate |
| C-011 | MCE Wiki power calculator | none | could not open | — | stays unverified; C-05 stays Cannot Evaluate |

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-012 (8 sources). C-012 (paper ref. [4]) was named in the reference triage without a table entry; added and read as abstract. Record lookup after the repairs: 11 match, C-011 has no identifier. Quotations for C-001, C-003, C-004, C-005 were matched in the downloaded source texts, C-006 to C-008 in the OpenAlex abstracts, C-002 in its source passage (15.5 kHz, 33 rows).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06 | 86 W | 86.4 W | (500 - 50) mW x 192 | yes |
| C-06 | at least 445 columns | 444.4 | 200 W / 0.45 W | yes |
| D-04 | SSA ASD 24, 9.2, 3.8, 2.9-3.1 nV/rtHz at 1, 10, 100, above 300 Hz | 24, 8.9, 3.8, 2.8-3.3 | pixel reading of the 600 dpi crop | yes, within 10 % |
| D-04 | 1/f power 8 times white at 10 Hz | 7.8 | (8.9/3.0)^2 - 1 | yes |
| D-04 | knee near 40-80 Hz | about 50-80 Hz for white 2.9-3.1; about 35 Hz for white 3.8 | crossing of sqrt(2) x white | yes; a bound of "above 30 Hz" added |
| D-07 | 21-25 rows at 100-200 Hz, about 3 at 10 Hz, under 1 at 1 Hz | 22, 3.4, 0.44 | (50/10.7)^2, (50/27)^2, (50/75)^2 | yes |
| D-07 | Z_SSA 125 ohm implied | 125 | 50 nV / (100 pA x 4) | yes |
| D-05 | 1.5 pA/rtHz | 1.49 | sqrt(4 k 4 K / 100 ohm) | yes |
| C-07 | 2.7 W per column | 2.66 | 85 W / 32 | yes |
| C-08 | about 510 W; 4 % margin | 510; 8 W of 200 W | 192/32 x 85; 200 - 192 | yes |
| A-02 | 1.25 us | 1.25 | 1/(10 kHz x 80) | yes |
| C-05 | 19 % of crate | 18.8 % | 0.5 W x 32 / 85 W | yes |

## 3. Quotations

All 33 claim texts were matched against the paper's text: 29 exactly, D-11 as words only, and A-03, B-06, C-06 not found. The four were checked by hand and are verbatim: A-03 runs across pages 2-3 around a footnote and Fig. 1; B-06 across pages 5-6; C-06 contains "full-scale" broken at a line end; D-11 differs only in the apostrophe.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table agrees after the two severity changes below (and the confidence change for D-07).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | The analog chain follows the MCE, so only the digital budget is new, and it is measured (Fig. 3 caption) | partly | answered: not a measurement of this system; stays Major | — |
| C-06 | Full-scale deployments can be much larger than Taurus, and the system as a whole saves hundreds of watts | partly | severity lowered Major to Minor; verdict stays Contradicted (the paper ties the savings to Taurus, 192 columns) | Sec. 4.1, last paragraph: under 200 W against about 500 W, so the system saving the paper's conclusions use (C-07, C-08, Sec. 5) stands without the digital-only figure |
| D-02 | The text says all SQ1s were swept by multiplexing all rows and the curve is one of them | partly | reply added; stays Partially Supported, Major: the figure cannot show it and no row count or dwell is given | — |
| D-03 | "Roughly in line" is hedged, and the Fig. 4 caption speaks for the white level | yes | none: no expected value is given anywhere | — |
| D-04 | The white level is not flat, so the knee depends on its definition | partly | answered: knee above 30 Hz even with white taken at 100 Hz; stays Contradicted, Major, because D-08 rests on it | — |
| D-07 | The claim is about aliased noise; 1/f does not scale with rows (D-10); 4 K and interference limits are stated | no | severity lowered Major to Minor, confidence High to Medium; verdict stays | Sec. 4.2: "aliased SQUID noise", the following sentence on aliasing and 1/f, and the 4 K and RF statement; above about 100 Hz about 20 rows or more are allowed |
| D-08 | The abstract says "Preliminary" and the SQ1 limits are stated | yes | none: the stated limits concern SQ1, not the missing expectation or the knee | — |
| D-09 | The wording is cautious, the SSA floor is low, and single-row operation is stated in the caption and text | partly | check reworded (not all architecture risks need several rows); stays Major: the abstract drops the limit and switching is not exercised | — |
| E-01 | Sec. 1 argues FPGAs cost more than purpose-built processors; power savings are shown | partly | reply added; stays Major: the power part survives, no cost figure. The claim was kept as one entry rather than split into cost and power | — |
| E-02 | Plain C and fast reflashing are a self-evident simplification over FPGA firmware | yes | none: that narrower form stands; system complexity is not measured | — |
| E-03 | "Preliminary performance" and planned TES tests are stated | partly | reply added; stays Major: the abstract sentence does not carry the limit | — |

Headline flags (B-01, C-01, C-07, D-08, D-09, E-01, E-02, E-03) were compared with the abstract and conclusion and kept.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-001 author form | reference amended, status corrected | citations.json, 06 | A-01, A-04, C-07, C-08, D-07, D-10 | no |
| 2 | C-012 missing from the table; C-009 title shortened | entry added; title completed; C-008 note extended | citations.json, 06 | none | no |
| 3 | C-06 severity too high | Major to Minor; synthesis I-4 moved to minor points | group_C, 06, 05 | C-06 | no |
| 4 | D-07 severity too high; reply not addressed | block rewritten; synthesis I-3 moved to minor points; I-5 renumbered I-3 | group_D, 06, 05 | D-07 | no |
| 5 | Authors' replies not stated; one overstatement in D-09 | replies added or reworded | group_C, D, E, 06, 05 | C-01, D-02, D-04, D-09, E-01, E-03 | no |
| 6 | Wording: "no data show several rows being switched"; garbled reference sentence; [10] omitted; quote characters in ref_9 | corrected | 06, ref_9 | none | no |

Final sweep: after corrections, no source marked as an error is in use in its uncorrected form.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (ref. [5]; A-01 also rests on C-001), C-010 (ref. [7]; B-06, Cannot Evaluate), C-011 (ref. [8]; the 500 mW MCE digital figure, C-05 Cannot Evaluate; the 86 W arithmetic in C-06 takes the paper's own 500 mW as given).

Not checked: how the paper's timing and power numbers were measured; the raw noise data.
