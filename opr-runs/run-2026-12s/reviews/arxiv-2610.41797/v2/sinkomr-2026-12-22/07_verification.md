# Verification log

Done in a fresh context: yes
Web access: yes (record lookup with `verify_citations.py`; source checks against the preprint texts downloaded in this run)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Nogués and Schuller, Exchange bias (1999) | metadata | could not open | — | stays unverified; only C-07 (Cannot Evaluate, Minor) and checklist item P-15 use it |

Valid: C-001 to C-008, C-011, C-012 (10 sources). `verify_citations.py`: 11 records, 11 matches. Recorded quotations were matched against the preprint texts; C-007 differs from the text extraction only in an accented character. C-004 was searched for Kerr, MOKE, dichroism and magneto-optic terms: none. No uncited outside source was found in phases 1 to 6.

## 2. Numbers

Loop values were recomputed with new code from the vector paths of Figs. 1, 2 and 3 (step plus linear background per branch). Path assignment was checked by colour and vertical position: Fig. 1a, 75–225 K; Fig. 1b, 50–237.5 K; Fig. 1c, 112.5–237.5 K, bottom to top; Fig. 2a, red +3 T, blue −3 T, green 0 T; Fig. 2b, loops 1–5. Field axes ±3 T and ±5 T match the ticks; y scales were set from tick labels, and the Fig. 1e axis from its tick lines.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-3: Fig. 2a centres | +0.38, −0.09, −0.16 T | +0.377, −0.092, −0.162 T | (H_down + H_up)/2 | yes |
| C-02, B-04: 200 K centres | +0.53 (1a), −0.20 (1b), −0.29 (1c) | +0.528, −0.202, −0.289 T | same | yes |
| C-04: Fig. 1c, 112.5–237.5 K | +0.48, +0.16, +0.19, −0.23, −0.29, −0.09, −0.13, −0.11 | +0.47, +0.155, +0.19, −0.235, −0.29, −0.09, −0.13, −0.11 | same | yes, after +0.48 → +0.47 |
| B-04: Fig. 1a, 75–225 K | −1.44, −1.18, −0.10, +0.53, +0.18 | the same | same | yes |
| B-04: Fig. 1b | −0.80 (50–75 K), −0.64, −0.03, +0.03, +0.19, −0.20 | −0.80/−0.76/−0.80, −0.64, −0.03, +0.03, +0.19, −0.20 | same | yes |
| C-01: Fig. 2b centres | +0.38 to +0.53 | +0.39 to +0.53 | same | corrected |
| C-05: Fig. 2b widths | 1.31, 1.77, 1.67, 1.59, 1.75 T | 1.31, 1.77, 1.67, 1.59, 1.75 T | H_up − H_down | yes |
| B-07: values at the centre, 10^-6 | −23, −19, −20, −42, −44, −25, +14, +15, +1, +6 | −23, −19, −20, −42, −44, −25, +14, +15, +1, +6 | (CD_down − CD_up)/2 within ±0.1 T | yes |
| B-07: which exceed the Fig. 1e bars | 87.5, 100, 112.5, 212.5 K | 75, 87.5, 100, 112.5, 212.5, 237.5 K at ±0.1 T; only 75 and 87.5 K for every window from ±0.04 to ±0.4 T | bars read from the vector figure | corrected |
| B-06: full step at 200 K; map ratio | 3–5×10^-5; 40–60 | 3.0–5.5×10^-5; 36–67 | half-steps 15–27×10^-6 doubled; 2×10^-3 / full step | corrected to 3–5.5 and about 35–65 |
| D-02: film point scatter | 14–21×10^-6 | 14–27×10^-6 (23–27 at 200 K) | rms about a quadratic fit | corrected |
| D-01: polished-surface scatter | about 3×10^-6 | 2.6–3.9×10^-6 | same | yes |
| B-08: half-steps, 10^-6 | 27, 41, 32 | 26–28, 41, 32 | step fit | yes |
| B-05: centre differences | 1.15, 0.29, 0.73 T | 1.15, 0.29, 0.73 T | run 1 − run 2 | yes |

## 3. Quotations

All 36 claim texts were matched mechanically by `build_claims.py`: 33 exact, 2 as words only (D-05, E-05; subscripts and dash, checked by eye against the text), 1 not found (A-01, a displayed equation, checked against p. 2). The p. 5 sentences quoted in C-09 and D-08 and the source quotations behind C-004 are verbatim.

## 4. Consistency

