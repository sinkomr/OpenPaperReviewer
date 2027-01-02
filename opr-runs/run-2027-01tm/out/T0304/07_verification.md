# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open.

Valid: C-001 to C-015 (15 sources). The record check on the first run gave 14 matches and 1 mismatch (C-015, first author missing from the reference text). The author was added; the second run matched all 15. This was a completeness fix to a reference, not an error in what the source was cited for.

Opened or searched again in this phase: the downloaded arXiv texts behind C-002, C-003, C-004 and C-008; the abstracts of C-005 and C-014. The others were checked against the quotation and URL recorded in Phase 4.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-2, C-09, C-11 | 18.96 matches 19.0 Å (0.2 %) | 0.21 % | (19.0 − 18.96)/19.0 | yes |
| C-09 | planar MHK 8 % larger | 8.4 % | 20.6/19.0 − 1 | yes |
| C-06 | 18.96 Å = √21 × 4.138 Å | 18.96 | 4.5826 × 4.138 | yes |
| A-04, A-06 | cells √19, √21; 23.41°, 10.89° | same | 3²+2²+3·2 = 19; 4²+1²+4·1 = 21; atan(√3/4), atan(0.866/4.5) | yes |
| C-01 | 0.8 % | 0.83 % | (18.1 − 17.95)/18.1 | yes |
| F-02 | 0.46, not 0.53; 0.33 | 0.463; 0.328 | 0.77 × 80/133; 0.77 × 74/174 | yes |
| D-04 | 2.03 nm = 20.3 Å | 20.3 | 2.03 × 10 | yes |
| A-11 | 9.5 % less area | 9.5 % | 1 − 19/21 | yes |
| A-12 | about 0.02 ML | 0.0205 | 1/(283.7 Å² × 0.172 Å⁻²) | yes |
| B-05 | 2.3-3.0° | 2.3, 3.0 | 12.5 − 10.2; 13.2 − 10.2 | yes |

## 3. Quotations

All 54 claim texts were matched mechanically against paper_raw.txt: 53 exact. A-01 was not matched only because "self-assembly" breaks across a line; checked by hand, verbatim. Quoted phrases in the synthesis, scrutiny blocks and reference files were also searched in the paper and source texts. The unmatched ones were one false match of the search pattern and abstract quotations from C-005, C-006, C-001 and C-009, which are not among the downloaded texts.

## 4. Consistency

No difference in verdict, severity or confidence between scrutiny blocks, Appendix A and claims.json after the corrections (claims.json rebuilt from the blocks).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | DCA barely sticks alone, so the ordered layer needs Fe; pure DCA packs unlike a metal-DCA trimer; cell fits DFT | no | answered in the block and I-1; confidence High to Medium; severity stays Major | Methods p. 16 (low sticking) and C-003; neither is a measurement of Fe on this surface |
| B-02 | Worded as an assignment; the clover motif is the known M(DCA)3 appearance | partly | none; the assignment carries A-01 and C-13 | — |
| B-06 | Both phases give the same motif on a sample LEED shows to be mixed | yes | none | — |
| C-13 | 18.1 Å fits 17.95 Å DFT and the literature close-packed cell, and no MHK model fits it | yes (composition still open) | none | — |
| C-09 | Hedged to "our analysis"; twisted model should look chiral and does not | yes, I-2 | none; no image is simulated for the twisted model | — |
| C-11 | "No match" means cell and appearance together | yes | confidence High to Medium; the reading is debatable | p. 13 |
| C-12 | B is easier to make and more stable than DFT allows, so something more is needed | yes, I-2 | none; the twisted two-metal model is still open | — |
| D-02 | It is only further support, against planar lattices that were actually reported, all larger than 19.0 Å | partly | verdict Unsupported to Partially Supported; severity stays Major (it bears on the headline C-09) | p. 14 and p. 12-13: the narrower statement that phase B is not a planar, unstrained MHK holds; the twisted model is not covered |
| C-10 | Only "suggested", the missing mechanism is stated, and the Conclusion does not assert it | no | severity Major to Minor | p. 13 ("we could not find a stabilization mechanism") and Conclusion p. 15: phase B is left unassigned, so no conclusion rests on C-10 |
| A-08 | Missing rate is a reporting gap; no conclusion names a rate | no | severity Major to Minor | Abstract and Conclusion p. 15 claim two phases without a recipe; Fig. 2a-d shows both, so they stand once the rates are added as a clarification |
| A-09 | Observed on one mixed sample, so preparation is the same for both | yes (minority phase fading first) | none; the ordering is restated as a result on p. 7 with no data | — |
| C-08 | The argument is offered conditionally in the discussion | no | severity Major to Minor; confidence High to Medium | p. 13 rejects the twisted model the sentence is drawn from and p. 15 says the structure "may require" registry; the Conclusion says only "influenced by" substrate effects, and no structural assignment depends on C-08 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The pure-DCA assembly in C-003 was cited without saying that the source contrasts it with the metal-coordinated lattice; the paper's low-sticking remark was not addressed | Both added | group_A.md, ref_56.md, 06_synthesis.md, citations.json | A-01 | no |
| 2 | A-08, C-08, C-10 rated Major | Rated Minor (section 5); I-3 now covers A-09 only, I-4 moved to section 4 | group_A.md, group_C.md, 06_synthesis.md | A-08, C-08, C-10 | no (severity) |
| 3 | D-02 Unsupported although a narrower statement holds | Partially Supported | group_D.md, 06_synthesis.md | D-02 | yes |
| 4 | D-13 Contradicted, but the introduction does say the central metal sets interaction and alignment; only adsorption sites are absent | Partially Supported, still Cosmetic | group_D.md, 06_synthesis.md | D-13 | yes |
| 5 | Reference 60 described as the "optB88-type" paper only | Described as a vdW-DF exchange-functional paper | group_D.md | D-09 | no |
| 6 | C-02 did not give its strongest evidence | Added that 17.95 Å is the optimised cell | group_C.md | C-02 | no |
| 7 | C-015 reference lacked an author | Added | citations.json | — | no |
| 8 | Phase 5 note "No verdict changed" could be read as covering this phase | Reworded | 05_methods.md | — | no |

Final sweep: no source was marked as an error, so no phase file uses one.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several sources were confirmed from abstracts or arXiv versions only, as listed in Appendix C of the synthesis.
