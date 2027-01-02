# Verification log

Done in a fresh context: yes
Web access: yes (record lookups; source texts downloaded earlier in the run were read locally)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Berret and Meissner 1988 | metadata | could not open | | stays unverified; no verdict rests on it |
| C-014 | White and Pohl 1996 | metadata | could not open | | stays unverified; record lookup gives year 1997 against 1996 as cited (noted) |

Valid: C-001 to C-010, C-012 (11 sources). Quotations of C-001 to C-005 matched the source texts by program; C-006's was confirmed by eye (a unit symbol defeats the match). For C-007 to C-010 and C-012 the records match; the recorded abstract quotations were not re-fetched. Statements on C-001 (n0 and P proportional with an assumed gamma; five shared calorimetry films; densities; no anomalous TLS needed) and the C-003 statements used by E-03, E-10 and E-11 were checked in the text.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-03, I-1: inferred gamma of the simulated log-normal | 1.13 eV for rms 1.10 eV | 1.11 eV, rms 1.08 eV | n0 = (P/2)<L(g)>, L = ln(4t/tau_min); Q0^-1 = pi P <g^2>/(2 rho v^2); Eq. 6 gives g_eff^2 = <g^2> L(g_eff)/<L>. Median 0.72, sigma 0.64: rms = 0.72 exp(0.41) = 1.084; <L> = 16.7 (v = 4.5 km/s) | close; corrected |
| Summary, E-03: ratio to measured gamma_t | 5-50 | 6.4-53 | 1.11/0.173, 1.11/0.021 | corrected to about 6-50 |
| E-05: window cuts exclude only very weak couplings | orders of magnitude below typical | 6 meV at 30 us, against median 720 meV | tau_min(1 eV) = 1.2 ns, proportional to g^-2 | yes |
| D-03: Fig. 4c is Eq. 4 with averaged gamma and v_t | e.g. 3.7e47 for sample 2 | all eight points match (1.5, 3.7, 1.2, 3.3, 3.6, 1.8, 4.0, 0.0019 in 1e47) | 2 rho v_t^2 Q0^-1/(pi g^2), with sample 16 paired to sample 7 | yes |
| D-03: size of the offset | 1.5-1.9 | 1.5 from the gamma mix; 1.7-1.9 against Eq. 2 includes pairing residual | (g/g_t)^2 = 1.225^2 | reworded |
| D-01: tabulated gamma_t reproduced to | 8-25% low | 8-25% (nearest film); 7-17% with sample 16 for sample 7 | iterative Eq. 6 at 2 K | yes; range widened |
| E-10: exponent of gamma against P | -0.30 / -0.40; -1/3 not determined | -0.35 +- 0.04 weighted (both sets); -0.29 / -0.39 unweighted | log-log fit, weights from Table SM2 errors, as the paper says it weighted | no; corrected |
| E-12: range below 4.45e22 | 1.4-3.3e-4, factor 2.4 | that range is for films up to 4.5e22; below 4.45e22 it is 1.7-3.3e-4 | Table SM1 | no; corrected |
| E-12: n0 variation in low-density films | 20 to 75 | about 77 (samples 1-6) | nat x c1 | corrected |
| I-3, E-12: Q0^-1 ratio | 79 | 78.6 | 3.3e-4/4.2e-6 | yes |
| B-04: decades in n0 | 3.1 | 3.12 | Eq. 1, Table SM2 | yes |
| E-08: correction | 12-16% | 12-17% | sqrt((L + 2 ln 6)/L) - 1 | yes |
| D-05: n0/Q0^-1 | 3.3e50, 1.0e51, 6e50 | 3.2e50, 1.0e51, 6.2e50 | samples 5, 7, 8 at Fig. 4 densities | yes; samples now named |
| A-02: densities above ref. [49] | 0.07-0.24e22 | 0.20e22 for all five in Fig. 4 | pixel positions in Fig. 4c against C-001 Table 1 | no; corrected |

## 3. Quotations

Claim texts were matched to the paper by program: 38 of 40 exact, E-08 as words only, E-07 not found because of symbols and checked by hand (p. 18 of the main text file; verbatim apart from the typesetting of the average). Other quotations used by Critical findings were read in the paper.

