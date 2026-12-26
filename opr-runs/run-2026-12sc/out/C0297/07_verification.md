# Verification log

Done in a fresh context: yes
Web access: yes, limited (publisher and several repository hosts refused)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | [25] Chapman 1995 | abstract | could not open (full text) | - | stays unverified; no Critical or Major finding depends on it |
| C-004 | [26] Wördenweber 2006 | metadata | could not open | - | stays unverified; A-04 changed to Cannot Evaluate; first author's spelling restored |
| C-005 | [27] Doria 2008 | abstract | could not open (full text) | - | stays unverified; D-02 rests on the paper |
| C-009 | [32] Pantoja and Strickland 2023 | abstract (Phase 4) | could not open (data); record not rechecked | - | stays unverified; E-10 Cannot Evaluate |

Valid: C-001, C-002, C-006, C-007, C-008, C-010, C-011, C-012 (8 sources). Quotations of C-001, C-002, C-007, C-010 and C-011 matched against the preprint texts; those of C-006, C-008 and C-012 (and C-003, C-005) against OpenAlex abstracts. Record lookup: 10 matches; 1 author-spelling mismatch (C-004, fixed); 1 not in Crossref (C-009, a DataCite DOI; DataCite refused). The quotation for C-001 was replaced by one that bears on the predicted Hall field; Eq. (2) of the paper was also compared with the gyration coefficient in that preprint and agrees.

## 2. Numbers

Fig. 2A values are those of the Phase 0 digitization, compared by eye with the raster.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, C-04 | 0.055-0.193 nV; 1.4-1.9σ | same; 1.42-1.88 | A(−4.5) − A(P); divided by hypot(0.084, SEM) | yes |
| I-1, C-01 | slope −0.070 ± 0.032 nV/dB | −0.070 ± 0.032 | weighted fit, six points | yes |
| B-05, I-1 | floor 0.17 nV; ratio 1.6-2.6 | 0.172 nV | 4/√(2 × 270); against 0.067-0.070 | yes |
| D-01 | β² ≈ 121 from consistent refit | 120 ignoring the common error; 86 ± 40 with it (59 ± 33 to −1.5 dBm) | least squares on d = k(P − P0), covariance diag(SEM²) + 0.084² | no: corrected |
| D-01, E-03, I-7 | crossing moves to about −7.4 dBm | −4.3 to −7.4 dBm by window and weighting; −1.25 not excluded | −1.25 − 10 log10(β²/29.2) | no: corrected |
| C-03 | chi2 4.0 plotted, 21 referenced | 4.0 and 21 ignoring the common error; 2.1 and 3.5 with it | six points, −4 to −1.5 dBm | no: corrected |
| D-03 | 0.468 µW/cm²; 1.75 | 0.468; 1.75 | 0.750 mW, −4.84 dB, × 67/(4π 53²); 0.82/0.468 | yes |
| D-03, A-02 | 3.4×10⁻⁴; 1.1×10⁻⁷ | same | Zs = ωµ0λ²/d = 0.063 Ω; 2Zs/(377 + 2Zs) | yes |
| A-02 | Pearl length 3.2 µm | 3.21 µm | 2 × 0.6937² / 0.3 | yes |
| E-05, I-6 | 125 m/s; 19 A/cm²; 0.02 m/s | 125; 18.5; 0.019 | a0 f; I/(wd); Jρn/Bc2 | yes |
| E-02 | 6×10⁻¹² T | 6.4×10⁻¹² T | 2.07×10⁻¹⁵ / 0.018² | yes |
| D-04 | 59.9 mT/(W/cm²) | 0.0599 T | 1.75/29.2 | yes |
| Methods Topic 5 | 10 nT; 0.30 µT | 10.4 nT; 0.30 µT | µ0 γ E0², ns from λ, E0² = 2 Z0 I | yes |
| E-06 | +6.5 dBm 0.24 ± 0.11 nV | 0.241 ± 0.105 | first value minus value; hypot | yes |
| E-08 | slope −0.005 ± 0.010 | −0.005 ± 0.010 (+4 to +10); −0.012 ± 0.012 (+4.5 to +10) | weighted fit | yes |

## 3. Quotations

All 36 claim texts were matched against the paper's text: 32 exact, 2 as words only (D-04, E-10), 2 not found (A-04, B-02). All four were compared by hand with the layout text and are verbatim; the misses come from column breaks and an equation glyph. Other quotations in the changed blocks were checked against pp. 6-7.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks after the changes; the Appendix A rows of the changed claims were rewritten to match. The builder reports 0 problems.

## 5. Defence pass

