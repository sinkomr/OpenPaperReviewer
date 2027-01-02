# Verification log

Done in a fresh context: yes
Web access: yes (OpenAlex answered; the hosts of one repository copy and of the PubMed Central figure images were blocked)

## 1. Sources

No source was found misattributed, unsupported or nonexistent. Record lookup (verify_citations.py): 10 of 10 match (C-005's title carries markup in the registry record and was compared by hand).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Ouisse 1998 | metadata | could not open | — | stays unverified; A-04 stays Cannot Evaluate |
| C-009 | Luryi 1988 | metadata | could not open (record only) | — | stays unverified; checklist and series-model mention only |
| C-010 | Goodall 1985 | metadata | could not open (record only) | — | stays unverified; checklist only |

Valid: C-001, C-002, C-004, C-005, C-006, C-007, C-008 (7 sources). Quotations of C-001, C-002, C-004 and C-008 were matched mechanically against the copies the review read; C-005, C-006 and C-007 against the OpenAlex abstracts, fetched again. C-002 had its quotation and description corrected (section 6). The repository copy of ref. 27 was tried again and its host was blocked. The statements about ref. 16 (0.2 to 2 meV, 0.46 and 0.40 meV per 1e15 m^-2, 23 meV at 60 V, 75 and 380 nm oxides, its citation of the 2004 study) and about ref. 23 (no silicon spin gap) were checked in the texts.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, D-04, I-1 | R = 1.33, 1.98, 3.70 for C_Q1 = 5.1, 10.2, 15 nF | same | review's fit.py rerun; 1 - 1/R proportional to C_Q1: 0.247, 0.495, 0.730 | yes |
| D-04 | step 4.87e-5, 4.55e-5; bare 4.92e-5 pF^-1; 1%, 7% | same | (1 - 1/1.98)/10170, (1 - 1/1.86)/10170, 0.5/10170 | yes |
| D-03 | 1 pF in C_G changes C_Q by 66% | 66% | (10170/124)^2 = 6.7e3 pF/pF | yes |
| C-04, I-2 | linear background R 3.7 (100 V), above 7 (60 V) | 3.73, 19.8 | rerun; 60 V midpoint sits at the window edge | wording changed |
| C-04, I-2 | cubic agrees with quadratic | 1.96, 1.76 | rerun; circular on model curves | no longer used as evidence |
| Topic 1 | 60 V window trimming R = 1.46-1.90 | 1.56-1.90 | rerun of fit.py | no, corrected |
| Topic 1 | centroid capacitance 128.7 pF at 100 V | 128.1 pF | 138.1 x 20/(20 + 4.67/3) | no, corrected (128.7 is the 60 V centroid) |
| E-02 | 36.7, 43.4 meV above E_F | same | sp.py rerun | yes |
| E-04 | 12.3 meV/V; 21.0, 34.6 meV | same | 1.57e-3/1.602e-19/7.94e17; x 1.7, x 2.8 | yes |
| E-04 | transport law gives 22, 37 meV | same | 0.46 x (48, 81)e15 m^-2 | yes |
| E-05 | rms 0.05 meV, 5 to 56 V | 0.047 | c4.py rerun | yes |
| B-03, B-04, D-01 | 8.53, 1.62 meV; 0.314 V; 10.17 nF | same | direct arithmetic | yes |
| C-01 | onsets +1.5 (Fig. 2), -1.45 V (Fig. 3a) | same | read again from the page images | yes |
| Topic 4 | exchange term 1.5, kinetic 1.3 eV nm^2 | 1.47, 1.26 | (1.44/7.8) sqrt(2/(0.01 pi)); 1/7.94e17 | yes |

## 3. Quotations

All 39 claim texts were matched against the paper's text: 36 exact, 3 (C-01, D-05, E-06) as words only because of symbols and line breaks, none missing. The three differ only in extraction of symbols and reference numbers.

## 4. Consistency

claims.json is built from the registry and the blocks; the validator compares it with the synthesis table. No mismatch was found before the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 | The text and caption say the lower plateau was fixed at theory | yes: the paper presents the ratio as fitted freely and both steps as results | none (Major kept) | — |
| D-04 | The claim is called model-based; C_Q1 is justified by 14 T data; the model dependence is stated on p. 5 | partly | answered with evidence (logistic identity; the paper does not say R depends on C_Q1; background not shown); confidence High to Medium | — |
| C-04 | The paper states the SP calculation supports the quadratic form | yes: the curve is not shown and the figure cannot exclude a linear form | answered with evidence (Major kept) | — |
| F-03 | "Consistent with" is weak and the next sentence states the limitation | partly | answered in the block (Major kept, as the headline rule requires for a narrowed claim); confidence High to Medium | — |
| F-06 | The claim is of potential, without repeated high-field runs, and the paper says zero-field data alone are not unique | no | verdict raised to Supported, severity removed; blocked-by D-04 removed (the splitting does not use R) | Abstract, last sentence ("potential ... without the need for repeated high-field measurements"); p. 4 ("Guided by magnetocapacitance"); p. 5 ("limiting unique identification"). The conclusion survives because zero-field features give the splitting once assigned |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-06 judged against a stand-alone probe the paper does not claim | Supported; main problem I-3 moved to a minor point | group_F, 05_methods, 06_synthesis | F-06 | yes: Partially Supported, Major, to Supported |
| 2 | The refit used the paper's plotted model curves (symbols hide the data), yet cubic agreement and no-sigmoid residuals were offered as tests | Stated plainly; circular tests dropped; C-05 now rests on Fig. 4b | group_C, group_D, 05_methods, 06_synthesis | C-04, C-05, D-04 | no |
| 3 | Degeneracy argued only numerically | Algebraic identity added | group_D, 05_methods, 06_synthesis | D-03, D-04 | no |
| 4 | Synthesis said the positions at 60 and 100 V match 14 T features; the 14 T map stops at 80 V | Limited to 60 V | 06_synthesis | D-06, E-01 | no |
| 5 | Ref. 33's 21 meV described as partly optical; it is from conduction data | Description and quotation corrected | group_E, ref_33, citations.json, 06_synthesis | E-06 | no |
| 6 | Two numbers in methods Topic 1 (1.46; 128.7 pF) | 1.56; 128.1 pF | 05_methods | none | no |
| 7 | B-07 said ref. 27 could not be opened, though its abstract was read | Reworded | group_B | B-07 | no |
| 8 | D-04 and F-03 confidence High on a judgement experts may weigh differently | Medium | group_D, group_F, 06_synthesis | D-04, F-03 | confidence only |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: ref. 15 (C-003), A-04 and part of the paper's comparison in E-06; Luryi (C-009), the series-model mention in methods Topic 1 and checklist item P-22; Goodall et al. (C-010), checklist item P-25. No verdict of Contradicted and no Critical severity rests on them.
