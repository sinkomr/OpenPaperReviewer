# Verification log

Done in a fresh context: yes
Web access: yes (some publisher and repository hosts are outside the session's network settings)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Jermain et al., arXiv:1612.01954 | full_text | error | unsupported | The review said C-006 and C-009 call out-of-plane FMR or a two-magnon fit "the usual test"; neither does. Patched: only the two-magnon term is attributed to them, the rest is marked as the review's unverified judgement. Quotation replaced; status corrected. D-08 unchanged. |

C-009 is the second source of the same sentence; it does write the linewidth with a two-magnon part, so it stays confirmed. Its quotation was lengthened.

Added: C-015 (record of the paper's Ref. 6, used by the cosmetic finding and missing from the table).

Valid: C-001 to C-005, C-007 to C-015 (14 sources).

Records: `verify_citations.py` matched all 15 identifiers. Its title notes on the short printed references were compared by hand. Passages supporting the statements behind D-11 (C-001 abstract, C-002 text), B-08 (C-007) and D-12 (C-005) were reread. Abstracts of C-001, C-004, C-008, C-010, C-011 and C-013 were re-fetched from OpenAlex, Crossref or OSTI.

Ref. 26 (not reached) and Ref. 43 (not opened) are references of the paper on which the review rests no statement; they have no entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, E-05 | α 1.1e-3 at x=2.53, 1.9e-3 at x=2.59; difference (7.4±1.8)e-4 | same, read at 300 dpi | 18.6−11.2=7.4; √(1.2²+1.3²)=1.77 | yes |
| I-1, E-05 | √3 d111 reversed | 1.2347 (2.53), 1.2341 (2.59) | Fig. 4a | yes |
| I-2, D-04 | refit (2.35±0.11)e-4, (16.5±0.3)e-4 | 2.35±0.11, 16.47±0.30 | the review's digitization script rerun on the PDF; plotted fit slope times 14 | yes |
| I-2, D-09 | 3.7, 2.1, 2.0, 2.9 (1e-4) | same | Fig. 3f at 300 dpi | yes |
| D-11 | 2.4 times lower; 4.5 times higher | 2.35; 4.50 | 2.02/0.858; 9.1/2.02 | yes |
| I-3, E-09 | factors 3.3, 9.2, 5.5 at 9.9, 13.8, 15.7% | same | Fig. 4c inset | yes |
| I-3, B-02 | thickness 51 to 69 nm | 51 to 68 nm | 0.15406/(Δ2θ·cos 25.5°) for periods 0.143° to 0.19° | corrected |
| D-07, D-12 | 0.72% strain | 0.73% | (12.466−12.376)/12.376 | yes |
| B-08 | dashed lines at 0.87634 and 0.71509 nm; films 0.8756 | 0.8763, 0.7150, 0.8755; bulk 0.87511 | pixel rows; 1.2376/√2 | yes |
| D-08 | about a quarter of the slope; 0.02 mT rms, 0.57 mT intercept | 0.019 mT, 0.57 mT | script output at 0.05 mT/GHz scaled by 0.6 | yes |

## 3. Quotations

All 43 claim texts were matched by script: 28 exact, 12 matching as words only, 3 not found. The three (A-05, B-08, B-09) are verbatim; line-end hyphenation in the text extraction causes the miss. The numbers in the twelve word-only matches were compared by hand and agree. The ellipsis in E-09 omits one sentence. Page locations of D-04, D-06, D-07 and D-08 were wrong by one page and were corrected to p.6.

## 4. Consistency

After rebuilding `claims.json` from the blocks, no claim differs in verdict, severity or confidence between its block and the synthesis table. Every change below was made in both.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-05 (I-1) | The text gives x = 2.54 to the 0.4 Pa film, and scaled XPS orders 0.4 below 0.5 Pa; in that order α and d111 are monotonic | partly (swap mentioned; XPS order missed) | answered with evidence; confidence High to Medium; "monotonic in pressure" restricted to below 1.5 Pa | — (verdict and severity unchanged: Fig. 4 plots ICP values and the methods disagree) |
| E-01 (I-2) | "Approximately"; the x = 3.00 film gives 2.0±0.7e-4 | partly | answered with evidence | — |
| D-09 (I-2) | The stated regime 1.5 < PAr excludes the 1.5 Pa film; the other three agree | yes, in part | answered with evidence; confidence High to Medium | — |
| D-11 (was I-3) | "Comparable" means same order of magnitude; 2.02e-4 and 8.6e-5 are both of order 1e-4 | no | verdict lowered (Contradicted to Partially Supported); severity lowered (Major to Minor); confidence High to Medium | Abstract (p.1) claims only comparability with single-target values (E-02, supported); Sec. IV (p.8) repeats no "lowest ever" comparison, so every conclusion stands once the sentence is corrected |
| E-08 (I-3) | "Significant role", not sole cause; further study of interface, depth profile and defects is requested (pp.4, 7) | partly | answered with evidence | — (those caveats do not cover other effects of pressure) |
| E-09 (I-3) | A rough indicator; 3.3 is near "two to three", 9.2 near "tenfold"; all points are plotted | partly | answered with evidence; wording of I-3 made fairer; confidence High to Medium | — |

E-09 is not repeated in the abstract or the conclusion. Its Major rating follows from the headline designation in the registry and the rubric's rule for a headline claim that stands only in a narrower form.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-11 rated Contradicted, Major | Partially Supported, Minor, Medium; main problem I-3 moved to minor points and I-4 renumbered I-3 | group_D, synthesis, ref_8, ref_9 | D-11 | yes |
| 2 | A-05 rated Supported although the cited paper shows no computation | Partially Supported, Cosmetic | group_A, synthesis | A-05 | yes |
| 3 | D-13 rated Supported although its stated premise fails | Partially Supported, Minor, blocked by D-12 | group_D, synthesis, ref_40 | D-13 | yes |
| 4 | "Monotonic in pressure" stated for the whole range; α is not monotonic within 1.5 to 3.0 Pa | restricted to below 1.5 Pa | synthesis, group_E | E-05 | no |
| 5 | XPS ordering of the two most deficient films not reported | added | synthesis, group_B, group_E | E-05, B-07 | no |
| 6 | Attribution to C-006 and C-009 | see section 1 | group_D, methods, citations | D-08 | no |
| 7 | Confidence High on judgements experts could weigh differently, or resting on a preprint | Medium | group_D, group_E, synthesis | D-09, D-12, E-05, E-09 | no |
| 8 | Thickness range 51 to 69 nm; page numbers; unclear wording on composition overlap with Ref. 41 | corrected | several | B-02, D-04, D-06, D-07, D-08 | no |
| 9 | Ref. 6 record missing from the citations table | C-015 added | citations, synthesis | — | no |

Final sweep: after corrections, a search of every phase file found no remaining attribution of the "usual test" statement to C-006 or C-009. No source was removed.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Read below full text: C-001, C-004, C-008, C-010, C-011, C-013, C-015 (abstracts). Preprints or manuscripts, not the published versions: C-002, C-003, C-005, C-006, C-007, C-009, C-012, C-014; D-12 depends on the preprint of Ref. 40.
