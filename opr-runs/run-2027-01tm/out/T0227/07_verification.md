# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Gross and Neveu (1974), paper ref. [48] | abstract | error | other | synthesis wording patched: a two-dimensional field theory with dynamical symmetry breaking, not "order" in a Dirac semimetal |

Valid: C-001 to C-013, C-015 to C-019 (18 sources).

Record lookup: 19 of 19 match (C-002 and C-010 first mismatched only because the reference text lacked a year; year added). Supporting quotations: C-001 to C-007 and C-009 to C-013 matched against the downloaded copies; C-008 and C-014 to C-019 matched against OpenAlex abstracts fetched again in this phase. No source gained access beyond what `citations.json` records.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-3 | 1.6 times resolution; about 50 meV if not deconvolved | 1.6; 50.0 meV | 64/40; sqrt(64^2 - 40^2) | yes |
| C-03 | about 10 fs against 4.4 fs | 10.3; 4.4 fs | 6.582e-16 eV s / 0.064 and / 0.150 eV | yes |
| D-03 | slope -0.0029 ± 0.0004 per K; chi-square 3.9 | -0.00286 ± 0.00038; 3.5 | weighted linear fit to the eight values in 00_extraction | slope yes; chi-square changed to about 3.5 |
| D-03 | rise about 33% | 33% | 2.91/2.19 | yes |
| D-05 | occupation about 0.01 | 0.0106 | 1/(exp(110/24.13) - 1) | yes |
| B-04, I-4 | x = 0.03 higher than x = 0 at the k boundary | not established | Fig. S8a: 0.208 is at k = 0, the parent's 0.196 at k = 0.05; at k = 0.2 the parent reads 0.186, x = 0.03 0.170 | no: corrected |
| B-04, I-4 | rise along k (added here) | 0.089; 0.091 eV | 0.196 - 0.107 (x = 0); 0.176 - 0.085 (x = 0.1) | added |
| C-03, section 2 | widths 64 against 112-160 meV | same | Fig. S8b | yes |

Figures S8 and 3 were looked at again for B-04 and B-05, and Fig. 4c for D-03.

## 3. Quotations

All 38 claim texts were matched mechanically against the paper's text: 38 exact. Quotations in the synthesis were compared with the paper: "Even stronger dispersion" was not verbatim ("even stronger AFM dispersion") and was fixed in two places. Locations were checked by page: content on printed p.4 (temperature series, mechanism, outlook, conclusion) had been cited as p.5, which holds references; fixed in the registry, blocks and other phase files.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks with `build_claims.py` (0 problems). The synthesis table was edited to match the changes below. No other disagreement was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 | The wording is "likely" and "we propose", and theory [48-52] shows Dirac nodes survive correlation before ordering | yes, in I-1 and E-02 | none: the theory shows the idea is possible, not that it operates; Critical kept | — |
| E-03 | "Indicate an interesting connection" is modest | yes: no observation is sensitive to topology | none | — |
| A-01 | ARPES [25-27] confirms the Dirac semimetal, and a lifted node still leaves a light quasi-linear band | yes, A-01 states the narrower form | none: the "topological" part must be narrowed | — |
| B-04 | The dispersion statement is about the (0 1 0) direction and the ordered films | partly | answered with evidence; Major kept, confidence High to Medium; comparison with x = 0.03 corrected | p.3 narrows the direction, but the "stronger exchange" of p.2 is still not shown |
| C-02 | Elastic peaks in Fig. 2a,c give a visual resolution scale and the text says "close to" | yes, I-3 | none | — |
| C-04 | [12] reports heavy damping, as the expectation says; the result rests on the comparison between films | no | severity Major to Minor; marked not headline (it frames C-03 and is absent from the Phase 0 headline list) | p.3, "When entering the PM SrIrO3 compound, the magnetic excitation keeps sharpening": C-03 and C-06 carry the conclusion without the expectation |
| D-06 | "Likely" wording, and the conclusion's list reports only the weight increase | yes, I-5 | none: the conclusion also says order is blocked "most likely by charge dynamics" (p.4) | — |
| E-01 | The wording is "suggest"; Sn from x = 0.1 and thinning give order; correlations peak at the ordering vector and grow on cooling | no | verdict Partially Supported to Supported, severity removed | p.1 (order on Sn substitution or thinning), Figs. 3a, 3b (p.3), 4c (p.4); C-002 also infers strong short-ranged correlations. The missing number for "strong" does not change the claim |
| E-04 | Random Sn breaks the symmetry locally and the substituted films are insulating | yes: the parent film on SrTiO3 already lacks the protection (C-003) | none | — |
| E-06 | It is offered as a proposal following Nagaoka | yes | none on verdict or severity; confidence High to Medium, as the source was read as an abstract | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Printed p.4 cited as p.5 | p.4 | 00, 01, 02, 03, 04, 06 | locations only | no |
| 2 | x = 0.03 compared with x = 0 at different momenta | restated at common momenta | group_B, 06 | B-04, B-05, B-06 | no; B-04 confidence Medium |
| 3 | E-01 held to a quantification the wording does not claim | Supported | group_E, 05, 06 | E-01 | yes: Partially Supported (Major) to Supported |
| 4 | C-04 severity and headline status | Minor, not headline | group_C, 02, 06 | C-04 | severity only |
| 5 | E-06 High confidence on an abstract | Medium | group_E, 06 | E-06 | no |
| 6 | Wording on [48] | patched; [48] and [52] moved to supporting in part | 06, citations.json | E-05 | no |
| 7 | chi-square 3.9 | about 3.5 | group_D, 06 | D-03 | no |
| 8 | Quotation "even stronger dispersion" | "even stronger AFM dispersion" | 06 | B-04 | no |
| 9 | Year missing in two references | added | citations.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. (C-014 is kept, with the corrected statement.)

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-008 and C-014 to C-019 were read as abstracts only. Paper references listed as background in Phase 1, and [34]-[36], [54], [55] mentioned as not opened, carry no finding.

Final counts: 38 claims; 17 Supported, 12 Partially Supported, 8 Unsupported, 0 Contradicted, 1 Cannot Evaluate; 2 Critical, 6 Major, 13 Minor, 0 Cosmetic.
