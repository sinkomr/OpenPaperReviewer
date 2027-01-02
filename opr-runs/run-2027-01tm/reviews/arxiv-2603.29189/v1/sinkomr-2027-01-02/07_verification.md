# Verification log

Done in a fresh context: yes. Phase 7 was done by a separate agent that had the phase files, the paper and the sources, not the reasoning that produced them.
Web access: yes

## 1. Sources

No source has the result error. Two could not be opened far enough to judge the statement and stay unverified.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Wang et al. 2018 [47] | abstract | could not open | none | kept, marked unverified; no Major or Contradicted finding rests on it |
| C-007 | Vorobeva et al. 2021 [57] | abstract | could not open | none | kept, marked unverified; no verdict rests on it beyond "not shown in what was read" |

Valid: C-001, C-002, C-003, C-004, C-006, C-008, C-009, C-010, C-011 (9 sources). C-001, C-002, C-006, C-008 and C-011 rest on the quotations Phase 4 recorded, checked against the statement each is attached to; they were not reopened.

Record check (`verify_citations.py`): 11 of 11 match; C-008 carries its publisher correction. The abstracts behind the B-04 finding (C-009, C-010) were reopened and contain the recorded quotations. C-003 (no Raman data in the preprint) and C-004 (the Bg 100.0 cm-1 sentence) were searched in the downloaded texts. The correction notices named for refs. [7], [18], [24] and [36] were confirmed as Crossref records; they are notices, not sources a finding rests on. The published version of the paper was not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, Fig. 7c,d spheres | alpha 23-120, beta 22-128 cm-1 | same | sphere centres located by colour; 4.01 px per cm-1 from the axis ticks; beta 22.3, 39.1, 51.3, 53.5, 90.0, 106.0, 109.3, 128.2 | yes |
| D-01, largest difference | about 9 cm-1 | 9.2 | 128.2 - 119 | yes |
| D-02 | 3.7 cm-1 (6.5 %), 9 cm-1 (8 %) | same | 3.7/56.7; 9/119 | yes |
| D-03 calculated shifts | -5, +1, +4, +8 | same | Fig. 8: 40-45, 53-52, 106-102, 128-120 | yes |
| D-03 size ratio | up to fourfold | about 4.7 | 8 / mean(2.2, 1.2) | no, corrected |
| Topic 2 fits, B-03, B-04 | 3c 0.195/0.087 | 0.198/0.083 | new digitization and grid fit, scripts outside the review folder | closely |
| Topic 2 fits | 4a 0.170/0.154, 4d 0.168/0.161, 3b 0.082/0.056 | 0.104/0.092, 0.088/0.085, 0.083/0.047 | the earlier extraction missed markers (19-24 points against 27-32 now) | no, corrected |
| B-04 equivalence | real plus background equals complex form | same | algebra: A = b^2+bg, B = c^2+bg, C = bc+bg covers -sqrt(AB) to sqrt(AB); equal residuals in all six panels | yes |
| B-04 background | about 0.34 | 0.33 | best fit to 3c | yes |
| B-05 | cross intensity depends on phi | same | (b - c cos phi)^2 + c^2 sin^2 phi = b^2 + c^2 - 2bc cos phi | yes |
| D-07 | b equal, c differs | same | Sec. 4: b 4.414/4.423 A, c 19.84/10.48 A | yes |
| C-12 peak positions | 633 nm near 100 and 117 | 56.0, 100.6, 117.4 (488 nm: 53.6, 100.6, 115.4) | Fig. 2a,d parallel traces | incomplete, corrected |
| C-13 heating | at most 10-15 K | same | (800/150 = 5.3) x 2-3 K | yes |
| B-07 | lobe ratio 1.3-1.6 | 1.31-1.61 | Figs. 4e,g,h, radius at 320 over 40 degrees | yes |
| C-05 | 0.8-1.2 cm-1 at 180 K | same | read from Fig. 5c-f | yes |
| D-09 | 2-8 % force-constant change | same | 2 x (1-4 %) | yes |

## 3. Quotations

All 40 claim texts were matched against `raw.txt` with `build_claims.py`: 36 exact, 1 as words only (C-09, line-break hyphen), 3 not found. The three (A-01, B-02, C-10) are broken by a hyphenated line end, math-font mode symbols and citation superscripts; none belongs to a Critical or Major finding. Six claim texts had been cut mid-sentence (B-02, C-09, D-02, D-05, D-07, E-03) and were completed from the paper; for D-07 the cut had removed the words the verdict rests on.

## 4. Consistency

`claims.json` was built from the registry and the blocks. Verdicts, severities and confidences in the synthesis appendix follow the blocks after the changes below. No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | The spheres highlight the calculated modes identified with observed ones (p. 21 says "highlighted"); the measured values are in Fig. 5 | partly | none: the legend reads "Exp" and the caption "experimentally observed"; the figure offered as the theory-experiment comparison shows no measured value. Rating it a caption correction (Minor) was considered and rejected because the agreement statement then needs numbers the figure does not give | — |
| D-03 | Fig. 8 shows the paired eigenvectors with symmetry labels, and the signs agree | yes | none; the paper itself says the patterns are not identical and gives no overlap | — |
| B-04 | A background of a third of the maximum is implausible for a background-subtracted peak area; S5 and S6 show the real tensor failing | partly | answered in the block and in I-2: no background was measured, and cross panels stay filled where both models give zero | — |
| C-12 | Fig. 2 shows 55 and 115 cm-1 higher at 633 than at 488 nm, and S7 confirms | no | verdict kept, severity lowered Major to Minor; evidence rewritten | Fig. 2a,d with Fig. 5; Sec. 2.3 p. 18 (S7). No conclusion rests on the assignment except the laser-switching statement, rated separately at C-13 |
| C-13 | The text says heating "promotes" stabilization and the Conclusions say "potential" | yes | none: Sec. 2.3 also states flatly that the spectrometer can be used to induce the transition, and no power series is shown | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Several fit residuals came from an incomplete marker extraction; "fails clearly only for 115 cm-1" overstated the narrowness | Table and sensitivity replaced; 100 cm-1 at 633 nm added as a weaker failure | 05, group_B, 06 | B-03, B-04 | no |
| 2 | C-12 omitted the 55 cm-1 peak and the Fig. 2a-2d comparison, and said the main text did not indicate beta | Evidence rewritten; severity Major to Minor; I-3 now covers C-13 only; Minor list updated | group_C, 06 | C-12 | severity only |
| 3 | B-05 judged a sentence with a true half as Contradicted | Split: B-05 (phase term) stays Contradicted; new B-08 (shape unchanged) Supported | 02, group_B, 06 | B-05, B-08 | new claim |
| 4 | "up to fourfold"; reversal of the 55 cm-1 sign stated without its condition | "about fivefold"; condition (the 60 cm-1 branch being Ag) added | group_D, 06 | D-03 | no |
| 5 | Truncated claim texts | Completed | 02, group_B, group_D, group_E | B-02, C-09, D-02, D-05, D-07, E-03 | no |
| 6 | Unverified sources not marked in synthesis Sec. 6 | Marked | 06 | none | no |

Final sweep: no source is marked as an error, so no use of one remains.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 [47] (the remark in B-02 that its abstract does not settle what it assigned); C-007 [57] (the remark in D-08 that its abstract gives no graphite value).
