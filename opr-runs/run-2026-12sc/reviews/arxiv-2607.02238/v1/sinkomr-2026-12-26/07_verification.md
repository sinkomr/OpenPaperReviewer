# Verification log

Done in a fresh context: yes
Web access: yes (OpenAlex, arXiv and Crossref records; publisher sites largely unreachable)

An earlier verification attempt was stopped early; it left only scratch files outside this folder and no edits here.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Zhang et al., Surf. Coat. Technol. 224, 120 (2013) | metadata | could not open | — | stays unverified; no finding rests on it |
| C-011 | Idczak et al., Phys. Lett. A 384, 126750 (2020) | metadata | could not open | — | stays unverified; C-02 stays Medium confidence |
| C-012 | Khorsand Zak et al., Solid State Sci. 13, 251 (2011) | none | could not open (record confirmed) | — | checklist benchmark only; stays unverified |
| C-013 | Birkholz, Thin Film Analysis by X-Ray Scattering (2006) | none | could not open (record confirmed) | — | checklist benchmark only; stays unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (9 sources).

Record lookup (`verify_citations.py`): 11 matches, 2 year mismatches (C-002, C-007). In both the reference gives the journal year and the record is the arXiv preprint; noted in `citations.json`, not an error. C-005 has a different preprint title, already noted.

Quotations: C-001 to C-004 and C-007 matched in the downloaded texts (C-001 after a non-layout extraction; its passage, the basis of F-05, was also read). C-005 was checked by eye (the text extraction uses a mathematical Q). C-006, C-008 and C-009 matched the abstracts returned by OpenAlex in this phase. The TiN-seeded value of 5.0e5 attributed to [30] was confirmed in C-001.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-01, H-03, I-1 | slope 0.0198 ± 0.0084, intercept -0.0021 ± 0.0087 | 0.01971 ± 0.00840, -0.00207 ± 0.00873 | squares located anew in the Fig. S6(c) image, axes from the tick pixels; ordinary least squares, 2 d.o.f. | yes |
| F-01 | 95 % slope interval -0.016 to 0.056 | -0.0165 to 0.0559 | slope ± 4.303 × 0.0084 | yes |
| F-01 | leave-one-out slopes 0.013 to 0.023 | 0.0127 to 0.0232 | four refits | yes |
| I-1 | drawn line at x = 0: about -0.0022 | -0.0022 (slope 0.0198) | fit to the red pixels of the plotted line | yes |
| F-02, I-1 | D = -64 nm | -63 nm (-58 to -70 nm for ±1 pixel) | 0.9 × 0.154 nm / (-0.00219) | corrected to -63 nm |
| I-1 | quoted uncertainty about half | 0.0042 / 0.0084 = 0.50 | ratio | yes |
| H-03 | TiN minus Nb 3.7 ± 2.5 (10⁻³) | 3.7 ± 2.48 | 7.2 - 3.5; √(1.7² + 1.8²) | yes |
| F-06 | -7 % (TaN), -9 % (TiN) | -7.3 %, -9.3 % | a/√2 against 3.306 Å | yes |
| F-03 | TaN d spacing about 0.8 % above reference | 0.78 % | sin(19.235°)/sin(19.08°) - 1 | yes |
| Methods 2 | critical angle 0.47-0.52°, depth 4-13 nm | 0.47-0.52°, 4.4-13.4 nm | same recalled constants, which remain unverified | yes |
| Methods 3 | 1/Qi 7.7e-6 (TaN), 6.8e-7 (Nb) | Qi 1.3e5, 1.47e6 | reciprocals against Fig. 4 and the text | yes |

Read again from images: Fig. 6 (error bars and (110) peak positions), Fig. S6 (above), Fig. 3(b) (C-03, Contradicted: the 20 °C curve runs from about 2.3-2.5 K to 1.65 K). The (110) widths in F-01 were not refitted.

## 3. Quotations

