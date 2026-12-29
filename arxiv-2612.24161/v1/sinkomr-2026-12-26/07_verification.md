# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source came out as error or could not open. `citations.json` holds all of them.

Valid: C-001 to C-009 (9 sources). `verify_citations.py`: 9 of 9 records match; for C-002 and C-004 the titles were then added to the reference text. C-001, C-002 and C-004 were re-read in full text (relevant sections); C-003, C-005, C-006 and C-007 as abstracts. C-008 and C-009 are new entries: group A had judged [15] and [16] from their records alone, and their abstracts were opened here.

References of the paper that Phase 1 only checked as records ([5], [41] and the rest) carry no statement of the review and have no entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02 | 6.3 pA/√Hz; 9.2 nV/√Hz | 6.30 pA/√Hz; 9.20 nV/√Hz | 92e-9/14.6e3; 0.63e-12×14.6e3 | yes |
| D-02 | floor about 4 µV/√Hz, about 40 times 92 nV/√Hz | 3.6-4.1 µV/√Hz, 39-44 times | 1.8e-6×√250/(7 to 8) | yes, within the stated factor |
| D-02 | at 92 nV/√Hz the 1.1 µV line would be ~200 times the noise | 189 | 1.1e-6/(92e-9/√250) | yes |
| D-02, D-01 (Fig. 3c reading) | 1.8 µV line about 7 times the noise; 1.1 µV about 3 times | about 7-8; about 3 | peaks 1.25e-3 and 5.2e-4 over a typical 1.5-1.8e-4, 600 dpi crop | yes |
| D-05 | 0.63 pA/√Hz is over 20 times 15-30 fA/√Hz | 21-42 | 630/30; 630/15 | yes |
| B-05 (Fig. 2b) | current ratio about 8 | 7.7-7.8 (left), 7.2 (right) | 24.5/3.2; 25.1/3.2; 24.5/3.4 | yes |
| E-04 (Fig. 4b, c) | sine 200 ns, square 100 ns; lines only at multiples of 5 MHz; panel c at 10-90 MHz | same; a numerical transform of a gated 5 MHz sine gives 5, 15, 25 … MHz | 1/200 ns, 1/100 ns | yes |
| C-03 | local slopes about 15-21 MHz/µA | about 16 and 20 | (45−5)/(10.5−8) on the 33 µA curve; (45−25)/1 on the next | yes |
| F-01 | 2Δ = 3.0 meV; ratio 5.6e5 | 3.04 meV; 5.6e5 | 3.53×0.08617 meV/K×10 K; 274e-18/4.87e-22 | yes |

## 3. Quotations

All 33 claim texts match the paper's text exactly (`build_claims.py --paper`). Paper phrases quoted in the blocks of the Critical and Major findings were found in the text. No mislocation found.

## 4. Consistency

`claims.json` was built from the registry and the blocks; `build_claims.py` reported 0 problems and 0 warnings.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (Critical) | A typing slip in one number, or another definition of noise (amplitude over √time, another reference point) | partly | answered with evidence: a sentence added that dividing an amplitude by √250 s does not give a noise density. Neither number fits Fig. 3c. Critical kept: the headline noise figures have no narrower form the paper supports | — |
| A-02 (Major) | No junctions means fewer critical steps; [25], [26] support it | yes: the narrower statement is granted | none; headline claim that stands only in narrower form | — |
| B-05 (Major) | The 18.4× pulse is in supplementary section 2 (p. 4) | yes | none; kept Cannot Evaluate, Major | — |
| C-02 (Major) | Relaxation oscillation of a shunted nanowire is established, and Fig. 2c shows it | yes (C-001, simulation) | none; periodicity of this device is still not measured | — |
| C-03, C-04 (Major) | Fits are in supplementary section 5 (p. 5) | yes | none | — |
| D-05 (Major) | p. 6 also calls it a "potential pathway", and the conclusion does not claim qubit readout | partly | none. The sentence judged says "well suited" without hedge and p. 5 calls the result high sensitivity as a readout system, so that conclusion needs narrowing. A reader could weigh it as Minor; confidence is already Medium | — |
| E-01 (Major) | Gating in Fig. 4b is mixing by construction | yes: gating is granted | none | — |
| E-04 (Major) | An axis-scaling slip; the theory curve shares the positions | no | answered in the block: a factor-of-two slip would explain it and mixing would survive with corrected axes. The panel as published still contradicts the traces, so verdict and severity are kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | [15], [16] judged from records only, with no citation entry | Abstracts opened; entries C-008, C-009; block and source table updated | citations.json, 03_scrutiny/group_A.md, 06_synthesis.md | A-05 | no |
| 2 | Onset on the 33 µA curve given as about 8 µA; the curve already shows several MHz there | Wording corrected | 03_scrutiny/group_C.md | C-02, C-06 | no |
| 3 | "all" lines in Fig. 4c are odd multiples: small bumps also sit at even multiples | "main lines" | 03_scrutiny/group_E.md, 06_synthesis.md | E-01 | no |
| 4 | E-03 implied extra lines for a 75 % duty cycle | Added that in this setting they fall on the same frequencies | 03_scrutiny/group_E.md | E-03 | no |
| 5 | Summary said the densities "differ tenfold from what the stated resistance implies" | Reworded: they disagree with each other by ten, given R | 06_synthesis.md | D-02 | no |
| 6 | Defences for D-02 and E-04 not addressed | Sentences added | 03_scrutiny/group_D.md, group_E.md | D-02, E-04 | no |
| 7 | Citation verification line | Set to all | 06_synthesis.md, run.json | none | no |

No verdict, severity or confidence was changed.

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none.
