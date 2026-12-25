# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Holewa et al. 2024 [43] | full_text | error | unsupported | the review said it does not support the planar 14% sentence; its supplement relays 14.4±1.5% from [52]. G-03 re-judged; status corrected |
| C-005 | Joos et al., preprint of [50] | full_text | error | other | reference carried the published year for the preprint; year corrected, difference in title noted; the G-04 use stands |
| C-007 | Nawrath et al. 2021 [52] | metadata | could not open | none | stays unverified; no verdict rests on it |
| C-008 | Kiraz et al. 2004 | full_text | error (found before this phase) | other | already removed |

Valid: C-001, C-003, C-004, C-009 (4 sources). The record lookup matched all 7 live entries after the C-005 correction. C-001, C-002, C-003, C-004, C-005 and C-009 were checked against text saved during this run.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-03 | V = 0.22±0.08 | 0.217±0.082 | 0.94×0.6/(2×1.3); relative errors 0.085, 0.33, 0.15 in quadrature | yes |
| F-03 | 0.39 (±1 ns), 0.28 (±2 ns) | 0.390, 0.276 | ratio of the two exponential integrals | yes |
| F-03, F-01 | measured 51% / 41% | 0.61 / 0.56 | column-by-column digitization of Fig. 4d (half-widths 1 and 2 ns); parallel counts hidden under the red trace bias this upward | no lower, as stated |
| C-04 | 5 nm and 10 nm | 5, 10 | 2.5×√4; 2.5×4 | yes |
| C-04, B-03 | extraction 13.5%, 2.6%, about 5% into NA 0.7 | 13.5%, 2.6%, 5.1% | review's transfer-matrix script rerun; ratio into NA 0.7 is 3.8 | yes |
| E-03 | 94.1%; 94.7% needs 0.053 | 94.1%; 0.053 | 1−0.059; 1−0.947 | yes |
| E-04 | about 0.06 | about 0.065 | digitized Fig. 4b, ±1 ns, line width removed | yes |
| E-06 | a ≈ 4.2, g²(131 ns) ≈ 1.15, g²(0) ≈ 0.068 | a ≈ 5.2, 1.18 (1.15-1.26), 0.070 | (1+a·e^(−13.1/39))/(1+a·e^(−131/39)) = 4; 0.059×1.18. Digitized peak ratio 3.5-3.9 | no, corrected |
| E-05 | ±0.017; A0≈900 needed for ±0.002 | 0.017; 870 | 0.059×√(1/12+1/200); (0.059/0.002)² | yes |
| F-02 | ±4-5% | 4.6% (2 ns), 3.7% (full) | (1−V)×√(1/A∥+1/A⊥) with the block's counts | yes |
| D-03 | 4.9 meV | 4.94 meV | 1239.84×(1/1540−1/1549.5) | yes |
| B-02 | 110 nm against 60 nm; model 48 nm, 0.94 | about the same; 48 nm, 0.936 | Fig. 2a-b reread; script rerun | yes |
| C-02 | 1.14 µm, ratio 1.1 | 1.14, 1.10 | 0.514×1.55/0.7 | yes |

## 3. Quotations

All 40 claim texts were matched against `paper_raw.txt`: 39 exact, 1 (G-02) as words only, none missing. G-02 was read by hand in the layout text and is verbatim across a page break.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks after the corrections; no mismatch remains. The synthesis table was updated for C-01, F-03 and G-03.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-03 | The fit is a side analysis of the parallel data; the reported result is the raw integrated visibility. | partly | severity lowered Major to Minor; verdict kept | p. 8, the paragraph after the fit: the analysis of record is visibility over the whole wave packet, not at τ = 0. Abstract and Summary quote only 51% and 41%/40%; no conclusion uses V0 or T_HOM |
| F-06 | "The platform already supports" is an existence statement, which one emitter establishes. | partly | none; kept Major, a judgement | — (p. 10 treats preserved photon quality as a property of the starting platform; no passage says how typical the dot is) |
| C-04 | p. 5-6 says only that the flux is sufficient for localization; higher extraction must help. | yes (strongest reading) | none | — (the Abstract says "crucial"; no passage compares with a structure without reflector) |
| E-03 | 0.059 is the slip, since the abstract and the 95% label agree with 0.053. | no | answered with evidence: added to E-03 and I-3; severity kept, as the rubric's headline rule requires | — |

Contradicted verdicts B-02, C-01 and D-03 were reread against the figures and kept. C-01 confidence lowered from High to Medium, because "three" may refer to the three brightest spots under an unstated threshold.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | [43] described as not supporting the planar 14% sentence | it relays the value from [52] | group_G, registry (references cited), ref_43, ref_52, citations, synthesis, 05_methods | G-03 | yes: Contradicted/Minor to Supported; confidence High to Medium |
| 2 | F-03 rated Major | Minor; moved from main problems to minor points and the others renumbered | group_F, synthesis | F-03 | severity only |
| 3 | Residual bunching computed against a baseline of 1, not the 131 ns peak | 18%, g²(0) about 0.070 | group_E, synthesis, 05_methods | E-06 | no |
| 4 | E-03 did not consider that g²(0) may be the wrong number | noted | group_E, synthesis | E-03 | no |
| 5 | C-01 confidence too high | Medium | group_C, synthesis | C-01 | confidence only |
| 6 | C-005 year did not match its record | corrected | citations | G-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 ([52]) was not opened. The 14% planar value (Table 1; note to G-03) rests on its relay in [43] and [46], not on the article itself. No Critical or Major finding depends on it.
