# Verification log

Done in a fresh context: yes
Web access: yes (records looked up with `verify_citations.py`; sources read from the copies the review fetched in this run)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Ref. [18], Marchand et al. | metadata | not opened | none | added: named in the Phase 1 triage, had no entry; unverified |
| C-009 | Ref. [34], Hickie et al. | metadata | not opened | none | added, as C-008 |
| C-010 | Ref. [37], Katiraee-Far et al. | metadata | could not open | none | added: named under E-04; no finding rests on it |
| C-011 | Ref. [64], Noack et al. | metadata | not opened | none | added: named under B-07; no finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources; records match, C-006's title compared by hand). The quotations for C-004 and C-005 were true but did not support the statement attached to them; both were replaced (corrections 7). The other references of the paper that Phase 1 names only for record irregularities ([6], [20], [21], [24], [46], [52], [54], [57], [71]) are not sources of any statement in the review and have no entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02 | 14,312 and 5,632 evaluations | same | 258×4 + 126×6 + 126×10 + 512×11 + 512×11 = 14,312; 512×11 = 5,632 | yes |
| E-02 | about 2.5 rounds, about 50 min | 2.54, 51 min | 14,312 / 5,632; × 20 | yes |
| E-01, E-02 | 43%, nearly 500% | 42.8%, 496% | 0.917/0.642 − 1; 0.697/0.117 − 1 | yes |
| E-03, I-1 | about half the drive frequencies | 0.53, 0.56 | 92.04/175; 106.44/191 | yes |
| Topic 3 | \|B\| = 20.7, 27.7 mT | 20.66, 27.67 | root sum of squares | yes |
| Topic 4 | g = 0.42, 0.45 | 0.417, 0.455 | f / (13.996 GHz/T × 0.030 T) | yes |
| G-01 | 70 min, last segment 20 min | same | 600 dpi crop of Fig. 1d; 70 − 50 | yes |
| B-04 | 0.60 | 0.60 at tc = 0 | τ = 0.15/ln 3, g(0) = 1/3, w6 g = 0.05; 0.55 + 0.05 | yes (0.70 is the ceiling of Eq. 2) |
| F-02 | 92% | 92% | 184/200 | yes |

## 3. Quotations

All 38 claim texts were matched against the paper's text: 36 exact, 2 (C-04, D-01) as words only because of subscripts and symbols; both were compared by eye and are correct. The quotations in the Major finding and in the headline blocks were checked. "No other parameter adjusted by hand" in the synthesis paraphrased the Fig. S6 caption inaccurately and was replaced by the caption's words. A page reference "p. 46" (readout calibration) was a file page; it is Note S3, S-16.

## 4. Consistency

No claim differed between its scrutiny block, the synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the registry and blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 | Round five, at one field, took the best score from 0.642 to 0.917; the field change is disclosed in the supplement. | Partly: E-01 recorded the rise, but E-02 put the fixed-field gain at 0.45 to 0.66 only | answered with evidence; verdict and severity kept (score is not coherence; the Rabi traces are not compared at one field) | — |
| E-03 | Both sentences of the caption are literally true; "as in (b)" is the colour convention; Figs. S6 and S7 give fields and frequencies. | No | verdict lowered, Contradicted to Partially Supported; Major kept | Fig. 4d caption, p. 9: the right panel did follow optimisation and colours mark lower and upper frequencies. The pairing still is not like for like, and neither the caption nor p. 10 says so. |
| G-01 | The autonomous tune-up ends with resonance detection and first Rabi drive (about 50 min); the optimiser is launched by hand afterwards and is not part of it. | Partly: raised as an alternative only | verdict raised to Supported; severity removed (was Major) | p. 9, "To conclude this tuning stage, ANITA applies a coherent microwave drive" and "launched manually after the otherwise fully autonomous spin qubit tune-up"; p. 10, "∼20 minutes", equal to the last 20 min segment of Fig. 1d. The bound of 1 hour therefore holds; only the figure caption needs a clarification. |
| G-03 | One run needed no supervision; multi-tile validation is openly listed as the next step. | Partly | verdict lowered, Unsupported to Partially Supported; severity lowered, Major to Minor | p. 10-11, "An important next step will be to validate ANITA across many individually addressable tiles". No headline claim or result rests on the sentence; with "in principle" every conclusion stands. |

B-04 (Contradicted, Minor) was also tested: the passage adds the tc term after its sums. The verdict was kept, since the sentence speaks of the score, and Eq. 2 and Fig. 2d include that term in a single-dot score; the reply is now stated in the block.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-02 omitted that the score rose 0.642 to 0.917 within round five at fixed field | Internal evidence, strongest reading, I-1 and summary rewritten | group_E, synthesis, Phase 5 | E-02, E-03 | E-02 no |
| 2 | E-03 Contradicted although the caption's sentences are true | Partially Supported | group_E, synthesis | E-03 | yes |
| 3 | G-01 judged against a reading the paper's p. 9 excludes | Supported; finding I-2 removed, caveat moved to minor points | group_G, synthesis, Phase 5 | G-01 | yes |
| 4 | G-03 rating did not allow for the established narrower form or the stated limitation | Partially Supported, Minor, Medium; finding I-3 moved to minor points | group_G, synthesis | G-03 | yes |
| 5 | "Rotated by hand" and "no other parameter adjusted by hand" go beyond the Fig. S6 caption; "these qubits" suggested Ref. [69] measured the same qubits | Wording follows the sources | synthesis | E-02, E-03 | no |
| 6 | B-04 did not state the reply or the dependence on predicted tc; "p. 46" | Added; page reference corrected | group_B, group_A | B-04, A-01, A-04 | no |
| 7 | Quotations for C-004 and C-005 did not support the attached statements | Replaced with passages from the copies read | citations.json, ref_68, ref_69 | E-02, D-01 | no |
| 8 | Four sources without a table entry | C-008 to C-011 added as unverified | citations.json, synthesis | E-04, B-07 | no |
| 9 | F-03 omitted that distance labels cover only a subset | Noted under alternatives | group_F | F-03 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 to C-011 (Refs. [18], [34], [37], [64]). Only their records were confirmed. No verdict or severity rests on them; [37] and [64] are mentioned under E-04 and B-07 as works the paper cites, and [18] and [34] only in the reference triage.
