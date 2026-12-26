# Verification log

Done in a fresh context: yes
Web access: yes (publisher hosts such as springeropen are blocked by network policy)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Pal et al. 2021 | abstract | could not open (full text) | — | stays unverified; B-02 stays Cannot Evaluate |
| C-008 | Rola 2017 | abstract | could not open (full text) | — | stays unverified; A-11 stays Cannot Evaluate |
| C-009 | Yue and Gu 2007 | abstract | could not open (full text) | — | added to the table (cited in C-11 without an entry); no verdict rests on it |
| C-019 | Sukhatme et al. 2001 | metadata | could not open | — | stays unverified; A-04 stays Cannot Evaluate |
| C-023 | Varoquaux et al. 1987 | abstract | could not open (full text) | — | stays unverified; A-07 stays Cannot Evaluate |

Valid: C-011, C-012, C-018, C-022, C-025, C-026, C-032, C-033, C-035 (9 sources). C-026 is valid only for what its abstract says.

Record lookup: 13 of 14 matched. C-009 is flagged on first author because the registry record holds the whole name "Shuanglin Yue" as the family name; title, year and venue agree by hand. C-032's record title contains markup; it was compared by hand.

C-035: the copy saved in Phase 4 was a server error message, not the article. The article was opened again here (PMC page and Europe PMC XML): 30 wt% KOH, 85 °C, no etch rate. The B-03 finding stands.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04 inset readings | 520 µm 0.97→0.74; 510 µm about 1.22 at 150–255 min | 0.98→0.75; 1.26, 1.21, 1.22 | inset image, log axis, 1.5 µm/min line as scale | yes |
| B-04 temperature effect | ±22 % | +25 % / −20 % | 0.6 eV/(k × 353² K²) = 0.056 K⁻¹, × 4 K (activation energy assumed) | yes |
| B-06 thickness effect | ±21 µm | 21.2 µm | √2 × 15 | yes |
| B-07, B-08 slope | 1.371 ± 0.13; 1.30; 1.60 | 1.371 ± 0.132; 1.30; 1.60 | least squares on the six plotted points | yes |
| B-09 implied thickness | about 370 µm | 369.9 µm | 523.17/√2 | yes |
| B-10 | 473 min; 5.4 h | 473 min; 5.4 h | integral of the cubic to 395 µm; 395/1.22 | yes |
| B-11 | 19.1 µm | 19.1 µm | 0.02 × 780 / sin 54.74° | yes |
| E-06 areas | 4.71, 3.13, 2.99 µm² | 4.71, 3.13, 2.99 | N π (D/2)² | yes |
| E-06 spread with 38 ± 9 nm | 0.5 to 2 times | 0.9 to 2.5 times the 30 nm value | (29/30)², (47/30)² | no, corrected |
| C-07 cone angle | 14.0°–16.7° | 14.0°–17.0° | atan(ΔD/2 / 50 nm), ΔD 25–30.5 | yes |
| C-09 refit | 27.7, 0.28 ± 0.02 | 27.9, 0.28 ± 0.02 | log fit to nine read points | yes |
| C-10 Gaussian model | σ ≈ 10 nm, rms 1.7 nm, 6 nm at 0.5 s | 10.2 nm, 1.7 nm, 7.8 nm | D² linear in ln t; the 0.5 s value is sensitive to the readings | partly, wording widened to 6–8 nm |
| D-04 | 4.8 µm | 4.83 µm | 69 × 70 × 1 s × 1 nm/s | yes |
| A-01 | about 52 nm | 51.7 nm | 0.3 × (1 mK/2.1768 K)^−0.67 | yes |

## 3. Quotations

All 51 claim texts were matched against the paper's text: 45 exact, 2 matching as words only (A-01, A-02; numbers checked by hand, correct), 4 not found (A-04, B-09, B-14, E-03). The four were checked by hand; each differs only by a line-end hyphen or a page break. No claim text was changed.

## 4. Consistency

`claims.json` was built from the registry and the blocks. After the changes below, the synthesis table and `claims.json` agree for all 51 claims.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | The 520 µm series falls and was followed longest; 510 µm stops at 255 min | yes, Topic 1 | none (narrowed form of a headline claim) | — |
| B-05 | The paper words the mechanism as "consistent with restricted mass transport", and no conclusion rests on it | no | verdict Unsupported → Partially Supported, severity Critical → Major | Sec. III, p.5: the hedged wording; Sec. IV does not use the mechanism, and the 13 h over-etch does not depend on it, so the abstract survives in the hedged form |
| B-06 | The plotted slope differs from the geometric line | yes | none | — |
| B-08 | The sentence before and after it is hedged ("may be associated") | partly; the flat sentence still supports the abstract's "leading to" | none | — |
| B-09 | The line is the ideal geometry, and Sec. IV compares with "ideal geometric scaling"; only the description is wrong | yes | severity lowered Major → Minor | Sec. IV, p.8, first paragraph, and Fig. 2 legend: every conclusion stands once the line is described correctly; the causal claims are rated separately |
| B-13 | Sec. III computes 38 µm of side-wall widening | yes: the offset is constant and cannot give a slope | none | — |
| B-14 | Films of 62 and 64 µm are shown and a high yield is mentioned | yes: one point per size, no counts | none | — |
| C-08 | Taper rises from about 11 nm at 0.5 s to 26 nm at 1 s, which is a shift away from a more cylindrical shape | yes: the hole is already tapered at 0.5 s | none | — |
| E-01 | Figs 3 and 4 show many similar holes | yes: no sizes across holes or chips | none | — |
| E-04 | Sec. III says the pores remain circular and gives 35 nm | yes: no image or measurement | none | — |
| E-06 | Even at 28.5 nm the area exceeds Sato's | yes: by 5 % with no uncertainty | none; comparison figure corrected | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-05 rated as a headline claim that fails in every form, although the paper's own hedged form survives | Partially Supported, Major | group_B.md, 06_synthesis.md | B-05 | yes |
| 2 | B-09 severity: a misdescribed line that no conclusion depends on | Minor | group_B.md, 06_synthesis.md | B-09 | severity only |
| 3 | A-08 judged Contradicted from an abstract alone, and the synthesis said the paper reported "observed" oscillations (the paper says "reported") | Cannot Evaluate; wording fixed | group_A.md, ref_26.md, 06_synthesis.md | A-08 | yes |
| 4 | E-06 called the 38 nm paper "later" (it is earlier) and gave a wrong area range | fixed | group_E.md | E-06 | no |
| 5 | C-10 Gaussian-model value stated too precisely | "6–8 nm" | group_C.md | C-10 | no |
| 6 | Ref. 6 and Ref. 8 listed as not reached; their abstracts are reachable | access updated to abstract, still unverified | group_B.md, ref_6.md, 06_synthesis.md, citations.json | B-02, A-11 | no |
| 7 | Ref. 9 cited without a table entry | C-009 added | citations.json, 06_synthesis.md | C-11 | no |

Final sweep: no source is marked as an error; a search of the phase files found no remaining "Contradicted" reading of Ref. 26 outside this log.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: Ref. 6 (the 1.5 µm/min value, B-02), Ref. 8 (stirring ratios, A-11), Ref. 9 (5:1 aspect ratio, a note in C-11), Ref. 19 (stability requirement, A-04), Ref. 23 (1 nm deflection, A-07). No Contradicted verdict or Critical severity rests on an unverified source.
