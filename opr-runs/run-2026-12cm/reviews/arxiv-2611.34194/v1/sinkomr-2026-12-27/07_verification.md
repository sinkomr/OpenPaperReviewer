# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): 11 matches, 1 mismatch (C-007: the reference gave no year; "2014" added, no error in the source or its use). No source has a result of error or could not open among those checked here.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Yang et al. 2023 | metadata | could not open (not retried; no finding rests on it) | — | stays unverified |
| C-010 | Muthukumar 1989 | metadata | could not open (not retried; no verdict rests on it) | — | stays unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-013, C-014 (10 sources). Reread in this phase: C-001 (preprint copy), C-007 and C-008 (preprint copies), C-002, C-003, C-005, C-006 (abstracts through OpenAlex or Europe PMC). C-004, C-013, C-014: record checked and recorded quotation judged against the statement, source not reopened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04, I-1 | 4500, 6500, 9300 cm^-1 at 1e-4 | same | read from Fig. 3B; > 7 h digitized value 9250 | yes |
| C-02 slopes | -1.32, -1.22 | -1.324, -1.218 over 1e-4 to 1e-3; -1.51, -1.38 over 2e-4 to 2e-3 | log-log least squares | yes, but window-dependent: corrected |
| A-04 widths | σ 0.42, 0.34 | 0.42, 0.34 | independent reimplementation, rms 0.02; with background free, same minima | yes; scale ratio 1.47 had not been stated |
| A-04, I-2 curve ratio | not stated | 1.65, 1.15, 1.24 (plotted); 1.000-1.006 (model, shared parameters) | interpolated plotted fits at 1e-3, 4e-3, 1e-2 | added |
| C-02 refits | 2.53-2.40, 2.40-2.24; full 2.54-2.11, 2.29-1.76 | same | rerun of fit3.py | yes |
| C-02 range | 2.2-2.6; "a few tenths" | 2.2-2.5; 0.13-0.16 (low q) | from the refits | corrected |
| C-05 ξ range | 7600-10300 Å | 8070-10280 Å | rerun of fit3.py | corrected |
| C-01 enzyme high q | factor 2.4 at 0.011 | 2.4 | 2.37/0.99 | yes |
| D-02, D-04, E-02 d_f | 2.35, 2, 2.38 | 2.35, 2.00, 2.38 | n = 3(5-2d_f)/(2(5-d_f)) solved for d_f | yes |
| D-04 tan δ at crossover | 0.6, 1, 3 | about 0.5, 1, 2 | read from Fig. 5A | corrected |
| D-10, I-5 | factors 2 to 4 | 0.7 to 3.9 (enzyme), 1.4 to 2.0 (acid) | G'AS/G'FS from Fig. 9 | corrected |
| F-01 | enzyme 2.52, 2.52, 2.50; acid 2.45, 2.42, 2.48 | same | 3 - 2/(n_G + n_γ) | yes |
| F-01 state at 3 h | not stated | (t - ts)/τ = 5, 10, 33, 81, 177 | Fig. 6B inset values, t = 10800 s | added |
| F-04 | 4.6 and 2.4 µm; 5.4 and 2.8; 2.1 ξ | same | R φ^(1/(d_f-3)); sqrt(D(D+1)/2) | yes |
| F-04 ratio | 3-6 times | 2.5-6 | 2.4/0.96, 4.6/0.81 | corrected |
| F-02 | 1.2 standard errors | 1.1-1.2 | difference over combined error | yes |
| G-02 | τ 745 and 131 s | same | 3.65 φ^-2.4, 0.07 φ^-3.4 at 0.109 | yes |

## 3. Quotations

