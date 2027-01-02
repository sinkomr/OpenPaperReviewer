# Verification log

Done in a fresh context: yes
Web access: yes (record lookups; source texts downloaded earlier in the run were re-read)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Wu et al. 2018 | metadata | could not open | — | stays unverified; E-04 does not rest on it |

Valid: C-001 to C-010 (10 sources). Records: `verify_citations.py` gave 10 matches and 1 entry without a DOI or arXiv id (C-008). C-009 first showed a year mismatch because the arXiv id (2017) was given with the journal year (2018); the identifier is now the journal DOI. Quotations of C-001, C-002, C-003, C-005, C-006, C-007, C-009 and C-010 were found in the downloaded texts. C-004 and C-008 rest on the quotation recorded earlier in the run.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01 ξ, x = 0.2/0.4/0.6/1.8 | 27.7, 25.9, 23.6, 27.2 nm | same | [Φ0/(2π HC2)]^½ | yes |
| C-01 λ | 171, 379, 447, 509 nm | 171.0, 379.2, 447.2, 508.6 nm | HC1 relation solved by iteration | yes |
| C-06 solution with ξ0/le = ξGL/le | n 3.6, 1.4, 0.40, 2.8 ×10²⁸ | 3.60, 1.41, 0.40, 2.75 | Eqs. 13–15, ρ0 from Fig. 3a | yes |
| C-06 Eq. 16 at tabulated n | 170, 570, 30, 13000 | 167, 567, 30, 13100 | r/(1+r)^½ = (2√3/π) ξ/le | yes |
| C-06 no solution with Eq. 16 | no n in 10²⁴–10³¹ | λ(n) ≥ 624, 1890, 996, 5779 nm, falling monotonically, above the measured λ | same equations, n scanned | yes; restated as a floor |
| B-07 inset slope | 2.5×10⁻³ emu/g/mT, ratio 25 | 2.2×10⁻³, ratio 29 | dashed line read at 300 dpi; 0.063/0.0022 | no, corrected |
| B-09 HC2(0), x = 1.8 | 0.28 T | 0.28 T | curve end at 300 dpi; point 0.119 T / 0.432 = 0.276 T | yes |
| B-05 SVF | 128, 99, 81, 81 % | 128, 99, 81, 81 % | 4πMρ/(10 Oe) | yes |
| C-08 Tc/TF | 0.00022, 0.00035, 0.00129 | same | 3.37/15484, 2.73/7811, 2.88/2232 | yes |
| C-04 HC(0), x = 0.2 | 50.8 mT | 50.8 mT | (10.92 × 429 / ln 6.15)^½ | yes |

## 3. Quotations

All 39 claim texts were matched against the paper's text: 36 exactly. Checked by hand: A-03 and E-04 differ only by line-break hyphenation and are verbatim. D-02 was not verbatim ("the specific heat" for "The jump in normalized specific heat") and was corrected; the mechanical match still misses it because of the typeset fraction, and it was checked against the page image.

## 4. Consistency

`claims.json` was built from the registry and blocks. The synthesis table was updated for C-01 and C-06.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | A unit slip: κ, the type-II conclusion and the comparison with Bi2Pd do not change | partly | severity lowered, Major to Minor | Eqs. 6–8 and the κ row of Table I (pp. 5–6): κ is a ratio, the correct lengths follow from the paper's own HC1 and HC2, and neither the abstract nor the conclusion (p. 8) uses their absolute values |
| C-06 | Eq. 16 is a misprint and ξ0 was taken as ξGL; no headline uses n | yes | verdict Unsupported to Contradicted; Major kept, because n, le, TF, Tc/TF and the Uemura analysis cannot be restored by a wording change | — |
| B-07 | The inset axis factor is a typo; HC1 is read from the departure field | yes | none (Major kept): the values and the trend to the layered x = 1.8 sample still lack a demagnetization correction | — |
| D-03 | The text claims only no observable deviation from s-wave (p. 7) | yes | none: the abstract says isotropic | — |
| E-03 | "Underlying superconducting state" means Tc and pairing | yes | none | — |
| E-05 | p. 4 says why only four compositions were studied | yes | none: the abstract keeps "across the doped range" | — |
| A-04 | Fig. 2c shows patterns for all nine compositions | yes | none: no parameters are given for x = 0.8–1.6 | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-06 verdict did not fit the rubric: the paper's own numbers are inconsistent with the statement | Contradicted | group_C, synthesis, claims.json | C-06 | yes |
| 2 | C-06 "no n between 10²⁴ and 10³¹" was narrower and less clear than the result; inputs (λ) and the ρ0 dependence not stated; Eq. 13 misprint missed | rewritten | group_C, synthesis, 05_methods | C-06 | — |
| 3 | C-01 severity | Minor; moved to the minor points of the synthesis, other Major findings renumbered; summary and order of next steps adjusted | group_C, synthesis, claims.json | C-01 | severity only |
| 4 | Inset slope and ratio | −2.2×10⁻³, nearly 30 times, 3.5 %; data range 0.53–0.66 Tc; sample-shape point added | group_B, 05_methods, 00_extraction, synthesis | B-07 | no |
| 5 | C-10 did not mention that its trends inherit the B-07 caveat | sentence added | group_C | C-10 | no |
| 6 | D-02 claim not verbatim | corrected | registry, group_D, claims.json | D-02 | no |
| 7 | C-009 identifier | journal DOI | citations.json | — | no |

Final sweep: after corrections, no source is marked as an error, and no phase file keeps the old inset ratio.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (Wu et al.), reference [25] of the paper: the review only says it could not be read (E-04, synthesis section 6).
