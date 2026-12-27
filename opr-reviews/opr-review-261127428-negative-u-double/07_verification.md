# Verification log

Done in a fresh context: no (the tool provided no sub-agent facility in this run, so the whole method, including this phase, ran in one agent; the checks below were done by re-opening sources and re-reading the paper rather than from memory).
Web access: yes

Run history: this run was interrupted by a usage limit after Phase 0 (run.json, prompt.md and 00_extraction.md had been written; 00_extraction.md was checked and found complete, ending with its Summary section). It was resumed in the same agent context from Phase 1, as instructed by the orchestrating session. No phase was redone.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Erlandsen et al., Nano Lett. 22, 4758 (2022) (paper's Ref. 28) | none | could not open | none | kept as unverified; C-08 rests on it only for the suppression of superconductivity and is given Low confidence |
| C-010 | Vaz et al., PRMaterials 4, 071001 (2020) (paper's Ref. 51) | metadata | could not open (content not read) | none | kept as unverified; D-06 judged on the arithmetic only |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources). All records were rechecked with `scripts/verify_citations.py citations.json` (9 matches, 1 without identifier). Quotations were rechecked against text fetched directly: C-001 and C-002 from nature.com HTML, C-003, C-006, C-007, C-008 from the arXiv API abstracts, C-004 from the arXiv PDF text, C-005 from the arXiv HTML.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05 | |U| = 34.7 ± 9 µeV | 34.7 µeV; ±9.0 | 1.5 × 57.88 µeV/T × 0.4 T; sqrt(0.25² + 0.0667²) = 0.259 → 9.0 | yes |
| C-05, E-04 | QD2 |U| ≈ 95-178 µeV | 95.5-178 | 1.5 × 57.88 × 1.1 = 95.5; × 2.05 = 178 | yes |
| B-07 | α12/α11 = 3.7; fit 3.0 | 3.69; 3.0 | 9.6/2.6; 7.5/2.5 | yes |
| B-07 | slope −0.27 to −0.33 | −0.27; −0.33 | −2.6/9.6; −2.5/7.5 | yes |
| D-02, E-01 | Δ02−20 ≈ 144 µeV for t = 80, |U| = 35, W = 0 | 143.5 | −17.5 + sqrt(306.25 + 25600) = −17.5 + 160.96 | yes |
| D-02 | measured 109 µeV gives t ≈ 63 | 62.6 | sqrt((109 + 17.5)² − 17.5²)/2 = sqrt(16002 − 306)/2 | yes |
| D-05 | |W| ≈ 7-28 µeV for W/U = 0.2-0.8 | 7-28 | 0.2 × 35; 0.8 × 35 | yes |
| D-06 | lSO ≈ 19.5 nm | 19.5 nm | (7.62 eV Å² / 1.3) / 0.030 eV Å = 195 Å | yes |
| E-02 | D ≈ 0.555 at U/t = −0.44 | 0.555 | 0.5 + 0.44/(2 sqrt(0.1936 + 16)) = 0.5 + 0.0547 | yes |
| E-04 | |U|/t = 0.44 ± 0.11 | 0.44 ± 0.11 | 35/80; sqrt((8/35)² + (10/80)²) = 0.26 | yes |
| E-04 | D ≈ 0.72 at |U|/t = 2 | 0.724 | 0.5 + 2/(2 sqrt(4 + 16)) | yes |
| E-06 | GaAs U/t = 23-50 | 22.7-50 | 500/22; 500/10 | yes |
| Topic 4 | kBT ≈ 3.4 µeV at 40 mK | 3.45 µeV | 86.17 µeV/K × 0.04 K | yes |
| B-01 | kBT ≈ 1.7 µeV at 20 mK | 1.72 µeV | 86.17 × 0.02 | yes |
| Fig. S5 readings (C-04) | blue BP 2.05, 1.9, 1.1 ± 0.2 T; QD1 values down to −0.87 ± 0.2 T; ~10 negative | re-read from a 200 dpi render of SI p. 4 | visual | yes (read from plotted points, ±0.05 T) |

## 3. Quotations

All 42 claim texts were compared programmatically with `pdftotext -raw` output of the PDF (hyphenation and punctuation folded): 40 matched as continuous strings; A-03 and C-08 span a page break interrupted by a figure caption and were checked by eye as verbatim. D-03's √ symbol is lost in extraction and is noted in the registry. E-06 quotes a table row as it extracts. Quotations from the paper inside the scrutiny blocks (S7 sentences, Discussion sentence on E-03, Conclusion phrases) were checked against the text.

## 4. Consistency

`claims.json` was generated from the registry and the scrutiny verdict blocks by script, and the synthesis Appendix A table was compared with it by script: no differences in tier, verdict, severity or confidence. Counts: 23 Supported, 13 Partially Supported, 2 Unsupported, 4 Contradicted, 0 Cannot Evaluate.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-04 | S5 says BP "do[es] not depend significantly" on resonance; outliers come from fits disturbed by nearby resonances, and the weighted average is standard | yes, in C-04 and Topic 3: the claim includes "between the two QDs", the QD2 points sit 3-8σ above the mean, and QD1 points scatter beyond their own error bars, so the weighted-average uncertainty does not represent the data | none |
| C-05 | the value is an average of many independent estimates | yes, in C-05: the average is of estimates that disagree beyond their errors, and is applied to both dots | none |
| D-03, D-04 | the measured width at the degeneracy is even narrower than predicted for zero splitting, so any splitting must be small; "negligible" means unresolved | yes, in D-03, D-04 and Topic 4: S7 itself says no bound follows; "small" relative to |U| is not shown at a ~100 µeV linewidth | none |
| D-07 | W = 0 and tSO = 0 are the extracted values within resolution | yes, in D-07: values without bounds are assumptions, and Table II states them as values | none |
| E-01 | "reproduced" means the qualitative features, which match | partly: accepted as the strongest reading; the main text says "excellent agreement" and the zero-field gap differs by ~30% | none (verdict already reflects the narrower reading) |
| F-01 | "oxide host" was meant as complex oxide | yes, in F-01: the wording is general; the narrower reading is a different claim the paper does not establish | none (severity corrected to Critical under correction 7) |
| F-03 | "establish … as hosts" means an existence proof, which one device gives | yes, in F-03: existence is the strongest reading accepted; the platform wording, without yield, goes beyond it | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-003 described as "stable from millikelvin to room temperature" from a tool summary; the abstract says stable "upon thermal cycling" to room temperature | wording corrected and verbatim quote substituted | 04_references/ref_25.md, citations.json | B-03 | no |
| 2 | C-008 quote in citations.json was a tool paraphrase, not verbatim | replaced with the verbatim abstract sentence | citations.json | F-01 | no |
| 3 | Registry header gave the claim count as 37 | corrected to 42 | 02_claims_registry.md | none | no |
| 4 | E-03 marked headline in the registry, although it is not in the abstract or conclusion | marked headline: no (severity stays Minor on the merits) | 02_claims_registry.md, group_E.md | E-03 | no |
| 5 | C-04 block attributed both +0.76 and +0.65 T points to Fig. S5b | corrected panel attribution and count of negative points | 03_scrutiny/group_C.md | C-04 | no |
| 6 | D-02 was marked headline, double-counting the abstract's parameter-extraction sentence, which is registered as D-07 (headline, Partially Supported, Major). The validator flagged that a headline Partially Supported claim must be Major. On the merits, the specific value t = 80 ± 10 µeV is a Results-section number, not a headline claim; the abstract-level claim is D-07. | D-02 marked headline: no; severity stays Minor | 02_claims_registry.md, claims.json, 06_synthesis.md (removed from the headline table) | D-02 | no |
| 7 | F-01 was a headline claim (it is in the Conclusion's summary of what is new) judged Contradicted but given severity Major. The rubric's rule is that a headline claim that does not stand is Critical; the narrower "complex-oxide" reading is a different claim that the paper does not establish, so it cannot carry a Major. The validator flagged it; the change is made because the rubric's definition applies to this claim on its merits, not to clear the check. The Critical finding concerns the novelty wording only and is resolved by a citation and rewording; no physics claim depends on it. | F-01 severity Major → Critical; synthesis 3.1, 3.2, 8 and Appendix A updated | 03_scrutiny/group_F.md, 06_synthesis.md, claims.json | F-01 | severity changed (verdict unchanged) |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-009 (paper's Ref. 28): that B⊥ = 200 mT suppresses superconductivity (C-08, Low confidence).
- C-010 (paper's Ref. 51): the αR ≲ 30 meV Å input to D-06 (the arithmetic was checked; the input was not).
