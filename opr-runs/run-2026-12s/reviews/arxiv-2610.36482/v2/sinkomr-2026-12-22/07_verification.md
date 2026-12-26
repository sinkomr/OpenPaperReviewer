# Verification log

Done in a fresh context: yes (a separate agent with the phase files, the paper and no drafting reasoning)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | McFadden et al., arXiv:2511.02913 | abstract | error | misattributed | title given incompletely; corrected, argument unchanged |
| C-008 | Kulkarni et al., ref. [18] | metadata | could not open | | stays unverified; no verdict rests on it |
| C-010 | Lawrence and Doniach, ref. [44] | none | could not open | | added as unverified; remark is from recall |
| C-011 | Kamerlingh Onnes, ref. [1] | none | could not open | | added as unverified; remark is from recall |

Valid: C-001 (full text reopened; quotation, the D_m inequality and the 1.0475 µm size confirmed), C-002, C-003, C-004, C-005, C-006, C-009 (7 sources; records and abstracts re-read through OpenAlex). The record title of C-005 is only "Article"; its title is as printed in the paper.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02 period | 97 Oe; 23 Oe at H1 = 15 Oe | 96.7; 23.3 Oe | 2π/0.065; 2π/(2.7×1.5/15) | yes |
| D-06 current | 0.81 A; 85 A/cm² | 0.812 A; 85 A/cm² | 406×0.002; 0.17/0.002 | yes |
| D-06 Table 1 densities | 22, 26 g/cm³ | 22.5, 26.3 | 0.027/0.0012; 0.021/0.0008 | yes |
| A-03 areal fraction | 6.8; 1.54 | 6.79; 1.54 | 1.785×π×(d/2)² | yes |
| A-03 diameter at 20 wt% | 0.39 µm | 0.39 µm | volume fraction 0.207; sqrt(4×0.207/(π×1.785)) | yes |
| C-01 | 2 eV | 2 eV | 2e18×1e-15×1 meV | yes |
| C-02 | 168 nm | 169 nm | ħv_F/(π×1.75 k_B×8.2 K) | yes |
| C-04 | 129 Å; 112 nm | 129 Å; 112 nm | sqrt(Φ0(1−2/8.2)/(2πH)) | yes |
| D-03 Eq. 20 | 5e-23 Ω | 5e-23 Ω | 1e-24×0.2/0.004 | yes |
| D-04 | 0.571ρ_Cu = 1.21e-9 | same | 0.8/1.4×2.12e-9 | yes |
| E-03 limit | zero at H = 0 | zero | Eqs. 53-55 as rendered (p. 32) | yes |
| B-09, C-06 | 5.85 K; 7.31-7.64 K labels | same | Figs. 1-8 re-read | yes |
| D-01 | 1.0e-5 against 1.5e-5 Ω | about 1.0 and 1.6e-5 | Figs. 14a, 15b at 2 K, 500 Oe | yes |
| D-07 Fig. 17, 66-86 Oe | about 5e-7 V at I = 0 | zero at I = 0 | the right panel has its own zero line | no, removed |
| D-07, I-4 Fig. 17, 0-20 Oe | no field dependence | about 40 to 30 mA | left panel re-read | no, corrected |
| E-01, E-04 Fig. 16 | not used; curves said not to reach 199 Oe | 2 K, 0-200 Oe in 5 Oe steps | legend and inset re-read | no, corrected |

## 3. Quotations

All 44 claim texts matched against the paper's text by script: 43 exact, 1 (D-04) as words only, 0 not found; D-04's formula was checked by hand against Eqs. 21-26. Page and section locations of the Critical and Major claims were checked. C-01 and D-08 quote lead-in phrases; their content is given by the location and block.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. No verdict, severity or confidence differed between the blocks and the synthesis table before the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 | Fig. 16 and Fig. 18 show how the threshold varies with field | no (Fig. 16 not used) | answered with evidence; claim split: E-10 (maximum and tail) judged separately | Figs. 16, 18 support the decay only; no recurrence, so E-01 is unchanged |
| E-02 | 0.065 is a misprint; 0.27 gives 23 Oe | partly | answered in block; period still a model input | — |
| E-05 | the model is the cited one and the line in Ref. [XX] fits | yes | none | — |
| E-06 | interference is expected for such arrays [23] | yes | none | — |
| F-03 | p. 25-27 discusses Coulomb phase dynamics and neglects fluctuations | no | answered in block; no study, stays Critical | — |
| A-01 | route described in [16] | yes | none | — |
| A-02, A-03 | "<2.2 µm" in [16]; "2.2 >" is a misprint | yes (1.0475 µm case) | answered in issue I-5 | — |
| B-02, B-03 | transport not meant to show the double transition; onset is labelled | yes | none | — |
| B-07, B-08, B-09 | arrows mark visible features; diagrams use their own criteria | yes (no criterion stated) | none | — |
| D-03 | p. 21 attributes 1e-24 to [36], [40] | yes | kept Major: the conclusion restates it as found | — |
| D-06 | a smaller section (4e-4 cm²) would give 406 A/cm² | no | answered in block; no such section is stated | — |
| D-07 | criterion stated and drawn | yes | wording corrected | — |
| D-09 | the model source predicts interference, not this observation | yes | none | — |
| E-03 | transcription error | yes | strengthened: the bracket also vanishes at H = 0 | — |
| E-04 | Fig. 16 reaches 200 Oe | no | answered in block | — |
| E-07, F-01 | weak-link behaviour is shown | yes | none | — |
| E-09 | areas of order 1 µm² agree | yes | none | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 17 right panel read against the left panel's zero | statement removed | 00, group_D | D-07 | no |
| 2 | Fig. 17 left said to have no field dependence | take-off 40 to 30 mA | 00, group_D, group_E, synthesis | D-07, E-01 | no |
| 3 | Fig. 16 (2 K, 0-200 Oe) overlooked | added as evidence and limit | 00, group_D, group_E, synthesis | D-07, E-01, E-04 | no |
| 4 | E-01 joined a partly shown part and an unshown part under one verdict | split; new claim E-10 | 02, group_E, 05, synthesis, claims.json | E-01, E-10 | new: Partially Supported, Major |
| 5 | B-06 said χ'' is largest at the lowest temperatures | 1-2 Oe data peak near 3 K | group_B | B-06 | no |
| 6 | E-07 put loss of zero resistance at about 100 Oe | between 100 and 500 Oe at 2 K | group_E | E-07 | no |
| 7 | [C-002] threshold called an onset "near" the paper's quench rate | critical concentration at about 1000 °C/s or more | group_F, synthesis | F-01 | no |
| 8 | C-007 title incomplete; "clean Nb" wording | full title; "intrinsic" | citations, synthesis | C-02, C-05 | no |
| 9 | [44], [1] remarks had no citation entry | C-010, C-011 added | citations, synthesis | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (what ref. [18] is about, seen by title only); C-010 (ref. [44] is a layered-superconductor model); C-011 (ref. [1] does not concern the Nb T_c). No verdict or severity rests on any of them.
