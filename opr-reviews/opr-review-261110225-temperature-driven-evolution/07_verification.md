# Verification log

Done in a fresh context: no (no sub-agent tool was available in this session, so the whole method, including this phase, was run in one agent, as SKILL.md allows; the check is therefore not independent of the reasoning behind the review)
Web access: yes

Run notes: not a resumed run (the output folder did not exist at the start). Sub-agents used: none.

## 1. Sources

All 18 citation records were re-checked with `scripts/verify_citations.py` on `citations.json`: 18 matches, no corrections or retractions reported. Every source with status confirmed was opened in this run (C-001 to C-006 full text via arXiv; C-007, C-008 abstract via OpenAlex) and its quotation was compared with the text read.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 to C-018 | refs. 6, 26, 27, 28, 31, 39, 32-35 of the paper | metadata | could not open (not opened beyond record) | none | kept as unverified; no verdict rests on them (B-02 rests on C-001, C-006; C-06 on C-002, C-003; F-04 on C-002, C-004, C-005) |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources).

Notes on use: C-004 (paper's ref. 16) is valid for what the review uses it for, and is recorded in `04_references/ref_16.md` as "Does not support" for the paper's own use of it. C-007 (paper's ref. 30) was read at abstract level; it is used only for its stated inhomogeneity finding, and its use by the paper for a damping comparison was not judged.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, C-03 | f ≈ 16.6 GHz at Hr = 3.4 kOe | 16.63 GHz | 2.45 × 1.3996 GHz/kOe × √(3.4 × (3.4 + 3.515)) = 3.429 × 4.849 | yes |
| C-04 | α ≈ 0.137 from Fig. 2(d) slope | 0.137 | 0.080 kOe/GHz × 2.45 × 1.3996 GHz/kOe ÷ 2 | yes |
| D-03, D-05 | g²·4πMeff ≈ 21, 28, 35, 38, 57 kOe (300-200 K) | 21.0, 28.1, 34.6, 37.9, 57.0 | 2.45²×3.5; 2.20²×5.8; 1.95²×9.1; 1.89²×10.6; 1.80²×17.6 | yes |
| D-03, synthesis 3.2.1 | product rises ≈ 2.7× from 300 to 200 K | 2.71 | 57.0 / 21.0 | yes |
| D-05 | 4πMeff(200 K) ≈ 9.5-12 kOe with g = 2.45-2.2 | 9.50, 11.78 | 57.0 / 2.45², 57.0 / 2.20² | yes |
| D-06 | KU(200 K) ≈ −2.5×10⁶ erg/cm³ | −2.48×10⁶ | Ms = 4900/4π = 389.9 emu/cm³; (389.9/2)(4900 − 17600) | yes |
| D-06 | KU ≈ −0.9 to −1.4×10⁶ with fixed g | −0.90, −1.35 ×10⁶ | 194.96 × (4900 − 9500); 194.96 × (4900 − 11800) | yes |
| D-06 | KU stays negative for g < ≈ 3.4 | 3.41 | 57.0/g² > 4.9 ⇒ g < √11.6 | yes |
| D-06 | ±0.7×10⁶ erg/cm³ from ±3.6 kOe | 0.70×10⁶ | 194.96 × 3600 | yes |
| D-06 | 4πMeff − 4πMs ≈ 0.2 ± 0.3 kOe at 300 K | 0.2 ± 0.34 | 3.515 − 3.3 (Fig. S2(a) read) | yes |
| D-07 | 4πMs grows ≈ 50% from 300 to 200 K | 48% | 4.9 / 3.3 | yes (first draft said "M at 200 Oe grows by about 25%"; corrected, see §6) |
| D-07 | effective term exceeds 4πMs by ≈ 2× or more for g 2.0-2.45 | 1.9-2.9× | 57/2.45² = 9.5, 57/2.0² = 14.3, over 4.9 | yes |
| D-08 | α/g: 0.077 → 0.051; fall ≈ 1/3 (330-200 K), ≈ 17% (300-200 K) | 0.0766, 0.0608, 0.0506; 34%, 17% | 0.19/2.48; 0.149/2.45; 0.091/1.80 | yes |
| D-08 | α(200 K) ≈ 0.12 at fixed g = 2.45 | 0.124 | 0.0506 × 2.45 | yes |
| F-01 | anisotropy field ≈ 10 kOe at 200 K | 12.7 kOe (fitted) | 2|KU|/Ms = 2 × 2.48×10⁶ / 390 | yes (order of magnitude; 9-13 kOe across plausible g) |

Values read from figures carry a reading uncertainty of a few percent; none of the conclusions depends on that level of precision.

## 3. Quotations

All 44 claim texts in the registry were compared programmatically with the paper's extracted text (whitespace-insensitive). 41 matched exactly; three (D-09, E-12, F-03) differed only by line-end hyphenation ("high-field", "low-temperature") or an interposed page number, and were confirmed against the PDF as verbatim. Locations were checked against the page numbers printed in the PDF. Quotations from sources were compared with the opened texts.

## 4. Consistency

`claims.json` was generated from the registry and the Phase 3 blocks by script, and the Appendix A table of the synthesis was compared against it: no claim differs in verdict, severity or confidence. Counts: 25 Supported, 12 Partially Supported, 6 Unsupported, 1 Contradicted, 0 Cannot Evaluate.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| D-08 (Major) | "We flag the g–Meff correlation and call α an effective damping." | yes, D-08 and 3.2.1: the flag is given for g but the α trend is still reported without noting that about half of it comes from g_eff | none |
| E-03 (Major) | "The two features we fit carry most of the spectral weight; the third is weak." | yes, E-03: the narrower statement (at least two dispersive features) is what stands; the abstract says "two-mode" | none |
| E-04 (Major) | "Fig. S3(b) shows a second feature at 25 K." | yes, E-04 strongest reading includes it; branches are tracked only to 50 K | none |
| F-01 (Major) | "We state that the origin is not identified and that domains, inhomogeneity or non-uniform spin waves cannot be excluded; 'dynamical crossover' means only a change in the dynamics." | yes, F-01: the strongest reading is exactly that change in this crystal; the abstract and conclusion attribute it to CFGT and present FMR as revealing behaviour of the material | none |
| F-06 (Major) | "We say 'appears to be' and that α may include extrinsic contributions." | yes, F-06: the hedge is noted; the specific, quantified eddy-current term for bulk Fe5GeTe2 [C-005] is not considered and crystal thickness is not given | none |
| G-01 (Major) | "Our conclusion follows from the observed change and the parameter trends." | yes, G-01: blocked by F-01 and F-06 | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-07 said M at 200 Oe grows ≈ 25% from 300 to 200 K (read from the Fig. 4(b) overlay); the relevant Kittel quantity is 4πMs, which grows ≈ 48% (Fig. S2(a)) | replaced with 4πMs 3.3 → 4.9 kOe, ≈ 50% | 03_scrutiny/group_D.md | D-07 | no |
| 2 | The synthesis appendix listed refs. 32-35 as "not relied on" without citation entries | added C-015 to C-018 as unverified | 06_synthesis.md, citations.json | none | no |

No verdict, tier or severity was changed to satisfy the validator.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 to C-018 (the paper's refs. 6, 26, 27, 28, 31, 32-35, 39), opened only as bibliographic records. They are mentioned in the review only as references the paper cites; no verdict, severity or confidence rests on them.
