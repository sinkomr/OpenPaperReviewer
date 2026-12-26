# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Gómez Salvador et al., Phys. Rev. B 110, 094514 (2024) | full_text (arXiv:2401.05503v1) | error | other: the quotation had an inserted word ("the squeezing") | quotation corrected; also C-02 re-judged in the light of what the source says about excitation-axis positions |

Valid: C-002 to C-010 (9 sources). All ten records match by identifier lookup (`verify_citations.py`); two titles with markup were compared by hand. C-002 to C-009 quotations were matched against the downloaded copies; C-010 against its abstract (OpenAlex), the only access.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-05 wp at 0.93 Tc | 1.02 THz | 1.02 THz | wp0 = 2.0/sqrt(1-0.41^4) = 2.03; 2.03 x sqrt(1-0.93^4) = 2.03 x 0.502 | yes |
| E-05 temperature where wp = 1.35 THz | 0.86 Tc | 0.864 Tc | t^4 = 1-(1.35/2.03)^2 = 0.558 | yes |
| E-05 curve reading there | 0.14 (0.12-0.18) | 0.14 (0.11-0.16) | log-axis pixel reading of Fig. 5c at t = 0.851-0.876 | range corrected |
| E-05 point and curve at 0.685 Tc | 25 % below | about 18 % below | 0.52 against 0.63 | corrected |
| E-05 point and curve at 0.82 Tc | 0.28 and 0.27 | 0.28 and 0.24 | same reading | corrected |
| C-02 expected R position along wtau | -1.35 THz | not a valid expectation | [17]: excitation-axis position is set by the pulse spectrum | withdrawn |
| E-01 Tc and 1.1 Tc against floor | 1.7 and 1.3 | 1.67 and 1.30 | 0.050/0.030; 0.039/0.030 | yes |
| E-08 offsets and ratios | 3.5 K, 8.4 K; 2.4 to 15 | 3.47 K, 8.40 K; 2.4 to 15.6 | 0.095 x 36.5; 0.23 x 36.5; 3.5/1.44; 8.4/0.54 | yes |
| B-03 threshold field | 63 and 41 kV/cm | 63 and 41 kV/cm | h x 2 THz = 8.27 meV; /(2e d), d = 0.66 and 1 nm | yes |
| C-06 channel difference | about 0.5 THz | about 0.5 THz | 1.85 - 1.3, Fig. 4 | yes |

## 3. Quotations

All registry claim texts were matched against the paper text with `build_claims.py`. A-04 and C-07 are not matched mechanically because a hyphenated line break splits a word; both were checked by hand and are verbatim.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks; synthesis tables, issue headings and run record were updated to match. No other differences were found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | The cited theory pins the excitation-axis position to the pulse spectrum; the shift is along emission | no | verdict raised to Supported; the linear-data comparison split off as C-09 | p. 6, Fig. 3c and Fig. 4 show the shift and p. 4 states the 2 THz drive; the channel contrast stands |
| C-05 | [17] predicts two coexisting peaks near Tc | yes (Literature) | none | — |
| C-07 | Theory and vanishing signal at high T argue against an artefact | yes (Alternatives, I-1) | none | — |
| C-08 | A change between 15 K and 34 K is measured | yes (narrower statement) | none | — |
| D-01 | The supplement holds the derivation; the main text gives the free energy and a scaling argument | yes | none | — |
| D-05 | NR has the largest absolute response, hence sensitivity | no | answered in the block; "all responses" still omits pump-probe (p. 5) | — |
| E-01 | The earlier study also saw responses above Tc; two floor points act as a control | yes | none | — |
| E-02 | The 40 K map has a central cluster at the drive frequency | yes | none | — |
| E-03 | Softening explains the loss, and a rephasing signal half the NR one would be near the floor | partly | severity lowered to Minor | the abstract and the summary (p. 9) do not use the statement, so they stand without it |
| E-04 | Floor points at 1.23 and 1.37 Tc control the tail | yes | none | — |
| E-05 | 1.35 THz is a pulse-filtered emission peak, not wp | partly | answered in the block and I-2; Major kept because no excess at 0.8 Tc is shown | — |
| E-08 | A crossover marks onset of decoupling; the text offers it as intuition | no | severity lowered to Minor, confidence to Medium | p. 8 "One way to intuit this behavior"; abstract and p. 9 summary do not rely on it |
| F-01 | The method is shown to follow the transition; [17] supports it | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-02 expected the rephasing peak near -wp along wtau, against the cited theory; 2Q also shifts along wtau, which the summary denied | C-02 split (C-02 Supported; C-09 Cannot Evaluate, Minor); issue I-6 removed; old I-7 moved to minor points | registry, group C, synthesis, methods, ref_17 | C-01, C-02, C-09 | yes |
| 2 | E-05 curve readings slightly off; inference stated without its condition | readings and wording corrected | group E, synthesis | E-05 | no |
| 3 | E-03, E-08 rated Major although no conclusion rests on them | Minor | group E, synthesis | E-03, E-08 | no (severity) |
| 4 | B-03 layer spacing was recalled | sourced to C-007; strongest reading corrected (fields together are comparable to 63 kV/cm) | group B, synthesis, citations | B-03 | no |
| 5 | C-001 quotation not verbatim | corrected | ref_17, citations | — | no |

B-02 was checked against Fig. 1c (points reach about 1.10) and left unchanged.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none that the review relies on. [13] was read as an abstract only. Paper references that the review does not rely on were checked as records at most.
