# Verification log

Done in a fresh context: no. The tool available to this run had no sub-agent facility, so the whole review, including this phase, was done by a single agent (0 sub-agents) in the context that wrote phases 0 to 6. The run was not resumed: the output folder did not exist when the run started.
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Nikitin et al., Erratum, Phys. Rev. Research 6, 039001 (2024) [paper's ref. 26] | metadata | could not open | none (APS returned a browser check, HTTP 403) | kept as unverified; no verdict rests on it; B-15 held at Medium confidence because the erratum might have changed the gap value |

Valid: C-001, C-003, C-004, C-005 (4 sources). Each was opened in full text (arXiv versions), its record (authors, title, venue, year, DOI) matched the Crossref record, and the quotation in `citations.json` was found in the text.

Reference list of the paper: `verify_citations.py` resolved 43 of 48 DOIs as matches; 4 reported mismatches were diacritic artefacts in author names and are matches; ref. [48] (doi:10.1201/9781003063049-204) returned 404 and is reported in `01_checklist_and_references.md`.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-14 | 4.5 T along a* component | 4.50 T | 9 T × sin 30° | yes |
| A-14 | 14.1 T component | 14.14 T | 20 T × cos 45° | yes |
| B-15 | Zeeman energy at Hb ≈ 1.6 meV | 1.633 meV | 2.03 × 0.05788 meV/T × 13.9 T | yes |
| B-15 | 1.0 meV gap ↔ 8.5 T | 8.51 T | 1.0 / (2.03 × 0.05788) | yes |
| B-03 | a-moment projection perpendicular to a* = 0.23 m_a | 0.228 | sin(103.16° − 90°) | yes |
| B-07 | R-factor ratio 0.47 µB vs best | 1.35 | 19.0 / 14.1 | yes |
| B-07 | other ratios | 1.15; 1.064 | 16.2/14.1; 15.0/14.1 | yes |
| B-10 | angle between the two moment directions of the 0.47 µB model | 137° | dot product of the Table S3 unit vectors | yes |
| C-05, C-08 (Larmor reference fields) | dashed lines at 3.5147 T and 7.4008 T | 3.5148 T; 7.4007 T | 149.65 MHz / 42.577 MHz/T; 315.1 / 42.577 | yes |
| C-05 | shift ratios 2.83/2.49/2.27 vs field ratio 2.11 | 2.83; 2.49; 2.27; 2.106 | 0.0441/0.0156; 0.0525/0.0211; 0.0581/0.0256; 7.4008/3.5147 | yes |
| D-04 | two-subsystem field predictions | 5.32, 6.53, 40.6, 21.6 T | from Hc(θ) formula in group D with the stated Ha, Hc | yes |
| A-12 | magnetization doubling at Ha | 2.15 | 0.043 / 0.020 | yes |
| E-01 | J ratios | 3.1 to 97 | 97 K / 31 K; 97 K / 1 K | yes |
| E-03 | J3 = 28 K in meV | 2.41 meV | 28 × 0.08617 | yes |

## 3. Quotations

All 54 claim texts were compared with the LaTeX source of the paper (arXiv source tarball) by script and then by eye. All are verbatim; A-01, D-02 and C-06 were flagged by the script only because of formula markup and an ellipsis, and are verbatim. Locations were checked against the rendered PDF pages. The quotations from the paper used inside the scrutiny blocks were checked in the same way for the Major findings.

## 4. Consistency

None found. A script compared verdict and confidence for all 54 claims across the scrutiny blocks (parsed into one table), Appendix A of the synthesis and `claims.json`; severities were compared between the scrutiny blocks and `claims.json` (severity null where Supported).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| A-06 | The low-T behaviour is in data the authors hold | yes, in group A: the data are "not shown", so the statement cannot be judged from the paper | none |
| A-09 | Smooth Hc(θ) for one transition is natural for one noncollinear magnetic system | yes, in group A: a smooth angular dependence also arises for a collinear system with anisotropic g and exchange; no calculation given | none |
| B-03 | The (200) SF signal requires a moment component perpendicular to a* | yes, in group B: agreed, but the a-moment contributes 0.23 m_a there, so b is not isolated | none |
| B-10 | Refinements over four angles converge to noncollinear solutions | yes; added to group B in this phase: the angle space includes collinear arrangements, so convergence is evidence, but without an R-factor for the best collinear point its weight is unknown | answered with evidence; no verdict change |
| B-11, B-12 | The collinear P-1 model was tried and rejected | yes, in group B: no R-factor or criterion is reported | none |
| C-05 (Critical) | The extra line is a spontaneous internal field from short-range order; the ratio could be affected by reading error in the figure | yes, in group C and Topic 4: shifts scale at least as fast as the applied field between 3.5 and 7.4 T at three temperatures (ratios 2.3 to 2.8, read on a 0.01 T grid whose Larmor lines check to 0.0001 T), as a field-induced (Knight-type) shift does; a reading error of 0.003 T would not bring the ratio near 1; spin-lattice relaxation would settle it | none |
| C-07, C-09, D-06 (D-06 Critical) | Spectra below TN are complex, as expected for noncollinear order | yes: any Γ4 structure gives one ± pair per H site, so line counting does not separate collinear from noncollinear | none |
| D-02, D-03, D-08 | ESR and NMR are qualitative support only | yes: claims are judged as stated; authors' own "beyond the scope" acknowledged in D-08 | none |
| D-04, D-05 | Different critical fields and jump sizes show two transitions | yes: the difference is accepted (Partially Supported); only the mechanism is not established | none |
| E-03, E-04 | A DM vector along the easy axis rotates spins out of the ab-plane, so the XXZ chain cannot give the observed order | added to group E in this phase: the authors' point is noted; the exclusion is still not calculated | answered; no verdict change |
| E-05 | Taken together the data favour a noncollinear state | yes, in the synthesis: "favoured, not established" is the review's reading | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "magnetic entropy to ~25 K" attributed to [C-003]; the figure is from that paper's own ref. 30 | replaced by what [C-003] states: short-range-order entropy up to ~50 K with a cmag/T hump near 20 K | 04_references/ref_27.md, 03_scrutiny/group_C.md, 03_scrutiny/group_D.md | C-09, D-07 | no |
| 2 | "Blocked by: B-12" on B-10 and "Blocked by: none" on B-15 were wrong or redundant | removed | 03_scrutiny/group_B.md | B-10, B-15 | no |
| 3 | 1.7 K NMR line positions misread | corrected to ≈3.453 T and ≈7.318 T (shift −0.083 T) from the 0.01 T grid overlay | 03_scrutiny/group_C.md | C-08 | no |
| 4 | Defence-pass points not addressed | added for B-10, E-03, E-04 (see section 5) | 03_scrutiny/group_B.md, 03_scrutiny/group_E.md | B-10, E-03, E-04 | no |
| 5 | C-05 and D-06 are headline claims judged Unsupported but had been given severity Major, on the reasoning that the paper's main headline (noncollinear order) survives. The rubric defines severity for a headline claim by whether that headline claim stands: "A headline claim that does not stand is itself Critical. If a narrower form of it stands, it is Major." No narrower form of either claim is established (the observation C-03 stands, but it is a different claim, not a narrower form of the SRO attribution or of the dimensionality claim). The validator flagged both; the change was made because the rubric's definition, applied to the merits recorded in the blocks, requires it, not to clear the validator. Both rest on checkable bases (paper Figs. 9a, 9b; C-001, C-004, C-005, all opened). | severity Major → Critical; synthesis section 3.1 rewritten, 3.2(b) heading and section 8 closing line updated | 03_scrutiny/group_C.md, 03_scrutiny/group_D.md, 06_synthesis.md, claims.json | C-05, D-06 | severity only; verdicts and confidence unchanged |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error), and no remaining attribution of the 25 K figure to [C-003].

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 (erratum to the paper's ref. [25]). No verdict rests on it. B-15 (Contradicted, Minor) rests on C-001 and C-003, both confirmed; it is held at Medium confidence because the erratum's content is unknown and could have changed the gap value. C-001, C-003 and C-004 were read in their arXiv versions, which may differ from the published versions.
