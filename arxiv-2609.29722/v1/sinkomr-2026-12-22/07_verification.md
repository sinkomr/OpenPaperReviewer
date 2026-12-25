# Verification log

Done in a fresh context: yes
Web access: yes

Checked by Claude Sonnet 5.6 (claude-sonnet-5-6), from the phase files and the paper, without the reasoning behind the review.

## 1. Sources

No source has the result error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). All six records match by DOI lookup (`verify_citations.py`). C-001 to C-004 were compared with the preprint text saved in this run; the C-005 and C-006 abstracts were fetched again. C-005 does not itself settle the selectivity statement, which the review already says. C-001's recorded quotation was replaced by one that supports its use in E-03 (correction 2).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05 | r = 0.928, 0.993 | 0.928, 0.993 | Pearson of 2g against η√m_eff, Tables I and III | yes |
| B-05 | 0.19 (antisymmetric with ASA), 0.11 (all 16) | 0.191, 0.107 | same | yes |
| B-05 | 0.87 pooled; 0.76/0.74 raw; rank 1.00/0.96 | 0.866; 0.757/0.742; 1.00/0.96 | same | yes |
| B-05 | prefactor factors 6.6 and 18 | 6.60, 18.3 | max/min of 2g/(η√m) | yes |
| B-06 | r(η, 2g) = 0.23 | 0.226 | all 16 | yes |
| C-02 | velocity factor: 0.99→0.98, 0.93→0.93 | 0.976, 0.926 | divide by √v_g | yes |
| D-01 | fits at d/a = 3.031 | AAS 2.0e-5, AAA 1.1e-3, ASA 5.2e-4, ASS 4.9e-5 | A·exp(−3.031/λ) | yes |
| D-01 | AAS marker 1.5e-3 (figure) | 1.6e-3 | re-read from the Fig. 6(a) crop | yes; about 75 times the fit |
| D-02 | r(ln A, 1/λ) = 0.78; 1.299/λ = 2.9 to 8.7 | 0.781; 2.91 to 8.68 | Table II | yes |
| E-10, I-2 | 1.3 kHz from SS; Q_wg about 2e5 | 1.28 kHz; SA 0.17 to 0.5 kHz (v_g dependent); about 2.2e5 | 4πg²L/v_g; SS slope in Fig. 9 about 4.6 km/s | yes |
| E-05 | pulse convolution gives 0.64 MHz at 0.35 MHz intrinsic | 0.64 MHz | sinc² (2 µs) convolved with Lorentzian | yes |
| C-04 | 104°; islands one period apart | 104° | 0.579 × 180°; spacing checked on Fig. 1(c) | yes |
| A-02 | 13 L1 modes | 13 | labels in Fig. 2(a) | yes |
| E-12 | 0.8%, about five linewidths | 0.84%, 5.2 | (397.7 − 394.4)/0.64 | yes |

## 3. Quotations

All 36 claim texts were matched with `build_claims.py --paper`: 33 exact, 1 as words only (B-02), 2 not found (C-01, C-07). C-01 (symbols) and C-07 (split by figures and a page break) were read by hand and are verbatim. C-02 quotes with a marked elision. The shorter quotations in the Major blocks were compared by eye with the text and are verbatim.

## 4. Consistency

Verdict, severity and confidence agreed between blocks, synthesis and `claims.json` before the changes. `claims.json` was rebuilt from the registry and blocks. `run.json` gave citation verification as partial while the synthesis and table gave all (corrected). `01_checklist_and_references.md` cited a nonexistent id C-008 for Roache (now C-006).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 (Major) | The ASA exclusion is disclosed and reasoned; r reproduces | yes, B-04/B-05 | none | — |
| B-06 (Major) | Sec. III.B already says raw η gives no universal scaling and claims leading order only | yes; the abstract says "primarily governed" | none | — |
| C-02 (Major) | Sec. III.C calls the factor heuristic and says "may contribute" | partly: abstract and Sec. V drop the "may", and a two-mode splitting does not depend on branch slope | none | — |
| C-05 (Major) | Sec. III.C says only "may therefore contribute" | partly: abstract and Sec. V state the association without that hedge, so they must be weakened | none; severity kept | — |
| C-07 (Major) | Fig. 5 shows the hybridization directly | yes; its causal role is what is not shown | none | — |
| D-01 (Major) | Sec. III.D calls the fits a compact characterization; most markers follow | partly | answered with evidence: log-space AAS fit changes the A and λ that Sec. III.D highlights | — |
| D-02 (Major) | Same caveat in Sec. III.D | yes: Sec. V still reads it as an interplay | none | — |
| E-10 (Major) | Sec. V claims only evidence "consistent with" coupling; App. F gives reference points | yes, E-10; the abstract says "experimental evidence" | none | — |
| E-11 (Major) | The authors computed the modes by FEM | yes: the list is not shown | none | — |
| E-12 (Major) | 0.8% agreement without tuning | yes | none | — |
| F-01 (Major) | Offered as a guideline, "leading-order" | yes | none | — |

No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-08 judged Contradicted, but "waveguide-related" can mean specific to the waveguide, and Fig. 12(c) shows the same below-gap modulation on the PhC point | Verdict lowered to the narrower reading; severity stays Minor | group_E, synthesis, claims.json | E-08 | yes: Contradicted → Partially Supported |
| 2 | C-001 quotation did not support the symmetry use | Replaced with the source's sentence on IDT excitation | citations.json | E-03 | no |
| 3 | run.json citation verification "partial" | Set to "all" | run.json | — | no |
| 4 | Dangling id C-008 | C-006 | 01_checklist_and_references | — | no |
| 5 | D-01 did not show what the bad fit does to the paper's reading | Added log-space AAS refit (λ ≈ 0.24, A ≈ 250 MHz) | group_D, synthesis | D-01, D-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-005 and C-006 were read as abstracts only.
