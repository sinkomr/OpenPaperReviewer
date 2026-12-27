# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

All four outside sources of the review (C-001 to C-004) were re-opened in this phase: the arXiv PDFs of Arnold (1506.06577v2), Han (1904.03179v3) and Ma (1809.09279v1) were downloaded again and the recorded quotations were found in their text; the Guin page (nature.com/articles/s41427-019-0116-z) answered HTTP 200 and its saved copy was checked for the quotation. The record lookup (`verify_citations.py`) returned 4 matches. Phase 1's record-check statement was re-run on its 30 identifiers: 30 matches, one with a notice (Ref. 28).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Arnold et al., Nat. Commun. 7, 11615 (2016) | full text (arXiv v2 and SI) | error in how the source was described; the quotation is valid | unsupported | patched: 04_references/ref_13.md said the source attributes the negative longitudinal magnetoresistance "in large part to current jetting" and "several samples from one batch"; the source observes a large negative MR for B ∥ I and shows that longitudinal measurements can be distorted by an inhomogeneous current (two growth batches). C-02, 05_methods Topic 4 and the synthesis had generalised this to "the known cause" of the Fig. 3 asymmetry; the source's 1.8 × 10⁴ % is a B ⊥ I value. Status set to corrected. |

Valid: C-002, C-003, C-004 (3 sources). C-002 note: ref_25.md listed "not examined for films" among the limitations "its authors state"; that is the reviewer's observation, so the line was corrected (the statement F-02 attaches to the source, a large bulk anomalous Nernst thermopower of about 6.0 µV/K at room temperature, is in the source; temperature range 60–340 K, crystal size 7.5 × 2 × 0.5 mm³ and the [111] gradient also checked). C-003: quotation found in the SI (growth section); C-004: quotation found, and the quadratic I–V, frequency and phase statements used for E-04 are in the source.

