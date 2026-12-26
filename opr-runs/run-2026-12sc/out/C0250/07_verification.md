# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open among those a finding rests on. C-008 and C-009 were already marked unverified (record only) and remain so.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). Records of all nine entries matched in verify_citations.py (C-005 to C-007 titles compared by hand against the record). C-001 and C-002 were checked against the saved arXiv copies; C-003 to C-007 against the OpenAlex abstracts. The C-001 quotation was replaced by the sentence that carries the threshold the review uses.

## 2. Numbers

Recomputed from the paper's equations and parameters, and from the vector data of Figs. 5a, 5b re-extracted in this pass.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02, I-1: Cs at 71, 75 K | 0.998, 0.980 | 0.9982, 0.9795 | Eq. 5 | second value corrected to 0.979 |
| E-02, I-1: J at 71, 75 K | 0.093, 0.012 | 0.093, 0.012 | J(T), TJ 65.32, ΔJ 6.08 | yes |
| E-02: change without Cs | 3×10⁻¹⁰, 0.005% of 6.1×10⁻⁶ | 3.0×10⁻¹⁰; 6.15×10⁻⁶ at 27 K | Eqs. 8-10 on a fine grid | yes |
| E-07: reference films | at most 0.01% and 0.4% | 0.013%, 0.40% of χ at the lowest plotted T | same | yes |
| C-04: R at 85, 86 K | 12.0, 13.9 Ω | 12.0, 13.9 Ω | calibration fitted to the plotted AH curve (rms 0.02 Ω) | yes |
| C-04: ΔU, 85-86 K | about 1.5×10⁻²⁰ J | 1.47×10⁻²⁰ J | least squares of ln R on 1/T | yes; ratio to 2.71×10⁻²¹ is 5.4 |
| C-04: other windows | none below 1.4×10⁻²⁰ J, 66-88 K | 86-88 K 1.1×10⁻²⁰; 89-93 K 2.3×10⁻²¹ | same | no as worded; restated for windows centred on 85.5 K (1.47 to 1.63×10⁻²⁰ J) |
| C-04: needed change in R | 2.7% | 2.7% | 2.71×10⁻²¹ × 1.368×10⁻⁴ / kB | yes |
| C-05: AH slope | 2EJ(0) I1/I0, about 1.7×10⁻²⁰ J | 1.70×10⁻²⁰ J | derivative of ln Eq. 6; EJ(0) 1.81×10⁻²⁰ J, x 1.08 | yes |
| C-05: 2EJ at 85, 86 K | 2.75, 2.36×10⁻²¹ J | 2.75, 2.36×10⁻²¹ J | ħIc(T)/e | yes |
| E-07, I-5: Figs. S1c, S2c | model off plot; −1.0 against −0.75×10⁻⁶ | same | page 15 rendered at 250 dpi | yes |
| B-01, C-01, E-06: residual rms | about 0.4 Ω each | Gaussian 0.23 Ω, AH 0.43 Ω | 30-150 K | Gaussian value corrected |
| B-04: Cs at 92 K | about 0.05 | 0.051 | Eq. 5 | yes |
| B-05: measured 10-90 width | 12.3 K | 12.2 K | digitized data | yes |
| B-06: dR/dT at 95 K | inset −1, data +0.2 Ω/K | +0.2 Ω/K; inset seen at about −1 | local linear fit; Fig. 3a | yes |
| D-02: model-data gap at 27 K | 0.4×10⁻⁶ (7%) | 0.46×10⁻⁶ (8%) | 6.15 − 5.69 | corrected |
| Appendix C: panel (b) scale 1.14 | scale needed | not needed | panel (b) axis re-read | no; statement corrected |

## 3. Quotations

All 33 claim texts were matched by build_claims.py: 21 exact after the fix below (20 before), 10 as words only, 2 not found. The words-only matches and the 2 (B-09, C-02, split by the page layout) were compared by hand with the layout text. D-04 and D-05 lacked a comma ("thin, disordered"); corrected in the registry and the blocks. Quotations in the synthesis match.

## 4. Consistency

claims.json was rebuilt from the registry and the blocks; verdicts, severities and confidences agree with the synthesis table (checked by validate_review.py).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 | The product Cs J expresses that screening needs connectivity, and Tc0 − TJ relates the two transitions | yes, I-1: the separation is between two independently fitted parameters; Cs changes nothing | none | — |
| E-03 | Both mechanisms and both data sets are discussed side by side as complementary (Sec. V) | yes, E-03: no shared quantity has any effect except Tc0 in λ(T) | none | — |
| C-04 | The fit used a different or wider interval than 85-86 K | partly | answered with evidence (windows centred on 85.5 K) | — |
| C-05 | The paper calls the barrier an effective value because EJ varies with T (Sec. IV B) | yes: the data side of the comparison still does not hold | none | — |
| B-04 | Sec. III A: the relation holds within the assumptions of the model | yes: the conclusions treat Cs as a physical growth of superconducting volume | none | — |
| C-02 | Sec. IV B calls 92 K an effective scale within the assumed form | yes: Sec. V and Fig. 7 use it as the local-pairing regime | none | — |
| D-02 | Sec. IV C calls the connectivity description phenomenological | yes: Fig. 7 assigns phase coherence to TJ | none | — |
| E-04, E-05 | Fig. 7 is labelled schematic | yes, E-04: the abstract states the regimes as results | none | — |
| E-06 | Sec. V calls the two descriptions complementary and effective | yes: the conclusion still states combined effects | none | — |
| E-07 | Sec. IV C: the model captures the transition region only | no | answered with evidence: Cs has no effect in that region | — |

Severities re-rated on the rubric's tests: unchanged.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Cs(75 K) rounded to 0.980 | 0.979 | 06, group_E | E-02 | no |
| 2 | "No window between 66 and 88 K below 1.4×10⁻²⁰ J" does not hold for every such window | restated for windows centred on 85.5 K | 06, group_C | C-04 | no |
| 3 | Residual rms given as 0.4 Ω for the Gaussian fit | 0.2 Ω (AH 0.4 Ω) | 05, group_B, group_E | B-01, E-06 | no |
| 4 | Panel (b) said to need a 1.14 scale factor | digitization statement rewritten | 06 | C-04 | no |
| 5 | Missing comma in two claim texts | added | 02, group_D, claims.json | D-04, D-05 | no |
| 6 | 27 K misfit 7% | 8% | group_D | D-02 | no |
| 7 | I-3 attributed the one-half threshold partly to the paper's statement | reworded | 06 | B-04 | no |
| 8 | [23] said to support the AH formula from its abstract | narrowed to what the abstract says | 06 | C-01 | no |
| 9 | Reply about the transition region not answered; NbTiN curve wording | added; reworded | 06, group_E | E-07 | no |
| 10 | C-001 quotation did not contain the threshold | replaced | citations.json | B-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (Presland relation, used by the paper in B-08; the review takes the formula as the paper gives it) and C-009 (reference [53], listed only as not read). No Critical or Major finding rests on either.