All 41 claim texts were matched against the plain-text extraction with `build_claims.py --paper`. One (F-02) was not verbatim ("The Ta on TaN seed layer" for "Ta on the TaN seed layer") and was corrected; all 41 now match exactly.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks; `build_claims.py` reports no problems. The synthesis table was updated to the same verdicts, severities and confidences.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| H-03 (Critical) | Few peaks give large errors but a fair relative comparison; the (110) shift and TEM show the same order | partly | answered with evidence; Critical kept: the caveat does not address the negative intercept or the understated error, and the shift is a different quantity from microstrain | — |
| F-01 | Errors are stated as large; the trend is what matters | yes | none | — |
| F-02 | No conclusion uses the crystallite size | no | severity lowered Major to Minor | Sec. II.E and Sec. III rest on K_D·ε only; D appears as a range on p.8 and in SI Sec. 6, so every conclusion stands once D is corrected (the fit problem remains under F-01, H-03) |
| E-04 | A loss inside a thin seed would grow with thickness; it does not | no: the review had said it need not grow | severity lowered Major to Minor | Sec. II.D p.6-7 and Fig. 5b,d; p.6 also notes that TaN quality may change with thickness, leaving only that caveat |
| E-05 | Seed choice matters, seed thickness does not, surfaces were treated alike, so interfaces dominate | partly | verdict Unsupported to Partially Supported; severity kept Major; no longer blocked by E-04 | Sec. II.D p.6-7, Fig. 5: supports interfaces or surfaces tied to the seed; buried ones are still not isolated |
| F-05 | The thickness series rules out the TaN volume; Sec. III also names chemistry and growth effects | partly | wording answered; Major kept, since the TaN recipe can act through the interface or exposed edges | — |
| F-06 | Mismatch is one of several causes offered; Sec. III assigns TiN/TaN differences elsewhere | no | severity lowered Major to Minor | Sec. III ("chemical and structural effects specific to reactively sputtered nitrides"): the conclusions do not depend on TaN being worse matched than TiN |
| H-01 | Identical DC properties, thickness independence, peak shift and TEM point to interfaces | yes | none | — |
| H-02 | Same as H-01 | yes | none | — |
| H-04 | The sentence says TEM "further supports" by resolving disorder, which it does; the paper says it imaged the two extreme stacks | no | verdict Partially Supported (Major) to Supported | Sec. II.E p.8, Fig. 6c-f, Fig. S7: disorder under TaN and not under Nb is what the sentence states |
| H-05 | In this study Nb gave the lowest strain and a sharp interface | partly | verdict Unsupported to Partially Supported, confidence High to Medium, Major kept (the microstrain half rests on the fits) | Fig. 6b, 6c-d support the narrower, process-specific statement |
| H-06 | Seed choice is interface engineering and changes Qi tenfold at equal film properties | no | verdict Partially Supported (Major) to Supported | Sec. II.C-D, Fig. 4, Fig. 5: the general sentence does not say which interface property to engineer |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-02 claim text not verbatim | text corrected | registry, group F, claims.json | F-02 | no |
| 2 | D = -64 nm | -63 nm | group F, synthesis | F-02 | no |
| 3 | Defence-pass results (section 5) | blocks, synthesis sections 2, 3, 4, 9 and Appendix A updated; former I-4 moved to minor points; checklist line P-5 updated | groups E, F, H, 05, 06, claims.json | E-04, E-05, F-02, F-06, H-04, H-05, H-06 | E-05, H-04, H-05, H-06 |
| 4 | I-1 did not state the authors' likely reply | added | synthesis, group H | H-03 | no |
| 5 | Year differences with preprint records unrecorded | noted | citations.json | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (TiN epitaxy statement, part of F-08, Minor); C-011 (bulk Tc value, C-02, Minor); C-012 and C-013 (checklist benchmarks for the Williamson-Hall and GI-XRD items; the findings rest on the paper's own data and on calculation). No Critical finding or Contradicted verdict rests on an unverified source.

Verdicts after verification: 18 Supported, 15 Partially Supported, 5 Unsupported, 2 Contradicted, 1 Cannot Evaluate. Severities: 1 Critical, 6 Major, 15 Minor, 1 Cosmetic.
