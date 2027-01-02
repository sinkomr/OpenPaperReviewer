# Verification log

Done in a fresh context: yes
Web access: yes (used for the record lookup; sources were re-read from the copies saved during the review, not downloaded again)

## 1. Sources

No source had the result error or could not open.

Valid: C-001 to C-010 (10 sources). `verify_citations.py` gave 10 record matches. Each recorded quotation was found in the saved copy. Two quotations (C-005, C-010) were labelled as from the abstract but are from the main text; the label was corrected. Versions read are in `citations.json`; C-004, C-007, C-009 and C-010 were read as preprints only.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02, I-1 | factor 0.42 at 14.1 nm | 0.422 | G = 4π/(√3·14.1) = 0.515 nm⁻¹; d = 1.675 nm; exp(−0.862) | yes |
| E-02, Topic 4 | factor 0.23 at 8.4 nm | 0.235 | G = 0.864 nm⁻¹; exp(−1.447) | yes |
| E-02 | overstated 2.4 and 4 times | 2.37, 4.25 | 1/0.422, 1/0.235 | yes |
| C-06 | factor 2.7, about 9 standard errors | 2.70, 8.9 | 11.6/4.29; 7.31/√(0.7² + 0.43²) | yes |
| C-04 | factor 2.5 | 2.45 | 16.6/6.77 | yes |
| A-03 | θ ≈ 0.40° for ε = 0.0163 | 0.40° | λ(0.40°) = 14.08 nm; λ(0) = 15.34 nm | yes |
| D-02 | intensities 1 and 0.15 | 0.148 | 1/(1 + (12/5)²) | yes |
| D-08 | height change about 0.8 Å | 0.81 Å | ln 6/(2 × 1.1) | yes |
| E-10 | about 1.5 meV | 1.47 | 3.5 × 0.42 | yes |

Values read from figures were checked again on 300 dpi renders for ED Fig. 9 (all panels), SI Fig. 4 (Chern numbers) and Fig. 5b: all agree with the review.

## 3. Quotations

All 46 claim texts were matched with the paper's text: 41 exact, 1 as words only, 4 not found. The five that were not exact (F-01, D-06, E-12, F-03, F-04) were checked by hand and are verbatim; line-break hyphenation and reference superscripts defeat the match. Six claims carried the wrong page (C-03 to C-06, D-03, E-03), now corrected.

## 4. Consistency

After the changes below, `build_claims.py` reports no problems, and the synthesis table was updated for the two claims that changed (C-06, E-09).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | Fig. 5b and p. 5 give ~1° | partly | answered with evidence: STM alone does not place it | — |
| C-06 | Consistency is of presence and order of magnitude; all values are printed | no | verdict lowered, severity lowered | p. 9 ("roughly on the same order of magnitude", said of D1), Methods p. 24, ED Fig. 9: every tip line sees the modulation on D3, so existence and the on/off contrast stand |
| D-02 | Orbitals are cuts of three model minibands (p. 29, Fig. 5e) | no | answered: separations are below the measured width | — |
| E-01 | Deformation terms are neglected with reasons; the competing study does not test imprinting | partly | answered with evidence: no estimate is given | — |
| E-02 | V1 is tied to experiment and can absorb the factor | yes, in the block | none: it cannot at all angles | — |
| E-03 | SI 5 states that V1 is matched to experiment | yes | none: the agreement is still presented as explaining the data | — |
| E-09 | "can carry" at "large negative D" holds for ξ = 0 at −0.84 V/nm | no | answered with evidence [C-001]; confidence High to Medium | — |
| E-12 | A charge-neutral moiréful reference predicts no modulation (p. 28) | no | answered: valid only if no other source exists | — |
| F-02 | Every STM device falls on the transport side expected; SI p. 63 explains the two sample sets | partly | answered in the block; the angle gap remains | — |
| F-03 | Worded "suggesting" | partly | answered: SI p. 64 states it more strongly | — |
| F-04 | Opens "Our results thus suggest"; exceptions allowed (p. 14–15) | partly | answered in the block | — |
| F-05 | The abstract rests on imaging plus simulation | yes | none: "topological" is still model only | — |

Severity was re-rated on the rubric's tests. Only C-06 changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-06 rated Contradicted and Major although no conclusion depends on the size that differs | Partially Supported, Minor, Medium; main problem I-4 moved to the minor points and I-5 renumbered I-4 | group_C.md, 06_synthesis.md, claims.json | C-06 | yes |
| 2 | E-09 counted the Fock sign reversal against \|C\| = 1 and did not answer the −0.84 V/nm case | Argument corrected; transport evidence added; confidence Medium | group_E.md, 06_synthesis.md, claims.json | E-09 | no (confidence only) |
| 3 | Wrong pages | p. 9, p. 10, p. 12 | 02_claims_registry.md, group_C.md, group_E.md, claims.json | C-03 to C-06, D-03, E-03 | no |
| 4 | D-01 gave the filling range as about −8 to 9.5 | About −7 to 9.5 in ED Fig. 9 | group_D.md | D-01 | no |
| 5 | Two quotations labelled "abstract" | "main text" | ref_56.md, ref_77.md | none | no |
| 6 | PDF abstract section of the extraction was empty | Filled | 00_extraction.md | none | no |
| 7 | "published treatments" for works that include preprints | "other theory papers" | 06_synthesis.md | E-02 | no |
| 8 | Defences not answered in the blocks | Added | group_B.md to group_F.md, group_C.md | B-03, C-06, D-02, E-01, E-09, E-12, F-02 to F-04 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Limits that remain: four sources were read as preprints only; the supplement of C-002 was not opened; background references of the paper were record-checked at most and no finding rests on them.
