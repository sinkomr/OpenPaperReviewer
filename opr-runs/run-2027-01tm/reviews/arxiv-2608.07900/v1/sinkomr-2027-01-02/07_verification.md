# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Chen et al., Nature Materials 2024 (read as arXiv:2211.07681v2) | full_text | error | unsupported | E-01 reworded; quotation replaced; status corrected |

Valid: C-001, C-002, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012 (11 sources). Record lookup (`verify_citations.py`): 12 of 12 match; one correction notice on C-007, not opened.

Reopened for this phase: C-001 (text, Table 1, Fig. 3), C-002 (abstract, OpenAlex), C-003, C-004, C-005, C-009 (quoted passages). C-006, C-008, C-010, C-011: recorded quotations checked against the statements attached to them, not reopened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02: electron term slope, 16 nm, 0 V | 3.9×10⁻² Ω⁻¹/T | 3.86×10⁻² | 1.602×10⁻¹⁹ × 4.29×10¹⁸ × 0.237² | yes |
| C-02: ratio to measured slope | 4×10⁴ | 4.3×10⁴ | 3.86×10⁻² / 9×10⁻⁷ | yes |
| C-02: electron sheet resistance | about 6 Ω | 6.1 Ω | 1/(1.602×10⁻¹⁹ × 4.29×10¹⁸ × 0.237) | yes |
| C-02: 30 nm term and cancellation | 0.19 Ω⁻¹/T; 1 part in 10⁴ | 0.19; 1.1×10⁴ | 1.602×10⁻¹⁹ × 6.15×10¹⁸ × 0.436²; divided by 1.7×10⁻⁵ | yes |
| I-3: mismatch with 10¹¹ densities | about 40 | 43 | 3.86×10⁻⁵ / 9×10⁻⁷ | yes |
| C-02: ratio to ref. [17] densities | 300 to 1000 | 1230 (16 nm); 600 (30 vs 32 nm) | 4.29×10¹⁴ / 3.48×10¹¹; 6.1×10¹⁴ / 1.02×10¹² | no, corrected |
| C-02: ratio to photoemission | about 80 | 78 | 4.29×10¹⁴ / 5.5×10¹² | yes |
| B-05: slopes, 30 nm, 4–5.9 T (+0.4, 0, −0.4 V) | 0.81, 0.97, 1.15 (±0.04) ×10⁻⁵ | 0.82, 0.99, 1.17 | colour trace of Fig. 2b, linear fit, both field signs | yes, within uncertainty |
| B-05: values at 6 T | 3.3, 2.8, 2.3 ×10⁻⁵ | 3.28, 2.80, 2.33 | same trace | yes |
| B-05, E-04: 16 nm +0.4 V slope largest | largest | 0.35, 0.31, 0.27 ×10⁻⁵ | trace of Fig. 3a, 4–6.9 T | yes |
| B-09: 16 nm +0.4 V slope, near zero and at 5–7 T | 2×10⁻⁶; 3.7×10⁻⁶ | 2.0–2.4×10⁻⁶; 3.5×10⁻⁶ | trace of Fig. 3a | second value corrected to 3.5 |
| D-02: 75 K values at 7 T | −0.85, −1.1 ×10⁻⁵ | negative throughout B > 0 | Fig. 3e,f image | yes |
| Methods Topic 2: capacitance | 37, 120 µF/cm² | 37, 124 | eΔn/0.8 V with Δn from Fig. 4c | yes |
| A-01: interlayer spacing | 3.96 Å | 3.958 Å | 1.5406/(2 sin 11.223°) | yes |

## 3. Quotations

All 29 claim texts were matched with `build_claims.py` against the raw text of the paper. A-03 is not matched because of a hyphenated line break; it was read on p.5 and is verbatim. B-10 and C-03 contained symbol glyphs garbled by text extraction (σxy, en_eμ_e²); they were rewritten as the page shows them and therefore no longer match mechanically (checked by eye on p.8 for C-03). Quotations in the synthesis ("strongly", "powerful approach", the listing's "less than 0.4 V" and "gat tunable") agree with the paper or the arXiv page.

## 4. Consistency

No claim differed between block, synthesis table and `claims.json` after the repairs. `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 | The paper calls the mechanism "plausible" and "possible" and admits the sign is hard to fix | partly | answered with evidence; Critical kept: the abstract states it without hedge and no measurement probes Rashba coupling | — |
| A-03 | p.5 states reproducible modulation; the ionogel works below 1 V | no (the statement was missed) | answered with evidence: stated, not shown; Major kept | — |
| B-09 | "Entirely" means the Hall sign is hole-like at all fields | yes, in the block | none; the headline wording still has to be narrowed | — |
| B-05 | The intended meaning is a more positive σxy at high field, and the inference does not need the slope | partly | severity lowered to Minor | p.6 (B* and low-field slope give the same inference) and p.11 (conclusions use only those), so no conclusion changes |
| C-01 | A slip for μ_hB ≪ 1; nothing reported depends on it | no | severity lowered to Minor | p.8 says only en_hμ_h² comes from this fit; no value of it is reported and p.11 uses none, so no conclusion changes. Electron values are judged under C-02 |
| C-02 | Axis exponent or unit typo | yes, in the block | none | — |
| E-01 | Gate-to-channel polarity is the usual convention; p.7 addresses rigid shift | partly | answered: polarity reversal called unlikely; mobility and electrochemistry remain; Major kept | — |
| E-03 | The paper calls the hybridization parameters phenomenological (p.10) | yes | none: the model is the only positive support for the mechanism and lacks parameters and carrier character | — |
| E-04 | In the 16 nm device the +0.4 V high-field slope is the largest | no | answered with evidence: a slope is not a density; Major kept | — |
| F-02 | Two devices, reproducible modulation (p.5) | partly | wording corrected; Major kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Review said reversibility and repeat were not reported; p.5 states reproducible modulation | "stated but not shown" | group_A, group_F, 05_methods, 06_synthesis | A-03, F-02 | no |
| 2 | C-003 said to show "rigid carrier filling" | reworded; citation corrected | group_E, ref_8, citations.json | E-01 | no |
| 3 | Density ratio "300 to 1000" | 600 and 1200 | group_C | C-02 | no |
| 4 | 16 nm high-field slope 3.7×10⁻⁶ | 3.5×10⁻⁶ | group_B, 06_synthesis | B-09 | no |
| 5 | Severity of B-05 and C-01 Major | Minor; moved to section 4, issues renumbered | group_B, group_C, 06_synthesis, claims.json | B-05, C-01 | severity only |
| 6 | E-02 and E-04 listed as blocked although each fails on its own | blocked-by removed | group_E, claims.json | E-02, E-04 | no |
| 7 | "Sign undeterminable" and "strongly indicate it" overstated or misattached the paper's hedges | reworded; hedges acknowledged | group_E, 06_synthesis | E-02 | no |
| 8 | Polarity alternative given without noting the usual convention | added | group_E | E-01 | no |
| 9 | Garbled symbols in two claim quotations | rewritten as printed | 02_claims_registry, claims.json | B-10, C-03 | no |
| 10 | Gel "covers only part of the Hall bar" could read as a fault | channel covered, contact arms not | 05_methods | none | no |
| 11 | [26] missing from the abstract-only list; Rashba abstracts read as full sources | fixed | 06_synthesis | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several sources were read as abstracts or preprints (synthesis, Appendix C).
