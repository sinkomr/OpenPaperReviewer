# Verification log

Done in a fresh context: yes
Web access: yes (some hosts blocked by the network proxy)

## 1. Sources

All DOI records (C-001 to C-017) match with `verify_citations.py`. C-001 to C-004, C-006, C-012 and C-013 were reopened in PMC through a fetch tool; the abstracts of C-008, C-009, C-010 and C-015 were reread through Europe PMC or OpenAlex. C-005, C-007, C-011 and C-014 rest on the recorded quotations.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Evans and Heinrich 2003, ref. [34] | abstract | could not open | — | kept unverified; no verdict rests on it |
| C-012 | Veatch and Keller 2003 | full_text | error | unsupported | cited for Tm uncertainty "from replicate preparations"; statement narrowed, quotation replaced, status corrected |
| C-014 | Gunderson and Honerkamp-Smith 2018 | abstract | could not open | — | kept unverified; the 5-10 °C figure is not checked |
| C-016 | Hamada et al. 2011, ref. [18] | metadata | could not open | — | entry added; nothing rests on it |
| C-017 | Kuroyanagi et al. 2026, ref. [37] | none | could not open | — | entry added; nothing rests on it |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-010, C-011, C-013, C-015 (12 sources). For C-006 and C-013 the recorded quotation did not state what it was cited for; the source does, and the quotation was replaced.

## 2. Numbers

The model scripts in the work folder were rerun.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02 | S = 0.21-0.91 | 0.21-0.91 | (0.030 to 0.130) × 0.7e-18 / 1e-19 | yes |
| D-02 | S = 0.02-0.09 with s0 = (b/π)² | 0.021-0.092 | s0 = 0.7/π² = 0.071 nm² | yes |
| D-07 | 0.026 T, about 8 K | 0.0259 T, 7.8 K | 0.040 × (π/8)(0.5 ln 3)(3) T; × 300 K | yes |
| D-07, Topic 5 | 4.7 K at S = 0.5; 2.8 K at 0.175; 1.5 K at 0.07 | 4.74, 2.75, 1.54 K | rerun run1, run5 | yes |
| D-07 | Fig. 2c 29.6 → 31.9 °C | 29.6, 32.0 °C | 50 % crossings on the crop | yes |
| E-02 | 0.4 K (0.2-0.9 K) | 0.40 (0.20-0.92 K) | rerun run3, u = 0.05 | yes |
| E-03 | u_max 0.54 / 0.44; 1.8 vs 0.9 and 0.4 K | 0.545 / 0.445; 1.77/0.91, 1.84/0.43 | rerun run1-run3 | yes |
| E-04 | about 1 % | 1.0 % | (45 + 1/0.78) / (45 + 1/1.22) | yes |
| D-03 | b3, b4 change under 5 % | b3 3.9 %, b4 5.8 % at S = 0, T = 1.1 | Eq. (A8) | no: changed to under 6 % |
| F-01 | Laplace about 1 N/m | 1.1 N/m | 180 × 8.314 × 298 × 5e-6 / 2 | yes |
| B-01 | Welch t about 3.5-4 | 4.1, 3.6, 3.5 | plotted SD and n at u = 0.02, 0.03, 0.05 | yes |
| C-01, C-04 | t = 2.8, 1.4; 5.3, 2.0, 0.6 | 2.8, 1.4; 5.3, 2.0, 0.56 | same method | yes |

## 3. Quotations

All 31 claim texts were matched mechanically against a `pdftotext` extraction: 28 exact, 1 as words only (C-02), 2 not found (C-04, F-04). All three were checked by hand and are verbatim (hyphenation and symbols). Page numbers were checked against the per-page text: many locations were one page low or high (mostly in Secs. II and IV and Appendix B) and were corrected.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. The synthesis table was updated for every changed verdict, severity and confidence.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | Osmotic dilution is the field's way of applying tension; the opposite aspiration result is discussed | no | answered with evidence | — |
| D-02 | Model is for mechanism; estimate is an aside; a smaller S still gives a comparable shift | partly | severity lowered (Major to Minor) | p. 8 ("rather than to quantitatively reproduce"), p. 16; with S ≤ 0.18 the shift is still 1-3 K, so no conclusion falls |
| D-07 | Full model gives 4.7 K; p. 16 says only "comparable" | partly | severity lowered (Major to Minor); verdict kept | p. 8, p. 16; a corrected estimate agrees with Fig. 2c, so the conclusion survives |
| F-01 | Sentence says "may"; qualitative results hold for any positive S | no | severity lowered (Major to Minor); verdict kept | p. 8, p. 16; the model's conclusions do not use the value's size |
| E-02 | Claim is about direction; the paper disclaims quantitative reproduction | no | severity lowered (Major to Minor) | p. 8; abstract and conclusion claim qualitative agreement only |
| C-01 | Tail-matched replacement is what grafting onto DPPC means, so the loss of free DPPC is not a separate confound | no | severity lowered (Major to Minor); verdict kept | p. 4 (Vesicle preparation), p. 16; the measured ordering stands. Remaining: one composition, not resolved with down-shock |
| E-03 | T = 1.05 T_A is stated and the explanation is limited to the present analysis | partly | answered with evidence | — (p. 16 repeats it without the condition) |
| E-05 | Fig. 6 does show the ordering at its temperature; p. 14 says comparison is not straightforward | no | verdict lowered (Unsupported to Partially Supported); Major kept | p. 13 and Fig. 6, p. 14; the narrower statement at T = 1.05 T_A holds |
| D-06 | "We theoretically show": the pinpointing is within the model | partly | answered with evidence | — (the sentence ties it to the observed features) |
| F-04 | Only a "simple physical picture" is claimed | no | answered with evidence | — ("is regulated by" goes further than the tests) |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Severity of three tension-number findings too high | Major to Minor; moved to minor points | groups D, F; synthesis | D-02, D-07, F-01 | severity only |
| 2 | Severity of model-size finding too high | Major to Minor | group E; synthesis | E-02 | severity only |
| 3 | Composition "confound" overstated | Restated; Major to Minor | groups C, E, F; methods; synthesis | C-01, C-03, E-05, F-04 | severity only |
| 4 | E-05 verdict ignored the narrower form that holds | Unsupported to Partially Supported | group E; synthesis | E-05 | yes |
| 5 | Main problems did not match the revised severities | Reorganised as I-1 to I-3 | synthesis | — | no |
| 6 | b3, b4 bound wrong | under 6 % | group D | D-03 | no |
| 7 | C-004 described as allowing either sign | "predicts the opposite sign" | group D | D-05 | no |
| 8 | C-008 described as showing a rise in temperature | "shift"; C-009 as induced separation | group B | B-01 | no |
| 9 | "could not be located in [34]" implied it was read | "could not be checked: only the abstract" | synthesis | F-01 | no |
| 10 | F-03 size match overstated | Fitted slope gives about 0.8 K against 0.5; confidence High to Medium | group F; synthesis | F-03 | confidence only |
| 11 | C-012 overstated; C-006, C-013 quotations | As in Section 1 | methods; citations.json | — | no |
| 12 | Page numbers | Corrected | registry, scrutiny, references, methods, extraction, synthesis | several | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement it did not support.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (the 30-130 mN/m values in [34] were not checked; F-01 rests on C-002 and C-003 instead); C-014 (Gunderson's 5-10 °C, used in F-02); C-016 and C-017 (refs. [18] and [37], nothing rests on them).
