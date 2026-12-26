# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the paper and the downloaded sources, but not the reasoning that produced them)
Web access: yes

Mechanical checks run in order: `verify_citations.py` on `citations.json` (11 of 11 records match; the title mismatches reported for C-005, C-007 and C-009 come from subscript markup in the Crossref titles and were compared by hand), then `build_claims.py --paper paper.txt --write` (47 of 49 claim texts matched exactly; 0 problems), then `validate_review.py`.

Scope decision: the citations table holds every source the review cites by C-id, plus the paper's references that the review names by author and comments on (triage table of Phase 1 and section 6 of the synthesis: Refs. 34, 28/29, 30, 31 and the correction notice on Ref. 14). References named only for formatting faults of the paper's list (Refs. 1/7, 2, 16/32, 23, 27) are statements about the paper, not sources the review relies on, and have no entry.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Balke et al., ACS Nano 9, 6484 (2015) | full_text | error | unsupported | Patched in place. The source shows charge-injection and electrostatic PFM artefacts in amorphous HfO2 (manuscript, description of the samples: "this sample is a good model system to show the effect of charge injection and electrostatic forces in PFM measurements"), and field-activated ionic and electrochemical responses in other oxides (SrTiO3, TiO2, LaAlO3, manganites). It does not document tip-driven electrochemistry on hafnia, nor surface raising by tip reactions. Reworded: synthesis I-1, C-01 Literature, F-05 Literature. The argument of each survives: none of the three verdicts rested on the overstated part. |
| C-007 | Shao et al., Nano Lett. 24, 1231 (2024) (Ref. 34) | metadata | could not open | — | Publisher page refused automated access (HTTP 403); no preprint found. Left unverified. The review states only that it was not read; no verdict rests on it. |

Valid: C-001, C-002, C-003, C-004, C-005 (recorded quotations found verbatim in the downloaded texts), C-008, C-009, C-010 (abstracts read from the Crossref records in this phase), C-011 (correction notice read in full in this phase) (9 sources).

## 2. Numbers

All derived numbers behind Major findings and Contradicted verdicts were recomputed (script `/root/opr-work/S0091-opus-high/verify/recompute.py`), plus five others.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| M-2, E-07, I-4: lattice-oxygen capacity | 4.2 × 10³ e⁻/nm² | 4.17 × 10³ | LSMO 3/(0.389 nm)³ × 30 nm = 1529 O/nm²; YHO 9.68/210.5 × 6.022 × 10²³ = 27.7 f.u./nm³ × 2 × 10 nm = 554 O/nm²; × 2 e⁻ | yes |
| M-2 table, σ per pass | 1.8 × 10⁴ … 2.0 × 10⁷ e⁻/nm²; ratios 4 … 4,800 | 1.77 × 10⁴ … 1.99 × 10⁷; ratios 4, 38, 954, 25, 254, 2862, 21, 424, 4770 | σ = 2I/(π a v)/e; e.g. 2 × 10⁻⁸ A /(π × 5 × 10⁻⁸ m × 4.5 × 10⁻⁵ m/s) = 2.83 × 10³ C/m² → 1.77 × 10⁴ e⁻/nm² | yes (all nine rows) |
| M-3, E-03, I-2: expansion coefficient and Δt | 0.14 per δ; −0.08 … −2.0 nm; Δδ ≈ 0.7 to match +2.8 nm | 0.135; −0.08, −0.20, −0.41, −0.81, −2.03 nm; 0.69 | (410 − 384)/384/0.5; Δt = −0.135 × Δδ × 30 nm; inputs 384 pm and 375/445 pm found in the source text (C-001, preprint SI S4) | yes |
| M-4, F-04, I-6: Clopper–Pearson 95% | 0–34, 14–79, 35–97, 69–100% | 0–33.6, 13.7–78.8, 34.9–96.8, 69.2–100% | exact binomial bounds by bisection | yes |
| M-4, F-04: Fisher one-sided | p = 0.18; 0.011; 1.1 × 10⁻⁵ | 0.183; 0.0108; 1.08 × 10⁻⁵ | 10/10 vs 6/8: C(16,10)/C(18,10) = 8008/43758; vs 4/9: 1001/92378; vs 0/9: 1/92378 | yes |
| D-04, D-06, I-2, §4 (Fig. 5D re-read at 300 dpi) | pristine mean 2.78, SD 0.09; scanned 2.39, SD 0.27; 2.30, SD 0.09 without R2; R2 = 3.08 | 2.782, 0.088; 2.389, 0.271; 2.303, 0.089; R2 3.08 | values re-read from the crop (axis 2.0–3.2): pristine 2.63, 2.92, 2.83, 2.83, 2.75, 2.79, 2.86, 2.70, 2.74; scanned 2.27, 3.08, 2.26, 2.28, 2.47, 2.25, 2.26, 2.23, 2.42 | yes |
| D-08, D-10, I-5 (Fig. 5G re-read) | pristine leaky mean 2.42, SD 0.27; F = 9.6 (5, 8), p ≈ 0.003 | 2.418, 0.270; F = 9.3, p = 0.0035 | pristine leaky 2.89, 2.26, 2.34, 2.33, 2.13, 2.56; F = s²(leaky)/s²(FE) | yes (F within reading error) |
| B-01 (Fig. 2A, 2H re-read) | scan 5 = −9 V, RMS ≈3.1 Å; scan 6 = +9 V, ≈15.3 Å | same | read from crop | yes |
| A-02 (random): Bragg d at 29.80° | "matching the quoted 2.98" | 2.996 Å (≈3.00) | d = 1.5406/(2 sin 14.90°); 2.98 Å needs 2θ ≈ 29.96° | no: off by 0.02 Å; text corrected, verdict unchanged |
| C-02 (random): share of Δh after scan 4 | ≈40% of the final value | 27–30% (≈37–43% of the scan-4 value) | (2.80 − 2.05)/2.80 = 0.27; (2.93 − 2.05)/2.93 = 0.30 | no: text corrected to ≈30% |
| E-03 (random): relative thickening | ≈7% | 8.3% | 2.80/33.65 nm (Fig. S6) | no: text corrected to ≈8% |
| B-03 (random): field under tip | 9–13 MV/cm | 9.0–12.9 MV/cm | 9 V / 10 nm, 9 V / 7 nm | yes |
| D-01, C-01 (random): S6 thickening | 2.80 nm | 2.80 nm | 36.45 − 33.65 nm | yes |

