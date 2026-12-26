# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open. Record lookup (verify_citations.py): 14 of 14 match; one notice (correction to Willsch et al., C-011; no finding rests on it). Quotations: C-001 to C-012 found in the local preprint text (C-002, which has mathematics, only in the layout extraction); C-013 and C-014 re-fetched from the OpenAlex abstract. Abstract only: C-013, C-014. Preprint rather than published version: see the notes in citations.json.

Valid: C-001 to C-014 (14 sources).

One statement was misdescribed although its source and quotation are right: C-003 (Ref. [27]) was said to list a different resistance; see correction 1. A-01 named "instrument papers", one of which ([26]) had not been opened; it now rests on the SM and [27].

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, D-03 | crossover 0.19, 0.72, 2.9 G0 | 0.19, 0.72, 2.86 | review's code rerun, widths 1.1, 4.4, 17.6 uV | yes |
| I-1, D-03 | 0.70-0.74 G0 for C_J 0.1-10 fF | 0.74, 0.70 | rerun; also E_C x100 changes S by ln 100 = 4.6, rho x 4.6 = 0.05 | yes |
| I-1, E-08 | classical 0.66 G0, I_S differs 9-18 % | 0.66; ratio 1.09-1.18 | rerun with S = 0 | yes |
| I-1, B-05 | intrinsic half width 0.028 uV | 0.0282 | pi rho k T / e | yes |
| I-2, E-02 | 48 and 0.0075 cycles per pair | 48.1, 0.0075 | 2 G0 / G_J with and without broadening | yes |
| D-02 (old) | R differs by factor 4; 17-32 pA with [27] | 269.29/4 = 67.32; 13 or 7 pA | the factor is a normalisation convention; rerun with R = 67.32, 1.5 or 3 uV | no, corrected |
| E-06 | beta E_J* = 1.4 at 0.007 G0 | 1.4 | 210 x 0.0072 x exp(-rho S) | yes |
| D-06 | limit near 8 G0 | 7.7 | 210 x 2 pi rho x 1.21e-3 = 0.0167 at G0; G^-0.5 | yes |
| A-03 | E_J/E_C = 1 at 1.8 G0 | 1.77 | E_C = 320 ueV, E_J(G0) = 181 ueV | yes |
| D-05 | rho beta E_J = 2.2 at G0 | 2.19 | 0.01043 x 210 | yes |

The recalculation code (scripts/qiz.py, work folder) was read against Eq. S43 and rerun; it was not reimplemented independently. It assumes a Gaussian with 4.4 uV full width.

## 3. Quotations

All 30 claim texts were compared with the paper's text after Unicode normalisation. 29 match. D-01 is split in the extraction by a page break and the Fig. 3 caption; checked by hand, verbatim. The 16 warnings of build_claims.py are mathematical glyphs, line breaks and this break.

## 4. Consistency

Before the corrections no difference was found between the blocks and the synthesis table. claims.json is built from the registry and the blocks after the corrections.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-06 (Major) | Earlier work reached only the onset or another environment regime; neither goes from pair tunnelling to a dissipationless supercurrent | no; the sources themselves show it | verdict raised to Supported | Abstract and p. 2: the claim concerns "both regimes" and in situ tuning from one limit to the other; [C-006] stops at 1.35 G0, [C-004] has Coulomb blockade on its strong side |
| B-05 (Major) | The claim is about what the data trace, not where or why; the paper says resolution shifts the crossover and qualifies the step "within our resolution" | partly | verdict raised to Supported | p. 2, both statements; the location and its cause stay under D-03 |
| D-02 (Major, Contradicted) | The resistance in [27] is in another normalisation: 269.29/4 = 67.32; all values are listed | no | verdict Partially Supported, severity Minor | SM VI lists every value; p. 5 says parameters were fixed at the low-conductance spectrum; no conclusion depends on the broadening matching [27] |
| D-03 (Major) | p. 2 already says resolution shifts the crossover; E_J/E_C = 1 near G0 is numerically true | now yes | kept; confidence High to Medium | p. 2 does not answer it: Fig. 4(b) caption and SM VI still give E_J/E_C as the location |
| E-02 (Major) | The noise is part of the junction's environment, so the measured slope is the right indicator | partly | kept; confidence High to Medium | none: the value still follows the broadening, not E_C |
| E-03 (Major) | Above 1 G0 the rotation is zero within resolution; Fig. 1(c) shows steps | partly | severity Minor; block on E-02 removed | p. 2 "within our resolution", Fig. 1(c), the sensitivity line on p. 4: the statement holds within resolution and only upper limits are missing |
| E-06 (Major) | P(E) theory, which fits, holds for any impedance when E_J << E_C | yes, strongest reading | none | the fit shows pair tunnelling, not a sharp charge |
| E-07 (Major, Unsupported) | Environmental resonances visibly disappear, which is reduced dependence | partly | verdict Partially Supported; severity kept | p. 2 and Fig. 1(c) support fading resonances, not the word "confirm" |
| E-08 (Major) | The data change smoothly from incoherent to coherent form | yes | kept; "blocked by" removed (it fails for its own reason too) | - |
| E-09 (Major) | E_J/E_C is tuned and p. 4 states the uncertainty is not measured | yes | kept; "blocked by" removed | the title does not carry the p. 4 caveat |
| A-05 (Minor, Contradicted) | True for conventional single junctions | yes, strongest reading | verdict Partially Supported, as the narrower form holds | p. 2: "routinely fixed by design" for circuit junctions |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The factor 4 between R_env and [27] was treated as a discrepancy, and the model was run with 269.29 Ohm in the paper's convention | main issue removed; only the broadening difference remains | group_D, ref_27, 05_methods, 06, citations.json | D-02 | Contradicted/Major to Partially Supported/Minor |
| 2 | Novelty claim lowered without a source that bridges both regimes | A-06 Supported; issue removed | group_A, ref_21, 06 | A-06 | Partially Supported/Major to Supported |
| 3 | B-05 lowered for a location the claim does not state | B-05 Supported | group_B, 06 | B-05 | Partially Supported/Major to Supported |
| 4 | Severity of E-03 above what the paper's resolution statements allow | Minor | group_E, 06 | E-03 | severity only |
| 5 | E-07 graded as not shown at all although fading resonances are shown | Partially Supported | group_E, 06 | E-07 | Unsupported to Partially Supported |
| 6 | A-05 called Contradicted while its narrower form holds | Partially Supported | group_A, ref_12, 06 | A-05 | yes |
| 7 | Paper's p. 2 statement on resolution missing from I-1 | added | group_D, 06 | D-03, E-08 | no |
| 8 | Unopened [26] leaned on in A-01 | reworded | group_A | A-01 | no |
| 9 | Main issues renumbered (I-1 to I-4) | headings and references updated | 06 | - | no |

Final sweep: no source is marked as an error; the phase files were searched for the old resistance statement and the old verdicts.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Two sources were read as abstracts only (C-013, C-014) and the arXiv sources as preprints.
