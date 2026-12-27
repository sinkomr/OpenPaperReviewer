# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had result error. Could not open (cited for existence only, status unverified):

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Li et al., Phys. Rev. B 113, 104505 (2026) | metadata | could not open | none | kept as unverified; no verdict rests on it |
| C-010 | Zeng and Lee, Phys. Rev. B 66, 092503 (2002) | metadata | could not open | none | kept as unverified; no verdict rests on it |

Valid: C-001 to C-008 and C-011 to C-016 (14 sources).

Method: record check by `verify_citations.py` (15 matched; C-015 first returned HTTP 429 and matched on retry). Quotations of the sources read as arXiv versions were matched against the downloaded PDFs; those of C-006 and C-014 to C-016 against the OpenAlex abstracts. The passages behind A-01, B-03, B-04, C-04, D-03 and D-08 were reread in the sources. No source outside the citations table was found in Phases 1 to 6.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-09 | exp(−14.8) at 2θ = 3°, σ = 25.5 Å | exp(−14.8) | q = 4π sin 1.5°/1.5406 = 0.2135 Å⁻¹; q²σ²/2 = 0.04559 × 650.25/2 = 14.8 | yes |
| A-09 | 10.6 decades, 1.55° to 3° | 10.59 | q⁻⁴: 4 log(0.2135/0.1104) = 1.15; damping: (0.04559 − 0.01218) × 650.25 = 21.7, /2.303 = 9.44 | yes |
| A-09 | 1.24 decades for σ = 2.55 Å | 1.24 | 1.15 + 0.217/2.303 | yes |
| A-09 | about 10⁻⁶ decade fringe with one rough interface | about 1.5 × 10⁻⁶ | 4 × 2.4 × 3.7×10⁻⁷ / 2.303 (2.4: ratio of the two interface amplitudes) | yes |
| A-09 | figure falls about 1.7 decades | about 1.7 | envelope about 195 px against 115 px per decade on the Fig. 1d raster | yes |
| C-04, I-1 | La full-period amplitude about 1/3; "lose about two thirds" | 0.36 to 0.47 | rows 2670 and 2706 px: 17.8 to 23.5 against about 50 in neighbouring rows, windows x = 830–1500 and 1950–2350 px; half-period 28 to 32 against 21 to 23 | no: corrected |
| C-03, C-05 | La rows alternate below, unshifted pairs in the transition region | confirmed | full-period phase row by row; shifts of 0.46–0.50 cycle below y = 3150 px; pairs near 0 between | yes |
| C-01 | 17–19 nm of film imaged | about 16 nm (Fig. 3b) | 19 nm image height includes the space above the surface | no: corrected |
| A-08 | t ≈ 53 nm | 52 to 54 nm | 1.5406 Å / (0.165° to 0.17° in radians) | yes |
| A-02 | (020) to (080) at 10.15, 20.39, 30.79, 41.45° | same to 0.01° | 2 asin(kλ/2b), b = 17.41 Å, k = 2, 4, 6, 8 | yes |
| B-04 | 0.04 K width in ref. [11] | 0.04 K | 2.00 − 1.96 K | yes |

## 3. Quotations

All 32 claim texts were matched mechanically: 31 exact, C-02 as words only (a page break falls inside it; checked by hand, verbatim). The paper quotations in the blocks of A-09, C-04, C-06 and D-08 were checked by hand. None was mislocated.

## 4. Consistency

Verdict, severity, confidence and tier agreed between scrutiny blocks, synthesis Appendix A and `claims.json` before and after the corrections.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | (0k0) reflections (p. 3) and STEM (p. 5) show the LaNiGa2 structure, so the composition follows | yes: structure does not fix the whole film's composition | none; Major kept, because the headline on superconducting LaNiGa2 films needs this evidence | — |
| B-03 | Zero resistance in an oriented film; no Ga peaks in Fig. 1b | partly | answered with evidence (sentence added); Major kept | — |
| C-04 | The wording is hedged ("consistent with", p. 5) and Fig. 3c shows the motif | partly | answered in the block and in I-1; Major kept, since the abstract drops the hedge and overlap is nowhere discussed | — |
| C-06 | The overlay is offered only as support; La columns are clearly resolved | yes | none; Major kept | — |
| C-07 | The sentence is tied to the TEM images, and bulk crystals are Cmcm (p. 2) | yes | none; Major kept: no count, area or diffraction average supports "of the film" | — |
| C-08 | Intro and summary say "Cmmm-like" (pp. 2, 8) | yes, in I-1 after the edit | none; Major kept: abstract says "Cmmm regions", p. 7 "direct observation of such intergrowths" | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-04 La-row figures: the middle and right windows crossed the white panel label, and "about 1/3" overstated the drop | Restated as 0.35–0.45 of neighbours (more than half lost), half-period up about 1.3×, label-free windows; other explanations named | group_C.md, 06_synthesis.md | C-04 | no |
| 2 | The authors' hedged wording and best reply were not weighed | Added | group_C.md, group_B.md, 06_synthesis.md | C-04, B-03 | no |
| 3 | Imaged film thickness overstated for Fig. 3b | About 16 nm of film | group_C.md, 06_synthesis.md | C-01 | no |
| 4 | D-03 was marked Partially Supported although the sentence is accurate as written; the note on two fits narrows nothing | Supported, severity none; kept as a clarification | group_D.md, 06_synthesis.md, ref_5.md, 05_methods.md, claims.json | D-03 | Partially Supported (Minor) → Supported |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 and C-010 (the paper's attribution of lattice parameters to refs [9] and [10] in D-03; D-03 is judged on ref. [5] alone). Also not verified: the α-Ga critical field of about 6 mT in B-03, which is recalled and marked so; no verdict or severity rests on it. D-04 stays Cannot Evaluate because ref. [6] was read at abstract level only.