## 3. Quotations

All 49 claim texts were matched mechanically against `paper.txt` by `build_claims.py`: 47 exact. The two not matched were checked by hand and are verbatim and correctly located: D-02 (Major; p. 10, broken by the line-end hyphen in "HAADF-STEM") and C-03 (p. 7–8, interrupted by the Fig. 4 caption). Every quotation from the paper in the synthesis and in `05_methods.md` was also matched (26 strings): all found except review labels and figure labels, and one heading in M-2 that put a paraphrase ("reaction electrons produce the leakage") in quotation marks; the quotation marks were removed. "Reproducibly" and "devices exhibiting wake-up" match apart from capitalization. The recorded quotations of C-001 to C-006 were found verbatim in the downloaded source texts.

## 4. Consistency

Before this phase, verdict, severity and confidence agreed between the blocks and the synthesis table for every claim. After the changes in section 5, the blocks, the Appendix A table, section 3 headings, section 4, the counts and `claims.json` (rebuilt with `build_claims.py --write`) agree. Group A's verdict count was updated. Note: three non-headline blocks exceed the rubric's 350-word limit (A-01 431, B-01 439, E-03 461 words). A-01 and E-03 were over before this phase, and B-01 was over (≈400) before its Phase 7 severity note was added. They were not shortened; the validator does not check this limit.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | "Identical" is what matters: the variability films were processed identically, which is why their different outcomes reveal variability; the cooling step was optimized afterwards to fix it. The two statements do not conflict. | no (the block's own internal evidence concedes both can hold) | verdict lowered (Contradicted → Partially Supported); severity lowered (Major → Minor) | p. 5 (lines "films processed under identical optimized conditions … to assess device-to-device variability") together with p. 12 ("systematic optimization of the post-deposition cooling profile"): a coherent sequence of identical baseline → variable devices → changed cooling. What remains is a disclosure gap (baseline conditions never given; "optimized" describes a later re-optimized step); after it is supplied every conclusion stands as written. The process-fix conclusion is assessed under F-04 (still Major). |
| B-01 | The large change ("pronounced increase", 3.1 → 15.3 Å, Fig. 2H) does happen at +9 V in scan 6; the small change in scan 5 is not "significant" on that scale. | partly (B-01 notes the sharp rise at +9 V) | severity lowered (Major → Minor); verdict kept (Contradicted: Fig. 2E visibly roughens half the frame during scan 5 and RMS nearly triples) | Fig. 2H (largest jump in the +9 V scan 6) and p. 6 ("threshold sample bias"): the paper's conclusions use the 9 V threshold magnitude, not the polarity at onset; correcting the onset scan leaves every conclusion standing. |
| D-04 | The direction of change, which is all the conclusion uses, agrees with the figure. | partly | severity lowered (Major → Minor); verdict kept | Fig. 5D: 8 of 9 scanned regions lie below every pristine region (means 2.78 → 2.39), so "reduces … indicating oxidation" (p. 10; D-05) stands with the plotted values. The text/figure mismatch remains Contradicted; homogeneity is D-06, calibration M-5. |
| E-06 (and I-3, formerly I-4) | The largest roughening occurs at +9 V, when LSMO is the anode, as interfacial oxygen evolution requires; the polarity does not argue against the pathway. | no | answered with evidence; wording revised, verdict and severity kept | Fig. 2A/2H: onset at −9 V, largest jump at +9 V, continued growth at −9 V, so polarity is mixed and a bipolar sequence cannot single out the pathway. The finding stands on the absence of any detected O2, void or oxygen loss (Fig. 5C, S7). The bias convention is taken from Methods p. 14 ("DC bias was applied to the sample through the grounded conductive AFM tip"). |
| E-07 | "Produces leakage" means the reaction causes leakage (opens paths), not that reaction electrons are the whole current. | partly (block notes the Discussion's weaker "contributes directly") | answered; sentence added to E-07 and I-4; kept Partially Supported, Major | Under the causal reading the Faradaic budget does not apply, but no measurement links reaction to conduction; the narrower statement in the block stands. Headline narrowed → Major by rubric rule. |
| E-03, E-04 | The rise is an oxygen-deficient interfacial hafnia layer formed by vacancy transfer, which is what "equivalently, a uniform transfer of oxygen vacancies from LSMO into YHO" (p. 11) says. | yes (E-03 alternative (i), M-3) | none | — (an ≈8% thickening with no net mass source is not explained by vacancy transfer alone; composition unmeasured) |
| D-02 | The dark lenses beneath the YHO band are the gas pockets; the domes are the lifted film. | yes (block: lenses "could be voids", no t/λ or O-K) | none | — |
| D-06 | "Relatively uniform" allows one outlier; R2 may lie outside the scanned area. | yes (block alternatives) | none (borderline Major: E-04's "homogeneous" must be narrowed to 8 of 9 regions) | — |
| C-05 | The paper only says "suggest". | yes (block); the abstract (C-01, E-04) and Discussion (E-03) go on to state it firmly | none | — (the hedge is not carried into the conclusions, so the at-most-Minor rule for stated limitations does not apply) |
| B-03, C-01, F-05, F-06 | The bare film adjacent to the electrodes is the same film as the devices. | yes (I-1) | none (headline claims that hold only in narrower form are Major by rubric rule) | — |
| D-10, E-05 | The two films were chosen as extremes; the correlation is the natural first test. | yes (I-5) | none | — |
| F-02, F-04 | The 10/10 yield on the optimized film speaks for itself. | yes (I-6, M-4: p = 0.18 vs 6/8; one film) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-006 cited for tip-driven electrochemistry "on hafnia" and for surface raising by tip reactions; it shows charge injection on HfO2 and electrochemistry on other oxides | Three statements reworded; C-006 status corrected (unsupported) | 06_synthesis.md (I-1), group_C.md (C-01), group_F.md (F-05), citations.json | C-01, F-05 | no |
| 2 | A-05 Contradicted/Major although the paper's two statements are compatible | Partially Supported/Minor; block text, summary and group count revised; moved from I-7 heading to section 4 | group_A.md, 06_synthesis.md | A-05 | yes |
| 3 | B-01 rated Major although no conclusion of the paper rests on the onset polarity | Severity Minor; note added; removed from issue heading; listed in section 4 | group_B.md, 06_synthesis.md | B-01 | no (severity only) |
| 4 | D-04 rated Major although the conclusion stands with the plotted values | Severity Minor; former issue I-3 moved to section 4; issues renumbered I-3 to I-6 and references in sections 3 and 8 updated | group_D.md, 06_synthesis.md | D-04 | no (severity only) |
| 5 | Polarity "argues against" the interfacial pathway; the largest jump is at +9 V | Wording: polarity evidence is mixed | group_E.md (E-06 text and summary), 06_synthesis.md (I-3) | E-06 | no |
| 6 | E-07 did not answer the causal reading of "produces" | Sentence added | group_E.md, 06_synthesis.md (I-4) | E-07 | no |
| 7 | A-02 said 2.996 Å "matches" 2.98 Å | Stated as ≈3.00 Å, within 0.02 Å | group_A.md, 06_synthesis.md (section 2) | A-02 | no |
| 8 | C-02 "≈40% of the final value" | ≈30% of the final value | group_C.md, 06_synthesis.md (section 4) | C-02 | no |
| 9 | E-03 "≈7% thickening" | ≈8% (2.80/33.65 nm) | group_E.md | E-03 | no |
| 10 | M-2 heading put a paraphrase in quotation marks | Quotation marks removed | 05_methods.md | — | no |
| 11 | Refs. 28/29, 30, 31, 34 and the Ref. 14 correction named but not in the citations table | Added as C-007 to C-011; abstracts or notice read where reachable; C-05 now cites C-009/C-010 | citations.json, 06_synthesis.md (sections 6, Appendix B, C), group_C.md (C-05) | C-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of C-006 for tip electrochemistry on hafnia or for surface raising; C-006 is now used only for what it shows. No source was found to be nonexistent or misattributed.

Totals after Phase 7: 11 Supported, 27 Partially Supported, 9 Unsupported, 2 Contradicted, 0 Cannot Evaluate; 15 Major, 22 Minor, 1 Cosmetic; no Critical. The eight headline assessments are unchanged.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (Shao et al., Nano Lett. 2024, the paper's Ref. 34): the synthesis's note that it was not read and concerns HZO (from its title). No verdict rests on it; E-01's "assumed for Y:HfO2" would be unaffected even if it supported the coupled-redox mechanism, since its title places it in HZO.
