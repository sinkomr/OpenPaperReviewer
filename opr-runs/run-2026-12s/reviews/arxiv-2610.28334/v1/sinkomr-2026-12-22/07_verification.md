# Verification log

Done in a fresh context: yes (a separate agent with the skill's phase files and the review's output, not the reasoning that produced them)
Web access: yes

## 1. Sources

No source has the result error or could not open among those entered as opened. C-009 was not opened (metadata only); it keeps status unverified.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Kalinikos and Slavin 1986 | metadata | could not open (not opened beyond the record) | — | kept as unverified; only Minor findings and checks lean on the formula |

Valid: C-001 to C-008 (8 sources). Records of all nine matched in verify_citations.py. Quotations of C-001 to C-006 were matched against the downloaded arXiv texts; C-005's quotation was interrupted by reference numbers in the source and did not itself show a measurement, so it was replaced by a sentence from the same text. C-007 and C-008 rest on the recorded abstract-level quotations and were not re-opened. No Critical or Major finding or Contradicted verdict rests on an outside source.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-12, I-2 | 19/4 about 0.4 % of 1/4 | 0.35 % | exp(−(1791 − 94)/300) µm | yes |
| B-12, I-2 | 80 µm, 19/4 about 10 % of 1/4, 30 times more | 0.11; 31 times | pixel heights in Fig. 2(d) at 400 dpi | yes |
| B-12 | about 750 µm needed | 770 µm | 1697 µm / ln(1/0.11) | yes |
| C-07, I-3 | half turn 80 to 84 ns; R about 100 µm for 140 ns | 84 ns; 100 µm | π·60/2.25; 140·2.25/π | yes |
| C-07, synthesis | 1.7 to 2 times | 1.7 to 2.1 | 143/84; 143/67 | yes |
| B-06 (Contradicted) | kM 0.15 at 0.62 GHz, 0.30 at 1.40 GHz | same | insets of Figs. 2(c), 3(c) read again | yes |
| C-03 | factor 0.73; 0.39; observed about 8 | 0.73; 0.39; 7.7 | exp(−94/300); exp(−94/100); 2.3e-3/3e-4 | yes |
| B-05 | dk/dB −0.22 rad/µm per mT | −0.224 | finite difference of the DE formula | yes |
| B-05 | 5 µm in z moves kM by about 0.1 rad/µm | 0.15 to 0.19 | point dipole: 6.64, 5.81, 5.11 mT at gaps 75, 80, 85 µm | no, corrected |
| B-11 | 41.9 ns; vg 2.16 µm/ns; 35 to 49 ns for R 50 to 70 µm | same | recomputed | yes |
| B-09, B-10 | delay ratio 2.8 to 3.0 at five heights | 2.8 to 3.0 at four; 2.5 to 3.1 at 110 µm | Fig. 2(d) peak positions | partly, corrected |
| A-01 | 5.8 mT at 57 µm | 5.81 mT at 57 µm | point dipole | yes |

Figure readings behind the Major findings (Figs. 2(d), 3(d), 4(a)) were checked on new crops. Delays agree within about 5 ns.

## 3. Quotations

All 42 claim texts were matched by build_claims.py: 35 exact, 1 as words only (D-04, stacked fractions), 6 not found (B-01, B-05, B-11, C-04, C-06, D-08). The seven were compared by hand with the text layer: the differences come from hyphenation at line ends, a figure or column break inside the sentence and the typesetting of formulae. All are verbatim and correctly located.

## 4. Consistency

claims.json was rebuilt from the registry and blocks. No verdict, severity or confidence differed between the blocks and the synthesis table.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Major) | The 1/4 and 3/4 arcs together cover the whole circle, both ways, and the simulation closes it; that is guiding onto a closed path | partly: the two arcs are credited (B-10) | none; the unhedged p.1 sentence on several loops added to the block. Two separate arcs do not show one wave completing the path | — |
| B-12 (Major) | The body says "possibly" and only "suggests" | yes | none; severity stays because the conclusion (p.5) states the subsequent loops without the hedge | — |
| C-08 (Major) | The paper itself says the peaks are not systematically at multiples; some at 100 µm are near 5 and 7 times | partly | answered with evidence (100 and 130 µm added). A stated limitation would be Minor, but the conclusion ignores it | — |
| E-03 (Major) | "Subsequent loops" refers to the simulation or to the hedged body text | yes | none: the sentence is about the frequency-to-time conversion of the measurement | — |
| C-07 (Major) | Only order of magnitude is claimed, and p.5 says the real route is more complex than a circle | partly | none: the p.5 account concerns the simulated geometry and gives no 180° delay match, so the route of the measured signal remains open | — |
| D-12 (Major) | The simulated long-wavelength feature sits where the 180° antenna is | yes (Topic 4) | none: same substance as C-07; position in a 976 MHz snapshot does not reconcile 67 ns with 143 ns | — |

Re-rated on the rubric's tests alone, all six stay Major: each leaves a headline claim standing in a narrower form. B-12, C-08 and E-03 are one underlying issue, as are C-07 and D-12; the synthesis groups them as I-2 and I-3.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Height sensitivity of kM understated | 0.15 to 0.2 rad/µm | group_B, 05, 06 | B-05 | no |
| 2 | Delay ratio given as near 3 at all heights without the 110 µm spread | stated | group_B | B-10 | no |
| 3 | 5/4 features said to be visible up to 110 µm; large 68 µm feature not mentioned | 80 to 93 µm; 9/4 at 68 µm added | group_B, 06 | B-12 | no |
| 4 | 180° late features judged from 85 µm only | 100 and 130 µm added | group_C, 06 | C-08 | no |
| 5 | Band-edge reading of the frequency range not considered | added | group_C | C-02 | no |
| 6 | Statements attached to paper references that were not opened | attribution removed or marked | group_A, group_B, group_D | A-03, B-05, D-08 | no |
| 7 | C-005 quotation did not show the measurement it supports | replaced | citations.json | E-04 | no |
| 8 | "Not separated from noise" stated more strongly than the figure allows | "not shown to stand above noise" | 06 | B-12 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (Kalinikos and Slavin): the dispersion recomputations in B-05, B-11 and methods Topic 5; no Critical or Major finding or Contradicted verdict depends on it. The paper's particle data sheet [35] was not reached and no verdict rests on it.
