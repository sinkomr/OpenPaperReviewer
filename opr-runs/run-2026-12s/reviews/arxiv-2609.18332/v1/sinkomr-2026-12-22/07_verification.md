# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Shim et al. 2004, Ref. [56] | metadata | could not open | — | added to the table as unverified; B-02 stays Cannot Evaluate |
| C-005 | Kung et al. 2017, Ref. [57] | metadata | could not open | — | added as unverified; marked in the synthesis (B-03) |
| C-006 | Samuelsen et al. 1969, Ref. [58] | none | could not open | — | added as unverified; marked in the synthesis (B-04) |
| C-007 | Larbi et al. 2017, Ref. [62] | none | could not open | — | added as unverified; D-06 uses the values in the paper's Table I |
| C-008 | Fechner et al. 2018, Ref. [63] | metadata | could not open | — | added as unverified; D-06 uses the values in the paper's Table I |

Full texts of C-004 to C-008 were not requested: no Critical or Major finding and no Contradicted verdict rests on them.

Valid: C-001, C-002, C-003 (3 sources). C-001: Table IV and its caption (O Lx = 9×10⁻⁹ ħ for the 33.310 meV A2g mode, Cr Lz zero for A modes, energy shifts) read in arXiv v2; the published version was not opened. C-002: onset, two-sample comparison, 266 cm⁻¹ DFT mention and decomposition table read. C-003: abstract read again through Crossref. Records of C-001 to C-005 and C-008 match (C-003 on the first of two runs; the second returned HTTP 429; the titles of C-004 and C-005 differ only in markup). C-006 and C-007 have no identifier. Paper references named only in the Phase 1 triage table are not used by any finding and have no entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, I-2 | ratio about 1e4 | 1.1×10⁴ | 1e-4 / 9e-9 | yes |
| D-07 | shifts about 0.01 cm⁻¹ | 0.014 cm⁻¹ | 1.738 µeV / 123.98 µeV per cm⁻¹ | yes |
| D-06 | 3.4, 13.5, 14.7 cm⁻¹ | same | 37/11, 148/11, 147/10 from Table I | yes |
| A-05 | 0.46-0.77 K/mW | same | 11.5/25, 11.5/15 | yes |
| E-03 | 24, 87, 127 cm⁻¹; "5 and 12 times weaker" | separations same; 5 and 11 | (80/24²)/(220/87²) = 4.8; (80/24²)/(220/127²) = 10.2; with 200 for 220, 5.3 and 11.2 | corrected |
| C-02, C-03 (behind E-01) | XX 0.09, XY 0.20, RR 0.34, RL 0.04 | consistent with a fresh 600 dpi render of Fig. 1c, within ±0.04 | heights above local background | yes |
| E-01 (polarization argument) | A1 borrowing adds XX and RR, no XY | same | a diagonal in-plane A1 tensor gives no crossed linear intensity | yes |

## 3. Quotations

All 28 claim texts were matched mechanically: 25 exact, 2 as words only (D-03, E-02), 1 not found (B-06). D-03 and E-02 (p.9-11) and B-06 (p.6-7, split by Table I) were checked by hand and are verbatim. The shorter quotations in the Major and Critical blocks ("very small", "quite small", "mainly", the p.11 condition on PAM) match the paper. Source quotations of C-001 to C-003 match.

## 4. Consistency

claims.json did not exist before this phase and was built from the blocks after the changes below; the synthesis table was updated to match (D-02, D-03, D-04), and no other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Critical) | The peak appears with the defect modes, the sample has vacancies, and vacancies break C2 (p.10-11) | yes: shared visibility threshold is the only link to 266 cm⁻¹; symmetry lowering adds only symmetric elements | none | — |
| C-05 (Major) | p.11 itself limits nonzero PAM to broken inversion or time reversal | yes: the narrower statement is what stands | none | — |
| D-02 (Major) | p.8-9 says the noncollinearity is very small; Fig. 3 shows O angular momentum | partly | answered with evidence; confidence High to Medium (9e-9 ħ rests on arXiv v2; Fig. 3 arrows fit the paper's value) | — |
| D-03 (was Major) | The sentence repeats the generic site-symmetry form; Fig. 3e,f draws nothing on Cr, and O is nonzero | no | severity lowered to Minor; verdict unchanged | Fig. 3e,f (p.9): no Cr arrows; the conclusion that the mode has atom-resolved PAM (p.11) survives through O, so only a correction is needed |
| D-04 (Major) | Fig. 3 is amplified 5000-fold relative to a chiral E mode, consistent with 1e-4 ħ; the present calculation may differ from [64] | no (the block read the caption as conflicting) | answered with evidence: no values are given and [64] tabulates 9e-9 ħ; confidence High to Medium; severity stays Major | — |
| E-02 (Major) | p.11 already calls the symmetric part rather small | yes: that part cannot explain XY and RR intensity | none | — |
| E-04 (Major) | The detection itself is shown (p.12) | yes: detection stands, general route not shown | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 said the 5000-fold caption amplification is hard to square with "similar"; the comparison figure in [64] (Fig. 6) is a chiral E mode with ±0.86 ħ, so it is compatible | Sentence replaced; D-02 and I-2 now say the figure fits the stated order; confidence of D-02 and D-04 to Medium | 03_scrutiny/group_D.md, 06_synthesis.md | D-02, D-04 | no |
| 2 | D-03 rated Major although every conclusion stands after the correction | Severity Minor; added to section 4 of the synthesis | 03_scrutiny/group_D.md, 06_synthesis.md | D-03 | no |
| 3 | E-03 intensity ratio | "about 5 and 11" | 03_scrutiny/group_E.md | E-03 | no |
| 4 | Outside sources mentioned without table entries | C-004 to C-008 added; marked unverified in the synthesis | citations.json, 06_synthesis.md | B-02, B-03, B-04, D-06, D-07 | no |
| 5 | Summary did not say which version of [64] was read | "arXiv v2 read" added | 06_synthesis.md | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [56] (B-02 comparison), [57] (the description of it in B-03), [58] (magnon energies in B-04), [62] and [63] (earlier calculated frequencies in D-06 and D-07, taken from the paper's Table I). No Critical or Major finding and no Contradicted verdict rests on any of them.