No claim differed between its scrutiny block, the synthesis table and `claims.json` before the changes below; after them `claims.json` was rebuilt from the blocks and the synthesis table edited to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 (Critical) | Fig. 2a, measured immediately after cooling, has the claimed signs and order; the contrary loops were taken on warming after other sweeps; positive cooling gives positive shifts in two cool-downs | partly | verdict Unsupported → Partially Supported; severity Critical → Major | Fig. 2a; Fig. 2b and Fig. 1c at 112.5–137.5 K against Figs. 1a,b at 100–112.5 K. A narrower statement (positive cooling, positive shift) survives; reversal by negative cooling is still not shown |
| C-09 (Critical) | The loop and its history dependence are on the as-grown surface and go on polishing | partly | verdict Unsupported → Partially Supported; severity Critical → Major | p. 3 and Fig. 3c. The surface part of the title survives, as in D-04; defects and a defect origin of the memory do not |
| D-06 (Critical) | A uniform bulk signal should survive polishing; film and two CVT crystals show none (p. 5) | now yes, in the block | none: no passage answers the damage-layer or cleaved-crystal objections | — |
| E-03 (Critical) | Shared mechanism may be below sensitivity; unexplained sign change suggests non-intrinsic AHE (p. 5) | now yes, in the block | none | — |
| B-04 (Major) | The paper says loops differ between runs; low-temperature shifts are negative in both | partly | severity Major → Minor | p. 3 ("are different in these two runs"); Figs. 1a,b at 50–87.5 K. No conclusion rests on the sign above the sign change |
| B-06 (Major) | Red and blue show both domain states at +1 T | yes, in the block (magnitude) | none | — |
| B-07 (Major) | Sign change and size are visible in the raw loops | no | severity Major → Minor; verdict stays Contradicted | Figs. 1a–c. Onset, sign change and size do not depend on the Fig. 1e points; flatness is judged separately (B-08, Minor) |
| C-03 (Major) | Width changes in Fig. 2b show history dependence | yes | none | — |
| C-04 (Major) | The sentence refers to lower temperatures | now yes, in the block | none: at 150 K, below the sign change, the loop is at −0.23 T | — |
| C-08 (Major) | It is offered as a proposal, with the origin said to be unknown | no | severity Major → Minor | pp. 4–5 ("We propose", "could explain", "remains unknown"). No headline conclusion rests on it |
| D-03 (Major) | Nulls may be below sensitivity | yes | none | — |
| D-04 (Major) | Polishing removes micrometres; defects uniform | yes | literature point added (patchy bulk signal in [C-002]) | — |
| D-05 (Major) | Hematite shows a bulk signal on polished surfaces | yes | none | — |
| D-08 (Major) | [22] does report a surface-state-driven AHE, which is what the sentence cites | no | verdict Contradicted → Partially Supported; severity Major → Minor | p. 5 sentence itself; Fig. 3c carries the conclusion without [22] |
| E-01, E-02 (Major) | Sample-to-sample variation is acknowledged; the link is labelled a hypothesis | yes | none: the abstract goes on to use the link | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-02 rated without weighing the difference in measurement history or the narrower form | block rewritten | group_C, synthesis, claims | C-02 | yes |
| 2 | C-09 inconsistent with D-04, whose narrower form also covers the title | verdict and severity | group_C, synthesis, claims | C-09 | yes |
| 3 | D-08 called Contradicted although [22] does report what the sentence cites | verdict and severity; ref_22 citation verdict | group_D, ref_22, synthesis, claims | D-08 | yes |
| 4 | Severities above the rubric's tests | B-04, B-07, C-08 → Minor | group_B, group_C, synthesis, claims | B-04, B-07, C-08 | no |
| 5 | B-07 list of points outside the error bars | restated by averaging window | group_B | B-07 | no |
| 6 | Map ratio, film scatter, film limit, two loop centres | numbers corrected | group_B, group_C, group_D, synthesis | B-06, C-01, C-04, D-02 | no |
| 7 | Patchy bulk signal in [C-002] not used | added | group_D, synthesis, citations | D-04, D-06 | no |
| 8 | D-06 "strongest reading" could be taken as a surviving narrower form | made explicit that it is D-04's | group_D, synthesis | D-06 | no |
| 9 | Main problems, plain-language, C-09 and C-02 headline rows and headline table followed the old ratings | rewritten | synthesis, methods (topics 2, 3, close-out) | several | — |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (Ref. [38]): C-07's verdict of Cannot Evaluate, and the source of checklist item P-15's benchmark. No Critical or Major finding or Contradicted verdict rests on it.
