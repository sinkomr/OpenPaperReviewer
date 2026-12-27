# Verification log

Done in a fresh context: yes (a separate agent that had the skill files and the review's files 00 to 06, prompt.md and run.json, but not the reasoning behind them)
Web access: yes

## 1. Sources

All 13 sources the review relies on (C-001 to C-013) were opened as arXiv full texts and checked against the statements attached to them. Seven further references of the paper that the review mentions as unread were added to the citations table as unverified (C-014 to C-020). The only sources with a result other than valid:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Davydova et al., Sci. Adv. 8, eabo0309 (arXiv:2201.00831) | full text (arXiv version) | valid, supports in part; erratum on the published record (doi:10.1126/sciadv.adk3281, found through Crossref) could not be opened, the publisher page refused access | none | kept as confirmed; the statement it backs (I-04) is hedged; note added in `citations.json` |
| C-014 to C-020 | refs [17], [18], [39], [40], [42], [36], [37] of the paper | record only (Phase 1 script match, repeated in Phase 7) | could not open (not attempted beyond the record; a rate limit on the arXiv API stopped a title search) | none | listed as unverified; I-01, I-02 and G-01 rest on the opened sources in part; C-014 also carries an erratum notice on its record, not opened |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-013 (12 sources). Supporting quotations were matched mechanically against the downloaded texts (whitespace, hyphenation and two-column layout normalised); all 13 quotations in `citations.json` were found. Points checked in the texts besides the quotations: 175 pA offset and the nonmagnetic control of 1 +/- 0.5 percent in C-001; the -21 mT window and 2 working devices of 14 in C-005; the 230 ueV gap, 30 mT coercive field and 4.5/6 nm shells in C-006; the 0 and pi-only statement for a field along the wire in the appendix of C-004; the 50 percent wurtzite overestimate in C-009; the Thomas-Fermi sentence in C-010. The v1 and v2 titles of C-001 were confirmed on the arXiv abstract pages. No error of type misattributed, unsupported or nonexistent was found. The paper itself has no journal reference or notice on its arXiv page.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 loop area | 4.5 um^2 | 4.5 um^2 | 2.07e-15 Wb / 4.6e-4 T = 4.5e-12 m^2 | yes |
| A-01 IR, IT at 40 mT and -25 mT | 5.5/2.5 nA and 9/5 nA | same | max = IR + IT = 8, min = IR - IT = 3 gives 5.5 and 2.5; 14 and 4 gives 9 and 5 | yes |
| A-03 screening parameter | about 1e-2 | 9.7e-3 | 2 L I / Phi0 = 2 x 1e-9 H x 1e-8 A / 2.07e-15 Wb | yes |
| A-04 tilt at 40 mT | 0.70 mT, 1.5 periods, 3 periods (6 pi) over +-40 mT | same | 40 mT x sin 1 deg = 0.698 mT; /0.46 mT = 1.52; 2 x that = 3.04 periods | yes |
| A-04 0.1 deg error | 0.6 pi | 0.61 pi | 80 mT x 1.745e-3 = 0.140 mT; /0.46 mT x 2 pi = 1.91 rad | yes |
| A-04 slope per 0.1 deg | 0.024 rad/mT | 0.0238 | 2 pi x 1.745e-3 / 0.46 mT | yes |
| A-04 plateau slopes and bound | -0.013 and +0.013 rad/mT at the two plateaus; residual tilt under 0.05 deg | -0.014 and +0.015 rad/mT for the two sweep branches at the +40 to +60 mT plateau; mean about 0 +- 0.005; bound under about 0.05 deg | marker positions of Fig. 2c at 300 dpi, 115.9 px per pi, 3.05 px per mT | bound agrees; the description of where the opposite signs occur was wrong and is corrected |
| C-04 stray-flux estimate | pole strength 4e-10 A m, 10-40 uT, flux 1e-17 Wb, 0.01-0.05 Phi0 | pole strength 3.6e-10 A m, 10-40 uT, flux 4.5e-17 to 1.8e-16 Wb, 0.02-0.09 Phi0 | 1.2e6 A/m x 2e-9 m x 150e-9 m; B = 1e-7 x q / r^2 at 1 and 2 um; x 4.5e-12 m^2 | no; the flux line had an arithmetic slip, corrected in group C; conclusion (far below the 1.3 Phi0 observed) unchanged |
| C-04 observed shift | 1.3 Phi0 | 1.3 Phi0 | 2.6 pi / 2 pi | yes |
| C-02, Fig. 2c excursion | 2.55 pi to 2.7 pi (+-0.1 pi) | red 2.47 pi, blue 2.69 pi | marker positions at -40 and +40 mT | yes, within the stated reading uncertainty |
| C-02, Fig. 2c points per sweep | about 35-40 | about 26-28 | marker count; steps of 4.8 mT over about 124 mT | no; corrected |
| C-03, Fig. 2c branch separation at H = 0 | 0.5 pi to 0.6 pi (+-0.15 pi) | about 0.78 pi (+0.37 pi and -0.41 pi) | marker positions at H = 0 (interpolated); consistent with a zero-crossing offset of about 15 mT at the local slope of about 0.05 pi/mT | no; corrected to 0.75 pi to 0.8 pi in files 00, 02 and 03 (group C); D-02 ratio changed from 0.6-0.8 to about one half (0.43 / 0.78 = 0.55) |
| D-02, Fig. 5b values | 0.27, 0.03, 0.66, 1.0 rad; 0.42-0.44 pi | 0.18-0.25 rad at 1 mT, 0.05 rad, 0.65 rad, 1.0 rad; 0.42 pi | axis 0 to pi/2 read from the plot; 1 mT point lies between 0.06 pi and 0.08 pi | yes, within +-0.03 pi |
| D-02 ratio to Fig. 2c/3a excursion | about one fifth | 0.43/2.14 = 0.20; 0.43/2.6 = 0.17 | | yes |
| E-01, Fig. 3a values | 0.52 pi at -7.5 V, 2.14 pi at 10 V | 0.52 pi, 2.15 pi | axis 0, pi, 2 pi at 575, 406, 235 px | yes |
| E-01 factor | about 4 | 4.1 to 4.3 | 2.15 / 0.52 | yes |
| E-02 | about 10 percent | 10 percent | 2.35 / 2.13 | yes |
| F-01 | -0.21; offset shift 2.7 percent | -0.209; 2.7 percent | (5.1 - 7.8)/(12.9); 2 x 0.175/13 | yes |
| G-02 | +20 percent and +21 percent | +19.7 and +21.2 percent | 8.5/7.1 and 10.3/8.5 | yes |
| G-02 gate positions of Fig. 4a points | (c) VBG -0.6 V, (d) -0.5 V | (c) and (d) both about -0.4 V; VPG about -0.2 V and -0.6 V | marker positions on the axes | no; corrected, and it matches the caption (b to c is a VBG step, c to d a VPG step) |
| G-05 alpha times hex | 689, 706, 814 (change about 2 percent) | 688.7, 705.5, 813.7; +2.4 percent | 7.1 x 97, 8.5 x 83, 10.3 x 79 | yes |
| G-05 chance of agreement | about 1 in 4 | 1/4 | two independent sign comparisons | yes |
| M3 alpha ratio | 2.4 times | 2.43 | 25 / 10.3 | yes |
| G-06 factor six | six | 6 | 0.12 / 0.02 | yes |
| G-06 toy model at alpha near 10 | about 0.01 pi | about 0.005-0.01 pi | Fig. 7c log axis reading | wording widened |
| E-05 | about 20 percent in device 2 | 17 percent | 1.1 pi / 0.91 pi | yes |

Device 2, Fig. S2a: reading of delta phi0 at +-40 mT gives 0.93 pi (blue) and 1.28 pi (red), consistent with the 1.1 pi plotted in Fig. S2b at the same gates; not a new finding.

## 3. Quotations

All 47 claim texts were compared with the paper by `build_claims.py --paper` (40 exact matches) and the 7 it could not find (A-01, A-04, A-06, C-02, D-03, E-06, F-02) were checked by hand against the line-wrapped and hyphen-split text (superscripts in A-01, hyphens at line ends in A-04, E-06; ellipses are used where indicated). All 7 are verbatim. Locations were checked mechanically by searching each claim's text on the 14 PDF pages: every claim was found on the page its location names (C-02 spans two columns of p. 2; the SM claims are on the SM pages quoted). Quotations of the paper inside the scrutiny blocks ('small', 'approximately 1°', 'independently determined', 'qualitative explanation', 'highlighting its sensitivity to the transverse electronic structure') were checked against the text. Figure readings were checked on renders of pp. 2, 3, 6, 7, 10 and 12 (Figs. 1-7, S2, S3, S5, Table I); the label values in Figs. 4a and S5 (7.1, 8.5, 10.3; 97, 83, 79; 190, 140, 170) agree.

## 4. Consistency

Verdict, severity, confidence and tier of every claim were compared between the scrutiny blocks, the registry, the synthesis table (Appendix A) and `claims.json` (built by `build_claims.py --write`): no difference after the change below. The headline table in Section 9 of the synthesis names all 11 headline claims. In Phase 7 the claim basis lines were reworked so that each entry parses as one location or one citation id (a semicolon had split some locations), and citation ids were added to the basis of claims that rest on a source.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| E-03 (Major, headline) | The main text ties "sensitivity to the transverse electronic structure" to the toy model's width dependence (Fig. 7c), not only to Fig. 3 | not before; the block did not mention the width dependence | answered with evidence (reply added to the E-03 block: the width dependence is a different, computed quantity with a changing mode count, not connected to Fig. 3); Major stands, a headline claim narrowed to a gate dependence |
| G-05 (Major, headline) | "Follows" means the trend direction; the paper says the gate scales are not meant to match quantitatively | yes (block and M2: same-sign trends only, magnitudes, device 2, hex, alpha times hex) | none |
| G-06 (Major, headline, tier 3) | The abstract only says "suggesting"; the SM says the calculations capture qualitative trends | partly (M3 noted that "suggesting" is appropriate) | answered with evidence (reply added: the main text and conclusions go on to "central role" and "reveal a correspondence" while the opposing hex trend, device 2 and the toy-model premise are not carried into them); Major stands |
| H-02 (Major, headline) | Programmability (Fig. 5) and gate tunability (Fig. 3) are each shown, and the remanent bias is a fraction of the gate-tunable excursion | yes (block H-02: not shown together at zero field, no retention) | none |
| E-03, G-05, G-06, H-02 re-rated on the rubric tests alone | each is a headline claim whose wording must be narrowed but whose narrower form (gate dependence; same-sign trends in device 1; compatibility with a role of alpha; separate demonstrations) stands | n/a | Major confirmed for all four |
| E-06 (Unsupported, Major) | The SM calls the orientation account "a qualitative explanation" and says the orientation was independently determined | no | severity lowered from Major to Minor (verdict stays Unsupported): the paper states the account is qualitative, it sits in the SM, and no headline claim depends on it beyond what G-05 already records. Block and synthesis updated |

No finding is Critical.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 2c zero-field branch separation read as 0.5 pi to 0.6 pi | re-measured as about 0.75 pi to 0.8 pi; D-02 ratio restated | 00_extraction.md, 02_claims_registry.md, 03_scrutiny/group_C.md, group_D.md | C-03, D-02 | no |
| 2 | Plateau-slope argument for the tilt bound placed the opposite signs at the two plateaus | restated as the two sweep branches at the +40 to +60 mT plateau (mean about 0), same bound | 03_scrutiny/group_A.md, 05_methods.md, 06_synthesis.md | A-04 | no |
| 3 | EuS stray-flux estimate: flux 1e-17 Wb and 0.01-0.05 Phi0 | 4.5e-17 to 1.8e-16 Wb and 0.02-0.09 Phi0 | 03_scrutiny/group_C.md | C-04 | no |
| 4 | Fig. 2c had "about 35-40 points per sweep" | about 26-28 | 03_scrutiny/group_C.md, 02_claims_registry.md | C-02 | no |
| 5 | Gate voltages of the Fig. 4a points (c) and (d) misread | both at VBG about -0.4 V, VPG about -0.2 V and -0.6 V | 03_scrutiny/group_G.md | G-02 | no |
| 6 | Fig. 7c value at alpha near 10 meV nm stated as 0.01 pi | about 0.005-0.01 pi | 03_scrutiny/group_G.md | G-06 | no |
| 7 | E-06 states that no orientation was measured, without noting that the SM calls the device-2 orientation "independently determined" and its account "qualitative" | text added; severity Minor | 03_scrutiny/group_E.md, 06_synthesis.md (M5 moved to Section 4, Appendix A row, Section 7 note), 05_methods.md (note) | E-06 | severity Major to Minor |
| 8 | Defence replies for E-03 and G-06 missing | added | 03_scrutiny/group_E.md, group_G.md | E-03, G-06 | no |
| 9 | ref [30] file called the method-label mismatch "Cosmetic" while G-01 is Minor | "Minor" | 04_references/ref_30.md | G-01 | no |
| 10 | I-01 relied on unopened refs for the quantum-dot and topological-insulator part | secondary support from the introduction of C-011 added | 03_scrutiny/group_I.md | I-01 | no |
| 11 | Citations table did not exist; synthesis Appendix B and the Phase 7 notes were provisional | `citations.json` written (C-001 to C-020); Appendix B, the header note and the last limits bullet updated; basis lines in the scrutiny blocks reworked | 06_synthesis.md, 03_scrutiny/group_*.md, citations.json, claims.json, run.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was found), and the old readings (0.5 pi to 0.6 pi branch separation, 35-40 points, 1e-17 Wb, M5) survive only inside the correction notes themselves.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 ([17], Szombati) and C-015 ([18], Assouline) for the quantum-dot and topological-insulator part of I-01 (also supported at secondary level by the introduction of C-011); C-016 ([39]), C-017 ([40]) and C-018 ([42]) for the spin-split superconducting states part of I-02 (the 0-pi switching and field-free diode parts rest on C-005 and C-001); C-019 ([36]) and C-020 ([37]) for the methods and background context of G-01 (the Thomas-Fermi wording rests on C-010). The erratum on the record of C-012 and the one on C-014 were not opened. No Contradicted verdict or Critical severity exists, so none rests on an unverified source.
