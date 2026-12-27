# Verification log

Done in a fresh context: yes (a separate agent with the phase files, not the reasoning that produced them)
Web access: yes (record lookups run in this phase; source texts opened earlier in this run were re-read or searched from the downloaded copies)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Presland et al. 1991 | metadata | could not open | — | stays unverified; no finding rests on it |
| C-005 | Gayathri et al. 2021 | metadata | could not open | — | stays unverified; A-05 rests on Bragg's law |
| C-012 | JCGM 100 | none | could not open (not opened) | — | named in 05_methods.md, not relied on; mention removed, entry kept as removed |

Valid: C-001, C-002, C-004, C-006, C-007, C-008, C-009, C-010, C-011 (9 sources). All 11 records with identifiers matched on lookup after the reference strings of C-006 to C-010 were completed (first authors, years, and the DOI of C-008, which was missing). These were gaps in the citations table, not wrong attributions. C-006 was marked unverified because its finding was an absence; the statement the review attaches to it (a high-pressure study) is now quoted from it, and a text search found no passage on annealing or films.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03, I-5 | STO Kβ lines 20.54, 41.77, 64.66° | same | 2 asin(1.3922 h / (2 × 3.905)), h = 1, 2, 3; lines seen at these angles in a 600 dpi crop of Fig. 2(a) | yes |
| A-04 | 35.21, 36.96, 52.69° | 35.21, 37.00, 52.75° | Cu Kα, d = 30.56/12, 24.276/10, 24.276/14 | yes |
| A-04 | "six lines" labelled Bi2O3 | five | labels in Figs. 1(a), 2(a): (012), (031), (130), (-213), (231) | no, corrected |
| A-05 | c = 24.33, 30.56 Å | same | 6d at 21.93°, 10d at 29.2° | yes |
| A-10, Fig. 2(b) vs Table S2 | 2212 5 h about 0.32 vs 0.2743°; 2201 3 h about 0.48 vs 0.3991° | 0.322; 0.48 | 600 dpi crop | yes |
| A-14 | ε 4.01e-3, 5.07e-3; 3 h and 5 h entries off | 4.02, 5.08, 4.60 | β/(4 tanθ) | yes |
| B-01 | satellite/lattice 0.14 to 1.02 | 0.141 to 1.025 | 12.35/87.65, 46.54/45.41 | yes |
| B-02, I-3 | 85, 59, 85, 100, 71, 90 % | 84.9, 59.0, 85.2, 100, 71.3, 89.6 | lattice/(lattice + Ox/OH), labels of Fig. S8 | yes |
| B-06, I-3 | Bi0 30-38 %, Cu+ 84-93 % | Bi0 30-33 % (840-880 °C), 27-38 % with 1 and 2 h; Cu+ 54-87 % (840-880 °C), up to 93 % | labels of Figs. S8, S9 | no, corrected |
| C-10, I-1 | p = 0.108 (89 K), 0.102 (95 K) | 0.1078, 0.1024 | 0.16 − sqrt((1 − 69/Tmax)/82.6) | yes |
| D-05, I-2 | spacings 5-7 mT; fall about 9 µA | 5.2, 6.2, 7.0 mT; 113.7 to 104 µA | 300 dpi crop of Fig. 5(d) | yes |
| D-04 | no step at 55 K | confirmed; step present at 2 K | 300 dpi Fig. S16(a) | yes |
| D-06 | 0.52 µm²; W ≈ 0.87 µm for 5 mT | 0.517; 0.873 | Φ0/4 mT; sqrt(1.842 Φ0/5 mT) | yes |
| D-02 | 6 to 8 K | about 6 and 8 K | Fig. 5(b) | yes |
| C-08 | 60 nm 51/65 K, 210 nm 66/65 K | same | Figs. S12, S13 | yes |

## 3. Quotations

All 49 claim texts were matched against paper_plain.txt: 36 exact, 10 as words only, 3 not found by the script (B-02, B-08, D-03). Those three differ only by hyphens at line breaks. A match ignoring spaces and hyphens left C-07 and E-04, which run across a page break. All are verbatim.

## 4. Consistency

