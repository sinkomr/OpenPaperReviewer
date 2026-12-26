# Verification log

Done in a fresh context: yes
Web access: yes (record lookups; source texts were the arXiv copies already downloaded for this review)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Alegria et al., arXiv:2005.00584 | full_text | valid after a fix | none (the reference text had no year, so the record check reported a mismatch) | year 2020 of the arXiv record added to the reference; synthesis appendix changed from 2021 to 2020 |
| C-013 | Arutyunov et al. 2008 | full_text (in part) | could not confirm | none | stays unverified; A-03 already says no passage was found |
| C-014 | Garg 1995 | metadata | could not open | none | entry added; unverified |
| C-015 | Forbes et al. 2003 | metadata | could not open | none | entry added; unverified |
| C-016 | Forbes and Deane 2007 | metadata | not opened | none | entry added; unverified |
| C-017 | Correction to C-016 | metadata | not opened | none | entry added; unverified |

Valid: C-001 to C-007 and C-009 to C-012 (11 sources), plus C-008 after the fix. All 17 records match their lookups. The quotations of C-001 to C-012 were found in the source texts (some only in the extraction without layout, because of two-column line breaks). Statements resting on C-001, C-002, C-003 and C-008 (two-term rate model, femtoampere rates, polarity asymmetry of simulated emission, sub-picoampere onset, phonons over micrometres, emission across vacuum) were checked against passages of those texts.

The benchmark sources named inside the core checklist cards are not cited anywhere in the review's phase files, so they have no entry; the synthesis says they were not opened. The ad hoc checklist items name C-001 to C-004, which are verified.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-1 | χ² 47 (FN) against 84 (exp); V0 103-148 V | 41 against 80; 102-148 V | refit after dropping three Fig. 2b markers clipped at the axis top (extracted at 1850 Hz and off the 0.5 V grid) | no; corrected |
| C-02, I-1 | common V0 128 against common slope 97 | 120 against 89 | same data; per-curve rms: FN worse at 13.0 and 14.5 µA, better at 13.5 and 14.0 µA | no; corrected |
| C-01 | 196 and 150 against 84 | 179 and 125 against 80 | same | no; corrected |
| D-04, I-3 | B = 30, 46, 90 give b(13 V) 0.56, 0.81, 0.41; B = 90 χ² 94 | same at 30 and 46; B = 90 gives χ² 87 and b(13 V) 0.29; B = 55 gives χ² 84 and b 0.13-0.54 | the earlier fit had upper bounds on A and B that were reached | partly; corrected |
| D-04 | 0 V cannot take the gated A, B | χ² 302 against 68 with A, B held at the gated values | 10 points of Fig. 3a | yes |
| D-03 | b > 1 needs Ic near twice the zero-gate value | not so: an artefact of the bound B ≤ 200. With Ic ≤ 18 µA, b = 5/4 is clearly worse at 5-12 V (Δχ² ≥ 28) and nearly as good at 13 V (35 against 29) | single-curve fits with wide bounds | no; corrected |
| 05 table | b = 5/4 free fit χ² 659 | 306, Ic at a 40 µA cap | wide bounds | no; corrected |
| D-01 | zero-gate rms 0.5 decades | best b 1.0, b = 5/4 χ² 71 against 68, rms about 0.4 | wide bounds | updated |
| A-09 | plateau ratio about 16; ohmic 13% | 0.366/0.022 = 16.5 (6-9 µA), 15.8 (5-9 µA); 17/15 = 1.13 | geometric means | yes |
| A-08 | 1 electron/s = 1.6e-19 A, eight orders below 15 pA | 15e-12/1.6e-19 = 9e7 | | yes |
| C-03 | 1.7e-48 A, 1.6e-26 A | F = 0.643 and 1.214 V/nm; 5.65e-3 A × e^-104.8; 2.02e-2 A × e^-55.5 | | yes |
| C-04 | 3.6e-17 A at β = 15 | about 3.5e-17 A | 5.7e-3 × 9 × e^-34.9 | yes |
| C-05 | offset 0.1-0.8 V | shift (0.2 to 1.5)/0.9 = 0.2-1.7 V, halved | | yes |
| C-07 | 170 pm at 17 V | 0.24 nm × (17/20)² = 0.173 nm | | yes |
| A-07 | points to 1.9 kHz in Fig. 2a | the 1.85 kHz values are the axis limit | | no; corrected |

