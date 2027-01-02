# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Zhang et al. 2013 | full_text | error | unsupported | DOS concentration corrected (D-01); no longer cited for B-05 |
| C-005 | pymatgen element data | full_text | error | unsupported | "metallic radius" comparison removed (B-06) |
| C-006 | McCusker et al. 1999 | metadata | could not open | — | stays unverified; publisher PDF returned HTTP 403 again |
| C-007 | Ungár and Borbély 1996 | metadata | could not open | — | stays unverified; Phase 4 search found no open copy |
| C-008 | Borup et al. 2015 | metadata | could not open | — | stays unverified; publisher page returned HTTP 403 |
| C-009 | Cannella 1974 (record for paper reference [1]) | metadata | could not open | — | added; remark marked unverified |

Valid: C-002, C-003, C-004 (3 sources). Record lookup (`verify_citations.py`): 7 of 8 original entries match; C-005 has no identifier. C-007's title differs only by the omitted subtitle. The separate lookup for reference [1] gives a first-author mismatch, which is the point the review makes.

C-002 was searched in the Europe PMC XML, C-003 and C-004 in their arXiv text (C-003 values also in images of its Fig. 12a,b), C-001 by a web fetch of the PMC page, and C-005 in the downloaded wheel.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, I-2 | PF 0.259, 0.270; 4% | 0.259, 0.269; 4% | (24.4e-6)²/2.3e-6; (19.6e-6)²/1.43e-6; 0.270/0.259 = 1.042 | yes |
| C-04 | PF 0.002, 0.045 | 0.0020, 0.045 | (2.4e-6)²/2.9e-6; (20.8e-6)²/9.6e-6 | yes |
| C-01, I-2 | S(0) 14 times below; PF "150 times" below | 14; 110–220 within reading error | 34/2.4; 0.31/(0.0014 to 0.0028) | S yes; PF ratio reworded to two orders of magnitude |
| C-05 | literature PF 0.31 | 0.31 | (34e-6)²/3.75e-6 | yes |
| B-05, I-3 | expected Δa −0.0065 Å; x ≈ 0.026 | −0.0065; 0.026 | (6.223 − 6.3139)/0.7 × 0.05; 0.0034/0.130 | yes |
| B-07, I-4 | squared strain ratios 1.45, 1.76, 1.92 | same | (2.25/1.87)², (2.48/1.87)², (2.59/1.87)² | yes |
| B-03 | 0.016° implied, 0.061° plotted | 0.0156°, 0.061° | 2 × tan 14.15° × 0.0034/6.3139; 28.335 − 28.274 | yes |
| A-01 | 165 K above solidification | 165 | 973 − 808 | yes |
| C-02 | sevenfold rise in ρ | 6.7 to 6.9 | 0.0096/0.0014 | yes |

Fig. 2b, 2c, Fig. 1 and C-003's Fig. 12a,b were viewed again; the values read agree.

## 3. Quotations

All 22 claim texts match the paper's text exactly (`build_claims.py --paper`). The short quotations "single phase", "Mix-phase Rietveld refinement", "ρ decreases but S increases" and "purely" were compared by eye with the text and are as written. No mislocation found in the claims behind Critical and Major findings.

## 4. Consistency

Before corrections, `build_claims.py` reported no problem; `claims.json` did not yet exist and was built from the registry and blocks. It was rebuilt after corrections.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | Minute phases need not be visible on the linear scale of Fig. 1a; the refinement found them (Sec. 3) | yes: no phase, fraction or fit is reported | none | — |
| A-05 | Sec. 1 says the ranking is revealed by the structural analysis | yes: no numbers are given anywhere | none | — |
| B-05 | The contraction follows Vegard behaviour and In doping of SnTe is known | yes, in I-3 | none (severity kept); attribution fixed | — |
| B-07 | Values are relative to x = 0 (Sec. 3) and density scaling with strain squared is expected | partly | reasoning narrowed; severity kept, since the fits are still not shown | — |
| B-08 | Strain rises with In (Fig. 2b) | yes: causes are not separated | none | — |
| C-01 | The sentence only says the data are plotted | yes: the verdict concerns the values it carries, which the abstract reports | none | — |
| C-02 | Relative to undoped SnTe, doped samples up to x = 0.04 have lower ρ and higher S | no: review said it held only to x = 0.02 | statement corrected; severity Major → Minor | Fig. 2c (p. 4): both x = 0.02 and 0.04 bear the sentence out against x = 0; no abstract or summary conclusion uses it |
| C-03 | Valence-band structure of SnTe is established (Sec. 1) | yes: exclusivity is untested here | none | — |
| C-05 | 0.270 is the highest plotted value | yes: 4% is not resolved without uncertainty | none | — |
| C-06 | A slip for "power factor" | partly | severity Major → Minor | Abstract (p. 1) and Sec. 3 (p. 4) state the 4% maximum is in PF; no other conclusion uses a maximum S, so the rest survives a one-word correction |
| D-01 | The resonant level is known from Zhang et al. | yes | none; DOS concentration corrected | — |
| D-02 | Structure and transport were measured on the same compositions | yes: no relation is tested | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Metallic-radius ordering attributed to C-005, which has no metallic radius for Sn | Removed; only atomic radii compared | group_B, synthesis, citations | B-06 | no |
| 2 | C-001 DOS implied at 0.25–1% In | Stated as a 3 atom % supercell | group_D, citations | D-01 | no |
| 3 | C-001 cited for In substitution being well established | Replaced by what C-004 summarises; cross-laboratory caveat added | group_B, citations | B-05 | no |
| 4 | Plotted densities presented as probably not an independent analysis | Noted that the scaling is roughly expected | group_B, methods, synthesis | B-07 | no |
| 5 | "Holds only between x = 0 and 0.02" | Holds for x = 0.02 and 0.04 against x = 0; severity Minor | group_C, synthesis | C-02 | no (severity) |
| 6 | Probable wording slip rated Major | Severity Minor | group_C, synthesis | C-06 | no (severity) |
| 7 | "About 150 times below" rests on a value near the reading error | "Some two orders of magnitude"; source identified as a preprint | synthesis | C-01 | no |
| 8 | Reference [1] remark had no citation entry and no unverified mark | C-009 added; marked | synthesis, citations | — | no |
| 9 | Old issue I-5 (C-02, C-06) no longer Major | Moved to minor points; I-6 renumbered I-5 | synthesis | C-02, C-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in the sense that was wrong.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006, C-007, C-008 (standard-practice benchmarks behind checklist items P-12, P-15, P-16 and methods topics 2–4; no verdict rests on them alone); C-009 (the Cosmetic remark that reference [1] may be a book review).
