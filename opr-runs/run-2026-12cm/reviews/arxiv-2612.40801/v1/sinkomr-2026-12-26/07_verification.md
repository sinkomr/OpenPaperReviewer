# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | Ref. 7 (Lou et al. 2022), used in F-01 without being opened; the statement that it used set angles is wrong | full_text | error | unsupported | statement replaced; source added as C-014 |
| C-012 | JCGM 100:2008 | full_text | error | unsupported | it does not ask for figure-by-figure steps or raw data; statement narrowed to clause 7.1.4, then confirmed |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-011, C-013, C-014 (12 sources), plus C-012 as now cited.

C-006 now carries the published DOI. The record lookup does not hold the Zenodo identifier of C-008; the record and its file list (Main_Text.pdf only) were opened again. C-013 was read as an abstract. The abstract of C-001 was read again through OpenAlex.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03 | exact and radial branches differ by up to about 0.02 | same list of values | reviewer script re-run (second shell, 15°: 0.551–0.615 exact; 0.571, 0.583 radial) | yes |
| C-03, C-01, old I-1 | the published maps rest on the radial approximation | no | exact-vector and radial curves overlaid on Figs. 3d and 4b: exact follows them to about 0.003, radial does not | **no** |
| C-01 | measured flat line near 0.68 without a calculated partner | 0.682 | column-averaged profile of Fig. 3e, 22–38° | yes |
| E-02 | correlation 0.06 → 0.42 at 0.28°; rms 0.29 → 0.23; 0.65 outside | 0.062 → 0.424; 0.286 → 0.225; 0.646 | script re-run; four frequency bands give shifts of 0.24–0.30° | yes |
| E-03, E-05 | median 0.40; 0.83–0.86; one-turn pairs 0.34–0.84, median 0.64 against 0.38 | same | script re-run | yes |
| A-06 | 1.68 µm; points near 1.2 µm | 1.68 µm; 1.21 µm | 2 × 0.61 × 550/0.40 nm; 400/(2 sin 9.5°) nm; Fig. 1f viewed | yes |
| D-03 | 0.80 | 0.80 | 0.72/0.90 | yes |
| D-05 | 0.60; 0.49 | 0.60; 0.49 | exp(−Δκ·50 nm), Δκ = 0.0157 × (0.877 − 0.235); 0.0157 × (1.923 − 1.015) | yes |
| E-06 | 22.9 µm at 1°; 0.35°; 0.7° | same | a/(2 sin(θ/2)) | yes |

## 3. Quotations

All 37 claim texts were matched against the paper text: 35 exactly. C-05 (which contains an ellipsis) and D-02 (hyphenated across lines) were checked by hand and are verbatim. Source quotations of C-001, C-002, C-004, C-006 and C-008, which a plain match against the saved copies did not find, were checked by hand.

## 4. Consistency

`claims.json` is built from the registry and the blocks; the synthesis table was updated for C-02 and C-03. No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | The parameter-free model gives the fan from 0° and the flat branches, and normal incidence is stated | yes, after rewrite: strong measured lines lack a partner, and the Conclusions say the model "establishes the reciprocal-space origin of the measured resonances" | evidence restated | — |
| C-02 | The claim says only "several principal features" and the next sentences name two misses | no | severity lowered Major → Minor | p. 11: the claim is hedged and survives with the caveat that the comparison is by eye |
| C-03 | The figures were computed correctly; only the SI description is off | no | severity lowered Major → Minor | Figs. 3b, 3d, 4b follow exact-vector sampling; SI S13.5 states that direct evaluation removes the approximation. Correcting the text leaves the conclusions standing |
| D-01 | The second shell adds dense structure at 0.56–0.59 that the first shell lacks | yes, I-2 | none | — |
| D-02 | Higher-order scattering is known, and the second-shell lines fill the right window | yes: no curve follows the arcs of Fig. 4c | dependence on C-03 removed | — |
| E-03 | RCWA shows strong displacement dependence and successive alignments differ | yes, I-3: offset is not measured | none | — |
| E-04 | The claim says only "consistent with" | yes: p. 17 goes on to say the simulations "support the assignment", with no measured feature assigned | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review said the model maps sample the radial approximation, and made C-01, C-02 and D-02 depend on it. The published maps follow exact-vector sampling | C-03 rewritten as an SI description error; C-01, C-02 rewritten; dependencies and blocks on C-03 removed; synthesis summary, I-1, Minor list, methods and next steps updated | group_C, group_D, 02, 05, 06 | C-01, C-02, C-03, D-02 | Verdicts no; C-02 and C-03 Major → Minor |
| 2 | Ref. 7 described as using set angles; it varies the angle continuously in a microwave bilayer. The paper's p. 4 sentence citing it among static snapshots was missed | F-01 and F-03 checks corrected; Minor point, reference note and C-014 added | group_F, 01, 06, citations | F-01, F-03 | no |
| 3 | GUM cited for more than it says | statement narrowed | 05 | methods | no |
| 4 | C-012, C-013 unopened | opened | citations, 06, run.json | methods | no |
| 5 | C-006 identifier pointed to the preprint | DOI given | citations | E-04, E-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-001 (correspondence relation) and C-013 rest on abstracts. References 15 and 28 are named in F-02 as not opened, and no statement rests on them.
