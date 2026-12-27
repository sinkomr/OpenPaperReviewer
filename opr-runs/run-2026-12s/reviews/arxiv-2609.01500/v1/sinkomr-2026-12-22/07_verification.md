# Verification log

Done in a fresh context: yes
Web access: yes (several hosts refused by the session's network settings)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | ArC ONE product page | none | could not open | — | keep as unverified; no Critical or Major finding rests on it |
| C-003 | Lanza et al. 2019 | metadata | could not open | — | keep as unverified; checklist and methods framing only |
| C-004 | Web search of open datasets; SOTON/D0132 | none | could not open | — | keep as unverified; F-01 stays Supported at Low confidence and the synthesis says so |

Valid: C-001, C-005 (2 sources). C-001: record lookup agrees; the recorded quotation supports the 0.2 V read bias. C-005: DOI handle lookup repeated, response code 100.

Numbered references of the paper named in the phase files ([14], [20], [22], [27] and others) are the paper's own; [14] is C-001, and the others are stated as not opened where a block mentions them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, synthesis | 1,163 devices; ratio 2.2 | 1,162.7; 2.199 | 0.855×408 + 0.887×364 + 0.896×548; 2557/1162.7 (middle rate read from Fig. S13) | yes |
| C-03 | TiOx about 1,025 | 1,025.0 | 0.977×471 + 0.987×551 + 0.038×553 | yes |
| C-05 | 4,619; 1,571 | 4,619; 1,571 | sum of nine n; 6190 − 4619 | yes |
| D-02 | term below 0.2% at 0.5 V | 0.18% at log10 b = −0.677; 0.14% at −0.742 | sinh(0.5b)/(0.5b) − 1 | yes |
| F-06 | tested wordline and bitline uncorrelated | 0.00 | 32 positions of Fig. S4(b): w = b for odd b, w = 33 − b for even b | yes |
| B-05 | about 26 GiB; 36 GiB | 25.5; 36.3 GiB | 1543 MiB / 10^7 rows × 169,270,462; (1543/588) × 13.85 | yes |
| C-06 | ten events differ in sign | 10 | 2107 − 2097; 460 − 450 | yes |
| E-05 | TiOx/AlOy medians "a few ohms" | 3.77 to 76.7 Ω (overall 10.64) | p. 37 | no; corrected |

## 3. Quotations

All 42 claim texts were matched mechanically: 38 exact, 1 (C-01) as words only, 3 not found (A-05, B-03, F-01). The three were checked by hand and are verbatim; line-break hyphenation defeated the match. C-01 agrees with p. 28-29. None mislocated among Critical or Major findings.

## 4. Consistency

`claims.json` was built from the registry and the blocks with `build_claims.py --write`. The synthesis table and headline table were changed together with the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Data Availability already says the record is restricted and will open before publication. | yes: the abstract's "Released as" ignores that statement | none | — |
| C-01 | R2 does separate high from low resistance, and forming is a large resistance change; the claim is only "practical branch-level indicator". | partly | verdict softened from Unsupported to Partially Supported; severity stays Major | p. 29, Fig. S10(b): the separation (99.4% and 96.3%) establishes the narrower statement; it does not test forming state |
| C-03 | The claim is about experiment-level forming events, and the contrast between stacks is far larger than repeats would explain. | no | verdict raised to Supported (was Partially Supported, Major) | p. 21 (definition), p. 29 and Fig. S11 (experiment counts, non-overlapping positive IQRs): the claim as written holds for events |
| C-05 | The rate is defined in the text, with its exclusions. | partly | severity lowered from Major to Minor | pp. 30-31: definition SUCCESS/(SUCCESS+NEVER) and exclusion of irregular sequences; the dependence on stack and area stands as a conditional rate |
| D-02 | The paper says lower-b branches are simply closer to linear, so the ordering holds. | yes | block notes the reply; severity stays Major (headline, narrower form only) | p. 32 keeps the ordering, not the TiOx value |
| D-03 | A metallic low-resistance state is ohmic, and the paper separates the lower-b population. | no | severity lowered from Major to Minor | p. 32 and Fig. S16(b) report the lower-b subset separately; p. 7, Fig. 4(e) uses the higher-b subset, so no conclusion beyond D-02 (judged there) depends on it |
| E-05 | Volatility is defined operationally, and p. 27 already says readout noise can affect it. | no | answered with evidence; severity stays Major | p. 27 states the caveat, but pp. 7 and 37 draw the dependence without applying it |
| F-04 | The sentence claims a workflow with traceability, not a good model; the interface is stated to be exploratory. | no | verdict raised to Supported (was Partially Supported, Major) | p. 9: "designed for exploratory fitting, diagnostics, and data review"; Fig. 6 shows the workflow, so the sentence holds; the low R2 stays as a note |
| F-05 | The features are presented as descriptive summaries, with noise caveats. | no | answered with evidence; severity stays Major | pp. 21-27 give the caveats; p. 7 still claims a "reliable basis" with no test |
| F-06 | Axis numbers are positions after clustering; the individual panels do not need the key. | partly | severity lowered from Major to Minor; verdict stays Contradicted | p. 7: Figs. 4(c)-(g) "explicitly validate" distributions and name their own quantities, so a corrected key leaves every conclusion in place |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-01 verdict was Unsupported although the block stated an established narrower form | Partially Supported | group_C, synthesis, claims.json | C-01 | yes |
| 2 | C-03 and F-04 faulted claims for things they do not say | Supported; remarks kept as notes | group_C, group_F, synthesis, claims.json | C-03, F-04 | yes |
| 3 | C-05, D-03, F-06 rated Major although no conclusion changes beyond a caveat or correction | Minor | group_C, group_D, group_F, synthesis, claims.json | C-05, D-03, F-06 | no |
| 4 | E-05 said TiOx/AlOy medians are a few ohms and that voltage dependence is mainly TiOx | range 3.8 to 77 Ω; both TiOx stacks | group_E | E-05 | no |
| 5 | The paper's own noise caveats (pp. 21-27) were not addressed | addressed in C-01, E-05, F-05 and the synthesis | group_C, group_E, group_F, synthesis | C-01, E-05, F-05 | no |
| 6 | F-06 asserted wordline and bitline independence without evidence | Fig. S4(b) layout added | group_F, synthesis | F-06 | no |
| 7 | D-02 stated that b is not determined, without a known noise level | "likely", "probably" | group_D, synthesis | D-02 | no |

Final sweep: no source was found in error, so none had to be removed from the phase files.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-002 (the quoted 1 nA minimum current, C-01 block and Methods Topic 1); C-003 (checklist items P-14 and P-15 and the yield practice in Methods Topic 2); C-004 (F-01, Supported at Low confidence).