Phase 1 record statement: one word differs. Crossref's record for Ref. 28 (Szymanski et al.) reads "...synthesis of inorganic materials", the paper prints "...of novel materials". The correction notice on that record (doi:10.1038/s41586-025-09992-y, opened in this phase) concerns structure identification and "novelty" wording and says the article text was updated; the paper cites the earlier title, as background only. 01_checklist_and_references.md and the synthesis were updated.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, B-04 | 3u = 3.126 µΩ; \|ΔY\|/u = 3.99 | 3.126; 3.99 | 3 × 1.04200 = 3.1260; 4.15734 / 1.04200 = 3.990 | yes |
| B-05, B-06 | SNR 6.808; Y-dominated | 6.808; X-only 0.85, Y-only 10.9 | √(5.9593² + 60.4140²) = 60.707; √(6.9917² + 5.5346²) = 8.917; ratio 6.808. X: 5.9593/6.9917 = 0.85; Y: 60.414/5.5346 = 10.92 | yes |
| B-07 | 30 windows = 18 (1 s) + 12 (3 s) | 30 = 18 + 12 | 2×3×3 = 18; 2×2×3 = 12 | yes |
| B-02 | expected sample signal at 100 µA about 10 nV; overload signal at least 10³ larger | 1.0 × 10⁻⁸ V; 1000 | 0.10 mΩ × 100 µA = 1.0 × 10⁻⁸ V; 10 µV / 10 nV = 1000. The factor needs an overload to mean a signal above the 10 µV sensitivity, as in the review; if the 10 mV input range was exceeded it is 10⁶. Retest inset read from the 5/12 page: 0 to about −50 nV, ±10 nV. | yes (lower bound) |
| B-04, I-2 | Y/I about 55 to 60 µΩ; zero-field R about 15 µΩ at 100 K, about 2 µΩ at 2 K; ratios "4" and "30" | ratios 3.6 to 3.9 (100 K); 20 to 30 on central values, at least 12 allowing ±3 µΩ (2 K) | Fig. 3 re-read on the 400-dpi crop: 100 K dot at 0.0148 mΩ (axis 0 to 0.05 over 122 px); 2 K dot 0.001 to 0.002 mΩ, uncertain by ±0.003; Fig. 2b means 54, 58.5, 54; 2c means 59.5, 60.5, 59.5. 54/15 = 3.6; 58.5/15 = 3.9; 60/2 = 30; 60/5 = 12 | the 100 K ratio holds; the 2 K "30 times" had no uncertainty and was restated as "at least 12 times" |
| B-04 (new check) | X/I and Y/I in the same run | Y/X = 10.1 | SI Eq. S8: 60.414 / 5.9593 = 10.14; X/I = −5.96 ± 6.99 µΩ is not resolved from zero | holds without the contact assumption |
| B-04, Topic 2 | 3-mA difference is 7% of Y/I | 7.1% (7.7% of 54) | 4.157 / 58.5 = 0.071 | yes |
| D-05 | condition number of [1, g, g²], 15 temperatures, R span 3.28% | 4.8 × 10⁴ | uniform R from 1 to 1.0328, g = (1/R)/mean(1/R), numpy cond of the 15×3 matrix = 48,144; other span conventions give 45,000 to 48,000; a 2.7% span (the plotted one) gives about 7 × 10⁴ | yes |
| C-01, ref_13 | MR "about 2 × 10⁴ %" at 2 K, 9 T; about 150% at 300 K | 1.4 to 2.1 × 10⁴ % (R(0) = 0.002 mΩ); 1 to 4 × 10⁴ % for R(0) 0.001 to 0.003 mΩ; 150 to 165% at 300 K | 0.29/0.002 − 1 = 144 (1.4 × 10⁴ %); 0.42/0.002 − 1 = 209; 0.29/0.003 = 97; 0.42/0.001 = 420. 300 K: 0.25/0.10 − 1 = 1.5; 0.265/0.10 − 1 = 1.65. Readings checked on the crop (longitudinal 2 K: 0.29 at +9 T, 0.42 at −9 T; 300 K 0.25 and 0.265) | agrees in order of magnitude; the review gave no uncertainty and did not note that Ref. 13's value is B ⊥ I and that Fig. 3's orientation is not stated; both added, with a factor-two band |
| C-02, Fig. 3 | field-even transverse part about −6 mΩ at 2 K, about 15 times the longitudinal resistance | −6 mΩ; 14 to 21 times | transverse −12 (−9 T) and 0 (+9 T) ±0.5, even part (−12 + 0)/2 = −6; 6/0.42 = 14, 6/0.29 = 21 | yes, restated as 15 to 20 |
| F-03 | tokens 2.82 B, not 2.75 B | 2.8248 B | 2.753 + 0.06478 + 0.00700 = 2.8248 B; bars 656.0 + 650.9 + 560.6 + 439.6 + 199.6 + 131.3 + 73.5 + 72.9 + 22.4 + 17.5 + 0.244 = 2824.5 M; shares 97.46%, 2.29%, 0.25% (stated 97.5, 2.3, 0.2); panel b 72.4 + 18.2 + 9.4 = 100.0 | yes |
| D-01, D-02 (random) | k = +636.55 / −686.97 nV/mA² against about +640 / −690 nV at 1 mA; odd part +666.5 nV at 300 K | 636.6 and −687 at 1 mA; (640 + 690)/2 = 665 | k × (1 mA)²; (V(+B) − V(−B))/2 | yes |
| D-03, D-06 (random) | Rxx span 3.28% against about 2.7% on the plot | 2.68% (164.3 → 168.7 mV, to 250 K) | (168.7 − 164.3)/164.3 = 0.0268 | yes (the plot ends near 250 K) |
| D-06 (random) | Im V_xy^2ω changes sign at about 30 K; Re V_xx minimum at 30 to 35 K | sign change at 30 K; minimum 30 to 35 K | read on the Fig. 4 crop (M2: zero crossing between 20 and 40 K at about 30 K; M4: lowest points at about 30 to 35 K, ±5 K) | yes, within the stated ±5 K |
| D-04 (random) | normalised ratios at 3555 Hz: 1.5 (26 K), 1.18 (20 K), 1.06 (80 K), 1.0 (300 K), 0.87 (40 K) | same | read on the Fig. 4 D3 crop; A3 prints +50% and −14% | yes |
| 02, SI Fig. 7 (random) | corpus counts 119 + 97 + 59 + 56 + 2 = 333 | 333 | sum | yes |

