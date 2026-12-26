# Verification log

Done in a fresh context: yes (a separate agent with the phase files, not the reasoning that produced them)
Web access: yes (nature.com returned 503; Crossref rate-limited some lookups)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Zhang et al., Nat. Mater. 25, 566 (2026), read as arXiv:2504.06251v1 | full_text | error | unsupported | The review said the parameter values could not be found and quoted only the title. Table 1 gives γ0 = 2.96, γ1 = 0.40, γ3 = 0.11, γ4 = 0.14 eV. Patched: statement, quotation, ref_74, A-01, synthesis §6. Status corrected. |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-012 (11 sources).

Checks made: every recorded quotation was found in the text of the copy read (all 12; C-011 before replacement matched only its title). `verify_citations.py` gave 6 matches and 6 year mismatches, each a preprint year against a published year. Crossref confirmed the published records of C-001, C-002, C-003, C-005, C-007, C-009 and C-004; C-010, C-011 and C-012 were not confirmed at the publisher.

Notice found: C-001 (Nature 655, 892) has an Author Correction dated 2026-12-18 (doi:10.1038/s41586-026-11410-w). Its text could not be opened. Phase 4 had recorded no notice. C-001 also shares authors with the reviewed paper; ref_55 had called it outside support.

C-010: the "transposed" interlayer matrix is the form for the opposite stacking chirality, not a discrepancy that bears on the paper. Wording corrected.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01 | C = 3, 4 at ΔU = +14 meV; 1 in magnitude at −14 meV | 2.997, 3.996; −1.004, −1.006 | `chern.py` checked against the Methods equations (layer potentials, t(p), T_j, Q sets) and rerun, cutoff 4, 18×18 | yes |
| A-01 | 4 at 8 and 11 meV (1.2°); 4 at 8 and 17 meV (1.4°) | same | same code | yes |
| A-01 | no chirality variant gives 3 or 4 at −14 meV | \|C\| ≤ 1.2 in magnitude | `chern_var.py`, each stack flipped, both rotation senses, coarse 12×12 grid | yes |
| A-01 (added) | source γ3, γ4 do not change \|C\| | 2.997/−1.004, 3.996/−1.006 | v3 = 0.11/2.96 vF, v4 = 0.14/2.96 vF | yes |
| ref_74 | vF = 6306.2 meV Å | 6306.1 | √3/2 × 2.46 × 2960 | yes |
| C-02 | drops of about 65, 50, 27 % | 64, 51, 27 % | 1−32/90, 1−75/152, 1−135/185 (ED Fig. 9f) | yes |
| E-05, I-4 | residuals 20/45, 6/22, 2/12 Ω | 18/43, 6/22, 1.5/11 Ω | ED Fig. 10e reread; normalized to each normal value: 0.49/0.69, 0.11/0.25, 0.03/0.13 | yes, within ±4 Ω |
| E-02 | ξ = 158 nm; Fig. 5c point ≈ 255 nm at ≈ 7.7×10^12; filling gives ≈ 4.2 | 159 nm; ≈ 253 nm at ≈ 7.75; 4.2 | (Φ0/2π×13 mT)^½; 4.56×10^12 × 3.7/4 | yes |
| E-03 | largest ratio about 70 | 71, 56, 42, 29, 22 | ξ/(10 nm/√n), Fig. 5c | yes |
| D-04 | 0.345 T at 185 mK; 0.316 T at 170 mK | 0.344; 0.316 T | 1.25 kB Tc/μB | yes |
| §7 | Φ0/2πξd ≈ 1 T | 1.1 T | ξ = 150 nm, d = 2 nm | yes |

## 3. Quotations

`build_claims.py` matched 40 of 41 claim texts exactly. D-01 was checked by hand: the only difference is a line-break hyphen ("in-/plane"); it is verbatim. Paper wording quoted in the Major blocks (D-06 Discussion phrases) was found in the text.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The synthesis Appendix A was updated for C-02 (confidence) and C-06 (verdict, confidence); the group C tally was updated. No other differences were seen.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| I-1 / C-02 | The abstract names a family: SC and HCIs occur within 2+n, and the body says openly that 2+6 shows only an anomalous Hall effect (p. 7–8). | partly | Verdict and Major kept: the sentence lists n = 6 and no 2+6 HCI is shown, so it must be narrowed. Confidence High → Medium, since a distributive reading is arguable. | — |
| I-2 / B-05 | Fig. 1b predicts an angle dependence, and C differs between 1.18° and 1.38°; n = 6 differs from n = 4, 5. | yes (B-05 alternatives; A-01) | none; synthesis now says the calculation is at positive ΔU | — |
| I-3 / D-06 | The Discussion only says the data "favors" triplet pairing, with two independent-looking lines of evidence. | yes | none: title, abstract and Introduction state spin polarization without the hedge | — |
| I-4 / E-05 | SCL states are labelled separately, the sentence is hedged ("primarily"), and nonlinear features recur across configurations. | yes (E-05, Topic 2) | none: the normalized residuals still differ by 1.4 times or more, and the abstract calls the SC "widespread", which rests largely on these states | — |

Severity was re-rated from the rubric's tests: the four Major findings stay Major.

Contradicted verdicts, all reread against the figures: C-02 kept; E-02 kept; E-03 kept; C-06 lowered. For C-06 the passage is ED Fig. 8d,e: the SCL1 region is wider at 1 T than at 0 T, which the block had not considered. The claim therefore holds for extent and not for the point of ED Fig. 8g.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-06 judged from ED Fig. 8g alone; the maps in ED Fig. 8d,e show the region widening at 1 T | Block rewritten; synthesis §4 and Appendix A | group_C, 06, claims.json | C-06 | yes: Contradicted → Partially Supported (Minor; High → Medium) |
| 2 | Parameter values said to be absent from the cited source | See section 1 | ref_74, group_A, 06, citations.json | A-01 | no |
| 3 | C-001 called outside support; correction notice missed | Noted as not independent; notice recorded | ref_55, 06, citations.json | B-01, B-05, B-07 | no |
| 4 | Interlayer matrix described as transposed without saying it is the other chirality | Reworded | ref_72, group_A, 06 | A-01 | no |
| 5 | C-02 confidence High for a judgement that could be weighed differently | Medium | group_C, 06, claims.json | C-02 | no |
| 6 | I-2 did not say its calculation is at positive ΔU | Added | 06 | B-05 | no |
| 7 | C-012 title truncated; C-001 and C-011 lacked volume and page | Completed | citations.json, 06 | — | no |

Final sweep: after corrections, a search of the phase files found no remaining statement that the parameter values are absent from C-011. No source was removed.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Not opened: the Author Correction to C-001, which may bear on the statements that cite it (B-01, B-05, B-07). Published versions of most sources were not read.
