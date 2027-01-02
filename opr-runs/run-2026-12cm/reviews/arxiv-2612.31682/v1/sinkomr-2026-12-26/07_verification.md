# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the review folder, not the reasoning behind them)
Web access: yes (publisher sites mostly not opened; copies saved in this run and two PMC pages were used)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Sandu et al., Phys. Status Solidi A 216, 1800569 | abstract | error | other (no year given; lookup mismatch) | year 2019 and title added |
| C-007 | Stolyarchuk et al., Sci. Rep. 8, 14111 (2018) | full_text | error | unsupported | wording of E-02 and ref_38 fixed; verdict unchanged |
| C-010 | Harrison 1961 | metadata | could not open | — | stays unverified |
| C-013 | Gallardo-Mödinger et al. 2025 | metadata | could not open | — | stays unverified |
| C-014 | Korbutowicz et al. 2017 | metadata | could not open | — | stays unverified |
| C-015 | Pobedinskas et al. 2012 | metadata | could not open | — | stays unverified |

Valid: C-001, C-002, C-003, C-005, C-006, C-008, C-009, C-011, C-012, C-016 (10 sources). Quotations were matched against the saved copies (C-001–C-005, C-008, C-009, C-011, C-012, C-016) or re-read at PMC (C-006, C-007). C-012 was set from unverified to confirmed for the one statement it carries (the record is a book review). Record lookup after repair: 16 matches, 0 mismatches.

## 2. Numbers

Profiles were digitized again from the embedded figure images with new code, then fitted as ln I against x², resampled evenly in x², with stray tick-mark pixels removed. D in cm²/s.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, I-1: 38% / 31%, S10a, 15–35 nm | 3.5e-17 / 3.4e-17 | 3.5e-17 / 3.4e-17 | 1/(4·86400·\|k\|) | yes |
| same, 35–70 nm | 1.4e-16 / 1.1e-16 | 1.4e-16 / 1.1–1.2e-16 | same | yes |
| D-05, I-1: Pt / GaN, Fig. 3d, 15–35 and 35–70 nm | 3.5e-17 / 5.8e-17; 1.4e-16 / 2.3e-16 | 3.5e-17 / 6.0e-17; 1.4e-16 / 2.3e-16 | same | yes |
| D-03: S9b 373, 573, 773 K, 35–70 nm | 1.2e-16, 6.9e-17, 6.5e-17 | 1.2e-16, 6.9e-17, 6.4e-17 | t = 48 h | yes (773 K is sensitive to stray pixels: 1.1e-16 without removing them) |
| D-03: same, 80–150 nm | 2.1e-16, 2.0e-16, 2.1e-16 | 2.2e-16, 2.0e-16, 2.1e-16 | same | yes (773 K 1.3e-16 without removing stray pixels) |
| D-04: S9b / 3b, 48 h | 1.8e-17 / 1.5e-17; 6.5e-17 / 5.2e-17 | 1.8e-17 / 1.5e-17; 6.4e-17 / 5.1–5.6e-17 | same | yes |
| D-01: Pt D(24 h)/D(96 h) | 3 to 6 | 2.9 to 6.2 | four windows, S9a | yes |
| D-01: Fig. 4b lines, 12, 48, 96 h | 2.1, 1.4, 1.1e-16 | same | slopes −2.7e-4, −1.06e-4, −6.8e-5 nm⁻² read from image | yes |
| D-04: reported ratios | 11; 3.5 (Pt/GaN) | 10.9; 3.5 | 3.29e-16/3.04e-17; 1.15e-15/3.29e-16 | yes |
| D-02: Tables S3–S5 means | as tabulated | same | arithmetic means | yes |
| D-03: Q and standard errors | 0.04, 0.06, 0.11 eV; 0.018, 0.015, 0.025 | 0.037, 0.063, 0.109; 0.019, 0.015, 0.025 | least squares on ln D vs 1/kT | yes |
| D-02 / I-1: window depths for 38% and Pt | 90–180 nm | about 50–210 nm | x² limits of lines in Fig. 4b–d | no, corrected |
| D-02: window depths, 31% | 15–34 nm | 14–34 nm | Fig. S12 | yes |
| C-05, I-2: 10 nm readings | 4.6e3, 2.5e4, 5.5e3, 1.9e4 | 4.6e3, 2.5e4, 5.3e3, 1.9e4 | digitized | yes |
| A-01: Fig. 1d widths; Scherrer sizes | 0.35°, 0.55°; 24, 77 nm | same by eye and formula | 0.9·0.15406/(β cos 18°) | yes |

## 3. Quotations

All 27 claim texts were matched against the paper's text: 25 exact. E-01 and E-02 were not found by the match because "N-polar" breaks across lines; both were checked by hand (Sec. 3.2.2) and are verbatim.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. The only differences from the earlier file are the changes listed below. The synthesis appendix was updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 | Most windows still give 1e-17 to 1e-15, so the range stands | partly | answered: the range follows from chosen depths and times | — |
| D-03 | Q values are labelled apparent and limited to this range | partly | answered; limit added that the temperature test covers only the 38% film | — |
| D-04 | Each film needs its own linear region; 38% holds more deep oxygen | yes | none (more signal is not a larger D; no selection rule given) | — |
| D-05 | Fit windows in Fig. 4d are deeper than those refitted | yes (100–180 nm comparison) | none | — |
| D-01 | The Fig. 4b lines do get shallower | yes | Pt time ratio also checked on the Fig. 3d curve (about 3.5) | — |
| C-05 | The Fig. 3c series is a 31% film, so curves need not agree | no | answered in block and I-2: 38% GaN curves still conflict | — |
| A-01 | 0.11° comes from another scan; GaN grains are still larger | no | severity Major → Minor | Sec. 3.1: the statement that the GaN film has the larger apparent crystallite size survives, since 24 nm > 16 nm |
| A-04 | Offered only as a possibility; sizes called estimates | partly | severity Major → Minor; blocked-by removed (fails on its own) | Sec. 2.2 ("sizes represent estimates"), Sec. 3.2.3 ("could provide"), Sec. 4 ("may therefore reflect"): no conclusion rests on it |
| B-02 | The baseline is claimed only for growth oxygen and background; the deep signal grows with temperature | partly | severity Major → Minor | Sec. 3.2.1 (roughness, depth resolution, ion yields cautioned) and Sec. 3.2.2, Figs. 3a, 3b: the MOCVD tail is fixed while the sputtered tail grows, so C-01 to C-03 stand |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-004 lacked a year | added; two other short titles completed | citations.json, synthesis, ref_44 | — | no |
| 2 | C-007 described as the authors' own plasma result | reworded | group_E, ref_38, citations.json | E-02 | no |
| 3 | Window depths for 38% and Pt misstated | 50–210 nm, mostly beyond 80 nm | group_D, synthesis | D-02 | no |
| 4 | Temperature test implied for all films | limited to the 38% film | group_D, synthesis | D-03 | no |
| 5 | A-01, A-04, B-02 rated Major with no conclusion depending on them | Minor; synthesis issues I-3 and I-4 moved to section 4 | group_A, group_B, synthesis, claims.json | A-01, A-04, B-02 | no (severity only) |
| 6 | Alternatives not addressed for A-01, C-05, D-01, D-02 | added | group_A, group_C, group_D, synthesis | as listed | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the wrong C-007 description; no source was removed.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (Harrison; the review says only that it was not opened), C-013, C-014 (the paper's references [39], [10]; no finding rests on them), C-015 (reference [32]; "concerns residual stress" rests on its title only).
