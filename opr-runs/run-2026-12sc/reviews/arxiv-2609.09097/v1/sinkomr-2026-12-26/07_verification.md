# Verification log

Done in a fresh context: yes
Web access: yes (some hosts blocked or refusing; not worked around)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Author correction to the paper's ref. [5] (cited in 01) | metadata | could not open | none | kept as unverified; no finding rests on it |

Valid: C-001 to C-009 (9 sources). C-001, C-002, C-003 and C-007 were checked in the downloaded full text; C-004, C-005, C-006, C-008 and C-009 in abstracts. All ten records match by identifier lookup. One wording fix in `04_references/ref_55.md`: the quotation labelled as the arXiv abstract was the published abstract's wording; it was replaced by the arXiv text.

Statements tightened to match the sources (not source errors): C-001's devices are 2–5 layers; C-002's ferromagnet is magnetized in plane.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, E-01 stray field | ≈ 15 mT | 14.7 mT | 0.4 T × 231 nm / (2π × 1 µm) | yes (inputs assumed) |
| C-001 in this paper's definition | η ≈ 30 % | 30 % | Q = 2ΔIc/(sum) = 2η; 60/2 | yes |
| D-01 onset efficiencies | 27 %, 29 % | 27.1 %, 28.7 % | 0.099/0.365; 0.107/0.373 | yes |
| I-3 criterion table, 5 and 10 µV | 7–8 %, 1–2 % | 7–8 %, 1–2 % | re-read from Fig. 5a,b | yes |
| B-03 | 11.1 % | 11.2 % | 0.051/0.457 | yes |
| I-7, G-05, A-01 heating | 13 µW, 15 µW | 12.7, 15 µW | 240 Ω × (0.23 or 0.25 mA)² | yes |
| D-01 resistance | 30 mΩ, 15 % | 30.4 mΩ, 15 % | 7 µV / 0.23 mA; /0.2 Ω | yes |
| I-2 Fig. 2b ΔIc(0) | ±0.05 mA, 0.1 mA apart | ±0.04 mA, 0.08 mA apart | re-read from Fig. 2b | no; corrected |
| I-2 Fig. 3d at B = 0 | at most about 0.02 mA | about 0.03 mA between the sweeps, opposite sense | colour boundaries, about ±0.015 mA each; very sensitive to B position | no; corrected |
| B-05 switching fields | 0.28 T; 0.50–0.55 T | 0.277/0.282 T; 0.48–0.56 T | Fig. 2b labels; Fig. 1d rendered at 600 dpi | yes |

## 3. Quotations

All 40 claim texts were matched against `paper_raw.txt`: 34 exact, 2 as words only (A-08, E-01), 4 not found (A-02, B-01, E-02, E-03). The four were checked by hand: they differ only by symbols, a lost hyphen or a page break.

## 4. Consistency

`claims.json` was built from the registry and blocks. No difference between blocks and the synthesis table was found before the changes below; after them the two agree.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Critical) | Remanent diode switches near ±0.28 T, so a magnet in the sample sets it | partly | answered with evidence; unchanged | — |
| A-01 | Fig. 1a is only schematic | yes | p. 2 "simultaneously" added | — |
| B-01 | A magnet remanence would not switch sharply at ±0.28 T | no | answered in block and I-2; offset still not excluded | — |
| B-02 | A stray field is also an effect of F3GT spin polarization | no | answered: stray field bears on E-01, not B-02; Fig. 3d and missing readout remain | — |
| B-05 | Loops are at different temperatures; hysteresis is consistent in kind | partly | verdict lowered (Contradicted to Partially Supported); severity Major kept | p. 3: Hall hysteresis "emerges in the MR curve above the critical temperature", while the diode is at 1.7 K. So the fields are not like-for-like; agreement remains unshown |
| B-06 | History dependence proves proximity | yes | "Blocked by B-05" removed, since B-06 fails on its own | — |
| D-01 | Onset criterion is usual | yes (criterion table) | none | — |
| E-02 | An interface does break inversion | yes (transverse asymmetry needed) | none | — |
| E-03 | Splitting may exist at interfaces | yes | none | — |
| E-04 | "Associated with" is hedged | yes (no evidence offered) | none | — |
| E-05 | Each layer of bulk NbSe2 keeps local Ising coupling | partly | confidence High to Medium | — |
| G-02 | "and/or": low efficiency alone satisfies the sentence, and ref. [57]'s efficiency is unknown | no | verdict lowered (Contradicted to Partially Supported); severity Major kept | p. 1: "and/or fail to achieve". The sentence survives only on efficiency; the zero-field polarity reversal in [57] is still uncredited |
| G-05 | It is an outlook ("potential") | no | severity lowered (Major to Minor) | Abstract, last sentence: "potential utilization"; Conclusion: "opening up the prospects". F-01 and the other results stand with the wording changed |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Contradiction across different temperatures | B-05 Partially Supported | group_B, synthesis | B-05, B-06 | yes |
| 2 | Contradiction ignored "and/or" | G-02 Partially Supported; summary, I-6, references reworded | group_G, synthesis, ref_57 | G-02 | yes |
| 3 | Outlook rated Major | G-05 Minor; issue I-7 moved to section 4 | group_G, synthesis | G-05 | no |
| 4 | Confidence too high | E-05 Medium | group_E, synthesis | E-05 | no |
| 5 | Figure readings | values in row 2 of section 2 | group_B, synthesis | B-02 | no |
| 6 | Comparisons stated without their limits | few-layer and in-plane-magnet caveats | group_E, synthesis | E-01 | no |
| 7 | Fig. 1b/1d offset possibility not said | caveat added | synthesis | none | no |
| 8 | Fig. 5 image cut at right edge | re-cropped, lines redrawn | figures | D-01 | no |
| 9 | Correction notice had no citation id | C-010 added | 01, synthesis, citations | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010, only the statement in `01_checklist_and_references.md` that ref. [5] has a correction. Every source behind a finding is confirmed, several from the abstract only.
