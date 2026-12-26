# Verification log

Done in a fresh context: yes
Web access: yes (record lookup); source texts were the copies downloaded in Phase 4, read again here

## 1. Sources

No source was found in error and none could not be opened. Record lookup (`verify_citations.py`): 7 of 7 match.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). Every recorded quotation was found mechanically in the source PDF. C-001 (text and Figs. 1-2), C-003 (text and Fig. 1) and C-004 (Figs. 5 and 12) were opened at the values the Major findings rest on.

Two qualifications, not citation errors: C-002's 0.7 meV fits restate those of C-001 (it cites them), and C-001's insulating film is only weakly insulating at the temperature of its spectroscopy, which the review had not taken into account.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, Fig. 1b points | (6.1, 1.51), (6.5, 1.49), (6.7, 1.35), (9.6, 2.15), (10.5, 2.08) kOhm, meV | same | read from a 600 dpi crop | yes |
| B-02 ratio | 3.3 | 3.31 | 2.15 / 0.65 | yes |
| B-01 width ratio | 2.4 | 2.36 | 1.3 / 0.55 | yes |
| B-05 earlier film | "not less disordered" than the 9.6 kOhm state | holds only at 10 K | C-001 fit: exp(0.4/2 - 0.4/10) = 1.17 from 10 K to 2 K; red inset of Fig. 1a about 2; Fig. 7 up to about 10 | no: comparison qualified |
| B-06 blue R | about 2.7 kOhm | about 2.2 kOhm | circled point of Fig. 1b, inset | no: corrected |
| C-02 Ghosal values | 0.153, 0.09, 0.11 at V = 0, 2, 3t | same | C-004 Fig. 5 | yes |
| C-02 U/2 | 0.75t | 0.75t | 1.5/2 | yes |
| C-03 Bouadim values | 0.92t, 1.2t | same | C-003 Fig. 1 | yes |
| C-03 Fig. 1d | 0.40, 0.45; at V = 5t 1.00, 0.64, 0.52, 0.69 | same | read from the figure | yes |
| C-02/C-03 clean mean-field gaps | 0.19, 0.16, 0.04; 0.35, 0.83, 1.36; 1.08 | same | BCS self-consistency on the square lattice, rerun | yes |
| D-02 smearing, 1 meV | 0.00, 0.05, 0.17, 0.31, 0.49 | 0.00, 0.06, 0.17, 0.31, 0.49 | integral of BCS DOS with -df/dE; 0.65 meV added: 0.04, 0.22, 0.43, 0.58, 0.73 | yes to rounding |
| D-05, F-01 scale | t = 0.215 meV; 0.09 to 0.24 meV | same | k_B x 2.5 K; 0.4t and 1.1t | yes |
| E-01 Fig. 5 excess | 1 to 4 percent | about 1 to 4.5 percent | 1.87/1.79 at 5 mV, 2.69/2.66 at 15 mV | yes |
| A-05 | factor about 4.8 | 4.8 | 2.66 / 0.55 | yes |

## 3. Quotations

All 40 claim texts were matched by `build_claims.py`: 36 exact, 3 as words only (A-01, C-07, D-04: symbols lost in extraction), 1 not found (B-06: equation and column break; checked by eye on p.2, verbatim).

## 4. Consistency

After the corrections `claims.json` was rebuilt from the blocks and compared by program with Appendix A: verdict, severity and confidence agree for all 40. No difference between blocks and synthesis was found before the corrections.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | "Films" means measured states; the Fig. 1b caption says points are annealing stages and App. A gives four samples | partly | severity lowered to Minor | Fig. 1 caption and App. A (p.7): the structure of the data is disclosed, so the trend stands as states of four films |
| B-02 | The overall rise is large compared with the scatter | yes, narrower form given | none | — |
| B-03 | The fits are in the supplement | yes; it was not supplied | none | — |
| B-05 | The earlier insulating film is a much weaker insulator, so 0.7 meV does not conflict with 2 meV deeper in | no | answered in part; verdict and severity kept, because fits and uncertainties are still absent and less resistive states here give 1.35 to 1.51 meV | — |
| C-02 | Mean field is not DQMC | yes, Unsupported rather than Contradicted | evidence added (C-004 Fig. 12) | — |
| C-03 | Fig. 1d plots a spectral edge, not the peak | no | answered: App. B says peak-to-peak, and Fig. 8a peaks are at twice the plotted value | — |
| D-01 | The dip visibly does not narrow | yes, taken up in D-02 | none | — |
| D-02 | Fig. 2a is representative of all films | yes: sample unidentified, narrow spectrum | none | — |
| D-05 | Fig. 2c is a quantitative overlay with symbols and curve agreeing | no | verdict Unsupported to Partially Supported; severity Major kept | Fig. 2c and its caption show the overlay; only the independent energy scale is missing |
| E-01 | The 6 K ratio is flat, so the 1.5 K excess is not an artefact of the division | partly | none: a field-dependent background can itself depend on temperature | — |
| E-02 | The log axis shows the excess over about two decades | yes: no unit, range conflicts with the sweep | none | — |
| F-01 | "Agreement" means the three trends | yes | none | — |
| F-02 | A field- and temperature-sensitive gap in insulators is what localized pairs predict | yes, narrower form given | none | — |
| F-03 | The model shows the continuity and the data match the model | yes | none | — |
| F-04 | The sentence is about deep in the insulator, which ref. [37] did not reach; p.1 cites [37] as near the SIT | no | verdict Contradicted to Partially Supported, severity Major to Minor | p.1: "the fate of this gap deep in the insulating phase has remained unresolved"; Figs. 1a and 7 show states far more insulating than the film of [37]; only the abstract's wording needs narrowing |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The earlier insulating film was compared by 10 K resistance only and called of similar resistance | Comparison restated with its weak temperature dependence; agreement on the superconducting side noted | group_B, group_F, ref_37, citations, synthesis | B-05, F-02, F-04 | F-04: Contradicted/Major to Partially Supported/Minor |
| 2 | Nine-versus-four films rated Major | Minor; moved to Minor points; issues renumbered | group_A, synthesis | A-04 | severity only |
| 3 | D-05 Unsupported although its own strongest reading was a narrower form | Partially Supported | group_D, synthesis | D-05 | yes |
| 4 | Blue-state resistance 2.7 kOhm | 2.2 kOhm | group_B | B-06 | no |
| 5 | C-005 cited as showing that correlators give different gaps, without saying the spread is small | Values given | group_B, ref_40 | B-02 | no |
| 6 | C-03 rested mainly on outside values | Added the paper's own Fig. 8a against App. B and Fig. 1d | group_C, methods, synthesis | C-03 | no |
| 7 | C-02 said the mean-field comparison reached only V = 3t | Added C-004 Fig. 12 (to V = 8t) | group_C, ref_42, citations, synthesis | C-02 | no |
| 8 | Thermal-smearing estimate used only 1 meV | 0.65 meV added | group_D | D-02 | no |
| 9 | Fig. 3b description wrong near the band edges at V = 6t | Reworded | group_E | E-04 | no |
| 10 | D-06 did not note that the citation mark covers only the first clause | Noted | group_D | D-06 | no |
| 11 | C-002 presented as if independent of C-001 | Noted | ref_38, citations, synthesis | B-05 | no |

Final sweep: no source is marked as an error, so none remains in use as one.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. All were read as arXiv versions; published versions were not opened.
