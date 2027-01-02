# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | [32] Takano, J. Phys.: Condens. Matter 21, 253201 (2009) | metadata | could not open | — | stays unverified; B-08 also rests on C-003 |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources).

The record lookup matched all 8 entries (for C-001 and C-007 the titles differ only by markup in the record) and all 39 references of the paper, with the erratum on [1]. The seven supporting quotations were found mechanically in the copies read in Phase 4. [30] Table I and its caption (Tc defined by zero resistance; optimum 107 K) and [31] including Fig. 4b, viewed as an image, were read for this check. For C-07 and C-08 the description of Fig. 4b was made more exact (row 4 of section 6).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, I-1 (as drafted), Figure 1 | 29 excursions over 1 K; 24 in the window; up to +2.1 and −1.8 K | 38; 33 in 20–27 s of 52.6 s, 37 counting the half-cycle repeat; +2.1 and −2.6 K | marker extraction rerun with the legend identified by position | no, corrected |
| D-03, D-04 periodicity | best 26.4 s, coherence 0.87, 29 random times at most 0.58 | 26.55 s, 0.941; 38 random times at most 0.54; each run shifted at random at most 0.92; 26 merged episodes 0.97 against 0.63 | 2000 trials each, same period search (15–90 s) | no, corrected |
| Same, threshold | 1 K | period 26.45–26.60 s, coherence 0.94–0.99 for 0.8, 1.0, 1.2, 1.5, 2.0 K | rerun at each threshold; with all points weighted by squared residual, 0.74 at 26.45 s against at most 0.72 for shifted runs | yes |
| Stage bumps | repeat on the cycle, 18–20 s into it | Figs. 3i, 3j: once per 52.6 s at 16–22 s; weak in 3k; none resolved in 3l, 4b | peaks of the stage residual | partly, reworded |
| C-05 | BDD mean 94.34 K, sd 0.97 K | 94.29 K, 1.08 K | corrected trace; a 2.96 K uniform ramp alone gives 2.96/√12 = 0.85 K | no, corrected (now closer to the paper's 94.3 ± 1.1) |
| C-08 | excess over thermometer at most about 6 K | 5.7 K | zero resistance about 100 K (Fig. 1c) − 94.3 K | yes |
| C-08 | steady rise at most about 0.1 K at 100 mW | 15.19 − 15.12 = 0.07 K | Fig. 2b viewed again | yes, near 15 K only (now stated) |
| D-06 | +0.25 K at 316 mW, +1.1 K at 1 W | 15.40 − 15.15; 16.22 − 15.15 | Fig. 2b | yes |
| A-04 | 7–9 K below the optimum | 107 − 100 = 7; 107 − 98 = 9 | [30] Table I | yes |
| B-03 | 4.3 K, 14 mK/mW | 4.33 K, 14.4 mK/mW | (16.41 − 12.08)/300 | yes |
| C-01 | 65 MHz gives 2.0 mT | 2.01 mT | 65 MHz × √3 / (2 × 28.0 GHz/T) | yes |
| C-07 | 16 K and 12 K | 110 − 94 = 16; 110 − 98 = 12 | [31] nominal Tc | yes |

The error in the first row came from the Phase 3 extraction script: it removed as "legend" every BDD point more than 12 pt from a smooth fit, which dropped the large real spikes of Figs. 3k, 3l and 4b, and it kept the legend marker of Fig. 3i as a spike at 7.3 s. The script was fixed, the traces and Figure 1 were regenerated, and the fold script now also runs the merged-episode and shifted-run tests. The corrected data agree by eye with Figs. 3i–l and 4b.

## 3. Quotations

All 28 claim texts were matched against the paper's text: 25 exactly, A-03 ignoring numbers and symbols, A-01 and D-05 not. All three were checked by hand and are verbatim; the differences are line-break hyphens ("boron-doped", "spike-like") and symbols. The quotation in the C-08 issue ("the transition temperature determined") is verbatim.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. All 28 verdicts, severities and confidences agree with Appendix A of the synthesis.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 | The BDD trace follows the stage ramp with a steady offset in all five runs, which is continuous monitoring; the text itself says spikes may be electrical. | partly | severity lowered, Major to Minor; verdict kept | Figs. 3i–l, 4b and p. 3 ("may also include contributions from microwave-induced electrical perturbations"): monitoring of the ramp stands; only fast features need the caveat. |
| D-04 | The sentence says "suggests"; the next sentences give a mechanism and name pickup. Recurrence with the sweep even points to particular frequencies. | the last point, yes: dips below baseline | severity lowered, Major to Minor; verdict kept | p. 3, the sentences after the claim; neither abstract nor conclusion draws frequency dependence, so those conclusions stand with the sentence withdrawn or caveated. |
| D-06 | The sentence says only that laser and microwave changes are detected that the stage misses; Figs. 2a and 2b show exactly that. | no: the draft objection rested on transients the sentence does not mention, and on a missing control for a result already accepted under D-01 | verdict raised to Supported, severity removed | Fig. 2b and p. 3 (the D-01 sentence): BDD rises at high power while the stage stays flat. Pickup stays noted as untested. |
| C-08 | The claim is hedged; Fig. 2b shows no clear rise at 100 mW; screening survives to 94.3 K. | yes: Fig. 2b is one frequency near 15 K, and the screening bound still allows several kelvin | none; stays Major | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Trace extraction dropped real spikes and kept a legend marker | Script fixed; counts, ranges, periodicity, trace statistics and Figure 1 redone | 00, 03 (C, D), 05, 06, figures/, claims.json | C-05, D-02, D-03, D-04 | no |
| 2 | "Shuffle test" described a test that draws random times; its sensitivity to run structure and threshold was not tested | Text says random times; shifted-run and threshold tests added | 06, this log | D-03, D-04 | no |
| 3 | Severity of D-03 and D-04 above what the rubric's tests give | Minor; moved to section 4 of the synthesis | 03 (D), 06, claims.json | D-03, D-04 | severity only |
| 4 | [31] described as having no signal at 100 K, onset "lost about 16 K below Tc" | Onset marker near 94 K, about 1 MHz shift at 100 K, ±3 K bars, nominal Tc | 03 (C), 04 (ref_31), 06, citations.json | C-07, C-08 | no |
| 5 | D-06 judged on material outside the sentence | Supported | 03 (D), 05, 06, claims.json | D-06 | yes: Partially Supported to Supported |
| 6 | Fig. 2b bound stated without its temperature | "near 15 K" added; reason for Major stated | 03 (C), 06 | C-08 | no |

Final sweep: no source is marked as an error, and a search of the phase files found no remaining use of the superseded trace values outside this log.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [32] (C-008), cited for B-08, which is Supported at Medium confidence on the general statement shown in the preprint of [17]. [17], [23], [30], [31], [33] and [34] were read as preprints only.
