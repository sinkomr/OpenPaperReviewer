# Verification log

Done in a fresh context: yes
Web access: yes (record lookups by verify_citations.py; sources checked against the preprint copies downloaded in this run)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Hajlaoui et al. 2012 | full_text | error | unsupported | statement corrected in E-04 and the synthesis: non-Fermi-Dirac at 0.1-0.4 ps, fits at 2 and 3 ps, abstract says recovery takes a few ps |
| C-008 | Puntel et al. 2026 | none | could not open | — | stays unverified; B-05 rests on the paper's figures |

Valid: C-001, C-002, C-003, C-005, C-006, C-007, C-009 (7 sources). Their quotations were matched in the preprint text. Record lookup: 6 matches, 2 mismatches (C-006, C-007: the record is the 2019 preprint, the reference gives the 2020 journal year; not errors), 1 without identifier.

## 2. Numbers

Figure values were re-digitized from the embedded images with new code.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-07, Fig. 3D curve | 1.00 + 0.52 exp(-t/2.15 ps), rms 0.002 | 2.135 ps, A 0.519, rms 0.0019 | least squares, 0.8-9.5 ps; after 2 ps the curve gives 1.96 ps (Table 1) | yes, but it is the authors' fit, not data |
| D-07, Fig. 3D points | curve follows points within scatter | no | 126 circle centres; residual to curve -0.009 after 5 ps; single exponential to pre-pump level 1.006: rms 0.012, reduced chi2 2.8; scatter 0.007 | no |
| D-01, peak | about 37 percent | curve 37, points about 36 | reading | yes |
| D-01, spectra integrals | +38, 20, 7, 2, -1 percent | +41, 22, 8, 2, 0 | sum -0.35 to 0.6 eV against -2 ps | yes |
| D-02, E-01, gain/loss at 0.6 ps | about 4 | 4-8.5 | split at EF; range from normalization | partly |
| D-03, unmatched gain | 77, 64, 37, 12 percent | 87, 79, 53, 21 (75, 59, 13, <0 with pre-pump rescaled 6 percent) | (gain - loss)/gain | partly |
| E-02 | within 15 percent | gain/loss 1.26 at 6 ps, 0.91 at 9 ps; net 1.5 and -0.2 percent | as above | partly |
| D-02, budget | about 1 percent of photons | 0.8 percent | 0.37 × 8e12 / (0.5 × 8.3e14) per cm^2 | yes |
| E-07, tail slopes | 28.8 and 19.3 per eV; 405/600 K, 360/530 K | 30.4 and 19.4 per eV (0.1-0.25 eV); 382/598 K flat, 360/544 K linear; other windows 357-435 and 497-680 K | ln N slope; kT = 1/slope | roughly; window dependent |
| E-07, ratio degeneracy | 300/395 as good as 400/590 K | ratios within 4 percent over 0-0.25 eV | Fermi functions | yes |
| E-04, tail fits | rms 0.04, 0.05, 0.09, 0.10; 0.12 at 9.1 ps | 0.04, 0.05, 0.09, 0.13; 0.11 | (E+0.35) f(E,T) | yes |
| E-05, ratio at EF | 0.8 against 1.05 | 0.92 against about 1.05 | read from Fig. 4C | no, corrected |
| C-07, Eq. (4) | -5.0 A at t0 - 2 ps | -5.0 A | erf(-large) = -1; exp(2/1.24) = 5.0; printed form is zero at t0, curves are near half height | yes |
| C-02 | 0.57 and 0.33 ps | step 95 percent 0.57 ps; interval 6 peak 0.28 ps | with decay factor | yes |
| C-06 | hole signal near -0.35 | about -0.85 | Fig. 3C | no, corrected |
| B-04 | 0.0302, 0.0335 | 0.0302, 0.0335 | quadrature | yes |
| A-03 | 459.6 fs | 459.6 fs | sqrt(475^2 - 120^2) | yes |

## 3. Quotations

All 37 claim texts were matched mechanically: 34 exact, 3 as words only (B-01, B-05, C-03), 0 not found. The three were compared by hand with pp. 7-8 and 10 and are correct.

## 4. Consistency

claims.json was rebuilt from the registry and blocks. No claim differed between block, synthesis table and claims.json after repair. A doubled "et al." in Appendix B was fixed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-07 (Contradicted, Major) | The claim is about the data; the points leave the exponential fit and are back at baseline by 6 ps | no | verdict to Supported, severity removed | Fig. 3D points; p. 11 "starts to level off at ~6 ps" |
| D-08 | Number cannot fall through cooling alone; bulk is the only sink | partly | Unsupported to Partially Supported, stays Major; block on D-07 removed | p. 11: deviation is visible in Fig. 3D; the destination is still not shown |
| E-07 (Contradicted, Major) | 300 K is the sample temperature; the ratio cancels unknown density of states and matrix element, so raw slopes are not temperatures | no | verdict lowered to Partially Supported, severity to Minor | p. 13 "room temperature before arrival of the optical pump" and "even if the density-of-states is not accurately known"; Sec. IV uses no temperature |
| C-02 (Contradicted) | "Nearly the same time" holds within the time resolution | no | verdict lowered to Partially Supported | p. 6-7, 475 fs cross-correlation; Fig. 3C interval 1 points |
| C-07 (Contradicted, Minor) | A typographical omission of "1 +" | yes | none | — |
| C-08 (Major) | The sentence only motivates Sec. IIIC, where the evidence is given | no | severity lowered to Minor | p. 11 "which we will address in section IIIC"; Sec. IV does not rest on it, and the non-equilibrium evidence is judged under E-04 and F-01 |
| A-01 | 10-20 meV source bandwidth; MDC widths match a 15 meV setup | yes, A-04 and B-04 | none | — |
| D-02 | Fig. 3B follows the surface dispersion; a matrix element alone would need a large variation; transfer is known | partly | answered with evidence; stays Major | — |
| D-03 | Excess is large and matches earlier work | yes | none | — |
| E-04 | The kink near EF lies outside the tail test | no | answered with a ratio fit through EF; stays | — |
| E-06 | The kink at other delays shows the difference | yes, E-04 | none | — |
| F-01 | Any hot state deviates from the equilibrium distribution | yes: p. 12 says thermalization is not achieved, a stronger statement | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-07 tested the authors' fit curve instead of the points | rejudged from digitized points; finding I-2 (decay) dropped, figure removed | 03 group D, 05, 06, figures | D-07 | yes |
| 2 | D-08 rested on a failed premise | rejudged, folded into I-1 | 03 group D, 06 | D-08 | yes |
| 3 | E-07 treated raw slopes as contradicting the ratio | rewritten | 03 group E, 06 | E-07 | yes |
| 4 | C-02 judged too strictly | rewritten | 03 group C, 06 | C-02 | yes |
| 5 | C-08 severity | Minor | 03 group C, 06 | C-08 | severity |
| 6 | Hajlaoui result misdescribed | corrected | 03 group E, citations.json, 06 | E-04 | no |
| 7 | Gain/loss numbers too precise; C-06 and E-05 values; 6 ps excess read from curve | restated | 03 groups C, D, E, F | C-06, D-02, D-03, D-06, E-01, E-02, E-05, F-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the corrected statement.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (ref. 44), the paper's statement that 10.8 eV cross sections favor the surface state (B-05); no verdict or severity rests on it.
