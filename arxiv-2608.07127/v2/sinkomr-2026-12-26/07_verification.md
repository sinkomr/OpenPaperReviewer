# Verification log

Done in a fresh context: yes
Web access: yes (the record lookup ran online; source contents were checked against the copies fetched earlier in this run)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-015 | Swenson 1983 | metadata | could not open | none | stays unverified; C-03 uses the paper's own αSi term as archived |
| C-016 | Barron and White 1999 | metadata | could not open | none | stays unverified; C-04 reference values marked unchecked |
| C-017 | Gross and Marx 2022 | metadata | could not open | none | as above; the DOI resolves to the book's preface chapter |

Valid: C-001 to C-014 (14 sources). The supporting quotation of each of C-001 to C-013 was matched mechanically in the copy read. C-014 is not in Crossref (the lookup returned "not found"); the archive's files were read directly.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 | intercept −0.423 MHz, σ 0.560 | same | least-squares line, σ = 4ρ·slope² | yes |
| B-01 | through origin 0.457 | 0.457 | slope = Σxf/Σx² | yes |
| B-01 | full model 0.55 (offset −0.40 MHz), 0.452 without | 0.550, −0.404, 0.452 | own Gauss-Newton fit | yes |
| B-01 | per length 0.506 to 0.341 | same | 4ρ(f1·l)² | yes |
| B-01, I-1 | Δ ≈ 1.2 µm at 20, 31 µm at 90 | 1.04 µm (Fig. 2b value), 31.1 µm; 25 µm from 0.341 | l·(√(0.56/σ) − 1) | yes, within data set used (0.498 gives 1.2 µm) |
| B-04 | rise 0.23-0.26 GPa, 51-85 % | 0.226-0.263; 1.51-1.85 | Fig. S2b, 13 K against 293 K | yes |
| B-05 | 81 % | 0.808 | (0.7655 − 0.5602)/(0.8144 − 0.5602) | yes |
| C-03 | α 9.6 to 12.0 ×10⁻⁶/K | 9.59 to 11.95 | 1.72×10⁻⁶ − Δσ/(181 GPa × (220 − 293 K)) | yes |
| C-01 | 188 ± 18; per string 187.5 ± 4.0 | 187.9 ± 17.8; 187.5 ± 3.7 (4.0 with n − 1) | Δ ≥ 5 averages | yes |
| D-03 | Q·D 1023 to 308; χ² 3.9, 3.1; factor 5.1 | same | Eq. (5), D = π²λ² + 2λ | yes; other temperatures (1.0 to 2.6) were not stated and are now added |
| D-05 | 377 to 857; 401→494 weighted | same | one-parameter fits | yes; 140 K without 20 µm: 848, χ² 0.3 (added) |
| D-07 | 17-30 % | 18-30 % | archived ratios | yes (17 % is 555/474) |
| A-02 | fringe minima up to an order of magnitude off | ratio 12 at 2.14° | data/simulation | yes |
| E-02 | 1.6 to 2.1 | 1.63 to 2.14 | 0.57/0.35, 0.75/0.35 | yes |

## 3. Quotations

`build_claims.py --paper` compared all 39 claim texts: 27 exact, 8 matched as words only, 4 not found (B-08, C-02, D-02, E-05). The four, and the numbers in the eight, were checked by hand against the text extractions and are as printed. Quotations attributed to C-001 to C-013 are present in the copies read.

## 4. Consistency

`claims.json` was built from the registry and blocks after the corrections; no problem reported. The synthesis appendix was updated to the same values.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 (Major) | p. 3 says the fit ignores length dependence and gives an average | in B-02 | defence written into the block; severity kept: the conclusion drops the caveat | — |
| B-02 (Major) | "average" means an effective value | yes | none | — |
| B-04 (Major) | "up to" refers to short strings; single-mode values read low; effective lengths may exceed nominal | partly | added: the 13 K / 293 K ratio is independent of length, so 45 % is not recovered | — |
| B-07 (was Major) | S2 calls the values rough estimates; 70 µm single mode is 4 % low | no | verdict Contradicted → Unsupported; severity Major → Minor | S2, "rough estimates that likely underestimate": direction borne out at 70 µm. The stress conclusions are judged in B-01 and B-04 on values that do not depend on this sentence |
| C-03 (Major) | per-length values lie within 0.6 to 1.4 error bars of 14 | partly (stated as within one bar, which is wrong for 70 µm) | statement corrected; severity kept: the value is given without uncertainty in abstract and conclusion | — |
| D-03 (was Major) | most temperatures fit within the spreads; other losses make Qintr a lower bound | no | verdict Contradicted → Partially Supported; severity Major → Minor | p. 4 below Eq. (5), lower bound; Fig. 4b at 13, 80, 220 K. The temperature trend and the 140 K maximum survive |
| D-05 (was Major) | at 140 K five lengths agree; the paper states lower bound and the σ(l) value | no | verdict Partially Supported → Supported; severity removed | p. 4 below Eq. (5) and p. 5 (17 to 30 % higher with σ(l)). "Up to 0.86×10³" holds as a lower estimate; no comparison in Table I changes |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-03 judged on 293 K (and 140 K) without saying that other temperatures fit | narrower statement given | group_D, synthesis, methods | D-03 | yes |
| 2 | D-05 spread 0.7-1.3 ×10³ at 140 K rested on one 20 µm point | re-judged | group_D, synthesis | D-05 | yes |
| 3 | B-07 "no step, within 5 %" overstated the contradiction; the single-mode values are low at 70 µm | restated and re-judged | group_B, synthesis | B-07 | yes |
| 4 | Fig. S2b 70/90 µm values described as differing by bending; they use other frequencies | corrected | group_B | B-01 | no |
| 5 | C-03 "difference within one quoted error bar" | 0.6 to 1.4 bars | group_C | C-03 | no |
| 6 | Ref. 54 film said to be deposited on SiO2 only | SiO2 and amorphous Si | group_A, ref_54 | A-04 | no |
| 7 | "fivefold" Q difference between Ref. 54 gap sizes | threefold to eightfold | group_E | E-01 | no |
| 8 | E-02 fails only through B-04 but did not list it | Blocked by B-04 added | group_E | E-02 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-015 (αSi values behind Eq. (4), as used by the paper), C-016 and C-017 (reference α values in C-04).
