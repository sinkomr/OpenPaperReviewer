# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error. `verify_citations.py` matched all 17 records. Could not open (record confirmed only; no finding rests on any of them):

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Behnia and Aubin 2016 | metadata | could not open | none | stays unverified |
| C-012 | Blatter et al. 1994 | metadata | could not open | none | stays unverified |
| C-013 | Wang, Li, Ong 2006 | metadata | could not open | none | stays unverified |
| C-014 | Daou et al. 2010 | metadata | could not open | none | stays unverified |
| C-015 | Shiomi et al. 2017 | metadata | could not open | none | stays unverified |
| C-016 | Author Correction to ref. 41 | metadata | could not open | none | stays unverified |
| C-017 | Published version of the paper | metadata | could not open | none | stays unverified; publisher not retried |

Valid: C-001 to C-010 (10 sources). The quotations of C-002 to C-010 were matched mechanically against the downloaded arXiv texts; C-001 was reopened in PubMed Central. The statements resting on C-002 (no sign change under gradient reversal, both accumulation components required), C-005 (SiO2 spacer control, sign below Tc) and C-008 (enhancement near Tc) were read in the source text.

## 2. Numbers

Values from Fig. 4 were re-read on the embedded figure image (1491 × 760, shown at twice that size), from dot positions against the axis ticks.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-07, I-3: 6 T 2.5 K (LAFO, SiO2) | +0.28, +0.14 µV | +0.275, +0.138 | (545−340)/747; (925−886)/282 | yes |
| B-07: 6 T 3 K; 6 T 5.5 K; 4 T 3.5 K | +0.31/+0.13; −0.05/−0.05; +0.11/+0.13 | +0.31/+0.12; −0.05/−0.05; +0.11/+0.13 | same scales | yes, within 0.02 |
| B-07: 8 T 2 K; 8 T 5 K | +0.55/+0.14; −0.06/−0.14 | +0.54/+0.14; −0.06/−0.14 | (546−140)/747; (965−926)/282 | yes |
| B-07: 10 T 4 K; 12 T 3 K; 12 T 3.5 K | −0.06/−0.85; −0.04/−1.40; −0.07/−0.93 | −0.06/−0.85; −0.04/−1.40; −0.07/−0.94 | same scales | yes |
| B-05: 6 T 4.5 K | +0.47, −1.14 µV | +0.47, −1.14 | (545−196)/747; (1248−925)/282 | yes |
| B-03: 80 % of R_N, LAFO | ≈3.8 Ω near 11 T | 3.84 Ω | 0.8 × 4.8 | yes |
| B-09: R at 4.75 K, 6 T, SiO2 | ≈17 Ω (≈50 %) | ≈14 Ω (≈43 %) | (1341−1164)/416 × 33 | no; corrected |
| B-02: ratio of peak field to saturation field | about 50 | 53 | 8 / 0.15 | yes |
| C-02: parallel-field entry field | of order 1–2 T | about 2.3 T | (2Φ0 γ/π(γd)²) ln(γd/1.07ξ), γ = 3, d = 19 nm, ξ = 8 nm | roughly; reworded to about 2 T |
| A-07: layers in 15 and 19 nm | about 23–30 | 24–30 | d / 0.63 nm | yes |
| A-08: self-heating of LAFO at 2.5 K | about 2 K | about 2 K | heated R at 11 T matches unheated R near 4.5 K (plot reading) | yes, rough |

Fig. 2C, 2F and 3A, B were viewed again for B-03, B-08 and B-09; the readings behind them stand.

## 3. Quotations

All 44 claim texts were matched mechanically against the raw text: 37 exact, 4 as words only (B-06, C-04, D-03, E-08), 3 not found (D-05, E-01, E-09). D-05, E-01, E-09 and the four word-only matches were compared by eye with the layout text and agree; the differences are line breaks, hyphenation, superscripts and page numbers. The short quotations used in Critical and Major findings ("exclusively in the vortex liquid", "across the entire temperature range", "efficient carriers") are in the paper at the places given.

## 4. Consistency

