# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Feng et al. 2015 | full text | error | unsupported | D-04 re-judged; statement corrected |
| C-012 | van Weperen et al. 2013 | metadata | could not open | | stays unverified; only checklist item P-7 refers to it |

Valid: C-001, C-002, C-003, C-005, C-006, C-007, C-008, C-009, C-010, C-011 (10 sources). C-007 was valid, but its supporting quotation did not support the statement about plateaus and was replaced. C-011 was opened in this phase.

Record lookup: all twelve records resolve. The reference text of C-002 lacked the year (added). The three "title not found" notes (C-001, C-004, C-006) come from dashes and markup in the registry titles. Quotations in the citations table and in `04_references/` were matched against the source texts; the C-007 and C-011 quotations were taken from the text opened here.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03 | g = 43 | 43.2 | 20 meV / (0.05788 meV/T × 8 T) | yes |
| D-01 | 0.85-1.25 region 3.0 V at 0 mV, 2.2-2.4 V at ±15 mV | 2.95, 2.35, 2.15 V | colour-bar mapping of Fig. 4(c) rerun; colour bar, axis frame and guides checked against the image | yes (lower value 2.15, within the stated ±0.3 V) |
| D-01 | guides imply about 0.8 V at ±15 mV | 0.8 V | guide vertices ≈ 12.0 and 15.2 V at 0 mV, apexes at ±20 mV: 3.2 × (1 − 15/20) | yes |
| A-02, C-03, I-5 | correlation 0.99998, rms 0.012 e2/h, 199 points | same | trace comparison rerun; both figures inspected | yes |
| B-05 | 22 meV; 9.7 meV | 22.4; 9.7 | g × 0.05788 meV/T × 9 T | yes |
| E-03 | 8.3, 5.0, 13 meV | 8.3, 5.0, 13.2 | h × 1e6 m/s over 500, 820, 314 nm | yes |
| E-04 | 2.3 and 11 meV | 2.3, 10.8 | scaling 5.4 and 26 meV by 4.18e5/1e6 | yes |
| C-02 | 1.65 kΩ; 1.10-1.48 e2/h | 1.65; 1.10, 1.48 | 25.813/0.94 − 25.813; with 4 or 10 kΩ removed | yes |
| A-08 | k_F ≈ 2.2e8 m−1 | 2.17e8 | l e/(ħ µ) | yes |
| B-04 | l_B ≈ 8.6 nm at 9 T | 8.55 | 25.66 nm / √9 | yes |

Figure readings behind Major findings (Fig. 2(c) shoulders; Fig. 3(d) shoulder and flat step) were looked at again and agree.

## 3. Quotations

All 32 claim texts were matched against the paper text: 29 exact, E-02 and E-05 as words only, G-01 not matched because of a hyphenated line break ("fault-/tolerant"). All three were checked by hand and are verbatim.

## 4. Consistency

`claims.json` was built from the registry and blocks with no problems. The synthesis table was updated for B-01, D-04 and G-01.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | The lines are labelled a guide to the eye, and the lower edge does broaden with bias | yes | none | — (p. 15 still extracts g from them) |
| D-02 | The 5-8 meV spacing is a zero-field estimate that a field can raise | no | answered: caveat added; verdict rests on D-01 | — |
| D-03 | The value is called effective and may include orbital terms (p. 15) | yes | none | — |
| E-01 | The text says surface and bulk are not separated (pp. 4, 15) and the abstract says "may" | yes: the title does not carry the hedge | none | — |
| B-04 | p. 9 says the field adds magnetic confinement | partly | answered in I-2: mentioned, not tested | — |
| G-01 | "prospective" and "promising" make it an outlook | no | verdict lowered to Partially Supported; severity Critical to Major | Abstract, last sentence, and Conclusion: an outlook for a gate-tunable platform, which Figs. 2(a), 3 and 4 support; only the fault-tolerance part lacks support |
| A-08 | p. 9 calls the transport quasi-ballistic | yes: abstract and conclusion say ballistic | none | — |
| B-01 | Ref [38] attributes its plateaus to quantum Hall states or leaves them open, not to 1D subbands; abstract and conclusion claim no priority | partly | severity kept (the same Device C plateau was already published and is not identified); confidence High to Medium | — |
| B-02 | Colour map and 8-9 T cuts show shoulders near 2e2/h | yes | none | — |
| C-01 | The caption already says "Weak conductance plateaus" | yes: abstract and conclusion drop the qualifier | none | — |
| C-03 | SEM supports the stated width | yes | none | — |
| C-05 | A step of 1e2/h means a non-degenerate channel | yes | none | — |
| E-05 | Surface origin is hedged | yes; the unresolved-spin explanation still conflicts with the paper's scales | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Feng et al. described as only quoting g ≈ 40 from the literature; they extract it from their own data | statement, quotation and D-04 reasoning rewritten; C-004 marked corrected | group_D, ref_24, synthesis, citations | D-04 | no; confidence High to Medium |
| 2 | Munyan quotation did not mention plateaus; plateaus not identified as quantum Hall | new quotation; wording fixed | group_B, ref_outside-2, synthesis, citations | B-01 | no |
| 3 | Ribbon plateau of ref [38] described as attributed to quantum Hall edge states | source calls its cause unclear | ref_38 | B-01, B-04 | no |
| 4 | Ref [38] contact resistance given "per contact" | source does not say per contact | group_C | C-02 | no |
| 5 | Ref [26] result called "ballistic" | source says quasi-ballistic | group_A | A-08 | no |
| 6 | No caveat on the zero-field spacing used against 20 meV | added | group_D, synthesis | D-02 | no |
| 7 | G-01 judged as if no narrower form stood, while the synthesis said one did | Partially Supported, Major; moved to 3.2 | group_G, synthesis | G-01 | yes |

Final sweep: after corrections, a search of every phase file found no remaining use of a source statement marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (van Weperen et al.), named as the benchmark for checklist item P-7. No verdict rests on it.
