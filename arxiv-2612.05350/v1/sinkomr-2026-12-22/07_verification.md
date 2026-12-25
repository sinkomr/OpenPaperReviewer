# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Hovhannisyan et al., arXiv:2508.21696 | full text | error (one attached statement) | unsupported | patched G-02 and the reading note; 75 GHz statement stands |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009 (8 sources). Record lookup: 9 of 9 match. All nine stored quotations were found in the opened texts (the texts saved in this run; no source was re-fetched).

C-003 was cited correctly but incompletely: the same source says that films thinner than 4.4 ξ can dissipate through perpendicular vortices tuned by a parallel field. This bears on C-04 and is now stated.

## 2. Numbers

Figure values were re-read on enlarged crops of the 300 dpi pages.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03, Fig. 2d, 5 K, 9 T | 103 Ω, 31 % of 330 | about 104 Ω, 32 % | read from figure | yes |
| A-03, Fig. 2b, 9 T at 165 Ω | 6.7-7.8 K | about 6.7 K | pixel read | no, corrected |
| A-03 alternatives, 9 T, 6.5-7 K | 165-177 Ω | 157-178 Ω | read from figure | no, corrected |
| D-05, Fig. 3f | 42/110 = 38 %, phase 22° | same | read from figure | yes |
| E-05, Fig. 2d, 4 K, 9 T | about 75 Ω | about 75 Ω | read from figure | yes |
| F-01, 34.6 GHz | 0.65 µV; noise ±0.3 µV | 13.5/20 = 0.68; -0.25 to +0.33 | Fig. 5a, divide by 20; step in 5b 0.65 | yes |
| F-06 | 3-10 µW | 3.2-10 µW | 0.316 mW / 31.6 to 100 | yes |
| E-02, Figs. 4b, 4c signs | opposite | opposite | colour scale against curves | yes |
| A-04 | ξ 7.8 nm, d 17 nm | 7.8, 17.3 | stated formulae | yes |
| C-04 | ξ 5-8 nm | 5.4-7.8 | ξ(0) = 7.8 × √(1 − 5/9.7); basis of the lower value was not shown, now added | yes |
| B-04 | I 0.14, 0.16 mA | 0.14, 0.16 | √2 R2ω/(B Rω γ) | yes |
| E-06 | 2.3, 1.6, 0.86 pW | 2.29, 1.59, 0.86 | 4 Pmax R Rs/(Rs+R)² | yes |
| F-07 | 0.03, 0.02, 0.005, 0.0015 V/W | 0.029, 0.021, 0.005, 0.0017 | slopes of Fig. 5d | yes |

## 3. Quotations

All 38 claim texts were matched with the paper's plain text: 35 exact, 1 as words only (G-03, split by a page break), 2 not found (C-04, D-04: line-break hyphenation). The three were compared by hand and are verbatim.

## 4. Consistency

No disagreement found before this phase between blocks, synthesis table and `claims.json` in the Major and Contradicted rows. `claims.json` was rebuilt from the blocks after the changes; the Appendix A rows for F-02, F-04 and G-04 were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | Field-odd, transition-bound signal; the narrow spikes of Fig. 3c are unlike a simple thermal voltage | partly | answered in the block: I·(P×B) does not predict the spikes either; Major kept | — |
| C-01 | The text says only "consistent with" and "phenomenological" | yes (C-02 judges the hedged form) | none; the abstract says "reveals" | — |
| C-03 | The diagram is labelled phenomenological; peak and zero lines are data | yes | none; markers, including BKT at 0 T, still have no criteria | — |
| C-04 | Fig. 2a is a proposed mechanism; thin films can dissipate in parallel field through perpendicular vortices | partly | block and synthesis now state the second point; Major kept, since Fig. 2g plots BKT points and the abstract states the vortex regime without the hedge | — |
| F-01 | Fig. 5b switching shows the source causes the step at 34.6 GHz | yes (F-03) | none; switching does not tie it to superconductivity | — |
| F-02 | The cutoff remark is a hedged aside; only 34.6 GHz is claimed | no | severity lowered, Major to Minor | Abstract and §3 claim only the measured "up to 34.6 GHz", so no conclusion rests on the extrapolated cutoff |
| F-04 | The paper's detection conclusions use 0.3 mW, not −20 dBm | no | severity lowered, Major to Minor (verdict kept) | §2.4: "The lowest detection power is 0.3 mW" and the µW estimate built on it; these stand or fall without the −20 dBm sentence (F-06 judged separately) |
| F-06 | The paper says the power at the sample is lower and gives a 15-20 dB estimate | yes | none; Figure S8 not supplied, headline claim in abstract | — |
| G-02 | "Extends" is relative to the cited approaches; the 75 GHz work is a preprint with a different mechanism | partly | reworded; Major kept, since the 34.6 GHz signal is also not shown to be nonreciprocal (F-01) | — |
| G-03 | "Platform" is a prospect, and §3 says further advances are needed | yes | none; "broadband, ultralow-power" must still be narrowed (F-01, F-06) | — |
| G-04 | A prospect, with the needed advances stated | no | severity lowered, Major to Minor | §3, outlook: coupling, matching, architecture, power and efficiency "will be essential for practical applications"; no result depends on harvesting |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Temperature range read from Fig. 2b and resistance range from Fig. 2d | 6.7 K; 157-178 Ω; note on the choice of R_N | group_A | A-03 | no |
| 2 | Parallel-field vortex argument omitted the source's own qualification | added; lower ξ explained | group_C, ref_ext3, synthesis I-2, citations | C-04 | no |
| 3 | 75 GHz polarity attributed to diode nonreciprocity | reworded; status corrected | group_G, ref_ext2, citations, synthesis App. B | G-02 | no |
| 4 | Fig. 3c spikes not weighed for B-02 | added | group_B | B-02 | no |
| 5 | F-04 lacked the expected-signal check | added 0.3 µV estimate and Fig. 5a noise band | group_F | F-04 | no |
| 6 | Severity of F-02, F-04, G-04 | Major to Minor | group_F, group_G, synthesis §3, §4, App. A, claims | F-02, F-04, G-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the misdescribed statement.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among those the review relies on.
