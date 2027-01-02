# Verification log

Done in a fresh context: yes (a separate agent with the skill, the phase files, the paper and the downloaded sources, not the reasoning behind them)
Web access: yes (cited sources were mostly read from the copies downloaded during this run)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Mutch et al. 2019 | full_text | error | unsupported | patched in A-04 and ref_26: the 10 meV gap is quoted by the source from other spectroscopy work, not its strain transport |
| C-008 | McCollam et al. 2005 | metadata | could not open | — | kept, marked unverified; only the form of Eq. 6 rests on it and the algebra was checked directly |
| C-009 | Shoenberg (book) | none | could not open | — | kept, marked unverified; the same point follows from the paper's Eq. 2 |

Valid: C-001, C-002, C-003, C-004, C-006, C-007 (6 sources). Quotations of C-001 to C-007 were matched mechanically against the downloaded texts (all found).
Record lookup (`verify_citations.py`): 8 match, 1 without identifier.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, I-1 | plus sign on the B term of n(B) | plus | (E + sgµB/2)² = M² + 2eħv²nB, solved for n | yes |
| C-07, I-1 | crossings 0.35, 0.49, 1.06, 13.9, 29.9, 37.2, 52.9, 60.1 T | same | sign changes in the deposited Fig. 3b, c curves (`check_src.py`) | yes |
| C-07 | 1.28 to 14.1 T with v = 1.01e5 | 1.28, 14.08 | roots of Eq. 2 at E = −6 meV (`check_ll.py`) | yes |
| C-03, C-07 | minimum near 4 T | 4.2 T | √(F0/c), F0 = 0.82 T, c = 0.0455 T⁻¹ | yes |
| C-04 | F0 = 1.06 T, c = 0.0448 T⁻¹; refit 1.47 ± 0.22 T | same | least squares on deposited Fig. 3a data | yes |
| defence of C-03 (new) | \|EF\| ≈ 3.3 meV | 3.24–3.28 meV | √(M² − 2eħv² × 1.06 T), with v from c | new |
| defence of C-07 (new) | no crossing below 2.25 T | 2.25, 10.55, 15.5, 31.4, 37.0, 53.4, 59.1 T at most | Eq. 2 at \|E\| = 3.24 meV, M = 5 meV, g = 27, one n = 0 level per spin, both orientations | new |
| D-05 | 0.10 me; 0.57 and 0.37 me at 35 T | 0.103; 0.575, 0.368 | (EF ± gµB/2)/v² | yes |
| D-05 | damping about 4e-7 at 0.8 T, 10 K | 3.9e-7 | χ/sinh χ, χ = 14.69 × 0.10 × 10/0.8 = 18.4 | yes |
| D-06 | ϕ/2 = 1.24, 1.14 rad on one branch | 1.24, 1.14 | π − 1.90, π − 2.00 | yes |
| D-06 | model offset about 1.4 cycles, constant | 1.40 | gµ_B EF/(eħv²) | yes |
| D-02, D-04 | single LK 4 to 30 times worse; 35 T solution with 1.4 me | 4 to 31; 1.40 me | `check_lk.py` | yes |
| C-10 | kz ≈ 3e-4 Å⁻¹ at 60 T | 3.25e-4 | πhn/(eB) | yes |
| E-03 | 1.45e16 cm⁻³ | 1.45e16 | 2 × (4π/3)kakbkc/(2π)³ | yes |
| E-04 | 6 to 50 times | 6.25 to 50 | 1.5e16/(2.4e15, 3e14) | yes |
| B-02 | extrema by polynomial degree | same | `check_bg.py` | yes |

## 3. Quotations

All 35 claim texts were matched against `paper_raw.txt` by `build_claims.py`: 28 exact, 2 as words only (D-04, E-02), 5 not found (C-02, C-03, C-07, E-03, F-01). All seven were checked by hand; the differences are hyphenation at line breaks, page breaks and displayed fractions. No misquotation or wrong location was found.

## 4. Consistency

