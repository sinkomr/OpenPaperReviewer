# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Only error or could-not-open results are listed; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | [33] Tan et al. | abstract | could not open (the plotted 55 ps is not in the abstract; full text not read) | — | keep, marked unverified; no verdict rests on it |
| C-012 | correction to [12] | metadata | could not open (publisher returned HTTP 503) | — | keep as a record fact, marked unverified; [12] is background |

Valid: C-001 to C-005, C-007 to C-011 (10 sources). All 12 records match (`verify_citations.py`). C-012 was added: the synthesis and Phase 1 cited the correction without a table entry. For C-001 and C-002 the PDF was fetched again and its extracted text was identical to the copy the review used. The abstracts for C-006, C-008 and C-011 were read in their Crossref records. The paper's other references were checked in Phase 1 for their records only and support no finding.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, I-1 | 47 ps; 50–44 ps | 47.1; 49.9–43.5 | √(62² − 30² − 27²); laser 25 and 35 ps | yes |
| C-05, I-4 | 54.8%; about 52% | 54.8; 51.8 | 0.73 × 75.1; 0.73 × 71 | yes |
| C-05, I-4 | Fig. 2f at 0.77 Isw: about 71% | about 71% at 16.1 µA | 0.77 × 20.9 µA, read from an enlarged panel | yes |
| A-02 | 127 nH | 127.5 nH | 51 pF × (50 Ω)² | yes |
| C-03 | 4.37 Gcps | 4.366 | 31 / 7.1 ns | yes |
| C-04 | 0.771; 2.18 Gcps; 27% against 23% | 0.771; 2.18; 27 against 22.9 | 1 − 7.1/31; 0.5 × 31/7.1 | yes |
| D-01 | 28, 40, 79 ps | 27.8, 40.2, 79.3 | quadrature subtraction of 30 and 27 ps | yes |
| B-05 | 1.20 | 1.200 | 75.1 / 62.6 | yes |
| E-07 | about 160 ps | 159 | 118 × 1.35 | yes |
| E-08 | 62 ps below the other measured points | no | 62 > 58 ps (QKD, 320 Mcps) | no, corrected |

## 3. Quotations

The 35 claim texts were matched against the paper's text: 33 exactly. C-04 (line-break hyphen in "count-rate") and E-03 (line break in "sub-50-ps") were checked by hand and are verbatim. Source quotations used in `citations.json` were matched against the opened texts.

## 4. Consistency

No difference was found between blocks, synthesis table and `claims.json` after the corrections below; `claims.json` was built from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | The components follow the rule of [39], under which the coupling poles cancel whatever the kinetic inductance; a long output tail need not be coupling-capacitor charge | partly; the block read the tail as proof of continuing discharge | wording corrected and reply answered (design argument, not a measurement); Partially Supported, Major kept | — |
| A-03 | [39] shows the benefit with a control | yes: single detectors near 10 Mcps, not this array | none | — |
| A-04 | Fig. 2g and the dead-time model show no loss at a steady flux up to 3 dB | partly: varying flux and bias scans are still absent, and Fig. 2g states no bias | none; Unsupported, Major kept | — |
| B-03 | "Average" means the per-channel mean, and Sec. 3 says "average channel timing jitter" | yes; the Abstract attaches it to the system, which measured 28 ps at 5 Mcps | none | — |
| B-04 | The claim is a maximum, not the operating value; Fig. 2f shows the plateau and states TE | no; the block narrowed it by the operating bias, which a maximum does not claim. A missing calibration and uncertainty do not narrow the value | verdict lowered: Partially Supported, Major → Supported; confidence stays Medium | Abstract ("maximum SDE"); Fig. 2f and its caption; Sec. 2.2 (TE); Fig. 2d per-channel sum. The number is shown as written; the calibration gap stays as a note |
| C-05 | Figs. A1c and A2 put the working point on the single-channel plateaus, so 54.8% is nearly right | no | answered with evidence: the array curve of Fig. 2f still reads about 71% there and no bias is stated for Fig. 2g; range given as 52–55%; Major kept (the abstract's number needs a condition it lacks) | — |
| D-05 | Sec. 2.3, Sec. 3 and App. C state the deconvolution and offline, one-channel-at-a-time recording | yes; the Abstract and the "sub-50-ps" title and Sec. 1 wording drop them, so the stated-limitation rule does not cap it | none | — |
| E-01 | The readout's share of the trade-off is removed; the rest is detector physics | yes: the sentence names recovery dynamics too, and jitter still rises | none | — |
| E-03 | As D-05 | yes | none | — |
| E-09 | A working array is itself a route | yes: the route's contribution is not isolated (A-03) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-04 judged against the operating bias, though the claim is a maximum | rewritten; I-4 now covers C-05 only; note added to minor points | group_B, 06 | B-04 | yes: Partially Supported / Major → Supported |
| 2 | C-05 marked blocked by B-04 | block removed; counter-evidence from Figs. A1c, A2 added | group_C, 06 | C-05 | no |
| 3 | E-08 said 62 ps is below the other measured points; 58 ps is lower | restated | group_E | E-08 | no |
| 4 | A-02 took the output tail as showing the coupling network still discharging | restated with the design rule of [39] | group_A, 06 | A-02 | no |
| 5 | Ref. 8 note: jitter "dominated" by measurement noise; the source says "expected to be" | wording fixed | ref_8 | E-02 | no |
| 6 | Synthesis still marked verification pending | updated | 06, citations.json, run.json | — | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (the 55 ps point plotted for [33], mentioned in E-08 and Sec. 6 of the synthesis as unchecked); C-012 (the statement that [12] carries a correction).
