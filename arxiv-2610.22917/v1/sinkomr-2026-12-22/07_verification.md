# Verification log

Done in a fresh context: yes
Web access: yes (record lookups by the citation script; sources read from the copies opened earlier in this run)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Lei et al. 2024 | metadata | could not open | - | stays unverified; no finding rests on it |
| C-006 | Prozorov and Kogan, arXiv:1712.06037 | full_text | error | misattributed (year and title did not match the arXiv record) | corrected to the arXiv version |

Valid: C-001, C-002, C-004, C-005 (4 sources). The C-001 quotation joined non-contiguous text and was replaced with a contiguous one (also in 04_references/ref_24.md). The C-004 quotation was replaced with a more specific one.

## 2. Numbers

| Where | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-13 | Hc1 = 247 Oe at 101.9 nm; 70.7 nm for 391.83 Oe | 246.7 Oe; 70.7 nm; 60.8 nm for 463 Oe | Eq. 7, ξ = 35.43 nm | yes |
| B-11 | N = 0.102 (Aharoni, from recall), 0.117 (C-006) | 0.1016 (three axes sum to 1.000); 0.1166 | 3.260 × 2.683 × 0.367 mm, H along length | yes |
| B-12 | about 463 Oe | 463 (N = 0.102), 471 (N = 0.117) | 391.83 × 1.062 / (1 - N); assumes the printed formula was applied | yes, conditional |
| D-03, D-09 | θD 84 K; λ 1.22 | 84.1 K, 105.9 K; 1.227, 1.049 | T³ law with N = 3 and 6; Eq. 14 | yes |
| D-02 | 1340 at T² = 97; δ ≈ -0.02 | 1338.5; -0.0204 | polynomial | yes |
| D-10 | low-T -10.6; 2 K -7.8; jump about 20 | -10.62; -7.76; 19.2 (Eq. 9 gap) to 20.0 (BCS scaling) | α-model, α = 2.025 | yes |
| D-10 | entropy integral +2.7, negative area 15; "not conserved" | integral +0.5, negative area 17.5: conserved within digitisation | red curve of Fig. 7 digitised; the α-model itself gives 0 | **no** |
| D-10 | (not examined) | α ≈ 2.2, γ ≈ 7.2 matches the plotted curve (rms 0.2); α = 2.025 with free γ ≈ 8.0 (rms 0.7) | least squares, 0.25-5.65 K | new |
| C-02 | misses by 11 Å at 101.9 nm | 10.5 Å; best ratio 3.84 at 70.7 nm; 4.23 at 101.9 nm (rms 1.2) | Fig. 5a digitised, Eq. 10 | yes |
| C-03 | n ≈ 3.4-4.2 | 3.3 (t ≤ 0.53), 3.9 (≤ 0.40), 1.2 (≤ 0.35), each at or below exponential rms | refit with offset | largely; lowest window added |
| C-05 | ρs(0.5) 0.92 at 101.9 nm; figure needs 63-71 nm; gap 4.6 / 4.2 | 0.93; about 55-70 nm; 4.56 / 4.16; 4.02 at 62 nm | Figs. 5a, 5b, inset; Eqs. 8-9, 12 | range corrected |
| E-03 | l ≈ 40 nm; slope 0.011 T/K, a quarter | 39 nm; 0.012 T/K, 0.28 of 0.042 | free electrons, 11 per f.u.; 4480 ρ0 γv | yes, wording adjusted |
| A-07 | ρ(300 K) from BG term 318 µΩ cm | about 318 | Eq. 2, small-argument limit | yes |
| B-04 | WHH 1700 Oe "below the 1600 Oe at 2.8 K" | 1700 is the T = 0 value; about 1200 Oe near 2.8 K | - | no; wording corrected |

## 3. Quotations