claims.json was built from the registry and the blocks with build_claims.py (0 problems). The synthesis appendix was updated for the seven claims changed below; no other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-08 | SI S12 and pp. 8-9 caveat the oxygen and doping reading | partly | answered with evidence | —; the abstract and p. 12 ignore the caveats |
| C-09 | SI S12 says the dome plot is not independent | yes | answered with evidence | —; abstract and p. 8 still say it is demonstrated |
| D-03 | Called Dayem-bridge-like; p. 11 caveat; step at 2 K | partly | answered with evidence | —; one step is not a Josephson signature |
| D-07 | "provides evidence", with the p. 11 caveat | yes | answered with evidence | — |
| A-03, A-04 | p. 4 words the assignment tentatively | yes | none | — |
| A-06 | c expansion is shown; the cause is a side remark | no | severity lowered (Major to Minor) | p. 12 and pp. 8-9 do not use thermal strain; Fig. 1c stands |
| A-07 | Paper itself reports degradation | no | severity lowered (Major to Minor) | p. 4, p. 9 |
| A-09 | Rods "maybe attributed"; XRD limit stated | no | severity lowered (Major to Minor) | p. 4, p. 9; no conclusion depends on the rods' phase |
| A-11 | 2212 width is slightly larger at 30 min than at 3 h | partly | answered with evidence | — (0.005°) |
| A-13 | Narrowest line holds; p. 6 disclaims phase purity | no | verdict lowered (Contradicted to Partially Supported), severity Major to Minor | p. 6, p. 9; the optimum rests on Tc |
| B-01 | SI S9 offers plasmon loss or adsorbed O2 | no | answered with evidence | — |
| B-02, B-03, B-04, B-06 | 860 °C maximum survives; etch removes surface species | yes | none | — |
| B-07 | 4f5/2 may be a slip for 4f7/2 | no | answered with evidence | — (energies still 2-3 eV low) |
| C-02, C-04, C-05, C-07, C-10, C-12 | Differences small; caveats on p. 9 and SI S12 | yes | none | — |
| D-01 | Compatibility is a feasibility claim; several devices superconduct; p. 10 caveat | no | verdict raised to Supported, severity Major to none | p. 10, Figs. 5, 6, S16a |
| D-04 | Some threshold criterion was used | yes | none | — |
| D-05 | Central lobe half-width is 3-4 mT | no | answered with evidence | — (successive minima 5-6 mT, one sweep) |
| D-06, D-09, E-01 | Text hedges the area; same device re-measured | yes | none | — |
| E-03 | D1, D3 and D4-D6 repeat superconducting devices | no | verdict Unsupported to Partially Supported, severity Major to Minor | Figs. 5, 6, p. 10 |
| E-04 | Recipe is usable; thickness limit stated on p. 8 | partly | answered with evidence | —; the quantum-device reach rests on D-03 |
| C-08 (Contradicted, Minor) | "work the best for 110 nm" can mean best result | no | verdict lowered to Partially Supported | p. 8, Fig. 4(e), Figs. S12, S13 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Bi0 and Cu+ ranges misstated | Ranges from Figs. S8, S9 | group_B, 00_extraction, 06 | B-06 | no |
| 2 | "Six" Bi2O3 labels | Five | group_A | A-04 | no |
| 3 | "One lift-off device": D3 and D4-D6 overlooked; D4 called lift-off though its route is not stated | Rewritten | group_D, group_E, 05, 06 | D-01, D-09, E-03 | D-01, E-03 yes |
| 4 | "Widths no larger than at 3 h" for the 30 min film | 2212 is 0.005° larger | group_A, 06 | A-11 | no |
| 5 | Severities above the rubric's test | Lowered (section 5) | group_A, 06 | A-06, A-07, A-09, A-13 | A-13 yes |
| 6 | Contradicted on an ambiguous sentence | Partially Supported | group_C, 06 | C-08 | yes |
| 7 | Pb-containing Bi-2223 reference called "BSCCO values" | "Bi-cuprate values" | group_B, 01 | B-07 | no |
| 8 | Unopened JCGM 100 named; refs 56, 57 described without saying from titles | Removed; reworded | 05, group_C, citations.json | — | no |
| 9 | Incomplete reference strings; C-006 status | Completed; confirmed | citations.json, 06 | A-12 | no |
| 10 | Not noted: Fig. 3(b) 2 h labels sum to 94 % | Added as cosmetic | 06 | B-03 | no |

Final sweep: no source is marked as an error; the only removed source (C-012) is no longer named in any phase file.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 (Presland) and C-005 (Gayathri). No verdict rests on either; the review says only that they were confirmed as records. C-004 and C-008 were read as abstracts only.
