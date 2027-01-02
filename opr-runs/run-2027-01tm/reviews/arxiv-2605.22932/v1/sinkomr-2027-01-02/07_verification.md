# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No citation was found in error and none could not be opened. One record was completed (C-012, first author added; the record lookup had flagged its absence).

Valid: C-001 to C-012 (12 sources).

The record lookup (verify_citations.py) gave 11 matches and the one C-012 first-author mismatch. Quotations for C-001 to C-006 were matched against the downloaded copies (C-001 after removing margin line numbers). Abstracts for C-007 to C-012 were re-fetched from OpenAlex and support the statements attached to them. C-004's single tanh for THz efficiency and tanh² for magnetoresistance (its Eq. (3)) were re-read in the text.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06 | 5.9 | 5.94 | 1.01/0.17 | yes |
| C-06 | fit 0.45, ratio 2.2 | 0.453, 2.23 | 1.94 × 3 × tanh²(1.09/1.9)/(1 + 2 coth(1.09/0.95)) | yes |
| C-06 | ratio 1.2 | 1.23 | 1.01/0.82 | yes |
| C-06, I-2 | thick Pt about twice | 1.78 to 1.92 | 1.80/1.01, 1.94/1.01 | yes |
| C-07, D-01 | 0.62–0.83 against 0.55 | 0.62–0.83, 0.54 | [4.1 + Z0(G_Co + σ·10 × 0.5224 nm)] / [4.1 + Z0(G_Co + σ·20 × 0.5224 nm)]; σ = 1 and 3.3×10⁶ S/m, G_Co = 0 and 0.009 S | yes |
| C-09 | 1.0 and 1.57 nm | 1.005 and 1.57 nm | least squares on seven points, free amplitude; squared residual 0.12 (tanh²) and 0.23 (tanh) | yes; residual added |
| C-11 | 1.08 nm | 1.08 nm | [1/13.9 Å²] / [4/60.2 Å³] ÷ 10 per layer | yes |
| C-12 | 20 ML below half the curve | 0.55 against 1.28 | same fit at 2.18 nm | yes |
| D-03 | 0.56, 0.85, 1.0 | 0.56, 0.85, 1.0 | 0.067, 0.101, 0.119 over 0.119 | yes |
| A-02 | 3% | 3.1% | (5.22 − 5.06)/5.22 | yes |
| A-07 | −0.37%, −0.6% | −0.37%, −0.62% | against 4.010 and 4.02 Å | yes |

## 3. Quotations

All 48 claim texts were matched mechanically against the paper's text: 42 exact, 4 as words only (B-06, C-04, D-08, E-04), 2 not found (B-05, F-04). The six were compared by eye with the layout text; the differences are line breaks, hyphenation and symbols. The quotations inside the Critical and Major blocks agree with the text.

## 4. Consistency

claims.json is built from the registry and blocks; the synthesis table was updated for every change below. No other difference was found by the validator.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | The Pt series does not turn over up to 7 nm, so loading does not make a bulk emitter fall here | no | answered; verdict and severity kept, confidence High to Medium | — |
| D-02 | Excess over the Pt fit, slab calculations and ref. 16 support extra channels | yes | none; none of these separates channels | — |
| C-02 | The text says "weak but nonzero" (p. 12) and "very limited" (p. 18) | yes | none; the abstract still says "absent" | — |
| C-03 | Steep rise through 2–5 ML (p. 12) | yes | none | — |
| C-05 | Weak monolayer and strong semimetal films follow the bare-film phases | yes | none | — |
| C-06 | The measured 1 nm Pt film is the equivalent-content reference (p. 13) | yes | none | — |
| C-07 | Stack loading is established physics | yes, narrowed | strongest reading softened in view of the flat Pt series | — |
| C-08 | Pt saturates as ISHE predicts | yes | none; the misses near 1 nm are where the headline ratio is taken | — |
| C-09 | tanh² fits the points better than tanh; the length is not a headline | partly | severity lowered to Minor; confidence to Medium | Abstract and Conclusion (pp. 2, 18) do not use the length; the excess near 1 nm in Fig. 3c holds with either form, so they stand |
| C-10 | Ref. 22 itself quotes earlier values of 1–10 nm; ref. 21 gives 1.45 nm | no | verdict to Partially Supported; severity to Minor | p. 13 uses the agreement only as a check on the Pt series; Abstract and Conclusion (pp. 2, 18) do not rest on it, and ref. 22 as opened gives the range |
| C-12 | The 20 ML fall is stated, and the headline ratio is at 10 ML | no | severity lowered to Minor; verdict kept | pp. 12 and 14 state the fall; Abstract and Conclusion (pp. 2, 18) claim the ratio at 10 ML only, so limiting the sentence to 1–12 ML changes neither |
| C-13 | Orbital Hall is treated in Fig. S6 | yes | none; PtTe2's own bulk ISHE is still untested. "Blocked by C-12" removed, as the failure does not depend on it | — |
| D-03 | Shapes agree where both exist | yes | none | — |
| D-04 | Reabsorption, not accumulation, lowers the thick films | no | answered; kept | — |
| D-05 | Fig. 4c shows a surface-weighted response | no | answered; kept | — |
| D-08 | p. 17 presents top and bottom slab layers as the interface response | partly | verdict Contradicted to Unsupported: profiles of free slabs do not establish the Co-interface splitting, but do not show its opposite | p. 16–17 and Fig. 4 caption; the claim remains unshown, so severity stays Major |
| A-08 | MBE at a slow rate gives layer control (p. 19) | yes | none | — |
| F-01, F-02, F-03 | Output does change strongly with thickness (Fig. 3a) | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The flat Pt series, a reply to the loading argument, was not addressed | Added and answered; estimate worded conditionally | group_C.md, group_D.md, 06_synthesis.md | C-07, D-01 | no (D-01 confidence Medium) |
| 2 | Ref. 22's quoted 1–10 nm spread was left out of the verdict | C-10 Partially Supported, Minor | group_C.md, 06_synthesis.md, ref_22.md, citations.json | C-10 | yes |
| 3 | Single-tanh refit given without its poorer fit | Residual stated; C-09 Minor, Medium | group_C.md, 06_synthesis.md, ref_21.md | C-09 | no |
| 4 | C-12 rated Major although no conclusion depends on the wider wording | Minor | group_C.md, 06_synthesis.md | C-12 | no |
| 5 | D-08 Contradicted rested on an inference from symmetry | Unsupported | group_D.md, 06_synthesis.md | D-08 | yes |
| 6 | C-13 listed as blocked by C-12 | Removed | group_C.md | C-13 | no |
| 7 | C-012 reference lacked its first author | Added | citations.json | — | no |

Final sweep: no source was marked as an error. 05_methods.md still notes that ref. 22 reports 8.0 nm, which is correct.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several were read only as abstracts or preprints (see Appendix C of the synthesis).
