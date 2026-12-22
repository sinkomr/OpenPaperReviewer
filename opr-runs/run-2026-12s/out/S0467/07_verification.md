# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): 15 records match, 1 entry has no identifier (C-014), no mismatch. Where the script could not match a title (C-006, C-008, C-009, C-011, C-012) the difference is markup or a title absent from the reference string; first author and year agree. Quotations were matched against the saved abstracts and arXiv texts; C-001 (OSTI record) and C-012 (OpenAlex record) were fetched again for this check.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Hyde et al. 2023 (ref. 23) | abstract | could not open (abstract silent on the point) | — | stays unverified; F-04 stays Cannot Evaluate |
| C-014 | Crystallography Open Database 1533440 | none | could not open (host blocked) | — | stays unverified; not relied on |
| C-015 | Toby 2006 | none (record only) | could not open | — | checklist benchmark only; P-18 is marked unverified judgement |
| C-016 | Makuła et al. 2018 | none (record only) | could not open | — | checklist benchmark only; P-20 is marked unverified judgement |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008, C-009, C-010, C-011, C-012, C-013 (12 sources). No source is marked as an error. C-001 (B-04), C-002 (E-01) and C-003 (F-05, F-07, F-10) were read against the statements resting on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-05, I-1: θ, 147-258 K | -66.6 K | -64.5 to -65 K (paper -65.7) | new pixel digitization of Fig. S3, linear fit of χ⁻¹ | yes |
| F-05, I-1: θ, 100-147 / 147-200 / 200-258 / 147-300 K | -28 / -51 / -80 / -103 K | -28 / -50 / -82 / -100 K | same | yes |
| F-05, I-1: C and μeff, same windows | 1.80, 2.03, 2.28, 2.48; 3.79-4.45 | 1.79, 2.02, 2.28, 2.46; 3.79-4.43 | C = 1/slope, μ = 2.828√C | yes |
| F-06, F-07: paper values | 4.16; 65.7 K | 4.159; 65.75 K | 2.828√2.163; 30.375/0.462 | yes |
| E-05: indirect intercept | 2.99-3.00 eV (four windows) | 2.99-3.01 eV (five windows), R² ≥ 0.996 | new digitization of Fig. S2, 3.05-3.45 eV | yes |
| E-05: direct intercept | 3.28 eV | 3.275 eV; 3.280 eV from Fig. S2 points squared twice | 545.32/166.51 | yes |
| E-05: effect of a baseline | "the reading would change" if a baseline were subtracted | indirect 3.00 → 2.94-2.98, direct 3.28 → 3.27 eV for trial baselines R/1.1 to R/1.3 | R = 1+α−√((1+α)²−1), α = y²/hν, refit | the result is robust; note added to E-05 |
| E-05: |1-R| argument | zero only where R = 1 | (αhν)^0.5 = abs(1−R)·√(hν/2R) | from Eq. 1 | yes |
| E-04 | 3.243, 3.263, 3.291 eV | 3.246, 3.273, 3.288 eV | Fig. S2 points | yes |
| C-02: 29.9° height | about 12% of the strongest | about 13% | peak heights in Fig. S1b | yes |
| C-02: model reflections near 29.9° | only a weak 30.14° | cell allows 29.74, 29.81, 29.96, 30.12° (Cu Kα1); the simulation gives the first three no visible intensity | d-spacings from Table 1 cell | yes; wording added |
| C-01: positions | +0.11 to +0.14° | (110) 9.94, (200) 11.49, (040) 32.84, (600) 34.97° | same | yes |
| B-01 | 886.5 Å³; 8.061 | 886.50 Å³; 8.062 Mg/m³ | a·b·c·sin β; ZM/(V N_A) | yes |
| F-12, E-01, D-02 | factor 2; 12100 cm⁻¹; 1.94 | 2.04-2.06; 12098; 1.94 | Fig. 6a against Fig. S3; 1.5 eV; 66/34 | yes |

## 3. Quotations

All 42 claim texts were matched by `build_claims.py`: 35 exact, 4 as words only (B-01, B-03, C-02, E-04: italic symbols, page numbers), 3 not found (E-03, F-10, G-05). The three were checked by hand in the layout text and are verbatim; a footnote or a line-end hyphen breaks the match. One quotation was truncated in a way that mattered: F-05 omitted the closing words "within this temperature range". Restored in the registry and the block.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. Synthesis Appendix A was updated for C-02, E-05 and F-06; the validator result is the final check.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-05 | The claim is limited to neighbouring intervals "within this temperature range", and Table S1 shows that | no (the qualifier was missing) | answered with evidence: the two halves of 147-258 K give θ ≈ -50 and -80 K | — |
| F-06 | The window is stated, the value is "≈", and the only conclusion drawn (below free ion) holds in every window | partly | verdict Partially Supported → Supported; severity Major → none; confidence High → Medium | p. 23 (147.3-257.9 K window) and p. 24; sub-windows give 4.02-4.27 μB, all windows stay below 4.54, so the number and the comparison stand |
| F-07 | θ is called apparent, the window is stated and crystal fields are mentioned | yes, extended | none: the caveats concern what θ means, not that the number moves by about 30 K inside its own window; abstract and conclusions give it without window or uncertainty | — |
| F-10 | The body and abstract say only "possible" | yes | none: the conclusion ignores the caveat | — |
| E-05 | The paper says 3.28 eV is assumption-dependent and not evidence of a direct gap | no | severity Major → Minor (verdict unchanged) | p. 22 ("rather than as definitive evidence of a direct fundamental bandgap"), abstract and p. 25 keep the assumption; every conclusion stands as written, and the ≈3.0 eV alternative is a caveat to add |
| C-02 | The claim says "major"; the paper says "apparent phase purity" and claims no purity in the conclusions | partly | severity Major → Minor (verdict unchanged) | p. 15 ("apparent phase purity"), SI p. 31 (29.9° "enhancement" relative to the colorless fraction), Table 1 and p. 25: phase identity rests on single-crystal diffraction and no conclusion rests on purity |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-05 quotation dropped "within this temperature range" | restored; reasoning now addresses the range | 02, group_F, claims.json, 06 | F-05 | no |
| 2 | F-06 rated Major for a caveat that leaves the conclusions standing | re-rated (defence pass) | group_F, claims.json, 06 | F-06 | yes: Partially Supported → Supported |
| 3 | E-05 rated Major although the paper states the assumption | Minor; synthesis item I-3 moved to Section 4; baseline test added | group_E, claims.json, 06 | E-05 | severity only |
| 4 | C-02 rated Major | Minor; synthesis item I-4 moved to Section 4; note on reflections the cell allows | group_C, claims.json, 06 | C-02 | severity only |
| 5 | B-05 evidence said Fig. 1a shows Mo orange and Yb grey; panel (a) draws Yb blue | corrected | group_B, claims.json | B-05 | no |
| 6 | Synthesis summary, Sections 2, 8 and 9 followed the old ratings | rewritten to match | 06 | F-06, E-05, C-02 | — |

Final sweep: no source is marked as an error, so no phase file uses one.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (ref. 23), the statement in F-04 that it could not be judged; C-014, a remark in B-02 that is not relied on; C-015 and C-016, the checklist benchmarks P-18 and P-20, marked as unverified judgement. No Critical or Major finding and no Contradicted verdict rests on an unverified source.
