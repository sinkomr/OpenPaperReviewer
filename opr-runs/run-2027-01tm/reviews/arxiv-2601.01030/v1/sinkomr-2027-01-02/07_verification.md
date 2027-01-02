# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Wolos et al. 2016 | metadata | could not open | none | stays unverified; g = 19.48 is attributed as quoted in C-014 |

Valid: C-001 to C-012, C-014 to C-016 (15 sources). C-016 (journal version, Crossref record and abstract) was added: it was cited in the intake and synthesis without an entry.

Record check (`verify_citations.py`): 13 match, 3 flagged (C-001, C-005, C-008), each on the year only (arXiv posting against publication year); authors and titles agree. Titles of C-013 and C-016 carry MathML and were compared by hand.

Quotations were matched against the downloaded copies for C-001 to C-010, C-012, C-014 and C-015. C-011 (abstract) was not re-opened; no Major finding rests on it. The negative statements were re-tested: C-002 (33 pages searched: STM is on buffer-layer films, Se vacancies are identified, no vacancy density is given), C-003 (no 15 meV in the preprint), C-010 (no opposite-sign statement; it calls electron and hole mobilities similar).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05 | Fig. 1c twice Eq. (1) | 1.84 vs 3.66 | (2.58 − (−1.09))/2 = 1.84; page rendered at 300 dpi | yes |
| C-01 | 1.00, 1.00, 0.69, 0.38, 0.04 | same | Fig. 2 peaks 2.68, 2.68, 1.85, 1.02, 0.11 | yes |
| E-11 curves, optically thin | A 1:1.57:1.82; B 1:4.0:7.3 | same | peak x = (τ1/τ2)^{τ1/(τ2−τ1)}; A ∝ (N/d)·τ1·x, B ∝ N·x, N ∝ d | yes |
| E-11 curves, 25 QL saturation | A 1:1.11:0.95; B 1:2.8:3.8 | same | N ∝ 1 − exp(−d/25) | yes |
| E-11 "neither preferred" | neither | B fits better | χ² over 5 points, one scale, σ = 0.4: A 7.7, B 3.9 (10 QL: 20, 0.7; 50 QL: 3.5, 7.7; 100 QL: 2.1, 10.5) | no, corrected |
| E-01 | 0.067%, 0.17%, 0.65%, 0.17% (150 meV) | same | tanh(gμB B/2kT); 3gμB B/(4ε_F); kT = 25.85 meV | yes |
| E-03 | v τ ≈ 50 nm; model about 7 A/m | 7.2–8.0 A/m | (1e22/0.003)·1e5 m/s·e·0.003·50 nm = 8.0; with 3e24 m^-3, 7.2 | yes |
| E-03 | convolution peak 0.37–0.67 | same | x(100,100) = 0.37, x(100,500) = 0.67 | yes |
| D-06 | 1.2e12 cm^-2 | same | ε ε0 d/(e μ τ), ε = 100, μ = 0.046 m²/Vs | yes |
| B-04 | about −0.83; 10% | same | 3.05/3.66; (3.66 − 3.05)/(3.66 + 3.05) = 0.09 | yes |

## 3. Quotations

All claim texts were run through `build_claims.py --paper`; 44 were not matched by the plain text match (lost "ti" ligature, symbols). A second match ignoring "ti" and non-alphanumerics covered most. The symbol-heavy texts behind Major findings (C-01, C-05, D-07, E-01, E-02, E-03, E-04, E-07, E-11, E-12, E-17, F-03) and B-01, B-02, B-05, D-06, D-08, E-09 were compared by hand or on the rendered pages; no wording or location error was found. The remaining unmatched Minor and Supported texts were not compared by eye.

## 4. Consistency

No difference found between blocks, synthesis table and `claims.json` after rebuilding `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | p. 4 credits the 15 meV to Ref. [26]; Ref. [28]'s published version was not read | no | verdict lowered (Contradicted to Unsupported), severity lowered (Major to Minor), confidence Medium | p. 4, (A1): "known ε_F ~ 15 meV [26]". The value's use as a bound is carried by E-01 and E-03, so correcting the p. 2 citation changes no conclusion |
| D-08 | Vacancies at the surface interface, compensated by the uniform density n0 = N_SC/d, give exactly the stated field | partly | verdict lowered (Contradicted to Partially Supported), severity lowered (Major to Minor) | p. 5: positive vacancies "at the Bi2Se3 interface" and "n0 = N_SC/d" (Fig. S10); Fig. 4b. Only the statement of the compensating charge is missing; τ ∝ d and the drift direction stand |
| E-09 | Electron and hole Hall currents of a common field do cancel in part | no | verdict raised to Partially Supported; severity unchanged | p. 6 |
| E-12 | The cancellation could by itself make B small | no | answered: block and I-3 now say so; verdict and severity kept, since the size is not given | — |
| E-07 | τ_jz depends weakly on r, so the drift velocity is unchanged | no | answered: the drift-velocity alternative was removed; the Hall angle μB is not fixed by μ n0, so the verdict stays | — |
| E-11 | Supplement IV may use measured absorptance | yes (limit stated, confidence Medium) | answered with the 37–41% absorptance quoted on p. 4; kept Major | — |
| E-01 | Larger g and room-temperature statistics nearly cancel (0.65%) | partly | answered in I-4; kept Major: the value is not derived | — |
| E-02, E-03 | Only an order-of-magnitude estimate is claimed | yes | none: the conversion length is far above measured values and no absolute current is shown | — |
| C-01 | Perhaps "r > 4%" was meant | yes | none: the headline wording must be narrowed, which is Major | — |
| C-05, E-17 | The claim is a correlation, and the paper concedes the ARPES-to-SCC translation is non-trivial (p. 6) | yes | none: title and abstract go further than that caveat | — |
| D-07 | The density is only an order of magnitude and Ref. [27] may differ in its published form | yes | none: it is the only independent anchor of the decay-time model | — |
| E-04, F-03 | "can consistently be explained" and "relevant for" are modest wordings | yes | none: the text (p. 5, p. 7) claims agreement and characterization of SCC efficiency | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-01 rated as contradicted although the paper credits Ref. [26] and Ref. [28] was read only as preprint | Unsupported, Minor, Medium | group_A, synthesis | A-01 | yes |
| 2 | D-08 called a sign error; the compensated vacancy sheet was not given its due | Partially Supported, Minor, Medium; I-5 reduced to D-07; methods and next steps reworded | group_D, synthesis, 05_methods | D-08 | yes |
| 3 | E-09 judged on the citation alone | Partially Supported; cancellation stated | group_E, synthesis, ref_42, C-010 note | E-09, E-12 | yes (E-09) |
| 4 | E-07 said lower mobility lowers the drift velocity, against the paper's τ_jz result | reworded | group_E | E-07 | no |
| 5 | E-11 said neither scenario is preferred under saturation; no use of the paper's absorptance | fit values and depth dependence given | group_E, synthesis | E-11 | no |
| 6 | I-4 did not say the E-01 errors partly cancel | added | synthesis | E-01 | no |
| 7 | Journal version cited without a table entry | C-016 added; its abstract keeps "r ≥ 4%" | citations, synthesis | none | no |

Final sweep: no source was marked as an error; a search of the phase files found no remaining "wrong sign" statement.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (Wolos et al.) was not opened. The g-factor 19.48 used in E-01, E-03 and I-4 rests on its quotation in C-014.
