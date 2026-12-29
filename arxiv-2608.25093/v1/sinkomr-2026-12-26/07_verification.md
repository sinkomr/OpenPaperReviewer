# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records: `verify_citations.py` gave 16 matches of 16. The record of [35] (C-003) carries a correction notice, already noted in the review.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-015 | Xing et al. 2020 | metadata | could not open | none | stays unverified; no verdict or finding rests on it |

Valid: C-001 to C-014 and C-016 (15 sources). C-001, C-002, C-005, C-007 and C-014, on which Major findings or their lowering rest, were searched again in the full-text copies read in Phase 4; Fig. 2c of C-005 was looked at. The abstracts of C-004, C-010 and C-011 were fetched again from OpenAlex and contain the recorded quotations.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01 contacts above 3.0 K; largest | 7 of 14; 5.2 K | 7; 5.2 K | values read again from Fig. 6 at 300 dpi | yes |
| D-02 mean and spread | 3.11, 0.79 K | 3.11, 0.79 K | 43.5/14; sample standard deviation | yes |
| D-04 field points in C-005 | near 2 T or below | about 2 T or below | Fig. 2c right axis | yes |
| B-05 Debye temperature | 135.4 K; 13.5 K | 135.4; 13.5 K | (5832/0.00235)^(1/3); (5832/2.35)^(1/3) | yes |
| B-08 γ ratio | 1.7 ± 0.4 | 1.72 ± 0.43 | 4.3/2.5 with errors in quadrature | yes |
| C-01 Hc2(0) | 6.3, 4.7 kOe | 6.33, 4.73 kOe | 0.693 × 2.36 × slope | yes |
| C-02 coherence lengths | 26.5, 19.8 nm | 26.5, 19.8 nm | anisotropic Ginzburg-Landau | yes |
| C-05 λ, κ | 526 nm, 20; 372 nm, 14 | 526, 19.9; 371, 14.0 | paper's formula, iterated | yes |
| A-02 ratios | 1.67, 1.81 | 1.670, 1.809 | at% sums | yes |

## 3. Quotations

All 40 claim texts were matched against the plain-text extraction: 33 exact, 3 on words only (A-01, F-01, G-02), 4 not found (A-05, C-01, D-03, E-05). The four were read in the text and are verbatim apart from line breaks, a figure caption between columns and superscripts. A-01, F-01 and G-02 wrote the space group without the overbar, which names a different group; it was corrected. No Critical finding exists, and the claim texts of both Major findings matched.

## 4. Consistency

No verdict, severity or confidence differed between blocks, synthesis table and `claims.json` before the changes below; `claims.json` was rebuilt from the registry and blocks. The extraction listed three discussion conclusions (B-07, E-05, G-01) as headline claims while the registry did not; the registry is kept, since none is in the abstract, and a note was added to the extraction.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | The mean is 3.1 K, the body gives about 5 K, and the Co value needs more statistics | partly | none; reply added to the block. Without Co the maximum is 3.5 K, still above "∼3 K", and a headline claim holding in another form is Major by the rubric | — |
| D-04 | The dV/dI text says the dip is suppressed by field, and contacts on the parent reach several tesla | yes: no data are shown for these crystals | none | — |
| E-02 | A centrosymmetric crystal has one termination, and XRD and the unfolded bands show this structure | no: the alternative kept in the block, a polar single domain, is excluded by A-01 and E-01 | verdict raised to Supported, confidence Medium (was Partially Supported, Major, High) | p. 3 and Fig. 1 (XRD), Fig. 7d-f and p. 6 ("This is a consequence of the substitution of Bi with Te"). The structure requires one termination; the single map remains a weak test on its own, noted as a minor point |
| E-03 | Inversion symmetry forbids Weyl arcs, and none are seen | partly | verdict raised to Supported, confidence Medium (was Partially Supported, Major, Medium) | p. 6 ("Fermi arcs are neither theoretically expected nor experimentally observed") and p. 7 ("The suppression of Fermi arcs is to be expected"), with p. 3 XRD and C-014. Fig. 7b,c also show compact spots absent from 7d, but the paper does not identify them, so this is not relied on |
| E-05 | The cited calculation says the inversion-breaking distortion controls the transition, and the paper says other symmetries are involved | partly: the block omitted the source's statement and the p. 7 passage | verdict lowered to Partially Supported, severity to Minor (was Unsupported, Major) | p. 7 ("additional symmetries are expected to lead to a semimetal-to-metal transition [31]") and C-002. Only "confirms" must become "is consistent with"; the mechanism remains that of [31], and neither abstract nor summary repeats the sentence |
| G-01 | "Conventional" contrasts bulk superconductivity with the unconventional surface state of γ-PtBi2 | no | verdict changed to Partially Supported (the bulk part stands), severity to Minor (was Unsupported, Major) | p. 8, summary: the word is used once, beside the "unconventional surface superconducting state" of γ-PtBi2; B-03 rests on Fig. 2. Removing the word leaves every conclusion standing |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Surface claims judged short of support although the review's own Supported claims exclude the stated alternative | E-02, E-03 re-judged | group_E, synthesis, methods, ref_9, citations | E-02, E-03 | yes |
| 2 | E-05 omitted that the source says the inversion-breaking distortion controls the transition | re-judged, source sentence added | group_E, synthesis, ref_31 | E-05 | yes |
| 3 | G-01 verdict did not reflect that the bulk part of the claim holds | re-judged | group_G, synthesis | G-01 | yes |
| 4 | D-04 gave only "up to 3 T" from C-007, which also says "several Tesla"; D-01 omitted the p. 8 caveat | added | group_D, citations | D-01, D-04 | no |
| 5 | Overbar lost in the space group P-3m1 | restored | registry and blocks | A-01, F-01, G-02 and others quoting it | no |
| 6 | Synthesis listed only [9], [15], [31] as preprints under findings | [35], [36] added | synthesis | G-03 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-015 ([3], Xing et al.), cited by the paper for Bi-deficient P31m crystals; the review draws no conclusion from it.
