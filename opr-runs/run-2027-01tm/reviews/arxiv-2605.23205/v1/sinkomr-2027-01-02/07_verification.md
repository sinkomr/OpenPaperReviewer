# Verification log

Done in a fresh context: yes
Web access: yes (publisher, arXiv and record pages saved in this run were re-read; record lookup run against Crossref and arXiv)

## 1. Sources

All eight sources in `citations.json` were checked: the record lookup gave 8 matches, and each recorded quotation was found in the saved copy (the C-005 quotation by hand, because of the two-column layout).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Li, X. et al., PRL 119, 056601 (2017) | full_text | error | other (value misread: not the zy geometry of the paper) | corrected in D-02 and I-3; verdict unchanged |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008 (7 sources). C-002 and C-008 were read as abstracts.

Checks on the sources behind the main findings:
- C-002 (E-03): the abstract reports "a non-thermal process that does not require the transient melting of antiferromagnetic order" beside a temperature-assisted one. This is inconsistent with "cannot happen without enough heating to remove the anisotropy barrier" as a general statement.
- C-003, C-004 (E-04): C-003 reports that without field a film heated past its ordering temperature ends demagnetized. C-004 describes earlier switching as needing a collinear field and reports field-dependent switching under self-heating. Both support the finding on E-04 as the review states it. C-003 also supports the remark on interfacial spin current and fall time (E-02).
- C-005 (C-03): the remanent field is "directed opposite to the last experienced strong field". After a ∓200 mT preparation it therefore has the sign of the ± cooling field, as the review says. The source concerns an MPMS; the review says so.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, C-05 (Fig. 2c) | 0.71 (-0.1), -0.88 (+0.1), -0.07 (0), 0.91-0.95 (0.3-0.6) | same, 15 points | rendered at 600 dpi, axis 1/0/-1 as scale | yes |
| C-03 zero crossing | within about 0.02 mT | about -0.006 mT | linear between -0.05 (0.48) and 0 (-0.07) | yes |
| D-02 (Fig. 3b) | 0.74; +0.05 to -0.03; 0.47 to 0.39 | same within ±0.02 | rendered at 600 dpi | yes |
| D-02 reversed fraction | f ≈ 0.23 | 0.23-0.24 | (1 - 0.39/0.74)/2 = 0.24; with 0.4, 0.23 | yes |
| D-02 expected plateau | 23 S/cm at 400 K, a third of 250 K, signal about 0.2 | 33 and 80 S/cm (zy), ratio 0.41; about 0.2-0.4 | C-006 Fig. 3; resistivity nearly flat | no, corrected |
| F-02 | 25-35 ns; 5e7 A/cm² | same | 125-175 K / 5 K/ns; sqrt(25-35) × 1e7 | yes |
| F-03 | about 1700 K | 1667 K | 6.25e-14 J / 3.75e-17 J/K | yes |
| F-04 | diffusion length about 50 nm | 50 nm | sqrt(7.5/3e6 × 1e-9) | yes |
| F-01 | 5.0 K; 8 K at 250 µΩ cm | 5.0; 8.3 | J²ρτ/(ρm C) | yes |
| C-05 | 0.7 is 85:15 | 85:15 | (1 + 0.7)/2 | yes |

## 3. Quotations

`build_claims.py` compared all 27 claim texts with the paper: 18 exact, 9 matching as words only, 0 not found. The nine (A-01, A-03, B-02, B-03, C-01, C-03, F-01, F-02, F-03) were read against the extracted text by hand; the differences are symbols, subscripts and line breaks, and the numbers agree.

## 4. Consistency

Verdicts, severities and confidences agree between the blocks, Appendix A and `claims.json` (built from the blocks).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-03 | The Discussion states the heat-assisted picture conditionally and contrasts it with pure spin-orbit torque switching; reference 26 is cited. A narrower form therefore stands. | partly | answered: the Conclusion drops the condition and states a universal negative; Major was considered and not applied, because the rubric makes a Contradicted headline claim Critical | — |
| C-03 | Fig. 2c is symmetric and crosses zero at nominal zero, so no large offset exists; the field was ramped slowly. | yes, C-03 block and I-2 | none | — |
| C-04 | Fifteen fields and both signs give a consistent curve. | yes, C-04 block | none | — |
| C-06 | The stated cycle may give branches that overlap within marker size; no headline rests on the loop, and both polarities are set against an opposite preparation. | partly | severity lowered, Major to Minor | Fig. 2 caption and Fig. 2a,b (p. 3), Fig. 3a: the order is set against the prepared state, so the abstract and Conclusion stand without the loop statement |
| D-02 | The final states at 409 and 438 K differ plainly, whatever the plateau reads. | yes, D-01 Supported | none | — |
| D-03 | Fig. 1c gives B0 above 0.2 mT up to at least 420 K, so order must be largely removed. | yes, D-03 block (window within a few kelvin of TN) | none | — |
| E-02 | The sentence is an analogy; films in the literature show heating followed by torque-set cooling. | yes, E-02 block | none (headline claim held only in part stays Major) | — |
| E-04 | "Some" experiments and "helps to reconcile" are hedged. | yes: the named regime where heating is sufficient still needs a field | none | — |
| F-04 | The adiabatic condition is stated. | yes: the nanopillar example and the design guidance ignore it | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Anomalous Hall conductivity taken from the wrong geometry | 33 S/cm, 0.4 of the 250 K value; expected signal about 0.2-0.4 | group_D.md, 06_synthesis.md, citations.json | D-02 | no |
| 2 | C-06 severity Major for a statement no headline rests on | Minor; moved to section 4 | group_C.md, 06_synthesis.md, claims.json | C-06 | no |
| 3 | C-02 severity Minor for a sign-label mismatch that affects no conclusion (answered by Fig. 1b, p. 2: the cooled state is the one the same field sign gives isothermally) | Cosmetic | group_C.md, 06_synthesis.md, claims.json | C-02 | no |
| 4 | Synthesis did not say what form of E-03 the Discussion states, and did not say that the central observation survives | both added | 06_synthesis.md | E-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the misread value.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. References 26 and 27 (C-002, C-008) were read as abstracts only.
