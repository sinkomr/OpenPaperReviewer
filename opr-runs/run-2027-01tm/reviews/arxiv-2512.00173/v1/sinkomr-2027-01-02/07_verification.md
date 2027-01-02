# Verification log

Done in a fresh context: yes
Web access: yes

Date of checks: 2027-01-02. Sources were read from the copies downloaded for this run. The record lookup (`verify_citations.py`) returned 12 matches of 12 (three titles differ only in markup). The claim check (`build_claims.py --paper`, paper plus supplement text) found 48 claim texts exactly and 2 as words only.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Andreev et al. 1996 | none | could not open | — | stays unverified; only F-06 (Cannot Evaluate) rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (abstract only, OpenAlex record), C-011, C-012 (11 sources). The `quote` fields held the reviewer's notes, not quotations, for these sources; each now holds a passage from the source, matched against its text (C-009 against the abstract). The notes moved to `note`.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-2: dashed points | 0.42, 1.08, 0.85, -0.10, -0.29, -0.30, -0.49 A/(K m) | same | L0·3 K = 7.33e-8 V²/K, times Δσ/Δx (S/m) times g; e.g. 7.33e-8 × 3.75e4/0.05 × 19.65 = 1.08 | yes |
| C-02: electrons per DOS cell | Δn = 3Δx | 1.2 at x = 40 %, 2.0 at 66 % | rough integral of Fig. S6 from the marked level to 0: 0.23+0.22+0.37+0.36 = 1.19 (3x = 1.20); plus about 0.8 to -0.138 eV (3x = 1.98) | yes |
| D-03, D-05, E-06, I-1 | E_F 0.43 to 0.59 eV, E_Weyl 0.53 to 0.61 eV (n = 3.00-3.03); E_F 0.69 at 3.10 | E_F 0.41-0.43 to 0.59; E_Weyl 0.53 to 0.61; 0.69 | Fig. 4a at 600 dpi, 697.5 px/eV, 2675 px per unit n; slopes 5.3 and 2.7 eV per electron | yes |
| D-03, I-1 | separation 0.33 eV at n = 2.99 | 0.31-0.33 eV | steep part of the curve | yes |
| D-04, E-07 | DOS at E_F about 0.1, peak about 2.2 st./eV near 1.7 eV (n = 3.0) | same | Fig. 5b | yes |
| E-02 | band widths 2.4-4.8 eV | same | 12 × 0.2; 8 × 0.3; 16 × 0.3 | yes |
| E-03 | separation 0.94 and 1.46 1/Å; DFT 0.061 1/Å | same | Fig. 5b,c: kz = ±0.47, ±0.73; 2 × 0.0196 × 2π/c with c about 4 Å | yes |
| E-04 | arccos argument above 5; 2.5 eV at n = 3.0 | 7.3; 2.48 eV | (0.3 - 0.27 + 2.15)/0.3; 0.6 × (1 + 1.88/0.6) | yes |
| E-09, I-4, Topic 5 | widths 0.08 and 0.03 eV, ratio 2-3 | 0.055-0.07 and 0.006-0.011 eV, ratio 5 or more | Fig. 4c-e, 710 px/eV, half maximum between line centres | no, corrected |
| E-08 | maxima at n = 3.000 and 3.013 | same | Fig. 4b | yes |

## 3. Quotations

All 53 claim texts were compared with the paper and supplement. Matched only as words: C-04, D-06 (symbols). Not matched: A-02 ("x-ray" broken across a line), B-06 (split by a page break and Fig. 1), E-07 ("half-filling" broken); all three were read in the text and are verbatim. Quoted strings in the scrutiny files, methods and synthesis were also matched: two paraphrases in the synthesis stood in quotation marks (C-04, F-03) and were replaced by the paper's words.

## 4. Consistency

No difference in verdict, severity or confidence was found between the scrutiny blocks, the synthesis table and `claims.json` for the claims changed or checked; `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 (Critical) | For n = 3.01-3.03 E_F is within 0.05 eV of E_Weyl and both move the same way | yes: the separation still changes fivefold over the window and the DOS there is small | none | — |
| A-01 | One description is a drafting leftover | yes | none | — |
| B-09 | 15 A/(K m) is a correctly cited literature value | partly | severity lowered to Minor | Sec. III p.8 and Fig. 2: the paper's comparisons use its own data, so no conclusion rests on 15 |
| C-01 | The mismatch survives any rescaling or sign | yes: it does, but the evidence shown for it is wrong | none (headline) | — |
| C-02 | n is counted per formula unit | yes: then g must be per formula unit too | none | — |
| C-05 | The claim only says a rigid band cannot explain the data; magnetization visibly changes | partly | severity lowered to Minor | Fig. 2d and Sec. II pp.5-6: the mismatch survives the corrected curve; unseparated scattering is a caveat |
| D-04, E-06, E-07 | E_F is nearly constant at large n | yes: there are no Weyl points there | none | — |
| D-05 | Both energies rise together | yes: at rates differing twofold or more | none | — |
| D-07 | "∼" may include an offset, and Fermi surfing keeps u constant near n0 | yes: the needed offset and its size are not written | none | — |
| D-08 | Band changes are part of the relative motion | yes: the whole σ_xy(E) curve changes | none | — |
| E-01, E-11, E-15 | A toy model with a stated doping-scale mismatch (p.8) | yes: the conclusion still says it "can correctly reproduce" the transport | none | — |
| E-02 | 0.2-0.3 eV means the hopping | yes | none | — |
| E-03 | The match is made at onset | yes | none | — |
| E-08 | The text says "around n ∼ 3.01", and both maxima are within 0.011 of it | no | verdict raised to Supported | Sec. II p.8, Fig. 4b: α_xy is positive where σ_xy falls with n, which the apparent violation needs |
| E-09 | The text states the derivative is narrower | yes: the reason given (temperature) cannot produce the gap | none (headline) | — |
| E-16 | The toy model shows the principle | yes | none | — |
| G-03 | The same sentence says disorder and correlations must also be considered | partly | severity lowered to Minor | Sec. III p.10: the caveat is stated and no later conclusion rests on the illustration |
| G-04 | Offered as an outlook for other materials | yes: it rests on pinning that is not shown | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Peak widths in Fig. 4c-e misread | 0.055-0.07 and about 0.01 eV; ratio about five or more | 03 group_E, 05, 06 | E-09 | no |
| 2 | Headline claim marked down for an offset its wording ("around") covers | Supported, no severity, Medium confidence | 03 group_E, 06 | E-08 | yes |
| 3 | Severity of G-03, C-05, B-09 above the rubric's test | Major to Minor; I-6 moved to minor points | 03 groups B, C, G; 06 | G-03, C-05, B-09 | no |
| 4 | Source quotations were notes | replaced by source passages | citations.json | — | no |
| 5 | Two paraphrases in quotation marks | paper's words | 06 | C-04, F-03 | no |
| 6 | Figure crop carried labels from the next panel; caption unclear | re-cropped from p.7; caption rewritten | figures/fig4a.png, 06 | D-03 | no |
| 7 | Fig. 5 caption remark in the synthesis had no source in the phase files | recorded in the extraction | 00 | — | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (F-06: the Fig. 2d points were not compared with Ref. [10]). C-009 was read as an abstract only (B-03, F-05).
