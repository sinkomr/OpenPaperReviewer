# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Shibata et al. 2015 | full_text (arXiv) | error in the review's use: the 100 GHz stack's 4.5 dB cold loss was left out of "earlier losses were below 4.2 dB" | other | redo D-06, D-07; status stays confirmed, the source is correctly cited |
| C-005 | Rubiera Gimeno et al. 2025 | full_text (arXiv) | error in the review's use: upper end of measured range was one estimator only | other | patched (A-01, ref_15) |
| C-007 | Meyer et al. 2024 | full_text (arXiv) | recorded quotation did not show the rates it was cited for | other | quotation replaced with the table row |
| C-008 | Rubiera Gimeno et al., PoS 567 | metadata | could not open | - | stays unverified |
| C-009 | Shibata et al. 2017 | metadata | could not open | - | stays unverified |
| C-010 | Rivasto et al. 2026 ([9]) | metadata | not opened; was mentioned without a table entry | - | entry added, unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources, after the corrections above). `verify_citations.py` matched all ten records; the identifier for C-010 came from a Crossref title search.

The quotations for C-001, C-002 and C-004 were compared with the copies read in Phase 4.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01, Eq. (1), 822 nm | 8.1×10⁻² Hz | 8.09×10⁻² | numerical integral, T = 300 K, R = 3 µm, NA = 0.14 | yes |
| A-01, 274 and 349 nm | 7.2×10⁻⁵, 2.3×10⁻⁴ Hz | 7.24×10⁻⁵, 2.29×10⁻⁴ | same integral | yes |
| A-02, D-01 | 1.1×10⁻⁸ (0.5 nm), 4.4×10⁻⁸ (2 nm) | 1.09×10⁻⁸, 4.35×10⁻⁸ | same | yes |
| D-02 | 3.3×10⁻³, 1.3×10⁻² Hz at 1550 nm | 3.32×10⁻³, 1.33×10⁻² | same; ×0.38 gives 5.0×10⁻³ | yes, but the filter transmission had not been applied in the reading "needs ≤0.5 nm" |
| D-03 | 2.7, 5.5×10⁻²⁰; η = 0.57 | 2.75, 5.49×10⁻²⁰; 0.573 | NEP = (hc/λ)√(2ṅ)/η | numbers yes; "decade reached only with 0.5 nm and near-unit efficiency" was wrong |
| B-07 | 4.2 dB = 38 %; start 51 %; 41–53 % | 4.20 dB; 0.507; 0.41–0.53 | 0.38/0.75; 0.75×(0.55–0.70) | yes |
| B-08 | 54 %, 69 % | 0.543, 0.691 | 0.38/0.70, 0.38/0.55 | yes |
| B-06 | 1.55–2.6 dB = 70–55 % | 70.0, 55.0 % | 10^(−dB/10) | yes |
| C-04 | 1.3–2.7 dB penalty | 1.6–2.65 dB | 4.2 − (2.6 to 1.55) | no, corrected |
| D-05 | gain ≈5 | 4.8 | 0.38×√160 | yes |
| D-06 | 2.7, 3.9 dB below 4.2 dB | read in sources | 4.5 dB (100 GHz stack) is above 4.2 dB | incomplete, corrected |

## 3. Quotations

All 26 claim texts were matched mechanically: 24 exact. A-06 (split by a page layout) and D-05 ("Ubench" hyphenation) were checked by eye against the PDF and are verbatim. The Shibata 2013 and 2015 and Yang quotations behind the Major findings are verbatim in the arXiv copies.

## 4. Consistency

No claim differed between block, synthesis and `claims.json` in the draft. `claims.json` was rebuilt after the changes.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-07 | 38 % is a direct PM20 reading (Sec. III, IV) and was seen repeatedly; the figure is only relative | yes, in I-1: no uncertainty, one run shown, and the implied start (51 %) is outside the stated range | none; stays Major (headline needs evidence it lacks) | — |
| D-02 | Sec. II states a 0.5 nm linewidth, for which the number recomputes; the lens covers 1550 nm; applying the filter transmission, even 2 nm gives 10⁻³ Hz decade | partly | block and I-3 corrected; confidence High → Medium; severity stays Major because the described filter would block 1550 nm and the headline must be narrowed to a refitted bench | — |
| D-03 | The claim says "range" and is conditional; values are 2.7–5.5×10⁻²⁰; Sec. II says η ≳ 50 % is needed | no; the draft said the decade was reached only with near-unit efficiency | block and I-3 corrected; confidence High → Medium; stays Major through D-02 | — |
| D-06 | The earlier stack of similar selectivity lost 4.5 dB at 3 K, more than 4.2 dB | no | verdict Contradicted → Unsupported; confidence High → Medium; severity stays Major (the improvement must be narrowed to comparability) | [C-001]; Sec. IV p.4 sentence is not established by Fig. 2(a) |
| D-07 | 38 % through a < 2 nm filter is comparable to the best similar earlier bench | partly | block and I-2 corrected; stays Partially Supported, Major | — |

No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | 4.5 dB cold loss of the narrow-band stack in [21] omitted; D-06 judged Contradicted | added everywhere; D-06 re-judged; summary and "most important reason" rewritten | group_D, group_A, 05, ref_19, ref_21, 06, citations | A-03, A-05, D-06, D-07 | D-06 Contradicted → Unsupported |
| 2 | 10⁻³ Hz and 10⁻²⁰ said to need ≤0.5 nm and near-unit efficiency | restated | group_D, 06 | D-02, D-03 | no |
| 3 | A-05 confidence High although it rests on reading a bench's modest loss as mitigation without realignment | Medium | group_A, 06 | A-05 | no |
| 4 | Cold penalty "1.3–2.7 dB (… 2.9)" | 1.6–2.65 dB | group_C | C-04 | no |
| 5 | Measured range of [15] given from one estimator | 6.9×10⁻⁵ to 1.1×10⁻² | group_A, ref_15 | A-01 | no |
| 6 | C-007 quotation; [9] missing from the table; used-for labels | fixed | citations, 06 | A-01, D-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 ([14], source of the paper's ΔE = 0.15 eV, used as an input in A-01's recalculation as the paper states it); C-009 ([23], listed among the low-efficiency filter works in A-03 and A-05); C-010 ([9], one of the two works cited for the observed 10⁻⁴ Hz). No verdict or severity rests on any of them. All other sources were read as arXiv versions, not the published ones.