## 3. Quotations

All 42 claim texts were matched against the paper's text: by the claim script (36 exact, 1 as words only) and by a letters-only match page by page. The five the script did not find, and B-03, contain symbols or cross a column or page; all were found in the text. Five locations had the wrong page and were corrected (A-07, A-08, A-09, C-04, F-03). Quotations from the paper inside the blocks were not all matched separately.

## 4. Consistency

No claim differed in verdict, severity or confidence between its block, the synthesis table and `claims.json`. `claims.json` was rebuilt from the registry and the blocks after the corrections.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | The gap leaves no solid path; emission is argued against separately | yes | none; severity fixed by the headline rule | — |
| A-02 | The sentence concerns substrate-mediated channels, and App. B covers current through the chip | partly | answered with evidence: App. B admits possible chip current and relies on arguments judged under D-06 and A-09 | — |
| A-08 | A linear current cannot be field emission | yes, linearity says nothing below the wiring background | none | — |
| A-09 | Plateaus grow far faster than the current | yes | answered further: per-electron trigger probability may rise with energy | — |
| C-02 | With the paper's fixed trigger probability V0 is common to all currents, and then the exponential fits better | only in passing | answered with evidence: per-curve comparison is split; verdict kept | — |
| C-04 | Blunt bumps with β near 15 would be visible in SEM | yes, the claim concerns sharper spikes, which rest on C-02 | none | — |
| D-04 | Ic should stay near its zero-gate value, which pins B and b | no | answered in the D-04 block: the paper states no such constraint; verdict kept | — |
| D-06 | The sentence says "simple" lowering, and it holds for that | partly | answered with evidence: App. B uses it to exclude heating; severity kept | — |
| D-07 | Worded as "suggests" and "tentatively"; the model is called phenomenological | no | answered in the block: the stated caveats list other correlation mechanisms, not the parameter sharing or additive channels; severity kept | — |
| E-05 | Emission is too weak in any case, and gate heating may not reach the wire | yes, C-02 and C-04 do not hold and the membrane is continuous | none | — |
| F-01 | A field-driven effect is what remains after exclusion | yes | none; headline rule | — |
| F-02 | The estimate is many orders below what is needed | yes, it rests on an assumed β | none; headline rule | — |
| F-05 | The geometry is a real step | yes, stated as what stands | none; headline rule | — |

No verdict or severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Three clipped markers in Fig. 2b were fitted as data | dropped; refit, figure redrawn | 03 group C, 05, 06, figures | C-01, C-02, C-04 | no |
| 2 | Upper bounds on A and B limited several escape-rate fits | refit with wide bounds; wrong statement on Ic removed from D-03 | 03 group D, 05, 06 | D-01, D-03, D-04 | no |
| 3 | A-07 took the Fig. 2a axis limit as a data value | reworded | 03 group A | A-07 | no |
| 4 | Five wrong page numbers | corrected | 00, 02, 03 | A-07, A-08, A-09, C-04, F-03 | no |
| 5 | Replies from App. B and from the wording of the paper not addressed | added to the blocks and synthesis | 03 groups A, C, D, 06 | A-02, A-09, C-02, D-06, D-07 | no |
| 6 | D-07 block described references that were not opened | reworded | 03 group D | D-07 | no |
| 7 | Four cited sources had no entry; C-008 had no year | added | citations.json, 06 | C-03, C-04 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (A-03, judged with Low confidence); C-014 (the Kramers form the paper takes from Garg, used in the D-04 refits as printed in App. D); C-015 (the paper's β model, mentioned under C-04); C-016 and C-017 (constants of the Fowler-Nordheim estimate in C-03, taken as printed in App. B). No Critical finding and no Contradicted verdict exists, and no Major finding rests on an unverified source.
