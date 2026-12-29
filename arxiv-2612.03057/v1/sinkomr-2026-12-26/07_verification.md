# Verification log

Done in a fresh context: yes (a separate agent with the phase files, not the reasoning behind them)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Priya et al., arXiv:2610.12044 | full_text | error | unsupported | patched: the "rhombus- or hexagonal-shaped" description is of the κ-CuBr and κ-CuNCS samples, not the Hg salt; statement corrected, F-02 verdict unchanged |
| C-010 | Sari et al., Solid State Phenom. 345, 47 (Ref. [9]) | abstract | could not open | — | entry added as unverified; A-04 stays Cannot Evaluate |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-009 (8 sources). Records of C-001 to C-009 match the registries (verify_citations.py: 9 matches); the C-010 record was found by a Crossref search. Quotations for C-001 to C-005 and C-007 to C-009 were matched against the copies; C-006 against the abstract served by OpenAlex.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02 slopes, B and A | −0.14 to −0.17; −0.026 to −0.035 G/Oe | same | a/(4π(1−N)): 4π(0.214) = 2.69, 4π(0.219) = 2.75; a = −0.37…−0.455, −0.072…−0.095 | yes |
| E-02 ratio | 4–6 | 4–6.5 | ratio of the above | yes |
| E-02 type-A, runs of Fig. 3(a) | — | 0.035–0.039 G | 0.095/2.75 × 1 Oe; 0.072/2.75 × 1.5 Oe; loop maximum 0.021 G | contradiction confirmed |
| E-02 type-B at the loop minimum | consistent | 0.59 G at about 4 Oe | 0.147 × 4 = 0.59 | yes |
| D-07 values at 0.625 | ZFC −0.60 to −0.675; FC −0.36 to −0.46 | same (Fig. 3(d) re-read) | ratios to type-A: ZFC 1.8–2.6, FC 2.3–4 | yes |
| D-10, 2.4 Oe | −0.73 expected, −0.85 shown; FC −0.37, −0.49 | −0.74, −0.85; −0.37, −0.49 | a/(1−N−Na), N = 0.786, a = −0.38, −0.11; colours re-read | yes |
| B-05 cuboid N | 0.81, 0.80 | 0.811, 0.795 | 4ab/(4ab+3c(a+b)) | yes |
| B-05 masses | 2.2, 1.45 mg | 2.29, 1.53 mg | 1.8×1.8×0.28 and 1.8×1.3×0.26 mm³ × 2.52 | no, corrected |
| B-05 effect on type-A χint | under 0.005 | about 0.03 | a = −0.085: −0.298 (N = 0.781), −0.328 (N = 0.81) | no, corrected |
| C-04 difference | 0.10 ± 0.09 | same | 2.70−2.60; (0.08² + 0.04²)^½ | yes |
| C-01 uncertainties | 0.04, 0.03 | 0.038, 0.032 | relative errors in quadrature | yes |
| E-05 | 1.33 | 1.33 | 0.811/0.609 | yes |
| E-03 | 14–23 Oe | same | 3/0.214, 5/0.214 | yes |

## 3. Quotations

All 38 claim texts were compared by build_claims.py: 35 exact, A-01 and F-08 as words only, E-05 not found. All three were checked by hand: they differ only by hyphenation or by a page break and figure caption in the text file; E-05 is verbatim across the Fig. 4 caption.

## 4. Consistency

No disagreement found between blocks and synthesis table before the corrections; claims.json was built from the blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-07 Critical | onsets recurred on more crystals (Sec. 2); "proxy" is practical guidance | partly | answered with evidence: no count, values or repeated shielding; kept Critical | — |
| B-01 | the companion uses the same sorting | yes | none | — |
| B-04 | the statement reports replication | yes | none | — |
| C-04 | Raman gives the same ordering (Sec. 3.1); only a comparison is claimed | no | answered with evidence (difference several times smaller); kept Major, since Hg content is one of the two stated aims (Sec. 1) | — |
| D-01, D-05 | Sec. 3.2 defines Tc and separates onset from the 4.3 K midpoint | yes | none: the values still cannot be read from T/Tc plots | — |
| E-02 | the sentence reports Fig. 4 faithfully | no | answered with evidence (Fig. 3 conflicts); kept Contradicted, Major, as the type-A magnetometry is internally inconsistent | — |
| E-05 | the argument survives with any ratio well above 1.3 | partly | verdict lowered to Partially Supported, severity to Minor | Sec. 3.2 (about three times smaller at 2 K) with Fig. 3(a), (b): temperature alone still does not explain the difference, so the conclusion stands once 30 is replaced |
| F-01 | two crystals differ strongly | yes | none | — |
| F-02 | worded "appear to"; companion diffraction on the same habits (Sec. 4) | partly | kept Major, Medium: measured crystals not identified; adverse reading of C-007 removed | — |
| F-06 | "resemble" compares volume fraction, and [15] does report full volume | no | verdict lowered to Partially Supported; severity kept Major | Sec. 4, "Earlier studies reported a partial superconducting volume ... whereas full-volume crystals ...": the comparison is one of volume, which holds; the link to the two forms does not |
| F-08 | follows if F-02 and F-07 hold | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-007 described as finding rhombus- or hexagonal-shaped Hg-salt crystals | statement corrected | group_F, ref_14, synthesis, citations | F-02 | no |
| 2 | F-06 Contradicted although [15] supports full volume | Partially Supported | group_F, ref_8, ref_15, synthesis | F-06 | yes |
| 3 | F-06, F-07 omitted that the crystals of [8] were rhombic, and that [6] lists [8] as ambient full volume; F-07 omitted the 30–50% figure that favours the paper | added | group_F, synthesis, ref_8, citations | F-06, F-07 | no |
| 4 | E-05 Contradicted, Major | Partially Supported, Minor | group_E, synthesis | E-05 | yes |
| 5 | D-06 High confidence despite the Fig. 3 / Fig. 4 conflict | Medium, conflict stated | group_D, synthesis | D-06 | no (confidence) |
| 6 | B-05 masses and type-A sensitivity to N miscomputed | corrected | group_B, methods, synthesis | B-05, D-06 | no |
| 7 | Ref. [9] had no table entry and was reported as not reached | record found, abstract read, entry C-010 | group_A, triage, synthesis, citations | A-04 | no |
| 8 | C-04 did not answer the Raman reply | answered | group_C | C-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (Ref. [9]), on which A-04 turns; only its abstract was read. The paper's references [1], [2], [4], [12], [13] were not opened and no verdict rests on them. The closeness of the Hg M and S K lines (C-03) is from recollection. C-006 was read as an abstract.
