# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Jeon et al., Nat. Mater. 21, 1008 (2022) | metadata | could not open | none | kept as unverified; no verdict rests on it |

Valid: C-001 to C-013 (13 sources). Records: `verify_citations.py` reports 14 of 14 matching; notices on C-007 and C-014 (corrections, content not read). Quotations were matched against the text copies; C-001, C-002 and C-008 were confirmed by eye where the two-column layout defeats the match. C-004's local copy was an error page, so its quotation was re-fetched from PMC and matched exactly. Versions read are in `citations.json`.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, C-04, D-02 | eta(0) -36 % and +26 %; crossings -3.6, +1.8 mT | -35.6 %, +25.5 %; -3.6, +1.8 | (103-217)/320; pixel positions in Fig. 2(c) | yes |
| C-03 | branch shift 5 to 6 mT | 5.5, 6.0 | peaks -7 to -2 and -1.5 to +4.5 mT | yes |
| E-05, F-04 | markers -33, +23 mT; switching near 75 mT | -33, +23; 73 | pixel positions in Fig. 4(b) | yes |
| F-04, synthesis | Zeeman ratio 5 x 10^-4 | 4 x 10^-4 to 4 x 10^-3 over both field scales | 0.058 meV/T x (0.004 to 0.04 T) / 0.56 meV | revised (C-01) |
| Fig. 2(a) against 2(b) | (new) axes differ tenfold | tenfold | dark-region edges against peaks: e.g. map -50: 188/108 uA, Fig. 2(b) -5: 233/150; map +50: 38/118, Fig. 2(b) +5: 75/157 | new finding |
| B-02 | -15.2 % | -15.2 % | (170-231)/401 | yes |
| C-02 | peaks +45/+47, -37/-37 % | same within 1 point | Fig. 2(c) pixels | yes |
| F-03 | eta = alpha3 sqrt(abs alpha0) / (sqrt 3 alpha2^1.5) | same | I_even/I_odd at q^2 = -alpha0/(3 alpha2) | yes |
| G-01 | lead 0.7 point | 0.7 | 35.7 - 35 | yes |

## 3. Quotations

All 37 claim texts were compared with the paper's text: 28 exact, 6 matching as words only, 3 not matched (B-01, E-05, F-07). B-01, E-05, F-07 and the Major claim B-03 were checked by hand against the layout text and are verbatim; the differences are symbol spacing. The other words-only matches (A-01, A-04, E-04, F-02, G-01) are not on Critical or Major findings.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks; verdict, severity and confidence agree with the synthesis table. The extraction gave the Fig. 2(a) field range as 90 mT; it is about 100 mT.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 | The crossings are -36 and +18 mT, beyond any remanence | no | answered in part; Unsupported to Cannot Evaluate; severity lowered Critical to Major | Fig. 2(a) field axis and Fig. 4(b) markers: if that scale is right, offsets cannot produce the ordering, so the claim needs a corrected, calibrated axis rather than failing outright |
| F-05 | The distinct thing is a non-helical cubic-momentum depairing diode; [3] treats paraconductivity | partly | Unsupported to Partially Supported; severity lowered Critical to Major | p.5, "We therefore identify a non-helical cubic-momentum SDE", with Eqs. (1) and (3): the distinction survives as a model proposal |
| E-06 | Real inverted crossings plus the trilayer simulation make ferrimagnetism the explanation | yes, added | none (a candidate explanation is not an established narrower form) | — |
| F-04 | C3 symmetry forces any intrinsic uniform-field diode to be cubic | yes, added | none (extrinsic origin not excluded in supplied material) | — |
| C-03, B-03, B-05, B-07, C-04 | Loops of 50 mT leave little remanence; or the larger scale is right | yes, added | answered with evidence; severity kept, the history and scale are not stated | — |
| C-01 | Only an axis label is wrong; the shape stands | yes | none (field values are part of the claim) | — |
| C-05 | Fig. 3(a) shows a zero-field diode in another device | yes | none (it does not replicate the field dependence) | — |
| D-01, D-03, E-02, E-03 | The supplement contains the analysis | yes | none (not available) | — |
| E-05 | Fig. 4(b) markers match the map scale | yes, added | none (markers are not an independent prediction) | — |
| G-03, G-04 | These are outlook statements | yes | none (stated as established in abstract and p.5) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Missed that Fig. 2(a) and Fig. 2(b,c) field axes differ tenfold | added; conclusions that depend on the scale made conditional | 00, 01, 05, 06, groups B to F | C-01, C-03, C-04, B-03, D-02, E-05, E-06, F-04 | C-01 Supported to Partially Supported (Major) |
| 2 | "Simulated field scale differs from the measured one tenfold" held only for Fig. 2(c) | restated | 03 group E, 05, 06 | E-05, E-06 | no |
| 3 | D-02 rested on the smaller scale alone | see Section 5 | 03 group D, 06 | D-02 | Unsupported (Critical) to Cannot Evaluate (Major) |
| 4 | F-05 rating ignored the narrower form that stands | see Section 5 | 03 group F, 06 | F-05 | Unsupported (Critical) to Partially Supported (Major) |
| 5 | Remanence figure given without its high-field condition | qualified | 03 group C, 06, citations.json | C-03 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 ([11]); only the plotted comparison value of 35 % in G-01, read from the paper's Fig. 3(b).