`build_claims.py` matched 41 of 42 claim texts exactly. B-04 was not matched because "Time-scales" breaks across lines; checked by hand, verbatim, in the abstract. Passage quotations added or relied on in this phase (Secs. 3.2.1, 3.2.2.2, 5.2, 6) were compared with the paper text. The C-001 quotation used for D-09 was compared with the preprint.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The synthesis table was updated for the six changes below. The C-01 short title was changed in the block and the synthesis.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | The local power law is present early; "equilibration" means that | partly | answered: its first appearance (1-2 h) is also after 65 min | — |
| A-04 | Table 3 says "Same as above"; all parameters are shared | partly | answered with evidence: the plotted curves cannot share them | — |
| C-01 | The sentence concerns low q and the longest timescales, where the fits follow the data | no | verdict raised to Supported; finding removed | Fig. 4A,B and the claim's own words "at low-q" and "longest timescales": agreement within about 12 % up to 4e-3 Å^-1; equilibrium is judged under B-04 |
| C-02 | "~2.5" is approximate and the model reproduces it | yes, in part | none to verdict; range and wording corrected | — |
| C-03 | RLCA means D_F > 2 (Sec. 1) and refs. 5, 6 agree | yes | none | — |
| C-04 | All curves approach one fractal line (Fig. 3) | partly | none: slopes change between windows and no fits are given | — |
| D-04 | Eq. 5 is used "again" at the crossover | yes | none | — |
| D-05 | G' rises after the gel point, so the gel evolves in stages | yes, but verdict too low | verdict raised from Unsupported to Partially Supported (Major kept) | Sec. 3.2.2.2 and Fig. 5B: continued evolution is shown without d_f |
| D-09 | "That size range" means the arrested regime | yes | none: the sentence names the critical gel as well | — |
| D-10 | Each point is short against the mutation time, and three moduli give one exponent | no | severity lowered Major to Minor | Sec. 3.2.3.3, Table 4 and Fig. 9: the same exponents from G'FS, G'AS and G0, so the scaling and ranking survive |
| F-01 | Three moduli agree; tan δ has reached its plateau | partly | answered with evidence | — |
| F-03 | Only similarity is claimed, within error bars | no | verdict raised to Supported; finding removed | Table 5 and Sec. 4.1: values within about 0.1; wider errors do not make them dissimilar |
| F-04 | Sec. 6 says ξ_floc depends on the unit chosen | no | answered in block and I-6; abstract and Sec. 5.2 omit the condition, so Major kept | — |
| F-05 | The claim only says what the models relate, and exponents are consistent | yes | none | — |
| F-09 | The paper says "may", "would suggest" and "not observed directly" | partly | severity lowered Major to Minor | Sec. 5.2 lead-in to the two bullets and Sec. 6: offered as a possibility; use of it as fact is G-03 |
| G-01 | 2.3 is the -1.3 fractal line plus 1 | yes | none: no 30 min curve, and the fits give 2.5 | — |
| G-02 | Power-law onset and τ values show the ordering | partly | severity lowered Major to Minor | Sec. 3.1 (scaling down to 2e-4 Å^-1 at 1-2 h against 2-4 h) and Sec. 3.2.2.1 (τ): the conclusion holds for these recipes with a caveat on windows and replication |
| G-03 | Offered as a hypothesis in Sec. 3.2.3.2 | yes | none: Sec. 6 asserts it | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Width mismatch stated without the scale mismatch; no model-free support | Added curve ratios and scale ratio | group_A, 05, 06 | A-04, C-02 | no |
| 2 | Slope rule said to give 2.2-2.3 | Window dependence stated: 2.2-2.5 | group_C, group_G, 06 | C-02, G-01 | no |
| 3 | D_F spread overstated; ξ range lower bound wrong | 2.2-2.5; 8100-10300 Å | group_C, group_F, 05, 06 | C-02, C-05, F-03 | no |
| 4 | C-01 rated against more than the sentence says | Supported | group_C, 06 | C-01 | yes |
| 5 | D-05 Unsupported although a narrower form holds | Partially Supported | group_D, 06 | D-05 | yes |
| 6 | D-10 severity; tan δ and ratio values | Minor; values corrected | group_D, 06 | D-04, D-10 | severity |
| 7 | F-03 rated against agreement the claim does not assert | Supported | group_F, 06 | F-03 | yes |
| 8 | F-04 ratio range; Sec. 6 condition not mentioned | 2.5-6; condition added | group_F, 06 | F-04 | no |
| 9 | F-09, G-02 severity | Minor | group_F, group_G, 06 | F-09, G-02 | severity |
| 10 | F-01 reply not addressed | Added state at 3 h | group_F, 06 | F-01 | no |
| 11 | B-04 evidence incomplete | Added Secs. 3.2.1 and 6 | group_B, 06 | B-04 | no |
| 12 | C-007 reference had no year | Added | citations.json, 06 | — | no |

The reference files and registry needed no change. `claims.json` was rebuilt.

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (Yang et al. 2023): only the triage and the note that no registered claim rests on it. C-010 (Muthukumar 1989): the origin of Eq. 6; its form was compared with the statement of the relation in C-001, and no verdict rests on the unread source.

Limits of this check: figure values were not all re-read (D-06 to D-08 and E-claims were not re-examined beyond what is listed); the USANS reconstruction, in both versions, is the reviewer's and not the authors' SasView model.
