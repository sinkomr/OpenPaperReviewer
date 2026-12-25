# Verification log

Done in a fresh context: yes
Web access: yes (record lookups by script; source texts read from copies fetched earlier in this run, in the work folder)

## 1. Sources

No source has the result error or could not open.

Valid: C-001 to C-008 (8 sources). The record lookup matched seven; C-005 was flagged on the year only (record 2024, first version; the review had given 2025, the version read), and the reference now says 2024 with the version noted. C-001, C-004, C-005 and C-006 were checked against the source text for the statements that findings rest on; C-002 (basis of E-03) against its opening pages; C-003, C-007 and C-008 against the recorded quotation and record only. C-008 carries a correction notice, stated in the review. One misdescription of a source's content was found (C-005: threefold dependence attributed to three magnets, shown in two) and one of the paper's use of a source (C-001: "only for structure and growth"); both are in section 6. Neither changes a source's status.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, synthesis (tilt estimate) | 5° tilt at 7 T gives "of order 2 mrad" | at most about 1 mrad; about 0.3 mrad of the 2-7 T rise | Linear scaling with Bz = 7 sin 5° = 0.61 T ignores that the in-plane field aligns the spins. Hard-axis field H = 3.5 - 1.8 = 1.7 T; tilt of M = atan[B sin 5°/(B cos 5° + H)] = 4.0° at 7 T, 2.7° at 2 T; Mz/Ms = 0.070, 0.047; polar 0.3 T: 0.3/3.5 = 0.086, about 1.1 mrad at 2.2 eV (Fig. 3c), so 0.9 and 0.6 mrad. Assumes rotation proportional to Mz. | no, corrected |
| B-07 | 0.85 vs 0.19 mrad, ratio 4.4 ± 0.3 | 4.5 | 0.85/0.19 (both re-read at 600 dpi) | yes |
| B-06 | 0.27 mrad at 8 K, about 30% of 4 K | 32% | 0.27/0.85 | yes |
| B-08 | Curie-Weiss 0.21 and 0.12 μB at 20 and 40 K; plot 4-5 times higher | 0.21, 0.12; ratios 3.7, 4.7 | C = 8.07²/8 = 8.14; χ = C/(T + 3.8); M = χ × 3500 Oe / 5585 | yes (rounded) |
| C-05 | anisotropy about factor two | 1.9 | 3.5/1.8 | yes |
| C-04 | factor of five or more | 6.7 | 1.28/0.19 | yes |
| Methods topic 4 | 20 K points about four error bars off | 4; the two points are one independent value (mirrored by antisymmetrization) | 0.14/0.035 | yes, note added in B-06 |
| D-01 (Fig. 4 image analysis) | correlations 0.70, 0.96, -0.76 to -0.97; mirror lines 60°/150°, 30°/120° | 0.54, 0.96, -0.69 to -0.85 (outer); same mirror lines | own crop at 600 dpi, red minus blue | partly; range widened. Mirror lines in all three panels fit one 60° frame offset |

## 3. Quotations

All 32 claim texts were matched by script: 29 exact, 2 (B-09, B-11) as words only, 1 (B-10) not found. The three were checked by hand: B-10 differs only by the line break in "off-diagonal"; B-09 only by symbols; B-11 is a figure label, seen in the Fig. 3a image. All verbatim. "Yet to be established" is on p. 4 as cited.

## 4. Consistency

Before corrections no difference was found between blocks, synthesis table and claims.json. After corrections claims.json was rebuilt from the blocks; the synthesis table was updated for B-06, B-07, C-05 and D-01.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-06 | The signal falls from 0.85 to 0.06 mrad by 12 K; 8 K is at the edge of the TN band | no | verdict Contradicted to Partially Supported; severity Major to Minor | Fig. 2f (values at 12-40 K), Fig. 2e: the steep fall the argument uses is shown |
| B-07 | The headline data are Figs. 2b, 2c, 3a, which agree; Figs. 2c-e give the temperature fall independently | no | severity Major to Minor (verdict kept) | Figs. 2b-e and 3a: every conclusion stands whatever the scale of Fig. 2f; the panel needs correction |
| C-01 | DC transport on such films shows a linear rise; tilt cannot make a 1 mrad rise | partly (transport) | tilt estimate corrected; Major kept | none: the paper gives no angle, null or energy for Fig. 3b |
| C-05 | The assumption is stated, Fig. 3d is called a simulation, and its form follows from symmetry | no | verdict Contradicted to Partially Supported; severity Major to Minor | p. 7 "assuming an isotropic magnetic susceptibility"; Fig. 3d caption "Simulation"; C-07 rests on Figs. 2c, 3c |
| D-01 | The text says "approximately"; mirror lines follow an unstated plot frame; the odd background is very weak on the log scale | no | severity Major to Minor (verdict kept) | Fig. 4 and its colour bar, p. 8 "approximately": central features transform as described |
| E-01 | The paper's effect is defined as governed by a ferroaxial moment, which earlier work does not invoke | yes | Major kept; source description corrected | none |
| E-02 | Ferroaxiality is the symmetry description, compatible with Weyl or multipole mechanisms | yes | Major kept: "reveals ferroaxial origin" still needs narrowing | none |
| E-03 | Ref. 18 calls order-induced ferroaxial magnets multiferroic | yes (its cases are spontaneous and time-reversal-even) | Major kept | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Field-tilt estimate ignored alignment of spins by the in-plane field | Re-estimated; synthesis and block rewritten | group_C.md, 06 | C-01 | no |
| 2 | B-06 overrated | Partially Supported, Minor | group_B.md, 06 | B-06 | yes |
| 3 | B-07 overrated; "Fig. 3b below 0.1 mrad" did not note its energy is unstated | Minor; text updated | group_B.md, 06 | B-07 | no |
| 4 | C-05 Contradicted and Major although the assumption is stated and the conclusion holds by symmetry | Partially Supported, Minor | group_C.md, ref_20.md, 06 | C-05 | yes |
| 5 | D-01 overrated; frame offset not recognised as explaining all mirror lines | Minor; block and Methods topic 5 rewritten | group_D.md, 05, 06 | D-01 | no |
| 6 | Threefold dependence attributed to three magnets in C-005 | Shown for Tb:BIG and Ni only | group_E.md, 06 | E-01 | no |
| 7 | Paper said to cite Ref. 20 "only for structure and growth" | It cites it for structure and technique | 06, ref_20.md | E-01 | no |
| 8 | "Substrate not subtracted" offered for excess magnetization; CdTe is diamagnetic | Reworded | group_B.md | B-08 | no |
| 9 | C-005 year | 2024, version 2 read | citations.json, 06 | none | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-002, C-003, C-007 and C-008 were read at abstract level or opening pages; Ref. 19's correction was not read.