`claims.json` was built from the registry and the blocks. `build_claims.py` reported no problems. After the changes below, the synthesis appendix was updated for E-06, the only change of severity.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Critical) | Field-odd lobes of opposite sign, tied to the resistive transition, far above the LAFO switching field; reproduced (Note 5) and reversed with the gradient (Note 7) | yes, I-1 and limits | none. A response odd in ∇T is also the Nernst response, and replication of an unmatched comparison keeps its confounds. The supplement was not read, so confidence stays Medium | — |
| D-02 (Critical) | The sentence says only "suggests" and "consistent with" | partly | answered in the block. A possibility that the data do not favour over alternatives is not a narrower established form (rubric: plausibility goes in confidence), and p. 7 goes on to "conclude" that spin-driven flow dominates | — |
| C-05 (Critical) | The net sign is reversed, so the spin-driven part must exceed the thermal one | yes, I-1 | none. This assumes the thermal part in the LAFO device has the SiO2 sign and the same wiring, neither shown | — |
| C-06 (Critical) | Vortex-mediated injection needs mobile vortices; p. 3 says only that the signals appear in the liquid state | partly | answered in the block; Blocked by E-01 added. "The signal is confined to the liquid state" says nothing about injection, so no narrower form of the claim about injection is supported. Were E-01 established, this finding would be Major at most | — |
| E-07 (Critical) | The abstract's conclusion follows if E-01 holds; theory (refs. 19, 22) supports efficient vortex transport | yes, E-07 and E-04 | none. Theory does not show that this measurement established it | — |
| A-08 (Major) | A sign comparison does not need matched devices, and several devices agree (Note 5) | yes, I-4 | none; Note 5 not available | — |
| B-05 (Major) | The claim concerns only the pronounced peak, and the two main lobes are plainly opposite | yes, block says so | none. The narrower form stands; the reference sign as "conventional" is not shown and replication is not in the main text | — |
| B-06 (Major) | Supplementary Note 5 shows the other devices | yes | none; verdict stays Cannot Evaluate | — |
| B-07 (Major) | "Opposite polarity" means the dominant lobes | yes, B-07 | none. p. 7 says "over the entire temperature range" | — |
| D-01 (Major) | Ref. 21 reads a published experiment as showing opposite signs | no | answered with evidence in the block and I-5: that is a reading of data, not a prediction | — |
| D-03 (Major) | p. 8 itself states that ref. 21 predicts (∇T)² and leaves it open | partly | answered in the block and I-5: the stated limitation is ignored by the abstract and the summary (p. 9), so the Minor rule for stated limitations does not apply | — |
| D-04 (Major) | The control is in Note 7 | yes | none | — |
| D-06 (Major) | p. 8: thick flakes suppress the inverse spin Hall signal | yes, I-6 | none; not quantified below Tc | — |
| E-02 (Major) | Ref. 46 uses a metal magnet and calls the reversal apparent, so it is not direct evidence | yes, I-7 | none. The statement still needs that work discussed and the difference stated | — |
| E-06 (Major) | The sentence draws an implication of theory; no transport length is claimed as measured | no | severity lowered to Minor | p. 2 attributes long-distance vortex transport to theory (19), and p. 9 puts it as a prospect ("opens a new route toward long-range spin transport"); the abstract's conclusions stand without the p. 8 sentence |
| E-08 (Major) | The approach also includes the temperature mapping and gradient reversal | yes, D-04, D-06 | none. Neither separates spin-driven from thermal flow as described | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | R at 4.75 K, 6 T misread as 17 Ω (50 %) | 14 Ω (43 %); synthesis says about 45–55 % | group_B, synthesis | B-09 | no |
| 2 | Entry-field estimate given as 1–2 T | about 2 T | group_C | C-02 | no |
| 3 | C-06 did not list its dependence on E-01 as blocking | Blocked by E-01; reply answered | group_C | C-06 | no |
| 4 | D-01 omitted ref. 21's reading of an experiment with opposite signs | added; "none compares" reworded to "none predicts" | group_D, synthesis | D-01 | no |
| 5 | D-02, D-03 did not answer the hedge and the stated limitation | answered | group_D, synthesis | D-02, D-03 | no |
| 6 | E-06 rated Major | Minor; finding moved from main problems to minor points; I-9 renumbered I-8 | group_E, synthesis | E-06 | no (severity only) |
| 7 | B-04 missing from the minor points | added | synthesis | B-04 | no |
| 8 | D-09 summary wording | reworded | group_D | D-09 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (standard practice for Nernst measurements, stated as the reviewer's judgement), C-012 and C-013 (textbook background for C-01 and C-04), C-014 (the cuprate half of D-07), C-015 (the low-field oscillation reference behind C-03), C-016 (that ref. 41 has a correction, content unread), C-017 (existence of the published version). No Critical severity or Contradicted verdict rests on any of them.
