# Verification log

Done in a fresh context: yes
Web access: yes (some hosts were not reachable, among them elifesciences.org)

## 1. Sources

All records were looked up with `verify_citations.py`: 17 match (C-007's reference text now carries the preprint year; C-016 now has an identifier). Sources behind the Major finding F-01 (C-001 to C-004, C-006, C-007) were checked against their text; C-008 against its abstract.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Wilken et al. 2023 | full_text (arXiv:2211.06510v2) | error | unsupported | F-01 had counted it among studies that are not sedimented-droplet coalescence; it images DNA droplets sedimented to a coated capillary floor. F-01, ref_9 and the synthesis patched; verdict and severity of F-01 unchanged |
| C-012 | Sholl and Skodje 1996 | metadata | could not open | - | stays unverified |
| C-016 | Meakin 1990 | metadata | could not open | - | record found (doi:10.1016/0378-4371(90)90238-n); stays unverified |
| C-017 | Goldman, Cox and Brenner 1967 | metadata | could not open | - | named in E-01 without a table entry; added, unverified |

Valid: C-001, C-002, C-003, C-005, C-006, C-007, C-008, C-009 (9 counting C-004 after correction). Recorded quotation not reopened in this phase, no Major finding resting on it: C-010, C-011, C-013, C-014, C-015.

## 2. Numbers

Recomputed with scripts written for this phase from the PDF's vector paths (same axis calibrations as the review, sanity-checked against the legend volume fractions).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, C-04, I-1 | Smoluchowski CV 0.34 / 0.23, skew +0.26 / +0.27; simulations +0.16 / +0.04 | the same | moments of the Fig. 3C curves in R/<R> | yes |
| C-03 | data skew -0.15 to -0.73, CV 0.22 to 0.26 | the same (Fig. 3A); ten runs in Fig. 3C: -0.14 to -0.46 | weighted moments | yes |
| C-03, C-04 | Monte Carlo 0.34, 0.28 (3D); 0.22, 0.31 (2D, gamma 2.2) | 0.34, 0.25 to 0.30; 0.22, 0.20 to 0.29 | exact mean-field simulation, 2e6 initial particles | 2D skew slightly high; text changed |
| D-04 | beta lacks 1/2 | confirmed | ln[N^-1/2 / (2 (3 phi Lz/4 pi N)^(1/3))] = ln[(1/2)(4 pi/3 phi Lz)^(1/3) N^-1/6] | yes |
| D-04, E-03 | unit slope at gamma about 1.5 corrected (0.99; 1.04 at 2) | 0.99; 1.04; printed 1.00 at 2 | log-log slope of F23(N)-F23(N(60)) | yes |
| D-05 | local mu 0.45 to 0.56 corrected | 0.40 to 0.56 | mu = (L-c)/(aL), a = (3+gamma)/3, c = 1/(2(3+gamma)); the review had dropped c | no; corrected |
| D-01 | N within 11% for eight of ten, 22 to 26% for two | ratios 0.89 to 1.04; 0.78, 0.74 | rate equation with per-run D(R) | yes |
| D-01, E-03 | Eq. 10 gives comparable agreement, mu for most runs | N within 15% for seven, worst 0.64; mu within 0.05 for seven | same with Eq. 10 | looser; text changed |
| E-02 | gamma per run, median 1.57 | the same; dilute 2.71, 1.96, 2.06 | power-law fits, Fig. 5 | yes |
| E-01 | pooled 1.70 without run 0.082 | 1.70 with dilute samples, 1.59 concentrated only | pooled fit | label wrong; corrected |
| E-03 | Eq. 10 local gamma 1.75, 1.47, 1.35 at 4, 10, 20 um | the same | local slope | yes |
| C-07 | ratio 1.515 to 1.519 | 1.516, 1.519, 1.516 | mean of Fig. 3A / <R> of Fig. 2A | yes |
| C-08 | printed form 0.21, 0.041 (cubed); curve 0.10, 0.014 | the same | f(0.5)/f(1), f(1.7)/f(1) | yes |
| B-04 | refit gives mu 1.28 against slope 0.57 | 1.29 against 0.57 | three-parameter fit, t0 = 200 min | yes |
| A-02 | 9 and 37 min | 8.8 and 37.5 min | v = 2 drho g R^2/(9 eta) | yes |
| A-03 | phi_v drift 10 to 25% | about 5 to 15% in Fig. S1A; 2 to 27% from Fig. 2 | figure read; (4 pi/3)<R>^3 N/Lz | no; corrected |

## 3. Quotations

All 33 claim texts were matched by `build_claims.py`: 23 exact, 6 as words only, 4 not found. The word-only ones (B-02, B-03, C-07, D-04, D-05, E-04) were compared by eye with the text and are verbatim. The four not found are verbatim: A-01 and A-02 are split by a page break or caption; C-03 and C-05 are hyphenated across lines. Page locations were wrong for C-01, C-04, C-05, C-06, C-08, D-02, D-03, E-01, E-02, F-03 and in several page references in the other files; corrected from a page-by-page text extraction.

## 4. Consistency

Verdicts and severities of scrutiny blocks, synthesis Appendix A and `claims.json` agreed before the changes below and agree after them. A-04's block said the PEG runs lie within the PAM spread while quoting 0.68 against 0.49 to 0.63.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 | The abstract says "nearly symmetric", the simulations (Fig. 3C) give 3D +0.16 against 2D +0.04, and the data look symmetric on the plot | partly: simulation values were in the block, not the synthesis | answered with evidence: data skew is -0.14 to -0.73 and 3D skew is small; synthesis now states the simulation values; Major kept | - |
| C-04 | The 3D curves reach further to large R, and the 3D simulation is more skewed than the 2D one | partly | answered: +0.16 and +0.26 are not "strongly" skewed, and the Smoluchowski pair is equal; Contradicted, Major kept | - |
| F-01 | "can be explained" and "need not" claim possibility, and the Conclusion says other mechanisms may still be needed (p. 7) | yes, F-02 is judged Supported | none; the abstract's claim to explain the discrepancy still has no discrepant data set fitted; Major kept | - |
| D-04 | A misprint: Fig. 4 has unit slope and the theory reproduces the data (p. 6) | no | severity lowered to Minor | Fig. 4 and p. 6; Conclusion p. 7: with beta corrected the median slope is still 0.99 to 1.04 for gamma 1.5 to 2, so the reproduction of the data stands; only the value of gamma needs correcting |
| D-05 | The statement is for "the long time limit", and the comparison uses "the exact solution of the model" | no | verdict lowered to Partially Supported; severity lowered to Minor | p. 5, sentences before Eq. 8 and before Eq. 9: the asymptote holds as stated and the quantitative test keeps the logarithm |
| E-03 | The extra mechanisms are offered only as possibilities; the dilute samples are steeper than Eq. 10 | no | dilute samples now addressed; severity lowered to Minor; Unsupported kept | p. 7, "such as the possibility of"; Conclusion p. 7 rests on the 2D-3D theory and does not use these mechanisms |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Wilken et al. described as not a sedimented-droplet case | stated as one; model not fitted to it | group_F, ref_9, synthesis, citations | F-01 | no |
| 2 | Severity of D-04 | Major to Minor | group_D, synthesis | D-04 | severity |
| 3 | D-05 verdict, severity, local-exponent range | Partially Supported, Minor, 0.40 to 0.56 | group_D, synthesis | D-05 | Contradicted to Partially Supported |
| 4 | E-03 severity; dilute samples not addressed | Minor; added | group_E, synthesis | E-03 | severity |
| 5 | Issue I-3 no longer Major | moved to Minor points; summary rewritten | synthesis | D-04, D-05, E-03 | no |
| 6 | "Paper's own curves have equal skewness" | Smoluchowski curves only; simulation values added; Monte Carlo values updated | group_C, synthesis | C-03, C-04 | no |
| 7 | phi_v drift range | 5 to 15% | group_A, synthesis | A-03 | no |
| 8 | PEG runs "within" PAM spread | one lies outside | group_A, synthesis | A-04 | no |
| 9 | "two decades includes settling" for all runs | true only of the 127 um cells | group_B, synthesis | B-02 | no |
| 10 | Eq. 10 agreement overstated; coverage limit 45% | exact figures; 40% at 60 min | group_D, group_E | D-01, D-02, E-03 | no |
| 11 | Pooled gamma label | both values given | group_E, extraction | E-01 | no |
| 12 | Missing table entry; missing identifier; preprint year | C-017 added; C-016 identified; C-007 fixed | citations, ref_62, checklist, synthesis | - | no |
| 13 | Statement about [53]'s distribution family though its equations were unread | reworded | group_C | C-08 | no |
| 14 | Wrong page numbers | corrected | registry, extraction, checklist, scrutiny, references | several | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (density difference of 5 kg/m^3 in A-02 is taken as given), C-012 and C-013 (form of the scaling function; C-08 rests on the paper itself), C-015 (exponent in Agarwal et al., F-03), C-016 (prior derivation of exponents, taken from the paper's own statement), C-017 (wall-drag theory, E-01). No Contradicted verdict or Critical finding rests on them.

Not re-checked in this phase: B-05's 0.14 late slope of <R>; the values of D/D_bulk in E-01; quotations of C-010 and C-014.