All 47 claim texts were matched by script: 36 exact, 10 as words only (symbols, exponents, hyphenation), 1 not found. A-06 was not verbatim ("single-crystalline" for the paper's "singlecrystalline In2 Bi") and was fixed. C-02 is not found only because the fraction is scrambled in text extraction; it was read on the rendered page 6 and is verbatim. E-04 was narrowed to a substring of the same sentence.

## 4. Consistency

claims.json was rebuilt from the registry and blocks. The synthesis was updated for every change below. 00_extraction.md and 05_methods.md were aligned (headline list; entropy statement).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered? | Action | Passage |
|---|---|---|---|---|
| B-13 | A typo; type-II and the fits are unaffected | partly | stays Critical: the abstract value has no narrower form; added that the fits are reproduced with 62-70 nm | - |
| D-10 | The curve is a single-gap α-model, fits the data and conserves entropy | no; the review said the opposite on entropy | verdict Contradicted to Partially Supported; Critical to Major | Fig. 7: a single-gap curve follows the data from 2 K to Tc, so the narrower statement stands |
| E-03 | "Dirty limit" is a passing qualifier; no result uses it | no | not a headline claim; Critical to Major | Conclusion (Sec. IV) omits it and states type-II, fully gapped s-wave without it; Sec. III B uses GL, not dirty-limit WHH |
| B-14 | Only a comparison remark; the value itself is judged under B-13 | no | Major to Minor | Sec. III C, p.5: no abstract or conclusion statement rests on the comparison |
| B-11, B-12 | The sign is a typo; normalised Hc1 is unaffected | partly | kept Major; B-12 confidence Medium, assumption stated | - |
| C-02, C-05 | The fits used the correct λ; only 101.9 is mistyped | yes now | kept Major: λ(0) used is not stated and the gap depends on it | - |
| C-03, C-04 | Exponential beats T²; flattening shows no nodes | yes | kept Major | - |
| D-02 | The fit is restricted to T > Tc, as stated | no | answered in block; kept Major, since γn is then untested against the normal-state data below Tc | - |
| D-03 | N = 6 is the unit-cell atom count | yes (9R and 80 J/mol K imply a 3-atom mole) | none | - |
| D-08, D-09 | Strong coupling holds either way | yes | kept Major (values change) | - |
| E-01, E-02 | Values differ but all are near or above BCS | yes | kept Major | - |
| E-04 | An independent study finds a single gap in In2Bi (C-002) | no | noted; verdict kept, as no two-gap test is made on these data; claim narrowed to the multiband part | - |

## 6. Corrections made

| # | What was wrong | Correction | Files | Claims | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-10 said the curve does not conserve entropy and no choice fits it | removed; reduced superconducting γ fit reported | group_D, synthesis, 05 | D-10 | Contradicted/Critical/High to Partially Supported/Major/Medium |
| 2 | E-03 rated as headline Critical | reclassified | 02, group_E, synthesis, 00 | E-03 | Unsupported kept; Critical to Major |
| 3 | B-14 over-rated | re-rated | group_B, synthesis | B-14 | severity Major to Minor |
| 4 | B-12 confidence | assumption stated | group_B, synthesis | B-12 | High to Medium |
| 5 | E-04 mixed two parts in one claim | nodes part left to C-04 | 02, group_E | E-04 | no |
| 6 | A-06 quotation | verbatim | 02, group_A | A-06 | no |
| 7 | C-02/C-05 λ(0) inference; C-03 window dependence; C-04 residual term; D-02 fit range; B-04 arithmetic; E-03 wording | rewritten | group_B, C, D, E, synthesis | as listed | no |
| 8 | C-001, C-004 quotations; C-006 record | replaced or corrected | citations.json, ref_24 | - | no |

Final sweep: a search of the phase files found no remaining statement that the Fig. 7 curve violates entropy balance, and no use of the old C-006 year.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 ([29]), the paper's stated agreement of θD and λ = 0.67 with it (D-05 rests on the paper's own Eq. 14). Aharoni's expression was evaluated from recall and agrees in substance with C-006.
