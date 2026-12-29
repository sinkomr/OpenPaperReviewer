# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened; `citations.json` holds all 19.

Valid: C-001 to C-019 (19 sources). The record lookup gave 19 matches after C-016's identifier was changed from the arXiv id (record year 2002) to the journal DOI (record year 1999). Quotations for C-001 to C-016 were matched mechanically against the source texts saved in this run's work folder; C-017 to C-019 were checked against abstracts read through Europe PMC. C-002 was reread at the passages behind A-01, G-01, G-02 and G-03: all four descriptions agree with arXiv v1. The journal version of C-002 was not opened. C-019 was added: the synthesis mentions Ref. 15 and its correction. Corrections on record (Refs. 15, 44) and the addendum on C-017 were not read, and no finding rests on them. The other references of the paper listed in Phase 1 were checked for their records only, and no statement of the review rests on their content.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, I-1: zero crossings | 132-165; 135-161; 124 to above 150 K | 132-165; 135-161; 124-513 (median 159) | marker positions from the Fig. 4 vector data, rerun of the linear fits over 33 windows each; markers checked against a 300 dpi render | yes |
| B-03, C-05: midpoints | 104, 92, 108 K | 104, 92, 108 K | halfway between 50-80 K mean and mean at and above 125 K, linear interpolation | yes |
| C-05: separation at about 2 GPa | 40-50 K; about 20 K | 44 and 50 K; 20 K | 132-88, 132-82; 108-88; Tρ(1.97) = 132.0 - 22.3×1.97 = 88.1 | yes |
| C-05: ambient midpoint below Tρ | about 27 K | 25-28 K | 129 to 132 minus 104 | yes |
| C-02: slopes | -20.1(1.2), -25.7(1.4), -22.5(1.6) | -20.2(1.2), -25.6(1.4), -22.5(1.6) | unweighted linear fits to the Fig. 1 values in 00_extraction.md | yes |
| B-07 | -1.3 K/GPa, 136 K | -1.31, 136.2 | equal-weight fit to four Tcr points | yes |
| G-02 | about 185 mT | 185.9 mT | 0.87/0.66 × 141 | yes |

## 3. Quotations

All 39 claim texts were matched against paper.txt: 36 exact, 1 as words only (D-01, Tρ symbol), 2 not matched (E-01, F-05). The two were checked by hand and are verbatim apart from line-break hyphenation ("Oxygenisotope", "preexisting"). Source quotations are covered in section 1.

## 4. Consistency

`claims.json` was built from the registry and blocks. No difference in verdict, severity or confidence between blocks and the synthesis table was reported by the scripts after the corrections below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | Tcr is defined as the extrapolated end of the f1 fall and called a broad crossover; GPS and GPD differ by 7 K and this is stated. | yes, in B-03 | none. The stated 7 K does not cover the 30-40 K between definitions, and the abstract quotes the value without the rule. | — |
| C-05 | With the paper's definition the separation is 44 K or more, and Sec. III.D says Tcr is less precise. | yes, in C-05 and I-1 | none. The number depends on a definition whose effect is not stated. | — |
| F-05 | Sec. V.A rests the support on theory together with diffraction and the proposed polar structure; Sec. VI says "qualitatively consistent" and that symmetry is not established. | yes, in F-05 | none. The abstract attributes the support to the theory comparison, which does not discriminate. | — |
| D-01 | The claim is no corresponding reconstruction, meaning none that is resolved: fields are smooth through Tρ(p) at two pressures and f1, f2 show no tracking step. Subtler changes are left open. | partly | verdict Partially Supported to Supported (severity Major to none), confidence Medium. A missing numerical limit stays as a minor note in synthesis section 4; D-02, resting on the same data, was already Supported. | Sec. V.B ("absence of a detectable reconstruction"; weakly coupled instabilities not excluded); Sec. V.C; last sentence of the abstract. The claim as worded asserts no more than the data show. |
| D-03 | The claim is limited to a substantial redistribution and says disfavor; Fig. 6e,f shows that strong moment differentiation changes the field distribution markedly. | partly | verdict Partially Supported to Supported (severity Major to none), confidence Medium. The narrower statement the review had offered amounts to the claim itself. | Sec. V.B (a sufficiently strong modulation would modify the fields; weak coupling not excluded); Fig. 6e,f; Sec. VI. |
| A-01 | Diffraction shows about 4% La4Ni3O10; the paper says minority-phase responses were identified separately in Ref. 10; the two high-field lines lie well above the unfitted structure. | no: the review said the analysis did not mention it | severity Major to Minor; verdict stays Contradicted, because "only" a 4% impurity disagrees with the 10-15% polymorph the cited source reports from muSR. | Sec. II.C (minority-phase responses, Ref. 10) and Fig. 2d,e (doublet near 124-143 mT, unfitted structure near 95-115 mT). A-04, B-02, B-06 and the Tρ comparison stand; what is needed is a statement of phase content and a check fit. |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-01 rated as failing for want of a detection limit that the claim does not require | Supported, none, Medium; reading and summary rewritten; moved from main problems to minor note | group_D.md, 06_synthesis.md | D-01 | yes |
| 2 | D-03 likewise | Supported, none, Medium | group_D.md, 06_synthesis.md | D-03 | yes |
| 3 | Review said the paper's analysis does not mention the minority phase; Sec. II.C refers to minority-phase responses in Ref. 10 | wording corrected; severity Minor; former I-4 moved to section 4 with its figure | group_A.md, 05_methods.md, ref_10.md, 06_synthesis.md | A-01 | severity only |
| 4 | "The two scales move apart under either definition": with the midpoint they cross (28 K below Tρ to 20 K above) | reworded | group_C.md | C-05 | no |
| 5 | C-05 depends on B-03 for its failure but listed no blocker | "Blocked by: B-03" added | group_C.md | C-05 | no |
| 6 | "f1 stays at 0.084-0.108 up to 105 K" omitted the lower limit of the range | "from 50 to 105 K" | 06_synthesis.md | B-03 | no |
| 7 | Topic 7 said standard practice requires an availability statement and cited two unopened sources | abstracts opened; wording limited to what they recommend | 05_methods.md, 06_synthesis.md | none | no |
| 8 | Synthesis listed unopened checklist benchmarks by name; Ref. 15 had no citation entry | names removed; C-019 added | 06_synthesis.md, citations.json | none | no |

Headline assessments for D-01 and D-03 changed from "established in part" to "established". Major findings went from four (I-1 to I-4) to two (I-1, I-2).

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-002, C-001 and several others were read as arXiv versions, not the journal versions.
