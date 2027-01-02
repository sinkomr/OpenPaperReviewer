# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error. One could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | de Faria et al., J. Alloys Compd. 1005, 175919 (2024) | metadata | could not open | none | D-06 stays Cannot Evaluate |

Valid: C-001 to C-007, C-009, C-010, C-011 (10 sources). Record lookup (`verify_citations.py`): C-001 to C-010 match; C-011 was added afterwards and its record matched through OpenAlex. Quotations: C-001, C-002, C-003, C-005, C-009, C-010 matched mechanically; C-004 by hand (symbol); C-006 and C-007 against the OpenAlex abstracts; C-011 against the arXiv text. C-011 (the paper's Ref. [53]) had been described in B-07 from its title only, with no table entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03 | n = 0.372 states/eV | 0.3722 | γ / (2π²k²N_A/3e) = 1.7547 / 4.714 | yes |
| C-03 | 0.486 needs γ = 2.29 | 2.291 | 0.486 × 4.714 | yes |
| C-03 | ΘD 183 K (n = 3), 201.9 K (n = 4), 156.2 K | 183.4, 201.9, 156.2 | (12π⁴Rn/5β)^(1/3) | yes |
| C-06 | λ = 0.79, 0.73 | 0.793, 0.733 | inverted McMillan, µ* = 0.13 | yes |
| B-03 | λ 0.58 → 0.56 | 0.582, 0.560 | same, Tc 2.4 and 2.05 K | yes |
| D-04 | jump 2.5 mJ/mol K², 11 %, 0.5 % | 2.51, 11.5 %, 0.46 % | 1.43γ; /(γ + β·4.6²); /550 | yes |
| D-01 | H/81; 0.3 % at 10 Oe, 3 % at 1 Oe; 100 % at 0.03 Oe | H/80.7; 0.32 %, 3.2 %; 0.032 Oe | H/4πρ, ρ = 6.42 g/cm³; M = 4×10⁻⁴ emu/g | yes |
| A-02 | d ratios put first peak at second order | d = 3.31, 2.20, 1.65, 1.32, 1.10 Å | λ/2 sin θ | yes |
| B-02 | x = 0.15 and 0.10 differ by 0.4 K at 90 % | about 4.49 and 4.36 K as read from Fig. 2b | pixel reading of the image | no: corrected |

## 3. Quotations

All 43 claim texts were matched against the paper's text: 35 exact; 6 as words only (A-04, A-05, B-02, C-06, D-06, E-01), whose numbers were checked by hand; 2 not found (C-02, D-04), both verbatim by hand, split by column and page layout.

## 4. Consistency

`build_claims.py` rebuilt `claims.json` from the blocks. The synthesis table was edited with the blocks. No other difference.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | The two Se rows of Table I differ, so Se changes γ and β | no | answered with evidence; Critical kept | — |
| C-03 | A labelling slip; Tc is unaffected | yes, block and I-1 | none | — |
| C-04 | Fig. 5 also shows a decrease | yes: a calculated DOS is not a measured γ | none | — |
| C-05 | Fig. 5 shows N(EF) does not rise with Se | partly | verdict changed to Partially Supported; Major kept | Fig. 5, p. 6: holds for ideal cells only |
| F-07 | The Ref. [15] values are simply quoted | yes: calculated, and 3.2 K was measured on ZrTe1.8 | none | — |
| B-01 | Tc exceeds the 3.2 K of ZrTe1.8 and varies with x | no | answered; confidence lowered to Medium | — |
| B-02 | 4.8 K is called an onset; zero resistance is highest at x = 0.15 | partly | answered with Fig. 2c | — |
| B-04 | The x = 0.30 curve already shows suppression | no | severity lowered, Major to Minor | Fig. 2b: only about 10 % drop at 2.0 K for x = 0.30, so the dome falls and the conclusions stand without the x > 0.3 statement |
| B-07 | Ref. [53] supports a CDW state | no | answered: [53] is on TiSe2; Major kept | — |
| B-08, F-02 | Caption says "Proposed" and marks the data | yes for F-02; added for B-08 | answered; the abstract and p. 2 do not carry the limit | — |
| C-08 | Hedged "likely"; smaller Se should compress | yes; the Summary states it flatly | none | — |
| D-01, D-02 | p. 11 suggests surface-confined superconductivity and notes the weak signal | no | answered with evidence; Major kept | — |
| D-03 | Hedged "suggest" | yes | none | — |
| D-04, D-05 | No anomaly is visible | yes: the plot cannot resolve it | none | — |
| F-03 | "Intrinsic" means no proximity layer; resistance reaches zero | yes: bulk phase not shown | none | — |
| F-04 | The pairing is stated as assumed | no | verdict changed to Partially Supported; severity lowered, Major to Minor | Sec. IV.B.2, p. 11: "assuming a conventional BCS-like Cooper pairing" and s-wave Δ for Fig. 12a; the gap holds within that model |
| F-05 | "may be achieved" is hedged | yes: no invariant is computed | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. [53] used from its title, no citation entry | Opened; C-011 added | group_B, 01, synthesis, citations | B-07 | no |
| 2 | x = 0.10 to 0.15 step at 90 % overstated from legend values | Read values and curve difference restated | group_B, synthesis | B-02 | no |
| 3 | F-06 Contradicted on an abstract that is only silent on MoTe2 | Unsupported | group_F, ref_56, synthesis | F-06 | Contradicted → Unsupported |
| 4 | C-05 ignored what Fig. 5 establishes | Narrower statement given; blocked-by removed | group_C, synthesis | C-05 | Unsupported → Partially Supported |
| 5 | F-04 ignored the stated assumption | Verdict and severity revised | group_F, 05, synthesis | F-04 | Unsupported → Partially Supported; Major → Minor |
| 6 | B-04 rated Major | Minor | group_B, synthesis | B-04 | severity only |
| 7 | Authors' replies missing | Added | group_B, C, D, F, synthesis | B-01, B-02, C-01, D-01, D-02 | B-01 confidence High → Medium |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (Ref. [8]); only D-06, which is Cannot Evaluate, rests on it.
