# Verification log

Done in a fresh context: yes
Web access: yes (some publisher and repository hosts are refused by the network settings)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-016 | Correction to Kim et al. (ref 22) | metadata | could not open (record only; content not read) | — | keep as unverified; removed the statement that it affects no claim |

Valid: C-001 to C-015 (15 sources). `verify_citations.py`: 16 of 16 records match. Abstracts for C-002 to C-005, C-008, C-009, C-011, C-013 to C-015 were re-fetched from api.openalex.org; quotations for C-001, C-006, C-007, C-012 were matched in the local arXiv texts. C-013 and C-014 moved from unverified to confirmed after their abstracts were read.

Recalled citations removed: "(McCumber; Stewart; not opened)" in B-02, and the sentence describing the paper's ref. 23, unopened, in A-02.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 | β = 23 | 23.1 | (2e/ħ = 3.04e15) × 1.12e-3 A × (5.21 Ω)² × 0.25e-12 F | yes |
| B-07 | πΔ/e = 3.5 to 4.1 mV | 3.46 to 4.08 mV | π × (1.1 to 1.3) mV | yes |
| B-07 | 1.4 to 1.8 times | 1.44 to 1.83 | 5.9/4.1; 6.4/3.5 | yes |
| B-07 | Δ of 1.9 to 2.0 meV needed | 1.88 to 2.04 | (5.9 to 6.4)/π | yes |
| C-03 | first zero 0.84 T and 25 mT | 0.84 T; 25 mT | 2.07e-15 Wb/(4.1 µm × 0.6 nm or 20 nm) | yes |
| C-03 | 3.6 Φ0 at 3 T, at most 9% | 3.6; 8.8% | 3/0.84; 1/(π × 3.6) | yes |
| C-02, C-12 | B slope 2.5%/T, 0.2% at 0.07 T | 2.5; 0.17% | (8.4 + 6.5)/6; × 0.07 | yes |
| D-02 | D 19%, A to C 54 to 73% | 0.19; 0.73, 0.54, 0.73 | 4.4/22.7; 0.85/1.17, 0.51/0.94, 0.83/1.14 | yes |
| E-02 | 4.6, 3.3, 2.6 mV | 4.60, 3.25, 2.64 | 6.5 × \|cos 3θ\| at 45°, 40°, 22° | yes |
| B-06 | A: 6.1 mV | 6.10 | 1.17 mA × 5.21 Ω | yes |
| B-09 | EJ/kBT = 1.3e4 | 1.34e4 | 3.69e-19 J / 2.76e-23 J | yes |

Figure values re-read on the images (Figs. 1c, 1d, 2e, 3e, 5, 6c, 6f) agree with the review. Fig. 1d also shows Ic+ ≈ 24.5 and |Ic−| ≈ 21 µA for D at 2 K, which the draft had not noted (added to C-09 and I-1).

## 3. Quotations

All 46 claim texts were matched against `plain.txt` by `build_claims.py`: 39 exact, 5 as words only (B-05, C-10, C-12, D-03, F-02; symbols and numbers), 2 not found (B-09, E-05). Both were read by hand: the words are in §3.1 p. 7 and the Abstract, split by hyphenation or a page break.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The synthesis table was updated for B-07, C-09 and C-11. No other difference found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-07 (Critical) | §3.6 puts R in the near-30° regime, so R against D isolates the bakeout; five other angles give η ≈ 0 | no | answered with evidence: one device each, R's angle unreported, D's disorder unmeasured; stays Critical | — |
| B-07 | "often associated" is hedged | partly | verdict and severity kept; hedging cannot cover values above the ballistic limit; confidence High to Medium (outside source read as abstract) | — |
| B-06, E-01, E-04, C-03 | ~1 mA currents are usual for NbSe2 twist junctions, and Farrar et al. showed theirs were junction-limited | yes, I-2 | none: that check was on other devices | — |
| E-02 | the curve is a guide to the eye | yes | none | — |
| C-02 | the paper says B and C rise to below 8% | no | answered: the conclusions say η stays near zero and call D's 11% enhanced | — |
| C-11 | the paper says A's η is finite but extremely small | no | verdict Contradicted to Partially Supported; severity Major to Minor | §3.3 p. 9: A "exhibits a finite but extremely small η"; the conclusion of negligibly small η survives a 1% signal |
| C-09 | D has error bars smaller than its scatter | no | answered: their meaning is unstated, and Figs. 5b and 6f differ in sign; field direction not stated (noted); confidence High to Medium | — |
| C-05, D-03 | the wording is "likely"; all four Ic(T) are monotonic | yes | none | — |
| C-12, E-05, E-06 | the claims are about 0.07 T | yes | none: the conclusions are stated without that limit | — |
| F-01, F-02 | 25% is "approaching 30%" | partly | wording softened; grade rests on one unmatched device | — |
| F-06, F-08 | only weak junctions show large low-field η; the framework is a caution | yes | none | — |
| A-02 | the analysis is in the Supporting Information | yes, I-4 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-11 ignored the paper's own caveat | Contradicted/Major to Partially Supported/Minor; moved out of I-3 to §4 | group_C, synthesis, claims.json | C-11 | yes |
| 2 | R's placement in the near-30° regime (§3.6) was missed | added, with answer | group_F, synthesis | F-01, F-07 | no |
| 3 | D's noise explanation was stated too firmly; error bars and Fig. 1d asymmetry omitted | reworded; C-09 confidence Medium | group_C, group_F, synthesis, claims.json | C-09, F-07 | no |
| 4 | B-07 confidence High with an abstract-only source | Medium | group_B, synthesis, claims.json | B-07 | no |
| 5 | C-02 did not answer the paper's caveat | reply added | group_C, synthesis | C-02 | no |
| 6 | Recalled or unopened citations in blocks | removed | group_A, group_B | A-02, B-02 | no |
| 7 | Said the ref. 22 correction affects no claim without reading it | says content not read | 01, synthesis | — | no |
| 8 | Source table: C-013, C-014 | confirmed, abstract | synthesis, citations.json | — | no |

Final sweep: no source was found in error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-016 (correction to ref. 22), only the statement that Crossref lists a correction. No verdict or severity rests on it.