Verdicts, severities and confidences agreed between blocks and synthesis table before the changes below; the table was updated with them and `claims.json` was built from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 | The index direction is arbitrary; read as −r, the fitted curve is exactly n(B) with EF inside the gap | no; the review said the physical sign could not give the monotonic index | answered with evidence; verdict and severity kept; wrong sentence removed | — |
| C-07 | Same reply; also valleys need not sit on crossings | no | answered with evidence: no level below 2.25 T, no re-crossing, peaks at 2.68 and 10.7 T unmatched in Fig. 3; kept | — |
| F-02 | Larger EF suppresses the Zeeman term (Eq. 3, Fig. S7); Tang's 1/B oscillations lie where the model also expects 1/B | partly | answered: the low-density regime is still not accounted for; counter-example reworded; Critical kept | — |
| F-03 | Agreement is qualitative (supplementary section 5) | yes | none | — |
| B-02 | A second sample shows similar structure; the stated third-order fit is what was used | partly, and it misapplied the section 2.4 windows to Fig. 3a | severity lowered to Minor; window statement corrected | Supplementary section 1, Figs. S1, S2, and section 9.1: non-1/B structure and persistence (B-03, B-04) stand; only a position uncertainty is missing |
| C-01 | The back-bending argument uses n ≥ 1 | no | severity lowered to Minor; sign-convention caveat added | p. 8, Eq. 3 and Fig. 3c: frequency and re-crossing of n ≥ 1 levels do not involve n = 0, so C-06 stands and C-07, C-08 fail independently |
| C-04 | EF = 6 meV agrees with other work | yes | none; physical-sign value 3.3 meV added | — |
| C-08 | Assignment is read from Fig. 3 | yes | none | — |
| C-09 | A curve F0/B − cB is nearly log-linear whatever its origin | partly | block corrected (the model is log-like only for EF in the gap, where low-field levels are absent); Major kept | — |
| C-10 | Reservoir pins EF; back-bending keeps states near EF; extrema do not move with temperature (pp. 14–15) | partly | answered in block; kept | — |
| D-02 | Two-term formula fits every field | yes | none | — |
| D-05 | The body text hedges and offers alternatives (p. 12) | yes; the Conclusion states it without hedge | none | — |
| D-06 | Chosen ϕ branch matches the model offset at low field | yes | none (field dependence is still not identified) | — |
| E-02 | Anisotropy is visible directly | yes | none | — |
| E-05 | Worded "could"; Tang's oscillations are at low field, where Eq. 3 predicts 1/B | no | severity lowered to Minor; block rewritten | p. 8 Eq. 3 and p. 14 ("could explain"), supplementary Fig. S7: the explanation holds within the model as a possibility; the unification is judged under F-02 |
| F-01 | Refs. 34 and 35 are cited | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "A monotonic fit needs a negative coefficient of B": false, since the curve is a level index if \|EF\| < M | Removed; the reply is stated and answered | group_C, 05_methods, 06_synthesis | C-03, C-04, C-07, C-09 | no |
| 2 | Section 2.4 background windows applied to the Fig. 3a positions | Corrected | group_B, 00_extraction, 05_methods | B-02 | no; Major to Minor |
| 3 | 10 meV gap attributed to Mutch et al.'s strain transport | Reattributed | group_A, ref_26, 06_synthesis | A-04 | no |
| 4 | "Preprint of ref. 34" where the published version was read and contains the statement | Reworded | group_B, group_C | B-05, C-09 | no |
| 5 | Which n = 0 crossing is spurious depends on a sign convention | Stated | group_C, 06_synthesis | C-01, C-07 | no |
| 6 | C-01 severity | Major to Minor | group_C, 06_synthesis | C-01 | severity only |
| 7 | E-05 severity and counter-example | Major to Minor | group_E, group_F, 06_synthesis | E-05, F-02 | severity only |

Final sweep: the only source error (C-005) was patched; a search of the phase files found no remaining use of the wrong attribution.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: McCollam et al. (C-008), the origin of the two-component amplitude form in D-02; Shoenberg (C-009), the named benchmark for checklist item P-9. No Critical or Major finding rests on either.
Not checked in this phase: the reference-record check of the paper's other references (refs. 32 and 39 mismatches), the background and low-priority references, and values read from figure images for Minor findings.
