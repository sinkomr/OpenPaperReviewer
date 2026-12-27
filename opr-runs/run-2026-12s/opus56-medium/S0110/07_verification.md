# Verification log

Done in a fresh context: yes. A separate agent did this phase with the phase files, the paper and the saved sources, and without the reasoning that produced the review.
Web access: yes, limited by a network policy that refused shicryogenics.com.

## 1. Sources

The record lookup matched 13 of 15 entries. C-007 did not match, because its reference gave no authors. C-015 has no identifier to look up.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Ali et al., helicity-selective Raman scattering from α-MoO3 (2021) | full_text | error | misattributed (authors missing) | patched in place; the modes at 817 and 992 cm-1 are in the source |
| C-010 | G. Hu et al., Nano Research (2025) | metadata | could not open | none | kept unverified; used for title and year only |
| C-011 | Carapella et al., Applied Physics Letters (2009) | metadata | could not open | none | kept unverified; used for title and year only |
| C-012 | Carapella et al., Physical Review B (2010) | metadata | could not open | none | kept unverified; used for year only |
| C-013 | Gurevich and Mints (1987) | metadata | could not open | none | kept unverified; F-05 rests on C-002 and C-003 |
| C-014 | Viña et al. (2003) | metadata | could not open | none | kept unverified; F-05 rests on C-002 and C-003 |
| C-015 | SHI RDK-101D product page | none | could not open | none | refused again (403); kept unverified; D-06 stays Minor, Low |

For C-010 to C-014 this phase confirmed the records only and did not try again to reach the texts.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-009 (8 sources). For those behind Critical and Major findings: C-001 Eq. 7 divides jc+ - |jc-| by their sum; C-002 and C-003 state the heating origin of hysteresis; C-006 Table 1 gives Tc from 7.95 K (5% N2) to 4.20 K (35%), and 5.80 K with resistance ratio 0.88 at 30%.

## 2. Numbers

Figure values were read again from the panel images.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, Fig. 1b, 4a | +12 and -12 mA | +12.0 and -12.0 mA | end of the zero-voltage segments | yes |
| B-02, B-03, Fig. 1c | ±17 mA (0 T), ±12 mA (0.5 T) | ±17, ±12 mA | same | yes |
| C-05, Fig. 4c | +11.5 and -12 mA | +11.55 and -11.96 mA | same; one step is about 0.5 mA | yes |
| C-01, Fig. 4b | ±4 mA, return near 3 mA | ±3.9 mA; 2.9 and 3.3 mA | same | yes |
| C-02, C-03 | eta 0.71; standard value 0 | 0.714; 0 | (12-2)/(12+2); (12-12)/(12+12) | yes |
| C-02 | eta 0.14 against 0.16 | 0.147 | (3.9-2.9)/(3.9+2.9) | yes |
| C-02 | 0.50 to 0.75 | 0.50 to 0.75 | (12-4)/16; (14-2)/16 | yes |
| C-05 | 0.84 | 0.84 | (11.5-1)/(11.5+1) | yes |
| C-04 | 7.4 and 2.7 ohm, factor 2.7 | 7.3 and 2.7 ohm, factor 2.7 | 0.146 V and 0.054 V over 20 mA | yes, within reading error |
| D-01 | 1.5 and 0.07 mW | 1.4 to 1.5 and 0.07 mW | 0.102 to 0.104 V x 14 mA; 13.5 mV x 5 mA | yes |
| D-01 | 830 K/W, 1.2 K | 833 K/W, 1.25 K | 2e-4/(0.01 x 2.4e-5); x 1.5 mW | yes |
| A-04 | ratios 1.149, 1.624, 1.903, 1.989; within 0.7% | 1.148, 1.623, 1.900, 1.987; within 0.8% | sin(theta) for 17.80, 20.47, 29.09, 34.19, 35.81 deg, from peak pixels | corrected to "within 1%" |
| B-02 | limit set by the step: not stated | about 8% at 4.5 K, 3% at 4 K | 2/(12+14); 1/(17+18) | added |

## 3. Quotations