Plot readings: the stated uncertainties hold (Fig. 3 ±5% of axis; the 2-K zero-field value is the least certain, which is why the 2-K ratios now carry a range).

## 3. Quotations

`build_claims.py --paper` matched 40 of 41 claim texts exactly; E-06 was not found only because the text extraction drops the hyphen in "agent-guided" (line break), and was confirmed by hand on p. 10. Claim locations were checked against page boundaries of the text (main text "p. n" = printed n/12, SI "p. n" = n/17): all 41 claim locations agree. The quotations inside the scrutiny blocks and the synthesis were checked by a program against the paper text, with every SI quotation of a Major finding located by page. Found and corrected:

- E-06 block: "not direct measures of experimental efficiency" is not verbatim (the SI says the counts "should not be interpreted as independent scientific reasoning steps, unique input content, or direct measures of experimental efficiency"); replaced.
- Synthesis I-1: "selected from human-defined options" is not verbatim (the text reads "selects ... from human-defined options"); the quotation was changed to the paper's words.
- Synthesis I-4: source-off "not an emergency stop" is not verbatim (SI p. 16: "do not constitute an emergency stop"; SI p. 5 figure note: "not an emergency-stop guarantee"); replaced.
- C-03 block: "I'll" was typed with a straight apostrophe (the paper's is typographic).
- Figure-panel text (Fig. 2, 3, 4 boxes) cannot be matched in the plain text; the ones used in Major findings ("AI: faster timing not qualified", "30/30 windows inconclusive", "Complex-signal SNR: 6.81 < 10", "−1 T drift check: NONPASS") were checked on the crops.
- Not matched mechanically (figure text, symbols): the Fig. 4 boxes quoted in 00_extraction.md and the D-group blocks; checked by eye on the 400-dpi crops, no discrepancy.

## 4. Consistency

Before the corrections no claim differed between its block, the synthesis table and `claims.json` (claims.json was rebuilt from the registry and blocks with `build_claims.py --write` and compared). After the corrections the Appendix A table, group summaries, section 9 table and counts were updated to the new values, and `claims.json` was rebuilt. Four claims changed value in this phase (section 5 and 6).

## 5. Defence pass

Re-rated on the rubric's tests alone. Rule used for headline claims: a headline judged Partially Supported is Major, an Unsupported or Contradicted one Critical, so a headline can leave Major only by becoming Supported.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 (headline), Partially Supported / Major | The claim is a design statement: the coordinator checks types, bounds, order and state before dispatch and logs rejections, the worker is the sole owner of the hardware, the plan is the only representation the validator accepts; the SI states the limits of "safe" itself, and the SSH channel carries "the MCP service", not a shell | no: the review treated the unspecified SSH session as a bypass without noting the caption, and counted stated SI limits and a missing optional test against the claim | verdict raised to Supported (severity none); the gaps kept as notes in the block and as a Minor bullet; I-4 removed | Methods p. 9 ("checks types, numerical bounds, requested command order and current instrument state before dispatch"; "sole owner of the live hardware sessions"); SI Fig. 3 caption (SI p. 5, "application-level validation and a durable queue", "exclusive instrument ownership"); SI Table 1 (p. 6); SI Fig. 2b caption (p. 4). The conclusion survives because the claim is about the validated path, and the stated limits (SI Table 3, p. 10, p. 16) are caveats on "safe", not undisclosed failures. |
| B-04, Partially Supported / Major | The channel is disclosed (axis Y/I; SI Eq. S4), the 3u and 1% rules are called operational choices, and the failed screen is said not to separate heating, pickup and drift | partly: the review did not say that the SI discloses the channel; it did not answer why Y is not the sample signal without the cross-figure assumption | answered with evidence: added the within-SI check (Eq. S8: X/I = −5.96 ± 6.99 µΩ, Y/I = 60.41 ± 5.53 µΩ); severity stays Major, uncertainty on the 2-K ratio stated | not lowered: SI p. 6 to 7 shows the channel but nowhere is X/I for the bracket shown, and the main text (p. 4) still concludes "a reliable resistance estimate". Would be Minor if X/I passed the same gate. |
| B-08, Contradicted / Major | The sentence says only that the longer setting was kept; the 3-s within-window values are under 5 µΩ; the figure panel says "faster timing not qualified" and "30/30 windows inconclusive" | no: the review did not note that the limit is printed in the figure panel and caption and that the headline verb is "evaluates" | severity lowered Major to Minor; verdict stays Contradicted | Fig. 2d panel text and caption (p. 5), SI p. 8 to 9; p. 2 "evaluates trade-offs". The conclusion that matters (B-09) survives in the narrower form that the comparison was made and left unqualified. The verdict stays because the SI states the opposite of "sufficiently long for reliable statistics" ("neither a timing setting nor a net time saving was qualified"). |
| B-09 (headline), Partially Supported / Major | Each verb is illustrated: two settings withheld, an overload cleared, two time constants compared | partly: the review wrote that the trade-off was "contradicted", but the headline says "evaluates" | text corrected (evaluated but left unqualified); stays Major under the headline rule, resting on B-04 and the single recovery example | Fig. 2d panel (p. 5) and SI p. 8 to 9 for the timing part |
| C-03, Unsupported / Major | The selection is shown (step-3 box); the paper says the curves are unprocessed; the caption has the trends "used to select appropriate analyses (step 3)" | no: the claim has a part that is shown, which rule 2 says to judge separately | verdict changed to Partially Supported; severity lowered to Minor (the gap is carried by C-06) | p. 4 ("have not been anti-symmetrized or symmetrized, respectively"); Fig. 3 caption ("without transverse anti-symmetrization or longitudinal symmetrization"; "the resulting trends are used to select appropriate analyses (step 3)"); p. 9. Stated three times, so the limitation is the paper's own. |
| C-06, Unsupported / Major | The claim describes the loop, the final answer is deliberately hedged, Fig. 3 is an illustration | yes, in the block (one survey shown, refined data absent, carrier question open) | none; blocked-by C-03 removed, as the claim fails on its own account | p. 4 only answers the unprocessed-curves part; "This example highlights QUANTA’s automated reasoning loop" and "Using the refined data" go past what is shown. |
| E-01 (headline), Partially Supported / Major | Every bound the review lists is stated by the paper, in the main text as well as the SI | no: the review cited these bounds as the reason for the verdict | verdict raised to Supported (severity none) | p. 2 ("human confirmation remains required for high-risk actions and physical interventions"), p. 4 ("from human-defined options"), p. 7 ("Automation also currently ends at operations that can be controlled electronically", "human researchers must remain responsible for the scientific interpretation"), SI p. 2 ("not a generic unattended campaign scheduler"). Decisions by rule against agent are left to E-04. |
| E-03 (headline), Partially Supported / Major | "Generalizable" means a modular architecture used on two materials and two measurement types; the SI itself says there is no held-out evaluation | yes, in the block and I-1 | none | SI p. 13 states the limit, but the abstract goes on to say the results "establish" generality, so the paper's conclusion ignores its own limit; Major stands. |
| E-04 (headline), Partially Supported / Major | "Show how ... can advance" is a capability statement; adaptive steps are documented (Fig. 2a, SI Fig. 4, Fig. 4) | yes | none | No passage answers the baseline point: Methods p. 10 defines a comparison and reports none; SI p. 13. |
| I-1 (E-03, E-04) | as for E-03 and E-04 | yes | E-01 removed from the issue | as above |
| I-2 (B-04, B-09) | as for B-04 and B-09 | yes | B-08 removed from the issue; Y/X check and uncertainty added | as above |
| I-3 (C-06; C-03) | as for C-03 and C-06 | yes | C-03 moved to Minor | as above |
| I-4 (A-02) | as for A-02 | no | issue removed (A-02 now Supported); its content is a Minor bullet | as above |

Other severities re-rated on the rubric's tests (the Minor, Cosmetic and Cannot Evaluate findings): none needed to rise; each is a caveat, missing uncertainty or correction after which the conclusion stands. No finding is Critical, and none could be on the evidence (no headline claim fails with no narrower form standing).

Headline rule check (rubric: Unsupported or Contradicted headline gives Critical, Partially Supported headline gives Major): 10 headline claims, A-01, A-02, D-07, D-08, D-09, E-01, E-02 Supported; B-09, E-03, E-04 Partially Supported / Major. `build_claims.py` reports no violation.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-02 rated Partially Supported / Major although the paper specifies the validated path and states the limits of "safe" itself; SSH point speculative | Supported, none; Minor bullet; I-4 removed | 03_scrutiny/group_A.md, 02_claims_registry.md (tier reason), 06_synthesis.md, claims.json | A-02 | yes: Partially Supported to Supported |
| 2 | E-01 rated Major on limits the paper states in its main text | Supported, none | group_E.md, 06_synthesis.md, claims.json | E-01 | yes |
| 3 | B-08 severity Major for a limit shown in the figure panel and SI; "trade-off contradicted" extended to B-09 | severity Minor; B-09 and I-2 reworded | group_B.md, 06_synthesis.md, claims.json | B-08, B-09 | severity only |
| 4 | C-03 judged as one block although its first sentence is shown | Partially Supported / Minor; C-06 blocked-by removed | group_C.md, 06_synthesis.md, claims.json | C-03, C-06 | yes |
| 5 | ref_13.md: source over-described (jetting, batches); jetting generalised as "the known cause"; MR comparison without uncertainty or orientation caveat | corrected in ref_13.md, C-01, C-02, 05_methods Topic 1 and 4, synthesis; C-001 set to corrected | 04_references/ref_13.md, group_C.md, 05_methods.md, 06_synthesis.md, citations.json | C-01, C-02 (verdicts unchanged) | no |
| 6 | ref_25.md: "limitations its authors state" attributed a reviewer observation to the authors | corrected | 04_references/ref_25.md, citations.json (note) | F-02 | no |
| 7 | 2-K ratios given without uncertainty ("30 times"; MR "about 2 × 10⁴ %"); "15 times" | restated with ranges | group_B.md (B-04), group_C.md, synthesis, ref_13.md | B-04, C-01, C-02 | no |
| 8 | Non-verbatim quotations (see section 3) | replaced | group_E.md, 06_synthesis.md, group_C.md | E-06, E-01, C-03 | no |
| 9 | Phase 1 said all record titles agree and the Ref. 28 notice was not opened | Ref. 28 title difference and notice recorded after opening it | 01_checklist_and_references.md, 06_synthesis.md | none | no |
| 10 | Several scrutiny blocks above the rubric's word limit once defence passes were added; B-02 and D-06 were already over | blocks shortened to 350 words (headline 600) | group_A, B, C, D .md | A-02, B-02, B-04, B-08, C-03, C-06, D-06 | no |
| 11 | Appendix A, section 9 and counts | rebuilt after changes 1 to 4 | 06_synthesis.md | A-02, B-08, C-03, E-01 | n/a |

Final counts (claims.json): 23 Supported, 12 Partially Supported, 3 Unsupported, 1 Contradicted, 2 Cannot Evaluate; severities: 5 Major, 12 Minor, 1 Cosmetic, 0 Critical, 23 none.

Final sweep: after corrections, a search of every phase file (00 to 06) found no remaining use of a source marked as an error: the over-statement of Ref. 13 ("known cause", "attributed ... to current jetting", "one batch"), the "limitations its authors state" line for Ref. 25 and the three non-verbatim quotations no longer occur.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among C-001 to C-004. Not opened and not relied on for any verdict: the vendor documents (Refs. 23, 24: "learned from instrument manuals" in A-02 is unchecked), the book (Ref. 11), the 1958 paper (Ref. 12), Ref. 15 (Yang et al., jetting in the planar Hall effect; the better-matched source for a Hall geometry), the published version of Ma et al., and the statement of a symmetry rule in D-06, which is the reviewer's recollection and is marked Low confidence in the block. Not checkable: the archived evidence bundle, the field orientation of Fig. 3 and whether Fig. 2 and Fig. 3 share contacts (the review states these as limits).
