# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the review folder and the paper, not the reasoning behind them)
Web access: yes, with some hosts blocked by network policy

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | PI Ceramic lifetime test document | none | could not open | — | stays unverified; host blocked again in Phase 7 |
| C-004 | Pertsch et al., ACTUATOR 2006 P11 | none | could not open | — | stays unverified; the Phase 4 search is logged, not repeated |

Valid: C-001, C-002, C-005, C-006, C-007 (5 sources). Their quotations were matched mechanically against the downloaded texts (all found), and the statements attached to C-001, C-002, C-005 and C-006 were checked in those texts. C-005 and C-007: `verify_citations.py` reports the JACoW DOIs as not found because Crossref holds no record; both redirect from doi.org to the JACoW proceedings site, and the identifiers are kept with a note. C-001 and C-006 match their arXiv records.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, amplitude ratios at 275 Hz | 2.0, 1.9, 2.0; B2 1.4 | same | 18.8/9.6, 17.9/9.6, 19.3/9.6, 17.9/12.6; values re-read on the embedded Fig. 4 | yes |
| C-05, best single setting | 1.6 | 1.61 | 15.5/9.6 | yes |
| C-05, about 300 Hz (added in Phase 7) | 1.8, 2.1, 1.9 | — | 17.85/10.0, 21.0/10.0, 18.75/10.0 | — |
| C-06, V² estimate | 1.3 | 1.30 | (15.5/9.6)²/2 | yes |
| C-06, Fig. 5 totals, median, range, counts | 2.17; 2.3; 0.88-7.6; 2 and 11 of 30 | same | `dig.py` rerun on the embedded image | yes |
| C-06, means and power | 0.96, 0.44 mJ; 9.6, 4.4 mW | 0.955, 0.441; 9.55, 4.41 | mean × 10 Hz | yes |
| D-01, current and rate | 0.13 A; 220 A/s; 30-600 A/s; 1.5 mA | 0.130; 224; 30-597; 1.45 | ωCV, ω²CV, 200 mA/s × 7.3 ms | yes |
| D-01, reduction | 83 %, sixfold | 83.5 %, 6.1 | 1 − 33/200; 200/33 | yes |
| C-04, V² × periods | 184, 318, 320, 308, 240 V² | 184, 318, 320, 308, 240 | amplitude² × periods | yes |
| A-06, Fig. 1 period | 1.25 ms, 800 Hz | 1.25 ms | maxima at −1.74 and −0.49 ms on the image | yes |
| A-07, dissipation | about 1.4 mW | 1.41 mW | π/4 × 5 µF × 0.02 × 20 s⁻¹ × (30 V)² | yes |
| A-01, current | 0.94 A | 0.94 A | 2π × 300 × 5 µF × 100 V | yes |

## 3. Quotations

All 26 claim texts were matched against the paper's text: 25 exact; A-01 is broken by a line-end hyphen and column layout and was checked by hand (verbatim). Other quoted strings in the phase files were matched against the paper and the sources. One was not verbatim: A-02's check quoted "infeasible to replace", which the paper does not say; reworded without quotation marks.

## 4. Consistency

Before the changes below, the scrutiny blocks, synthesis table and citations table agreed. `claims.json` did not yet exist and was built by `build_claims.py` from the registry and blocks after the corrections.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 (was Partially Supported, Major) | The stated aim is to minimise voltage; both double-period pulses at their best need less than any single pulse, and the best pulse on energy is also double-period | no | verdict lowered to Supported; B2's lack of energy saving kept as a caveat | Optimization, p. 2 (aim); Fig. 4. "Most effective" holds on the paper's own criterion, and also on V² × periods for the best pulse |
| C-05 (was Partially Supported, Major) | At the default 275 Hz, and at the earlier 300 Hz, C2 halves the amplitude against all three single timings, so the unnamed timing does not matter | no; the review's counter-case was B retuned to 230 Hz | verdict lowered to Supported (Medium); 1.6 kept as a caveat | Introduction, p. 1 (about 300 Hz); Results, p. 3 (275 Hz default); Conclusion, first sentence (from a conventional single sine). Ratios 1.8-2.1 at those frequencies |
| C-06 (was Partially Supported, Major) | The claim is about the net energy; Fig. 5 measures it on 30 cavities and totals a factor 2.2, with every cavity shown | no; spread and unstated setting do not change the net value | verdict lowered to Supported (Medium); unstated setting, energy definition and Table 1 mismatch kept as caveats | Fig. 5 and caption; Conclusion (baseline is the conventional single sine). The 1.3 estimate applies to a retuned baseline the paper does not claim to compare with |
| C-02 | 275 Hz is called representative, and the authors tuned all 32 cavities | yes, I-2: no per-cavity frequency data are shown | none | — |
| D-01 | "Inrush" means the onset (Introduction, p. 2), and 200/33 is unit independent | partly | answered in the text; Major kept, since the quantity that fell is still not identified | — |
| E-01 | Lower amplitude means less piezo-induced vibration (Abstract) and lower stress | yes: the mechanism is plausible but no stability or ageing measurement is shown | none | — |
| E-04 | Same, plus the cited lifetime law for reliability | yes, I-3 | none | — |

Severity changes: C-04, C-05 and C-06 from Major to none, with the passages above.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-04 judged on energy of B2 although the claim and the paper's aim concern the most effective strategy, mainly amplitude | Supported, none, Medium | 03_scrutiny/group_C.md, 06_synthesis.md | C-04 | yes |
| 2 | C-05 comparison did not use the earlier operating frequency or the conventional baseline named in the Conclusion | Supported, none, Medium; 300 Hz ratios added | same | C-05 | yes |
| 3 | C-06 narrowed although the net value claimed is measured | Supported, none, Medium | same | C-06 | yes |
| 4 | Summary, issues (old I-1 removed, others renumbered), headline table and open questions followed the old verdicts | rewritten; comparison table and figure moved to section 2 | 06_synthesis.md | C-04 to C-06 | — |
| 5 | Summary said only one double-period pulse saves energy; B2 does save energy against single pulses A and C | replaced by "B2 alone saves no energy against B" | 06_synthesis.md | C-04, C-06 | — |
| 6 | C-04 block said C2 exceeds single pulses only above about 360 Hz; it also does at 200 Hz | corrected | 03_scrutiny/group_C.md | C-04 | — |
| 7 | D-01 did not say that the paper defines the inrush at the pulse onset | added | 03_scrutiny/group_D.md, 06_synthesis.md | D-01 | no |
| 8 | A non-verbatim quotation in the A-02 check | reworded | 03_scrutiny/group_A.md | A-02 | no |
| 9 | No note on the two DOIs without a Crossref record | note added | citations.json | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 and C-004, the paper's [4] and [5]. They bear on A-07 and A-08 (A-08 is Cannot Evaluate) and on the reliability part of E-04, which rests on the absence of a measurement, not on these sources.
