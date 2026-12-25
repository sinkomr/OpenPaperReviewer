# Verification log

Done in a fresh context: yes
Web access: yes

Publisher and repository hosts other than the index services (OpenAlex, OSTI) were refused, so outside sources were checked against abstracts only.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Itaya et al. 2009 | abstract | error | unsupported | the abstract gives a pressure dependence of the Korringa factor but not its direction; E-04 wording narrowed, verdict kept |
| C-010 | Kawamoto et al. 1995 | abstract | could not open (formula) | — | stays unverified |
| C-011, C-012 | Saito and Kawamoto 2016; Miyagawa et al. 1997 | metadata | could not open | — | stay unverified |
| C-013, C-015 | Ref. [4]; JCGM 100:2008 | none | could not open | — | unverified |
| C-014, C-016, C-017, C-018 | Refs. [6], [9], [10], [21] | metadata | could not open | — | unverified; added to the table because the phase files cite them |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009 (8 sources). Records: verify_citations.py gave 17 matches; C-013 has no identifier.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-03, I-1: K at 1.2 GPa | 1.50 | 1.50 | 1.6 × 4.163e-6 × 0.017 / (275e-6)²; Fig. 8 cropped at 300 dpi shows 1.5 | yes |
| E-02: K at 0.25, 0.45 GPa | 3.2, 2.7 | 3.25, 2.81 (Fig. 6); 3.17, 2.66 (Fig. 7) | same relation | yes, within reading error |
| E-01, I-1: F per site | 1.33, 1.74 (mean 1.5) | 1.38, 1.75 (mean 1.57) | x = principal in-plane direction of Eqs. (9), (10); F = 2Axx²/(\|A·y\|² + \|A·c*\|²) | no; corrected |
| A-07, hyperfine values along x, y | 4.2; −0.24, −0.52 | 4.17, 4.21; −0.24, −0.52 | eigenvalues of the a′b block | yes |
| A-07: site-B shift along x | 399 ppm against 448 | 400 against about 448 | Eq. (5) projected on x; Fig. 3(b) at 300 dpi | yes |
| A-06: mean shift expected at 180 K | about 410 ppm | 410 ppm | Ks ≈ 335 + σ along x ≈ 75 | yes |
| B-05: 11 kHz at 7 T | about 150 ppm | 147 ppm | 11e3 / (7 × 10.708e6) | yes |

## 3. Quotations

All 32 claim texts were matched by build_claims.py: 23 exact, 5 as words only (D-03, D-04, D-05, E-03, E-05), 4 not found (A-03, B-05, E-04, E-07). All nine were compared by hand with the paper text and are verbatim; the differences come from column breaks, hyphenation and symbols.

## 4. Consistency

claims.json was built from the registry and the blocks. The synthesis table was updated for E-01 and E-03; no other difference found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-03 (I-1) | The abstract and p.6 say only "approaches" unity; with F uncertain, 1.5 is not distinct from 1 | partly | answered with evidence: the abstract's wording is now acknowledged; the Summary's "nearly unity" (p.7) is still stronger than the 1.5 of Fig. 8. Major kept, as a headline claim that stands only in narrower form. Confidence High → Medium, because the distance from unity depends on F | — |
| C-05 (I-2) | The wording is hedged ("suggests … contributes"), which leaves room for other causes, including the 20 K anomaly the paper reports | yes, in the block | none. The hedge does not supply a test that inhomogeneity contributes at all, and the competing account in the cited Ref. [25], that a density-of-states loss explains the whole Tc drop, is not discussed. Major kept; this is a judgement call, at Medium confidence | — |
| E-06 (I-3) | Hedged "supports a link"; K is normalised by Ks, so the trend in correlations is not a density-of-states effect; the claim concerns the high-Tc state only | partly | answered with evidence: Tc can fall from the density of states alone, and the paper's Ks falls from about 320 to 275 ppm (Fig. 6a). The low-Tc comparison was marked as outside the claim. Major kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F per site was computed as 1.33 and 1.74; the values are 1.38 and 1.75, whose mean rounds to the paper's 1.6, so the estimate reproduces | E-01 rewritten; a missing uncertainty alone does not narrow the claim, and it is noted under E-03 and in the minor points | 03_scrutiny/group_E.md, 06_synthesis.md | E-01 | E-01 Partially Supported (Minor) → Supported (none) |
| 2 | Source [14]'s abstract was said to report the downward κ trend | Narrowed to a pressure dependence | 03_scrutiny/group_E.md, 04_references/ref_14.md, 06_synthesis.md | E-04, E-06 | no |
| 3 | Defence-pass points not stated | Added to E-03, E-06, I-1 and I-3 | 03_scrutiny/group_E.md, 06_synthesis.md | E-03, E-06 | no; E-03 confidence High → Medium |
| 4 | [6] was used in E-07 as if checked | Marked as the paper's own statement | 03_scrutiny/group_E.md | E-07 | no |
| 5 | Sources cited in the phase files were missing from Appendix B | Five rows added | 06_synthesis.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the statement marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (form-factor formula, checklist item P-12 and methods topic 3); C-011 (the κ-NCS values of Fig. 8, E-04); C-012 (χs in the hyperfine tensors, A-07); C-013 (Ref. [4], A-01 also rests on C-009); C-014 (band structure, E-07, taken as the paper states it); C-015 (error propagation standard, methods topic 3); C-016, C-017 (superstructure onset and coupling, B-07); C-018 (chemical-shift tensor, methods topic 3). No Critical or Major finding and no Contradicted verdict rests on any of them.
