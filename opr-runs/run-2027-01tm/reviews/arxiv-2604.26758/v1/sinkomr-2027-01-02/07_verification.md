# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the review files, not the reasoning that produced them; same model and effort as the main run)
Web access: yes

## 1. Sources

No source had an error or could not be opened. The record lookup (`verify_citations.py`) returned 7 matches of 7; for C-005, C-006 and C-007 the reference text was compared with the record title by hand.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). The quotations of C-001, C-002, C-003 and C-005 were matched against the downloaded full texts; C-002 Figs. 5 and 6 were looked at again. C-004, C-006 and C-007 support only Minor or Supported items, and their recorded quotations were judged against the statements made; they were not reopened. C-004 and C-007 remain abstract only.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-12 | slope about 0.03 J/mol-K⁴, T² 4–8 K² | 0.028, 3.9–8.2 K², intercept about 0.08 | pixels of Fig. 4a inset: (0.31−0.19)/4.3 | yes |
| B-12 | θD about 58 K, about 100 times lattice | 59 K; 75–125 | 234×3×8.314/0.03 = 1.9×10⁵ K³; 0.03/(2.2–3.7×10⁻⁴) | yes |
| B-09 | about 23 K | 23.3 K | 35×10.5/15.75 | yes |
| B-15 | −ΔS about 1.1 J/kg-K | 1.14 | (7×10⁴)²×1.2×10⁻³/2 erg/mol-K over 258.5 g/mol | yes |
| B-02 | average θ −50 K | −50.4 | (−9.5−88.1−53.7)/3 | yes |
| D-12 | f about 1.3 (1.1 for C-002) | 1.26; 1.11 | 50.4/40; 43.8/39.3 | yes |
| Topic 4 | ρ 12–15 times C-002 | 12 at 300 K, 15 at 2 K | 270/21.8; 21/1.4 | yes |
| D-01 | MMT3 at 9.5 T (7 K), step 10.8 T | 9.5, 10.8; 5 K point 10.4 T | pixels of Figs. 7 and 8 | yes, but interpretation corrected |
| C-05 | peak 131 %; 118 % at 16.5 T | 131 % near 17 T; 118 %; 77–95 % at 18 T | 1.5 K trace at 1200 dpi | yes |
| D-03 | MR at 14 T, 110 % on the 1.5 K curve | 102–110 % | two branches | corrected |
| B-13 | Fig. 4a 5 T peak 38.6 K | about 38.7 K against 37.4 K | pixels of Fig. 4a, 4c | corrected (about 1.3 K) |

Figure readings behind Major findings were checked on the images: sweep arrows of Figs. 6c and 7 (disagreement confirmed over 7–11 T), the dotted line and MMT5 points of Fig. 8, the absence of a feature near 23–24 T at 5 and 7 K, and the Fig. 3a loops.

## 3. Quotations

All 42 claim texts were matched against the paper text by `build_claims.py`: 42 exact.

## 4. Consistency

Scrutiny blocks, synthesis table and `claims.json` agree after the corrections; `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-12 | The paper only says 'suggests' | partly | answered: Sec. IV still draws on correlation physics; stays Major | — |
| C-07 | Sec. III.E states the criterion (up-sweep shoulders, touching points) and explains 2u/2d | partly | complaint about MMT2 and missing rule narrowed; MMT5 objection stands; stays Major | — |
| D-01 | T* from dχ/dT; boundaries from shoulders; the line above 14 T is dotted as a guide | partly | MMT3 point rewritten as a change of tracked feature; T* wording narrowed; stays Major | — |
| D-02 | MR falls above 25 T as expected on polarization | yes | stays Major: no magnetization above 14 T | — |
| D-05 | Sec. III.D says high-field work was done mainly for B ∥ a | yes | stays Major: the abstract's 'only' ignores that scope | — |
| D-06 | Fig. 7 shows loops and an up-sweep shoulder near 6 T | yes | stays Major: these are weak, the strong step is at 11 T | — |
| D-07 | An aside in the conclusion; nothing rests on it | no | severity lowered Major to Minor | Sec. IV is the only place; the abstract and Sec. III make no family comparison, so every other conclusion stands without the clause |
| D-08 | 'Platform for exploring' is prospective; a metal with field-tunable MR | yes | stays Major | — |
| D-09 | [24] reports nodal lines in orthorhombic GdAlGe | yes | stays Major: not shown for TbAlGe | — |
| D-10 | The next sentence of Sec. IV calls for calculations and neutron work | yes | stays Major: the sentence still claims insight, and the abstract frames the study the same way | — |

Checks of Contradicted verdicts: B-09 stands (C-003 text). C-03 stands, reworded. C-05 and D-04 lowered to Partially Supported (rows below).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | MMT3 disagreement described as a plotting mismatch | It is the loop closing tracked at 5 and 7 K instead of the sharp step | group_D, synthesis, methods | D-01 | no |
| 2 | 'χ shows a clear anomaly only at 12 and 14 T' omitted the faint 7 T break and the use of dχ/dT | Reworded | group_D, synthesis | D-01 | no |
| 3 | MMT2 drawn twice listed as a fault although the paper explains it; 'no rule' overstated | Removed or narrowed | group_C, group_D, synthesis, methods | C-07, D-01 | no |
| 4 | C-05 judged Contradicted although MR does exceed 120 % and passes it near 17.7 T | Narrower statement given | group_C, synthesis | C-05 | Contradicted to Partially Supported |
| 5 | D-04 judged Contradicted although two of the three sign changes accompany transitions | Narrower statement given | group_D, synthesis | D-04 | Contradicted to Partially Supported |
| 6 | D-07 rated Major | Rated Minor; moved to minor points | group_D, synthesis | D-07 | severity Major to Minor |
| 7 | C-03: '14 T triangle marks nothing' overstated | There is a faint slope change near 10 K | group_C, synthesis | C-03 | no |
| 8 | Overlay figure stacked panels with different field scales and no top axis | Figure remade with both axes; caption says the scales differ | figures/sweep_arrows.png, synthesis | D-01 | no |
| 9 | MR at 14 T and Fig. 4a peak readings | 102–110 %; 38.7 K | group_B, group_D, methods | B-13, D-03 | no |

Final sweep: no source is marked as an error, so none remains in use in that state.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none of those the review relies on. References of the paper that were checked by record only (for example [39], [40]) are not used as evidence for any verdict.
