# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found to be in error.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

Valid: C-001, C-003, C-004, C-005 (quotations found in the text read; records match). C-002 (record matches, abstract quotation re-read through OpenAlex) was read only as an abstract, which does not settle the point it is cited for in the paper, so it stays unverified.

The record lookup returned 5 matches. For C-003 to C-005 the reference text carries no title, so titles were compared by hand with the record. The published version of Ref. [7] was not opened: the publisher gave a browser check in Phase 4, and a repository copy at TIB was refused by this session's network settings in Phase 7. Its published abstract (OpenAlex) does name neutron Larmor diffraction. References of the paper that the review only checked as records and relies on for no finding are not in the citations table.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-2, D-02 | red curve maximum L = 2.91; factor 2 missing in Eq. 2 | yes | 1/(4 × 0.0858) = 2.91; Eq. 2 as printed gives 5.83; page image checked | yes |
| I-2, D-02 | Sr, Fe contribute essentially nothing | yes | structure factors from the CIF: Sr 0, Fe ≤ 0.12, O 0.5–2.9 | yes |
| I-2 | χ² 76 / 22 / 2.4 (red as drawn, red rescaled, Eq. 1) | 75.8 / 21.6 / 2.40 | weighted refit of the digitized points | yes |
| I-2 | bilayer from CIF about 86 | 86–88 | equal, 45:55 or free twins | yes |
| D-07 (was I-2) | Bmmb peaks about 39 | 39 only with a free twin ratio of about 88:12 | near-equal twins: 162–190 (width fixed), 94–102 (width free, about 2) | **no: assumption not stated** |
| D-03 | L = 2 is 2.6–3.8 times other peaks | yes | 8.7/3.4, 8.7/2.3 | yes, for equal twins |
| D-06 | ratio 3.8 predicted, 0.5 fitted | 3.8; 0.49 | 8.7/2.3; fitted heights at L = 2 and 3 | yes, for equal twins |
| D-05 | d/c 0.072–0.088 | 0.0712–0.0875 | refits with different peak sets | yes |
| C-03 | 1.11, 1.02; about 0.35 cells | yes | 1/0.90; 1/0.98; 1/(0.9π) | yes |
| C-04 | 25–40 % below | 22–29 % | 1 − 0.70/0.90; 1 − 0.70/0.98 | **no** |
| C-06 | reduced χ² about 2–3 | 2.1–2.7 from 205 K; 3.5 at 200 K; 7 at 150 K | refit of Eq. 3 | in part |
| C-09 | at least of order 100 Å | about 109 Å | 2π/(√2 × 0.025 × 2π/3.85 Å) | yes |
| E-01 | L width thirty times H width | about five times | 0.9 × 2π/20.1 = 0.28 Å⁻¹ against 0.058 Å⁻¹ | **no** |

## 3. Quotations

All 38 claim texts were matched against the paper's text: 28 exact, 7 as words only (A-02, A-05, A-06, A-07, A-09, C-04, C-08), 3 not found (B-07, C-03, C-06). The three were checked by hand: B-07 is split by a page break and figure, C-03 and C-06 contain mathematics; all are in the paper where stated. One phrase quoted from Ref. [7] ("simplest description compatible") was not verbatim and was corrected.

## 4. Consistency

`claims.json` did not exist before this phase and was built from the registry and blocks. The build found A-04, a headline claim, judged Contradicted with severity Major, which the rubric does not allow (correction 1).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | Larmor diffraction measured a lattice-parameter splitting, not nuclear shifts inside the cell; §1 asks whether "the atomic nuclei also shift", and Ref. [7] saw no superlattice reflections and could not fix the oxygen positions | partly, under Alternatives | verdict lowered to Partially Supported; severity Major kept (the framing must be narrowed but survives); confidence Medium | §1, p. 2; Ref. [7], refinement paragraph and REXS discussion |
| D-02 | The paper calls the curve "crude" and schematic, and says it does not fully capture the data | no | answered: §5 drops "crude", and §4 draws a fine-tuning inference from its d/c; a correct calculation fits far worse than the curve drawn. Major kept | — |
| D-07 | Expected Bragg intensities, with both twins, peak at L = 2; the data do not, so the bilayer form is plainly closer. The paper already says neither fully captures the data | no | verdict lowered to Partially Supported; severity lowered to Minor | §4, p. 5 ("not fully captured by the crude bilayer structure factor"). With near-equal twins the ranking holds (87 against 94 or more), so the sentence needs the caveat that neither fits and that the twin ratio matters |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Headline claim Contradicted but Major | Narrower form is established, so Partially Supported, Major; confidence High to Medium | group_A, synthesis, ref_7 | A-04 | yes |
| 2 | Bmmb χ² ≈ 39 rested on an unstated free twin ratio near 88:12; with near-equal twins the bilayer forms do better than Bragg peaks | D-07 rewritten: Partially Supported, Minor; I-2 retitled and limited to D-02; D-08 reasoning updated; blocked-by removed from D-07 and D-08 | group_D, synthesis, methods, ref_7 | D-07, D-08 | yes (D-07) |
| 3 | Twin assumption and inaccurate oxygen positions not stated for the model comparisons | Caveats added | group_D, synthesis | D-02, D-03, D-06 | no |
| 4 | E-01 compared widths in reciprocal-lattice units of different size | "thirty times" replaced by about five times in Å⁻¹ | group_E | E-01 | no |
| 5 | C-04 percentage wrong | 22–29 % | group_C | C-04 | no |
| 6 | C-06 χ² range incomplete | Stated by fit window | group_C | C-06 | no |
| 7 | Quotation of Ref. [7] not verbatim | Corrected | group_B, synthesis | B-01 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 (Ref. [6], abstract only): the paper's account of the 1960s Mössbauer result (A-05, Cannot Evaluate). No Major finding rests on it.