## 4. Consistency

No mismatch between blocks, synthesis table and claims.json before the changes; claims.json was rebuilt from the blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-03 | p. 14: the model may not match quantitatively; the claim is about the log-normal form, and a film-dependent log-normal reproduces each (n0, Q0^-1) pair | partly | verdict lowered to Unsupported; severity kept (no test is made, and the conclusions ignore the caveat) | p. 14 caveat and the wording of the conclusion (p. 18): a rescaled log-normal is not contradicted by any datum |
| E-05 | Eqs. 2 and 4 weight a distribution differently | yes, but verdict ignored the part that holds | verdict lowered to Partially Supported, severity Major | Eqs. 2 and 4: the narrower statement on weighting stands |
| E-14 | STM holds if gamma varies between films; p. 13 argues against extra states | yes (E-14, E-15) | none | — |
| E-16 | distributed coupling is offered as a framework | yes; p. 16-17 alternatives noted | none | — |
| E-02 | the sentence says "likely"; p. 14 caveat | yes | none | — |
| E-04 | p. 12-13 calls gamma an effective average | yes | none | — |
| E-06 | the inferred values are below the acoustic 1 eV | yes: the stated cause is what is not shown | none | — |
| E-10 | the fit is weighted and good (adj. R2 0.90) | no: review disputed the exponent | exponent point withdrawn; verdict stays (Q0^-1 proportional to P^1/3 is not saturation) | supplement C, Fig. 6 inset |
| E-12 | p. 11 says Q0^-1 levels off at low density; it saturates with rising TLS density | yes | none; block now says which word holds | — |
| E-13 | ref. [49] assumed gamma and had no loss films at the low densities | partly | answered with evidence; verdict and severity kept, since extra non-coupling states with one gamma are not excluded | — |
| E-15 | field independence, common density trend, nanovoids | yes | none | — |
| D-01 | films are the same material over the same densities; Q0^-1 is nearly flat there, so pairing hardly affects the trend | no | severity lowered to Minor | Table SM1 and Fig. 4a (pp. 12, 28): Q0^-1 varies less than twofold among the low-density films while gamma spans about eightfold, so the conclusions survive once the pairing is stated |

The physics behind E-03 and E-05 was derived again (Section 2). The paper does not answer it: p. 13-14 argues that longer windows lower gamma without a calculation; Eq. 7 (gamma_max in the logarithm) raises the inferred value by about 11%; p. 16-17 mentions qualitatively that some TLSs may couple weakly. The paper's own statement that inferred values are root-mean-square values supports the finding. It assumes gamma independent of asymmetry and tunneling parameter, as the review says.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Contradicted went beyond the claim as written | Unsupported; paper's own p. 17-18 and p. 14 statements added; numbers updated | group_E, synthesis | E-03 | yes |
| 2 | Narrower true statement not credited | Partially Supported, Major | group_E, synthesis | E-05 | yes |
| 3 | Pairing gap rated Major | Minor; Fig. 4c pairing noted | group_D, synthesis, methods | D-01 | severity |
| 4 | Exponent said undetermined from an unweighted fit | weighted fit supports -1/3 | group_E, synthesis | E-10 | no |
| 5 | Wrong density limit and n0 range | corrected | group_E, synthesis | E-12 | no |
| 6 | Density offset from rounded table values; table/figure mismatch for sample 5 missed | 0.20e22 uniform; mismatch noted | group_A, ref_49, synthesis | A-02 | no |
| 7 | Fig. 4c offset overstated | factor 1.5 | group_D, synthesis | D-03, D-04 | no |
| 8 | C-001 comparison incomplete (assumed gamma, loss-film densities) | added | group_E, synthesis | E-13 | no |
| 9 | Oxygen content on p. 7 differs from C-001 for shared films; not noted | minor point added | synthesis, methods, ref_49 | none | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (Berret and Meissner, background on the coupling relation; reference check only) and C-014 (White and Pohl, background for the beta to Q0^-1 comparison, C-04 and C-06; those verdicts rest on the paper's data). C-001 to C-006 were read as preprints, not as published. Abstract-only sources C-007 to C-010 and C-012 were not re-read. No Critical finding rests on an unverified source.
