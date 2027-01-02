# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Shelimova et al., Inorg. Mater. 36, 235 (2000) | metadata | could not open | none | stays unverified; B-06 and B-07 stay Cannot Evaluate. Phase 4 logged the open-copy search |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-010, C-011 (10 sources).

Method: `verify_citations.py` matched all 11 records. C-001, C-002, C-003 and C-011 were compared with the downloaded full texts at the passages the review relies on. The abstracts of C-004 and C-006 to C-010 were fetched again from OpenAlex, which lists no open copy for any of them. C-011's recorded quotation covered only the kz criterion; it was extended to the crossing-count criterion that D-01 also relies on. No source was in error; one use of the reference list was incomplete (F-02 omitted what [46] supports, correction 4).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, I-4: Gamma-M slopes | 1.34 / 1.77 eV A | 1.32 / 1.75 | Line fit to the orange dash centroids: 0.997 and 1.316 px/px, times (1370 px per 1/A)/(1032.5 px per eV) = 1.327 | no, corrected |
| D-04, I-4: Gamma-K slopes | 2.14 / 1.98 | 2.13 / 1.97 | 1.593 and 1.471 px/px, times 1380/1032.5 = 1.336 | no, corrected |
| D-04: stated calibration | 137 px per 0.2 1/A, 509 px/eV | 274 px per 0.2 1/A, 1032 px/eV at 2100 px width | y ticks 0.0 to 0.8 at px 971.5 to 145.5; x ticks 137 px per 0.1 1/A. The stated pair mixed up the tick interval and had an eV scale about 1.4 % low | no, corrected |
| I-4: left-right spread, quoted difference | 0.43; 0.49 | 0.43; 0.49 | 1.75 - 1.32; 1.83 - 1.34 | yes |
| I-2, E-05, D-07: node and turnover | -0.01 eV; about 40 meV | -0.008; 35 meV | read from Fig. 4(b) | yes |
| D-07, I-2 (added): branch steepness | - | about 0.15 eV measured, under 40 meV calculated, at 0.15 1/A | Fig. 3(c) upper branch 0.42 to 0.49 eV less 0.29; Gamma-M = 2 pi/(sqrt(3) x 4.286) = 0.85 1/A sets the Fig. 4(b) scale | added |
| D-03, I-3 | window several times 50 meV | yes | about 0.4 eV against 0.05 eV | yes |
| C-02, I-5: dashed segment | k = -0.31 to -0.24 1/A | -0.305 to -0.235 | (213 - 682)/1540 and (320 - 682)/1540 on the Fig. 3(a) enlargement | yes |
| B-04 | n = 1.01e21 cm^-3 | 1.01e21 | R_H = 5.55e-8/9 = 6.17e-9; n = 1/(e R_H) | yes |
| B-05 | 33 and 12 cm^2/Vs | 33, 12 | 6.17e-9/1.86e-6; 5.6e-9/4.8e-6 | yes |
| A-01 | resistivity ratio 2.6 | 2.58 | 0.48/0.186 | yes |

## 3. Quotations

All 39 claim texts were matched against the paper's text by `build_claims.py`: 30 exact, 4 as words only (A-05, B-01, C-01, D-02), 5 not found (A-01, A-03, A-04, B-06, C-02). All nine were checked by hand against the text and page images; the differences are line-break hyphenation, symbols and figure text interleaved by extraction.

## 4. Consistency

No claim differed between its scrutiny block, the synthesis table and `claims.json` (rebuilt from the blocks after the corrections). No verdict, severity or confidence was changed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | It is the literature structure, and antisites are acknowledged on p. 3 | yes: the calculations go on to assume full order, so the stated-limitation cap does not apply | none | — |
| C-01 | Positive Hall slope and hole doping require a hole Fermi surface | yes: transport part accepted, the ARPES part narrowed | none | — |
| C-02 | Hall data show a band must cross E_F | yes: the claim is an observation in Fig. 3(a), which does not resolve it | none | — |
| D-01 | A strong Z2 index requires a surface Dirac cone, and one is seen at Gamma | yes: rests on calculation, which does not match quantitatively | none | — |
| D-03 | The crossing lies between the bands the text names on p. 4 | yes; the projected gap in Fig. 4(b) was checked and is also about 50 meV | answered with evidence | — |
| D-04 | Velocities are "estimated", and both Gamma-K lines are steeper than both Gamma-M lines | partly: no passage gives a fit or uncertainty, and 1.83 matches neither line | answered with evidence; Major kept | — |
| D-05 | The Summary says anisotropic "dispersion", which warping allows away from the node | no | block and I-4 now state the reply and its limit; Unsupported and Major kept, as no fit establishes the anisotropy | — |
| E-05 | Hole doping explains the node offset; the linear range is small and resolution limited (p. 4) | partly | offset conceded; shape mismatch quantified; Major kept | — |
| G-01 | Calculation plus a Dirac-like crossing is the usual identification | yes: narrower form stands, hence Major not Critical | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Slopes 1 to 1.5 % high and pixel calibration misstated | 1.32/1.75, 2.13/1.97; calibration restated | group_D, 06, 00, claims.json | D-04, D-05 | no |
| 2 | D-05 did not face that both Gamma-K lines are steeper, and its summary overstated ("do not resolve one") | reply stated and answered; summary reworded | group_D, 06, claims.json | D-05 | no |
| 3 | Node offset presented as a mismatch without saying in the synthesis that doping can explain it | said so; mismatch rests on branch shape and steepness, now quantified; D-07 no longer relies on resolving the small W dip | 06, group_D, group_E, claims.json | E-05, D-07 | no |
| 4 | F-02 omitted that [46] supports the statement for bulk Ge2Bi2Te5 | block, synthesis, basis, reference record and used_for updated | group_F, 06, ref_46, citations.json, claims.json | F-02 | no |
| 5 | "The same W-shaped state" as the preprint overstated the match | "a W-shaped state for its ordered cell too" | group_E | E-05 | no |
| 6 | C-011 quotation did not cover the topological-origin criterion | quotation extended, note added | citations.json | D-01 | no |
| 7 | D-03 did not address widening of the gap by surface projection | Fig. 4(b) check added | group_D, 06 | D-03 | no |

Final sweep: no source was marked as an error; a search of the phase files found no remaining use of the old slope values outside this log.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 ([19]): the paper's carrier-type trends across the series and the Bi-on-Ge antisite statement (B-06, B-07, both Cannot Evaluate). [54] was not checked.
