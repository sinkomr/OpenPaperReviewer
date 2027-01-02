# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error and none cited for a finding could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

Valid: C-001 to C-011 (11 sources). DOI records for C-001 to C-010 were looked up with `verify_citations.py` (10 matches); C-011 was added in this phase, because the paper's reference [27] was read in Phase 4 without an entry, and its quotation was checked against the downloaded arXiv copy. C-001 and C-004 are abstract only (the abstracts were fetched again here). C-002, C-003 and C-006 were reread in the downloaded arXiv copies; the quotations for C-005, C-007 to C-010 were checked against the downloaded copies.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05 | qnest − qCDW = (0.25, 0.25, 0) | same | 0.75 − 0.5; h+k+l is not an even integer | yes |
| C-05 | arrows span 0.75 per component | same | 0.375 − (−0.375) | yes |
| C-05 | inner nodes differ by 0.25 | same | 0.125 − (−0.125) | yes |
| C-05 | Table S3 (0, ±0.25) equals tetragonal ±(0.125, 0.125) | same | a_M = a − b, b_M = a + b gives h = (k_aM + k_bM)/2, k = (k_bM − k_aM)/2 | yes |
| C-05 | SM Fig. S8 conversion off by two | same | monoclinic 0.5 = tetragonal 0.25 per component for this cell | yes |
| D-02, I-2 | bands overlap before the shift | about −80 meV | 40 − 120 meV | yes |
| E-02 | 0.35 meV, 4 % | same | 9.36 − 9.01; /9.01 | yes |
| E-09 | monoclinic peaks higher | yes | Fig. S11(e) at 300 dpi: about 2.8/2.4, 6.9/6.4, 10.6/9.9 THz (black/red) | yes |
| B-02 | J2 differs by a third | same | (0.6 − 0.4)/0.6 | yes |

## 3. Quotations

All 36 claim texts match the paper's text exactly (`build_claims.py`). The source quotations listed in `citations.json` were compared as described in section 1.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks; the synthesis tables were updated to match. Group summaries for B and E were recounted.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 | SM Fig. S8's conversion (monoclinic 0.5 = tetragonal 0.5) puts the inner nodes exactly qCDW apart; or a supercell makes the vectors equivalent | partly | answered with evidence: the conversion does not fit the √2×√2 cell or Fig. 3b's zone; in that zone qCDW is a reciprocal vector and the four clusters are distinct points. Opposite charges within a cluster remain unexcluded and are stated | — |
| C-06 | "Potential", and p. 4 calls confirmation future work | yes | none; the caveat does not cover the premise, which is stated as demonstrated | — |
| D-02 | SM S3B searched both phases for nodes; p. 4 gives distortion and orbital splitting | partly | answered: no monoclinic result is tabulated, U changes too | — |
| D-06, F-02 | Z4 = 0 in the insulator and Weyl points in the metal | yes | none | — |
| E-04 | No softening at q = 0.45 (or 0.55 at 95 K), 130 K point at 0.5 matches neighbours, longitudinal modes unmoved, calculation has no imaginary mode | partly | answered in I-3; the transition-temperature range at qCDW is still unmeasured and the calculation has U = 0 in the metal | — |
| E-03 | Neighbouring q and longitudinal data show nothing | yes | none | — |
| E-08 | U = 0 is argued from metallic screening (Methods); the insulating calculation with U shows no condensation | yes | none; the instability in question is of the metallic structure | — |
| D-01, D-03, D-04 | Calculated contrast; Z4 reported; earlier work supports the gap | yes | none | — |
| B-04 | Bond angles, equal valence, J unchanged across the MIT | no | answered with evidence ([29], C-006) | — |
| B-06 | The attribution is accurate ([17] is quasi-1D) and SM S3C argues a chimney is not strictly 1D; the Peierls exclusion rests on phonons | no | verdict lowered to Unsupported; severity lowered to Minor | p. 3 sentence and SM S3C (attribution correct); abstract and conclusion rest the exclusion on phonon condensation, so no conclusion changes |
| E-09 | Only the wording is reversed: a softer metal has more entropy, which suits a metal at high temperature | no | severity lowered to Minor | Fig. S11(e) gives the corrected direction; abstract and p. 5 conclusion do not use the entropy argument |

Also checked outside the Critical and Major findings: E-02 (SM S1 gives about 0.2 meV instrumental accuracy and calls the 0.45 meV elastic shift instrumental) and E-06 (Fig. 4d has a second low point at q = 4.25).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-06 called Contradicted; the paper's attribution to [17] is accurate and only the inference fails | Unsupported, Minor, Medium | group_B, ref_17, 06, claims | B-06 | yes |
| 2 | E-02 called Contradicted without weighing the instrumental uncertainty | Partially Supported, Medium | group_E, 06, claims | E-02 | yes |
| 3 | E-06 said linearity rests on one point; Fig. 4d has two | Partially Supported, Medium | group_E, 06, claims | E-06 | yes |
| 4 | E-09 rated Major though no conclusion rests on it | Minor | group_E, 06, claims | E-09 | severity only |
| 5 | C-05 did not deal with the SM Fig. S8 reading that would give qCDW | added to the block and I-1 | group_C, 06 | C-05 | no |
| 6 | D-02 omitted that SM S3B reports a node search set up for both phases | added | group_D | D-02 | no |
| 7 | B-04, E-04 lacked the authors' strongest replies | added | group_B, 06 | B-04, E-04 | no |
| 8 | E-10 lacked [29]'s own reading of the pressure data | added | group_E, ref_29, citations, 06 | E-10 | no |
| 9 | [27] had no citation entry | C-011 added | citations, ref_27, 06 | none | no |
| 10 | Verification line said partial though every source relied on is confirmed | all | 06, run.json | none | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-001 and C-004 were read as abstracts only, and C-002, C-003, C-006, C-008, C-010 and C-011 as arXiv versions.
