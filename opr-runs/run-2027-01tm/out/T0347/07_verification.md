# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Wang et al. 2023 ([42]) | metadata | could not open | none | kept; D-08 stays Cannot Evaluate (Phase 4 logged the open-copy search) |

Valid: C-001 to C-012 (12 sources). All 13 records match in verify_citations.py. Quotations of C-001, C-003 to C-007 and C-010 were matched against the Phase 4 copies (C-001 by hand, ligatures). C-008 and C-012 were reopened on PubMed Central; C-012 access raised to full_text. C-011 (rests under Major B-04, E-07): open-copy search done now, none found. C-002 and C-009 were not reopened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06 R0, Co2MnGa | 87e-4 | 92e-4 | pixel fit of embedded Fig. 8b, 15-99 kOe: 9.2e-8/(1e3 x 1e-8) | yes, within stated 10%; range now quoted |
| C-06 Rs | 4.4e-2 | 4.2e-2 | 3.4e-6/(1e-8 x 8025) | yes, within 15% |
| C-07 Ge R0, Rs | -0.30e-4, 1.1e-3 | -0.28e-4, 1.1e-3 | pixel fit of inset, 25-98 kOe | yes |
| C-07 checks on Si, Sn R0 | -1.5e-4, +1.0e-4 | -1.42e-4, +0.96e-4 | same fit | yes |
| C-04 | 420, 2.9, 11, 21, 48 | same | Rs/\|R0\| from Table 3 | yes |
| D-06 | 15, 4.5, 3.5 | 15.3, 4.55, 3.5 | 237.1/15.5; 4.50/0.99; 9.1/2.6 | yes |
| D-12 sigma | 470, 50 S/cm | 462, 47 | rho_AH/rho^2 | yes |
| E-03 | 3.48 muB; 0.50 of 0.93 | same | 1.9x9+1.02x7+1.08x3-24; 4.22-3.72 | yes |
| A-03 | 4.40, 4.75, 5.48, 4.89 | same | Table 1 compositions | yes |
| E-02 splines | negative \|R0\|, rho0 | seen in Fig. 10 | figure inspected | yes |

The Co2MnGa (110) shoulder (A-02) was checked on Fig. 1; it is present, with no matching one on (211).

## 3. Quotations

All 45 claim texts were matched by build_claims.py: 39 exact, 3 as words only (B-09, C-06, C-07) and 3 not found (B-04, B-08, D-03). All six were checked by hand against the text: B-04, B-08 and D-03 differ only by line-break hyphenation; B-09, C-06 and C-07 match (the "-" in the C-06 row is the empty A cell, so R0 is +61.8). Other quotations inside scrutiny blocks were not all matched.

## 4. Consistency

claims.json is built from the registry and blocks. No mismatch with the synthesis table was found beyond the two severity changes below, applied to both.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-05, E-06, E-08 | Topology is cited from published work | yes | none | — |
| E-12 | The title says candidates | yes | none | — |
| A-02 | (211) is single, so the sample is one phase | partly | answered in A-02 and I-5; verdict kept | — |
| B-04, E-07 | Gamma pockets are visible | yes; Ge marginal | none | — |
| C-06 | Conclusions do not depend on the exact values | no | severity lowered Major to Minor | Fig. 8b and Secs. 3.3, 3.5.1: hole sign, Ga maximum of \|R0\| and Rs above Si, Ge, Sn all hold with plotted values |
| D-06 | Single-band model is stated; mobility is tabulated; not a conclusion | partly | severity lowered Major to Minor | Sec. 3.3 (single-band model) and Table 3 (mobility); the Conclusions do not repeat the explanation, so a caveat suffices |
| D-12 | The sentence says "may" | yes | none: the Conclusions go on to say "confirming" | — |
| E-01, E-02 | Moments agree; highs and lows group together | yes | none | — |
| E-03, E-04 | Wording is "possible" or "expected" | yes | none: Conclusions state it more firmly | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-06 severity above the rubric test | Minor; second reading added; issue moved to Section 4 | group_C, synthesis | C-06 | no |
| 2 | D-06 severity above the rubric test | Minor; moved to Section 4; issues renumbered I-1 to I-6 | group_D, synthesis | D-06 | no |
| 3 | A-02 did not mention the unsplit (211) line | added | group_A, synthesis | A-02 | no |
| 4 | [46] summary omitted that it supports the DOS statement | reworded | synthesis | D-07 | no |
| 5 | "et al. et al."; C-012 access; C-011 search not logged | fixed | synthesis, citations.json | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 ([42]), which carries D-08 (Cannot Evaluate) only.
