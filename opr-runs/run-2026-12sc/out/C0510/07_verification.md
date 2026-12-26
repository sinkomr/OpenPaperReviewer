# Verification log

Done in a fresh context: yes
Web access: yes

Phase 7 was done by a separate agent that had the phase files, the paper and the downloaded sources, not the reasoning behind the review. Same model as recorded in `run.json`; effort taken as recorded there, from the launching agent (the tool showed this agent only a numeric setting, 1.5).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Göppl et al. | abstract (and body passages) | error | unsupported: the review said kinetic effects become negligible in wide lines; the source gives about 1% for one 10 µm Al line and says the kinetic part can be significant in superconductors | patched in E-01, D-01, I-1 and Methods Topic 2; verdicts stand |
| C-006 | Endo et al. | abstract (and filter-design passage) | error | misattributed: preprint title given with the journal reference | reference now states both titles; statement supported |
| C-010 | Suzuki et al. 2012 (paper's [7]) | metadata | could not open | — | stays unverified; D-09 Cannot Evaluate |
| C-011 | Suzuki thesis (paper's [9]) | none | could not open | — | stays unverified; D-09 Cannot Evaluate |
| C-012 | Nomura and Kobayashi (paper's [12]) | none | could not open | — | stays unverified; B-01 rests on recomputation |
| C-013 | Recalled interdigital-capacitor formula | none | could not open | — | stays unverified; B-03 confidence lowered to Low |

Valid: C-002, C-003, C-004, C-005, C-007, C-008, C-009 (7 sources).

How checked: `verify_citations.py` gave 7 matches, 3 year mismatches and 3 entries without identifier. The mismatches (C-004, C-005, C-006) are preprint year against journal year; the journal records were confirmed on Crossref. Quotations of C-001, C-002, C-004, C-005 and C-006 were matched in the downloaded texts; C-003, C-007, C-008 and C-009 against the OpenAlex abstracts. All sources behind the two Major findings (C-001, C-002, C-005, C-006) were opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, E-01 | narrow-line kinetic share at least 35% | 34.7% | Ls/w = 1/2 = 0.5 pH/µm; 0.5/1.44 | yes |
| I-1, E-01 | 0.003 pH/µm, below 1% | 0.00275 pH/µm, 0.19% of 1.44 | 0.11/40 (width assumed) | yes |
| E-01, Topic 2 | dln f0/dln Ls "up to about −0.18"; "up to about 3 GHz, upper bound" | −0.17; 2.6 GHz; not a bound | −0.5 × 0.35; 0.17 × 0.1 × 150 GHz; 35% is a minimum share, not a maximum | value yes, "upper bound" no: corrected |
| I-2, D-06 context | S31/S21 cross near 245 GHz at about −35 dB (±3) | about 246 GHz, −32 dB (±2) | pixel reading of the Fig. 6b crop | no: corrected; still below −30 dB |
| E-02 | edges coincide to about 0.1 GHz down to −35 dB | 0.02 to 0.1 GHz | pixel reading of Fig. 8 at −10, −20, −30, −35 dB | yes |
| E-06 | 10 to 40 dB above simulation above 9 GHz | median about 17 dB, maximum about 48 dB near 15 GHz, below simulation in places | pixel reading of Fig. 8 | no: corrected |
| B-01 | ripple ≤ 0.23 dB; BW 45.05/39.75/39.70 GHz; centres 0.6 to 1.6 GHz low | ripple ≤ 0.23 dB; BW 45.03/39.77/39.70; centres 148.4/219.2/269.2, 0.8 to 1.6 GHz low | ABCD cascade of Table I, 90 Ω, width at −0.2 dB level | yes, except 0.6: corrected to 0.8 |
| B-02 | Table II reproduces | all eight entries | L/l = Z0√εeff/c, C/l = √εeff/(Z0 c) | yes |
| D-01 | totals 1168.8, 993.4, 807.7 µm | the same | 8 lr plus the nine capacitor sections of Table IV | yes |
| D-05, D-08 | λg/4 = 68 µm; 3.9 λg | 68.1 µm; 2.4/0.617 = 3.89 | c/(4 f √εeff); εeff 9.9 and 10.5 | yes |

## 3. Quotations

All 34 claim texts were matched against the paper's text by `build_claims.py`: 33 exact. E-04 was not found because Table IV splits the sentence in the extraction; checked by hand, it is verbatim (Sec. IV-A). The quotations in the E-01, A-04, D-06 and D-07 blocks agree with the paper.

## 4. Consistency

No claim differed in verdict, severity or confidence between its block, the synthesis table and `claims.json` (rebuilt from the blocks).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| I-1 (E-01) | Sec. IV-A says openly that the test filter was a Nb, 50 Ω original; scaling tests the quasi-lumped CPW design method and its EM modelling, and kinetic inductance enters that model as a sheet parameter | yes: the block and I-1 keep the narrower statement that the geometry-level modelling is borne out | none: Major on re-rating, since the abstract says the measurement demonstrates the validity of "our proposed filter design" without the difference; the headline claim survives only narrowed | — |
| I-2 (A-04, D-07) | Sec. III-B states that ideal junctions were used; the claim is a design, not a device; air bridges are a routine extra step (C-006 says Al bridges are readily made on NbTiN) | partly: the ideal-junction statement is credited; the routine-bridge reply concedes a second process, which the single-layer argument of Sec. I does not include | none: Major on re-rating, since Sec. V drops the ideal-junction qualifier and ground ties are nowhere mentioned; both claims survive narrowed. Confidence stays Medium, as experts might weigh this differently | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-001 cited for a width dependence it does not state | statements rewritten; source marked corrected | group_E, group_D, 05_methods, 06_synthesis, citations.json | E-01, D-01 | no |
| 2 | Frequency shift for a 10% Ls error called an upper bound | called a rough estimate, with the reason | 05_methods, 06_synthesis, group_E | E-01 | no |
| 3 | Fig. 6b crossing read as −35 dB | −32 dB, small margin noted | group_D, 00_extraction | D-06 | no |
| 4 | Stopband excess given as 10 to 40 dB | up to nearly 50 dB | group_E, 06_synthesis, 00_extraction | E-06 | no |
| 5 | Lowest centre offset given as 0.6 GHz | 0.8 GHz | group_B | B-01 | no |
| 6 | B-03 confidence Medium although its check rests on recall | Low, as the rubric defines it | group_B, 06_synthesis, claims.json | B-03 | no (confidence only) |
| 7 | C-006 title and journal reference mixed | both versions stated | citations.json, 06_synthesis | A-04, D-07 | no |
| 8 | Manifold design said to "normally end" with junction EM, more than the abstract says | reworded to what the abstract states | group_D | D-06 | no |
| 9 | Garbled entry in limits list and an unbalanced bracket in the sources table | reworded | 06_synthesis | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in the sense that was wrong.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-010 and C-011 (the two comparison sizes in Table V; D-09 is Cannot Evaluate); C-012 (the paper's circuit transformation; B-01 rests on recomputation instead); C-013 (the rough check of the 21 and 9 fF capacitances in B-03, confidence Low). No Major finding rests on an unverified source.
