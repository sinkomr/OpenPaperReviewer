# Verification log

Done in a fresh context: yes
Web access: yes (record lookups on Crossref and arXiv; sources read from copies downloaded earlier in this run)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Yang et al., IEEE TASC 2018 | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-006 | Miki et al., APEX 2009 | metadata | could not open | — | stays unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004 (4 sources). All six records match the Crossref or arXiv record. The quotations for C-001 to C-004 were found in the source PDFs. One value the review read from C-001's Fig. 4(c) was wrong (section 6, correction 1); the source itself is correctly cited.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06, I-1: rfSET t_min in [C-001] | about 3 ns at -100 dBm | about 2 ns at -100 dBm; about 3 ns at -102 dBm | read from arXiv v4 Fig. 4(c), 195 px per decade | no, corrected |
| D-02: resonance with 122 nH | 855 MHz | 855 MHz | 1/(2π√(122 nH × 284 fF)) | yes |
| D-02: inductance for 334 MHz | about 800 nH | 799 nH | 1/((2π × 334 MHz)² × 284 fF) | yes |
| D-02: extra capacitance | about 1.4 pF | 1.58 pF | 1.86 pF − 0.284 pF | no, corrected to 1.6 pF |
| D-02: β | 0.79, 0.12 | 0.79, 0.12 | Z0 R C_C²/(L(C+C_C)), R = 20 kΩ | yes |
| D-05: film voltage limit | 55 µV | 55 µV | 33 nA × 2π × 334 MHz × 800 nH | yes |
| D-04, D-05 | 0.091; 1200; 359 | 0.091; 1210; 359 | 3.33/36.7; 10/0.0909²; 10/0.167² | yes |
| C-11 | 1000-3000 times | 1060-3190 | 637 µs / 0.6 µs and / 0.2 µs | yes |
| C-03 | 6.8, 13, 32 | 6.8, 13, 32 | 2.6/0.38; 2.6/0.2; 9.0/0.28 | yes |
| C-05 | about 100, 180 | 98, 184 | 59/0.6; 105/0.57 | yes |
| C-04, I-1: off-state IQ points | (2.34, 2.48) and (3.35, 1.11) V, 1.7 V apart | same within 0.01 V; 1.70 V | re-read from Fig. 3(c,d) insets | yes |
| C-09 | 3.9×, 6.9× | 3.8×, about 7× | re-read from insets | yes |
| E-01 | about 2 nA | 2.1 nA | 4.4 nA/mV × 0.467 mV | yes |
| B-08 | 5.4, 7.6 mV | 5.4, 7.6 mV | 27 nA and 38 nA × 200 kΩ | yes |
| E-04 | node RC about 28 ns | 28 ns (100 kΩ alone); 12 ns with 75 kΩ in parallel | R × 278 fF | partly; range now given |

## 3. Quotations

All 44 claim texts were matched against the paper's text by `build_claims.py`: 39 exactly and 2 as words only (A-06, D-08; formulae). Three were not found by the match (A-02, C-01, E-05) and were confirmed by hand: each is verbatim, split by a column or page break in the text extraction.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks, and the synthesis table updated to match. C-11 was flagged as a headline claim although it is not in the Phase 0 headline list; flag removed. C-03 referred to a claim C-12 that does not exist; now C-11. D-09's basis pointed to p. 2; the claim is in Sec. V, p. 5.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 (Major) | the small-signal points are defined and drawn across the step, which is where a threshold detector is operated; the comparator is also read at its best point | no | verdict raised to Supported; severity removed | Sec. IV (definition of the SS points), Fig. 3(b) and caption, Sec. I (operation close to a transition). The claim is the measured enhancement at those points; other offsets are a further characterisation, kept as a note |
| E-01 (Major) | proof of concept with mimicked events; dynamics stated as unexplored; Fig. 3(b) recovers near 32 nA | partly | verdict raised to Supported; severity removed | Sec. IV ("mimick" the charge states), Sec. VI (proof-of-concept; switching and recovery remain to be explored). The claim asserts an enhanced response, which Fig. 3 shows, not speed or reset |
| C-11 (Major) | the ratios are measured SNR ratios at one t_int; no absolute time is claimed in the abstract | partly | severity lowered to Minor; headline flag removed | Abstract (ratios only), Sec. IV (637 µs for both modes), Sec. VI (times not resolved). Every ratio conclusion stands; absolute times need a caveat |
| D-06 (Major) | Eq. 5 gives more input power at fixed node voltage whatever the film limit | no | verdict raised to Supported; severity removed | Sec. V, Eq. 5. The film limit caps the node voltage, not the advantage at that cap; it stays charged to D-05 |
| C-06 (Major) | "conventional" means the same sensor in normal mode, a controlled comparison | yes, in I-1 | none | — |
| D-02 (Major) | 122 nH applies to a future zero-field device with a separate bias line (App. A) | no | answered in the block and synthesis; kept | — (Sec. V does not say this and claims the experimental values of this circuit) |
| D-05 (Major) | P_r is fixed to avoid overdriving; a zero-field design has far larger I_C | partly | answered in the block; kept | — (the margin below I_C is not modelled) |
| E-06 (Major) | "a route towards" is forward-looking, and the circuit can be redesigned (Sec. III, V) | yes | none | — |
| E-08 (Major) | the limits are of an idealised circuit model | yes, in D-02 and D-05 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | rfSET t_min of [C-001] misread (3 ns at -100 dBm) | about 2 ns at -100 dBm | group_C, 06 | C-06, E-06 | no |
| 2 | extra capacitance 1.4 pF | 1.6 pF | group_D | D-02 | no |
| 3 | defence pass (section 5) | verdicts and severities as listed; former Major issues I-2 and I-3 moved to Section 4 of the synthesis | 02, group_C, group_D, group_E, 05, 06, claims.json | C-05, C-11, D-06, E-01 | C-05, D-06, E-01 to Supported; C-11 severity only |
| 4 | node RC given as one value | 12-28 ns | group_E, 06 | E-04 | no |
| 5 | C-12 reference, D-09 basis | fixed | group_C, group_D | C-03, D-09 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 and C-006 (refs. [30], [31]); only the description of what the paper cites them for (E-05). E-05's verdict rests on the paper's own text.
