# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Eiles, Martinis, Devoret, PRL 70, 1862 (1993) | abstract | error | unsupported | The abstract shows periodicity changing with bias relative to twice the gap, not a statement about blockade thresholds. B-03 wording narrowed; status corrected |
| C-012 | Schmitt et al., SuST 36, 024002 (2023) | abstract | could not open | — | stays unverified; no verdict rests on it |
| C-013 | Schüffelgen et al., Nat. Nanotechnol. 14, 825 (2019) | metadata | could not open | — | stays unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-010, C-011 (10 sources). Checked in this phase: C-001 (files re-read), C-002 (re-fetched; prints 0.1 T, states no bias for Fig. 4e,f), C-003, C-004, C-006, C-008 and C-011 (quotation or title matched in the saved text), C-005 (abstract re-read from OpenAlex). Records were not looked up again where Phase 1 or 4 had already matched them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02 mean spacings | 0.1657/0.1655, 0.1764/0.1764 V | same | notebook thresholds on VG_003, VG_001 | yes |
| D-02 standard errors | 0.008, 0.006 V | 0.0084, 0.0060 | sqrt(s_e²/n_e + s_o²/n_o) | yes |
| D-02 periods | 0.305 V map; 0.176, 0.180 V sweeps | same; 0.6 T map 0.34-0.35 V | zero-bias cuts, peak finding | yes; "factor 1.7, not 2" was misleading, see below |
| D-02 short spacings | three below 0.1 V; residual -0.4 mV | nine; about +2 mV at the notebook threshold | injected 40 mV alternation with label swaps | no, corrected |
| D-02 local test | r = 0.35, 0.46; 0.016 V | 0.37, 0.47; 0.014-0.016 V | notebook peaks, spacings over 0.1 V | nearly, corrected |
| D-02 DC bias (new) | — | DC current 59-73 and 59-213 pA; slopes 19, 24 µV; zero-bias sweep 3 µV | linear fit of I_DC against differential g | new |
| B-03 apex | 78-107 µV (0 T), 44-63 µV (0.6 T) | same | linear fit of blockade width against bias | yes |
| B-03 normal state | "e/C_Σ about 70 µeV" | e²/C_Σ about 45-70 µeV | eV_apex = e²/C_Σ | unit and range corrected |
| B-04 | e/C_Σ = α ΔV_G = 120 | 120 µV; 26 % above 95 | 4e-4 × 0.30 V | yes; wording corrected |
| B-05 | 0.86, 0.84, 0.22 fF | same | ε0·9.7·A/d; e/(2E_C) | yes |
| B-06 | 0.53 aF | 0.53 aF | e/0.30 V | yes |
| C-01 | 0.06 → 0.72; 0.08 → 0.27 | same | max g(0) / mean g(>170 µV) | yes |

## 3. Quotations

All 27 claim texts were matched mechanically: 25 exact. A-06 and B-01 were not matched because of subscripts and line breaks; both were checked by hand against the text and are verbatim.

## 4. Consistency

No differences between scrutiny blocks, synthesis table and `claims.json` after the corrections; `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 (Major) | "Scalable" states what a lithographic, post-processing-free process permits; several devices per chip follow | no | verdict Supported | Sec. II p. 3, "enables fabrication of many devices on the same chip"; Fig. 2; two geometries on one chip (Fig. S4). The claim asserts no yield, so the missing count is a note |
| A-03 (Major) | In situ growth and the hard gap of the sister ribbon show a clean interface | partly | severity lowered to Minor | Sec. II p. 3 (no air exposure) and SI Fig. S4: the conclusion survives in the sense of uncontaminated and proximitizing; only a caveat on microscopy is needed |
| A-04 (Major) | The ribbon from the same chip also works | yes | none: a different geometry, no resistances | — |
| B-03 (Major) | 95 µeV is e²/C_Σ read from the zero-field diamonds, a common convention | partly | verdict Partially Supported, severity Minor | Sec. III p. 4, "From the diamond size"; abstract and Sec. IV use no value of E_C, and the p. 4 comparison with simulation points the same way for a smaller value |
| C-03 (Major) | "Clear" means evident, not hard; the paper calls the gap soft | partly | verdict Supported | Sec. III p. 5, "presence of a soft gap in the proximitized island"; Fig. 4a-c. The suppression is large and field-sensitive, and no conclusion needs a hard gap |
| D-02 (Major) | (a) The short period is finite-bias peak splitting; (b) same island after a change of gate coupling; the null then holds | no for (a), partly for (b) | (a) answered with evidence (map cuts at finite bias, valley depths, spacing correlation); (b) Major kept, confidence High → Medium | — |

Finite bias: the sweeps do carry a DC offset, which the review had raised only as unresolved (Phase 5). It does not by itself reproduce the 0.17 V period in the maps. The paper offers no statement on 1e/2e, doublets or bias that accounts for it.

Out-of-plane axis: confirmed. The Fig. S3 files step B_y from 10 to 30 mT, and the in-plane files step B_z. VG_001 has B_y = 0.2 T in every row.

Headline flags: A-02 and C-03 are flagged headline (abstract; conclusion); both flags were kept.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | DC bias of the parity sweeps left unresolved | Added evidence for a +20 to +30 µV offset and tested splitting | group_D, 05, 06 | D-02 | no; confidence Medium |
| 2 | "1.7, not 2, so not a parity effect" rested on the zero-field period only | Argument now uses the normal-state 0.34 V period | group_D, 06 | D-02 | no |
| 3 | Count of short spacings and local-test values | Recomputed at the notebook threshold | group_D | D-02 | no |
| 4 | A-02 rating | Supported | group_A, 05, 06 | A-02 | yes |
| 5 | A-03 severity | Minor | group_A, 06 | A-03 | no |
| 6 | B-03 rating, units, normal-state range | Partially Supported, Minor | group_B, 06 | B-03, B-04 | yes |
| 7 | C-03 rating | Supported, with wording note | group_C, 06 | C-03 | yes |
| 8 | C-005 attributed more than its abstract says | Statement narrowed | citations, group_B, 06 | B-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its earlier sense.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (Pt barrier reference [32]) and C-013 (stencil reference [31]); they are reported in the references section and no verdict or severity rests on them.