Unless a lowering is shown, the reply does not remove the finding.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | An antiphase offset turns a rising Hall term into a falling magnitude; differences fit a line in power | yes | none | — |
| C-05, C-01 | Six strictly decreasing points from the first power are rare for white noise | no | answered in C-01: drift would do the same; size about 2σ | — |
| C-04 | The intervals do not overlap, as written | yes | none | — |
| B-05 | The bars are true block SEMs; the preamplifier may be quieter than quoted | yes | none | — |
| B-02 | Eq. (3) keeps the modulation frequency; derivation in the supplement | no | answered in block and issue | — |
| B-01 | Referencing removes a static instrumental offset | yes | none | — |
| B-03 | On-off drive is a full-depth test of heating and shows no trend | partly | verdict lowered from Unsupported to Partially Supported (less adverse); severity kept | Methods p. 8, Fig. 2A: the H-port bound holds; "ruling out" still fails |
| B-04 | No significant trend, as claimed | yes | none | — |
| C-06, C-08, F-01 | 80 K and 110 K differ; theory predicts the effect | yes | none | — |
| C-07 | The null agrees with Eq. (2) | partly | severity Major to Minor | p. 2 argues the suppression from Eq. (2); p. 6, Fig. 2A null is consistent; C-06 does not depend on this sentence |
| D-01 | β = 5.40 is compatible with the data once the common baseline error is counted; D-03 uses Bc1 and intensity | no | severity Critical to Major, confidence Medium | pp. 4 and 6, Fig. 2B: the value is poorly fixed, not excluded; D-03's arithmetic does not use β directly |
| D-02 | It is offered as an attribution, with simulation details in the supplement | yes | none | — |
| D-03 | It is a stated device-level effective value | yes | none | — |
| D-04 | It is derived from D-03 and β | yes | none | — |
| D-05 | Optical IFE needs ultrafast high-energy drive | yes | confidence Medium (abstract only) | — |
| A-02 | "Entire volume" means through the thickness | yes | confidence Medium | — |
| A-04 | Mechanism sketched on pp. 6-7, supported by [26] and the supplement | no | verdict Unsupported to Cannot Evaluate; severity kept | — |
| E-02 | The simulated crossing matches the loss of signal | yes | none | — |
| E-03 | β comes from low-power data, so the crossing is an independent check | no | answered: β poorly fixed | — |
| E-04 | Each peak stands out from its neighbours and follows the continuation | partly (+3 dBm 3σ granted) | none | — |
| E-05 | Velocity is set by Jmw(T) and η(T), not the bias (p. 7) | no | answered in block and issue: no dc drift, none shown | — |
| E-06 | "Weak, attenuated" is relative to the unattenuated continuation | no | verdict Contradicted to Unsupported; severity Major to Minor | Fig. 2B caption, p. 6: continuation about 0.9 nV at +6.5 dBm; the n = 3, 4 claim does not rest on it |
| E-08 | "Begins to set in" is hedged; slope is slightly negative | no | verdict Contradicted to Unsupported; severity Major to Minor | p. 6, Fig. 2A: data do not conflict with a weak trend; it serves only the n = 5 account |
| E-09 | [33] is cited for the general idea of an ordered state | yes | none | — |
| E-10 | 25 nm is called a nominal value (p. 5) | yes | none | — |
| F-02 | It is an outlook | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Refit and chi2 treated the common baseline error as independent, overstating the model-data conflict | Recomputed; β stated as poorly fixed; D-01 Major | group_D, group_E, 05_methods, synthesis | D-01, C-03, E-03 | severity (D-01) |
| 2 | E-06 and E-08 called Contradicted on data that only fail to show them | Unsupported, Minor | group_E, synthesis, 05_methods | E-06, E-08 | yes |
| 3 | B-03 ignored what the on-off control does bound | Partially Supported | group_B, synthesis | B-03 | yes |
| 4 | A-04 judged Unsupported though its evidence could not be read | Cannot Evaluate | group_A, synthesis | A-04 | yes |
| 5 | C-07 severity above what it does to any conclusion | Minor | group_C, synthesis | C-07 | no |
| 6 | Confidence High on judgement calls or abstract-only support | Medium | blocks, synthesis | A-02, D-05 (also B-03, D-01, E-06) | no |
| 7 | Replies from the paper not addressed | Added | group_B, C, E, synthesis | B-02, C-01, E-03, E-05 | no |
| 8 | Plain-language summary said the effect was "about as large as the scatter"; antiphase caveat missing from summary | Reworded | synthesis | C-02 | no |
| 9 | Author spelling (C-004); weak quotation (C-001); [33] description | Fixed | citations.json, ref_26, ref_33, synthesis | - | no |

Issues were renumbered: the processing issue is now I-7 under Major; the former Major issue on E-06 and E-08 moved to Minor points.

Final sweep: no source is marked as an error, so none remains in use. A search of the synthesis found no remaining statement of the old β ≈ 11 or −7.4 dBm result.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 ([25], Magnus force and phase-slip field, A-03); C-004 ([26], Hall quenching, A-04, Cannot Evaluate); C-005 ([27], field enhancement, D-02); C-009 ([32], a0 = 25 nm, E-10). No Contradicted verdict remains, and no Critical severity rests on an unverified source.