All 36 claim texts and every quotation of eight characters or more in phases 1 to 6 were compared with the text mechanically. The program matched 33 claim texts. B-03, D-03 and D-04 break across a line at a hyphen and were confirmed by hand on pages 4, 1 and 11. One phrase in the D-02 block, "finite relaxation", was in quotation marks but is not verbatim; the marks were removed. The quotations of C-001, C-002 and C-008 were confirmed by hand in the source text or abstract. The F-04 sentence was located on p. 1 but runs on to p. 2, and the field-reversal statement cited in B-03 is on p. 2, not p. 1; both were corrected.

## 4. Consistency

No difference between the blocks, the synthesis table and `claims.json` before the repairs. After D-04 was changed, both were updated and `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | Page 8 already says the asymmetry is not direct evidence of unequal intrinsic critical currents | no | answered with evidence: the abstract and p. 4 still report a pronounced asymmetry, and the figures show none above the current step. Critical kept: no narrower form of a polarity difference survives | — |
| B-03 | The curves do evolve with field | yes, in the block | none; only the loop width changes | — |
| C-03, F-01 | Eq. 1 is openly defined with the return current | yes, in the C-03 block | none; an open definition does not make a loop width a direction test | — |
| C-05 | NbN is asymmetric in one sweep | yes, in the block | none | — |
| D-03 | The abstract itself names sweep history as a cause | yes, in the block | none; relaxation and boundary conditions have nothing left to explain | — |
| C-01, E-03 | Page 8 describes the extra vapour cooling | yes, I-2 | none; it is described, not measured | — |
| C-04 | "Same configuration" means the same instruments and four-probe method | yes, in the block | none; the change of resistance by 2.7 is still unexplained | — |
| D-01, F-03 | Heating is established physics and the loop shrinks | yes, I-2 | none; the lower switching current is not a cooling effect | — |
| D-04 | "Not solely" is a cautious wording | in part | severity raised from Minor to Major: it is a stated conclusion and does not stand as written for weak links | — |
| C-06, C-08 | The text speaks of positive and negative sweeps in the 14 T system | no | answered with evidence: only the forward sweep is shown and described | — |
| C-07, D-05 | Both temperatures are printed openly | yes, C-07 block | none; the conclusion ignores the difference, and the current ranges differ too | — |
| E-02 | Page 10 states the limits of the model | yes, I-4 | none; the conclusion on p. 11 drops them | — |
| A-04 | Raman also shows an oxide | yes, A-05 | none; a surface oxide does not identify the main phase | — |

Each severity was rated again on the rubric's tests. All others were kept; no verdict or severity was lowered.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 rated Minor although a stated conclusion must be narrowed | Major; moved from the minor points to I-2 | group_D, 06, claims.json | D-04 | no (severity only) |
| 2 | Absence of asymmetry was stated without the limit set by the current step; D-03 claimed 0.3 mA | limit stated (1-2 mA; 8% and 3% for Mo) | group_B, group_D, 05, 06 | B-02, D-03, D-04 | no |
| 3 | Current step of 1-2 mA was applied to NbN too | about 0.5 mA for NbN | 05, 06 | C-05 | no |
| 4 | The paper's disclaimer on p. 8 was not weighed | added | group_B, 06 | B-02 | no |
| 5 | The text's mention of both sweeps for NbN was not weighed | added | group_C, 06 | C-06 | no |
| 6 | Peak ratios "within 0.7%" | new ratios, within 1% | group_A, 05, 06 | A-04 | no |
| 7 | A-03 summary was unclear on which peaks are labelled MoO2 | four of the five sharp peaks | group_A, claims.json | A-03 | no |
| 8 | C-007 had no authors | authors added, status corrected | citations.json, 06 | A-05 | no |
| 9 | "finite relaxation" was marked as a quotation | marks removed | group_D | D-02 | no |
| 10 | Page numbers for F-04, refs [15] and [16], and the field-reversal statement in B-03 | p. 1-2 and p. 2 | 01, 02, group_B, group_F, claims.json | F-04, B-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error; C-007 is in use only in its corrected form.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010, C-011 and C-012 (titles and years in F-04); C-013 and C-014 (that refs [32] and [33] fit by title, F-05); C-015 (a lower cooling capacity, D-06). No Critical or Major finding and no Contradicted verdict rests on them.
