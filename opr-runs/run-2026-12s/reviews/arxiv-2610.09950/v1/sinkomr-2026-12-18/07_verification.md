# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the paper, not the reasoning behind the review)
Web access: yes

## 1. Sources

The record lookup (`verify_citations.py`) matched all 12 records (first author, year, title) before and after the repairs. Sources 1 to 12 were collected from phases 1 to 6; no source cited in a phase file was missing from the table.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Lee et al., Appl. Phys. Lett. 102, 112410 (2013) | abstract (Crossref record, opened in this run) | error | unsupported (in part) | The abstract gives a near-linear threshold in the anisotropy field and in an in-plane field applied along the current; it does not treat a transverse field, which is how the review used it (C-01, D-01, D-02, synthesis I-1, 05_methods). Patched: the statement is narrowed to a supporting analogy, the argument rests on the paper's own model numbers. Status `corrected`. |

Valid: C-001 (full text, open access page opened; quotation and the logic-section details of ref_39 confirmed, including 1.5 mA inputs, ±0.6 kOe bias, reset pulse, NOT from NAND; the introduction's "up to thousands of times" sentence confirmed), C-002 (abstract only: the Crossref record was opened and its quotation, "as low as 4 × 10^7 A/cm^2", matches; the publisher page is closed, no preprint exists; the substrate and conditions stay unconfirmed, as the review already says), C-007 and C-008 (arXiv abstracts opened; quotations match) (4 sources). C-003, C-004, C-005, C-009, C-010, C-011, C-012 remain `unverified` (record only); no Major finding rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-01 | 9.7 and 12.9 times | 9.69; 12.94 | 4×10^7/4.13×10^6; 4×10^7/3.09×10^6 | yes |
| B-03 | same factor for 30 and 40 mA; 0.97 μm² | 1.337 vs 1.333; 0.971 μm² | 4.13/3.09; 30×10^-3 A/3.09×10^6 A/cm² = 9.71×10^-9 cm² | yes |
| D-01, C-01, I-1 | 500 Oe is 50 times 10 Oe | 50 | 500/10 | yes |
| D-02, I-1 | model current densities 35 to 85 times the measured | 37 to 84 for λ ≤ 0.3 (small: 1.15 to 1.75×10^8 over 3.09×10^6 = 37 to 57; large: 3.15 to 3.45×10^8 over 4.13×10^6 = 76 to 84). Fig. 4(f) re-read at 300 dpi agrees with the recorded values. At λ = 0.4 the small threshold (3.05×10^8) gives 99 | ratios as shown | yes, for λ ≤ 0.3; the range is wider for larger λ (noted here, not an error) |
| D-02 | asymmetry 0.49, 0.33, 0.06 for λ = 0, 0.3, 0.4; measured about 0.3 | 0.489, 0.327, 0.062; 0.304 | (L − S)/(L + S) with L, S = 3.35, 1.15; 3.45, 1.75; 3.45, 3.05; measured (37.5 − 20)/57.5 | yes |
| C-01, I-1 sensitivity | centre shift 33% of mean at 500 Oe = 0.065%/Oe; measured 1.1 mA/Oe = 4%/Oe; ratio about 60 | 32.7%, 0.0654%/Oe; 1.13 mA/Oe, 3.9%/Oe; ratio 60 | (3.45 − 1.75)/2 = 0.85 over mean 2.6; (12 − (−5))/15 mA/Oe over 29 mA; Fig. S6(b) re-read at 300 dpi (centres +12 and about −4 to −5 mA, ±3) | yes as arithmetic. Two hidden assumptions, now stated in the text: the model's average slope over 0 to 500 Oe is taken as its slope at 10 Oe (not simulated), and the ratio depends on λ (about 40 at λ = 0, over 300 at λ = 0.4) |
| F-07 | 20 to 40 μJ per pulse | 21.3 μJ at 30 mA, 39.7 μJ at 40 mA | R = 442.5 + 53.5(I/40)² Ω (Fig. S5 re-read: 442.5 Ω at 0, 496 Ω at ±40 mA); P = I²R = 0.43 W and 0.79 W; E = P × 50 μs | yes |
| B-01 | switched signal about 1.2% of saturated AHE; a third of the low-field step | 1.17%; 0.32 | 0.016/1.37; 0.016/0.05 (Fig. 2f re-read: ±8 mΩ, 16 mΩ peak to peak; the 1.37 Ω and 0.05 Ω are read from Fig. 1c, which shows offset curves, so these are readings to about ±10%) | yes |
| B-08 | PHE change for a 10° rotation about 1.7 mΩ | 1.69 mΩ | 28 × (1 − cos 20°); Fig. 1(d) PHE amplitude about ±0.03 Ω | yes |
| B-01 | Oersted field about 0.75 Oe | 0.75 Oe | H = Jt/2 = 4×10^10 A/m² × 3×10^-9 m/2 = 60 A/m = 0.754 Oe | yes |
| C-06 | slope 1.1 mA/Oe | 1.13 | see above | yes |

## 3. Quotations

`build_claims.py --paper` found 36 of 39 claim texts exactly and 3 (C-03, D-01, E-06) only when symbols and numbers are ignored. I checked these three by hand against the paper text: C-03 (subscripts on Hx and Hy), D-01 (the ± signs and Heff) and E-06 (a page number, "14", falls inside the sentence) are verbatim. No claim text was missing. Locations: two were wrong and are fixed. F-07 sits on p. 15 (the Conclusions are all on p. 15), not "p. 15-16". C-01's text is verbatim only from the Discussion (p. 14); the Abstract words it "Combined experiments and macrospin simulations reveal that the asymmetric switching originates from an in-plane effective field Hy", so its location now says so. Quotations of the paper inside the Major blocks (D-01, D-02, F-05, F-07, C-01 and the S6, S4 and p. 8, 10, 14, 15 passages) were read against the text. Quotations from sources: C-001 "five basic logic gates …" and the "up to thousands of times" sentence, C-002 abstract sentence, C-006 abstract sentence, C-007 and C-008 abstract sentences all match what was opened. Not matched mechanically and not checked by hand: the short quotations in Minor blocks (none belongs to a Major finding).

## 4. Consistency

All 39 claims have the same verdict, severity, confidence and tier in the scrutiny blocks, in Appendix A of the synthesis and in `claims.json`, as built by the script (compared by a script on the table rows; no difference). The only change is D-02 (Major to Minor), made in the block and in the synthesis together (Section 5); `claims.json` was rebuilt afterwards. The five headline claims are the same in the registry, `claims.json` and Section 9 of the synthesis. The two Contradicted verdicts (D-01, E-04) each have a basis in the paper. The wording of when the modelled asymmetry vanishes differed between blocks (λ of 0.5 in C-01 and the synthesis, 0.7 in D-02 and D-03); the figure shows 0.05 at λ = 0.5 and zero within the reading error from 0.7, and both places now say that.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | The Hy origin does not rest on the simulation: the mirror-symmetry argument (p. 6) and the compensation experiment (S6, 10 to 15 Oe cancels the offset; Fig. 2b,c show 5 to 10 Oe field shifts) establish it, and the simulation is meant to show how Hy produces the two thresholds (Fig. 3) | yes (block C-01 and I-1 say the experiment stands and the model does not carry weight) | none; severity re-rated Major. The headline sentence names the macrospin simulation as evidence, and its quantitative support is 50 times off in field; a narrower form (symmetry plus S6 for one stack) stands, which is Major by rubric rule 4 | p. 6 and S6 for the part that stands; Figs. 3, 4 and p. 8-9 for the part that does not |
| D-01 | Hx and Hy in the model are "effective in-plane exchange fields" (p. 8) used "to simulate", not stated to equal the measured 10 Oe; a macrospin with Hk = 4 kOe needs hundreds of Oe to show any shift, so the choice is an illustration | partly: the block lists "illustration at exaggerated fields; the paper does not say so" as an alternative | none; Major kept. The paper offers the 500 Oe as the Fe field and its own S6 gives about 10 Oe for the same field; if the model is only an illustration, the "macrospin simulations reveal" of the headline claim must be narrowed, which is what the Major test asks | p. 8-9 (the statement itself) against S6 |
| D-02 | The next sentence limits the claim to what it checks: "both the switching polarity and the bias direction agree with the experimental results shown in Fig. 2(e)" (p. 10); at λ = 0.3 even the relative asymmetry (0.33) is close to the measured about 0.3 | partly: the block lists the sign agreement and the 0.33 against 0.3, but rates the scale mismatch as a failure of the claim | severity lowered, Major to Minor (verdict kept, Partially Supported). The scale mismatch is real, but its consequence for a headline claim is already carried by C-01 and D-01; for D-02 itself it is a caveat after which the claim stands in the scope the paper gives it | p. 10, "Figures 4(a)-4(d) show the simulated switching curves …": polarity and bias direction agree with Fig. 2(e); Fig. 4(f) and Fig. 2(e) for the asymmetry values |
| F-05 | "These results" refers to this stack; Sections S6 and p. 14 name the coupling field between Fe and MCA as the source; DMI is addressed on p. 14 | yes (block F-05: strongest reading is the one-stack statement; DMI dismissed without a test; [39] read) | none; Major kept. "the physical origin of asymmetric magnetization switching" is general, the evidence is one stack, so only the narrower form stands (rule 4) | p. 14 ("our results do not indicate signatures of DMI …", no data) and Abstract |
| F-07 | The Discussion hedges the point ("this approach could enable SOT-MRAM architectures …", "highlighting the potential of this structure for CIM", p. 14-15) and states that programming needs an external field "which may limit device scalability" (p. 15); "pathway" is not a claim of a demonstrated product | partly: the review cited the p. 15 limitation but not the hedges; now added to block F-07 and I-2 | answered with evidence (hedges and the limit located, and shown to be dropped in the Conclusions: "establish", "viable pathway toward efficient"); severity kept Major. The Conclusions go on to ignore the stated limitation, so the "at most Minor" rule for stated limitations does not apply; the sentence needs narrowing to device-level reconfigurable logic, and every experimental conclusion stands. This is the closest call of the five | p. 14-15 Discussion (hedged) against p. 15 Conclusions (unhedged) |

Severity changes: D-02 Major to Minor (above). No verdict changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Lee et al. (C-006) cited for a near-linear dependence of the threshold on "the in-plane field", applied to the transverse Hy; the abstract concerns a field along the current | narrowed to a supporting analogy for a field along the current, stated that the abstract does not treat a transverse field; the 0.35% figure that was first drafted from a recalled formula was not kept | 03_scrutiny/group_C.md, group_D.md, 06_synthesis.md, 05_methods.md, 01_checklist_and_references.md, citations.json (status corrected, error unsupported) | C-01, D-01, D-02 | no |
| 2 | The "60 times more sensitive" figure stated without its assumptions | stated that it compares an average slope over 0 to 500 Oe, assumes linearity, and depends on λ (about 40 at λ = 0, over 300 at λ = 0.4) | 03_scrutiny/group_C.md, 06_synthesis.md | C-01 | no |
| 3 | Inconsistent λ at which the modelled asymmetry vanishes (0.5 in C-01 and the synthesis, 0.7 in D-02, D-03) | both now say: 0.05 at λ = 0.5, zero within the reading error from 0.7 | 03_scrutiny/group_C.md, 06_synthesis.md | C-01 | no |
| 4 | F-07 located at "p. 15-16"; it is on p. 15 | corrected | 02_claims_registry.md, 03_scrutiny/group_F.md, claims.json (rebuilt) | F-07 | no |
| 5 | C-01 located at "Abstract; Discussion", but its text is verbatim only from the Discussion; the Abstract words it differently | location and block now say so | 02_claims_registry.md, 03_scrutiny/group_C.md, claims.json | C-01 | no |
| 6 | F-07 block and I-2 answered the p. 15 limitation but not the hedged Discussion text | added the hedging passages and where the Conclusions drop them | 03_scrutiny/group_F.md, 06_synthesis.md | F-07 | no |
| 7 | D-02 rated Major although the paper scopes the claim to polarity and bias direction and the relative asymmetry agrees at λ = 0.3 | severity Minor; reasons in the block, in a Section 4 bullet and in the Appendix A row; I-1 heading updated | 03_scrutiny/group_D.md, 06_synthesis.md, claims.json | D-02 | severity only |
| 8 | [39] reading in Phase 4 missed that it proposes an on-chip in-plane nanomagnet to remove the external field | added to ref_39 and to the F-04 block (supports the existing statement that the new element is field-free operation after a preset, and that [39] is not named) | 04_references/ref_39.md, 03_scrutiny/group_F.md | F-04, E-06 | no |
| 9 | Notes on C-001 and C-002 in the citations table did not reflect what was opened | notes updated (Phase 7 reading; the abstract does not name the substrate) | citations.json | F-01, F-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of C-006 as support for the transverse-field sensitivity, and no claim of "p. 15-16" or of a λ of 0.5 at which the asymmetry vanishes; no source marked as an error remains in use in its original form.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 and C-004 ([38], [37]; F-02, Cannot Evaluate), C-005 ([43]; A-05, Cannot Evaluate), C-009 ([40]; second source of F-03, which also rests on C-001), C-010 (Liu et al. 2012; named benchmark of an ad hoc checklist item only), C-011 ([44]; cited by the paper for the symmetry condition in C-02, which the review judged by derivation), C-012 ([41]; A-02, which also rests on C-002 at abstract level). No Critical or Contradicted verdict rests on an unverified source; the Contradicted verdicts (D-01, E-04) rest on locations in the paper.
Not resolved: the conditions of the benchmark in C-002 (substrate, field, pulse width, definition of J) are not available, so F-01 stays at "9.7 to 12.9 times against the best value of [42], conditions unknown".
