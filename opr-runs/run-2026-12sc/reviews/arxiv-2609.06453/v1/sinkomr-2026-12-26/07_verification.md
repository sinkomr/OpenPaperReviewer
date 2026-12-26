# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | [44] Samila et al., Solid State Nucl. Magn. Reson. 110, 101700 (2020) | abstract | could not open | none | kept unverified; only B-05 mentions it and no verdict rests on it |

Valid: C-001 to C-013 and C-015 to C-020 (19 sources). Record lookup: 20 of 20 records match.

- C-002 ([42]) had been read through a web-fetch summarizer. The Europe PMC full-text XML of PMC13376931 was opened here. Confirmed: short-range charge order in the inner layer below about 150 K; La(2) LF1 and HF1 NMR satellites symmetric, with smooth splitting, above about 133 K ("absence of significant EFG changes at the La(2) site above ~133 K"); La(2) NQR frequency and asymmetry parameters smooth across 150 K; La(2) satellite width rising gradually below about 150 K, attributed to short-range spin order; abrupt broadening and pronounced asymmetry of the La(2) satellites below about 133 K, attributed to spin order plus an EFG modulation. The La(2) lineshape statements concern high-field NMR satellites, and 133 K is that crystal's T_DW. Wording narrowed to say so (D-04, I-1).
- C-010 ([25]) had been read as an abstract and F-03 (Major) cites it. The full text was opened here (PubMed Central); it confirms the statement.

Quotations: each recorded quotation was matched against the source text. C-003's is interleaved with figure text in the extraction and was checked by eye; C-010 and C-014 were checked against the abstract or full text.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02 widths, field z / x, 2 mT | 12.0, 12.4, 12.1 / 18.1, 5.7, 0.13 kHz | 12.0, 12.35, 12.06 / 18.07, 5.66, 0.125 kHz | own diagonalization of the I = 7/2 Hamiltonian, 5.18 MHz, η 0.096, 6.0146 MHz/T, in-plane rf; along y 28.9, 5.5, 0.12 | yes |
| D-05 w_m/w2 at r = 1.40, 1.48, 1.50 | 0.48, 0.22, 0 | 0.482, 0.218, 0 | sqrt((9 − 4r²)/5) | yes |
| E-01 earlier T_DW at 2.3 GPa | 101 to 105 K | 101.0, 105.2 K | 131.1 − 13.1×2.3; 135.1 − 13×2.3 | yes |
| E-01, E-09 ref. [18] trend at 2.3 GPa | about 107 K | about 107.5 K | read from Fig. 4: 136 K at 0, 113 K at 1.85 GPa | yes |
| E-03 rate | 10; 11.5 K/GPa | 10.0; 11.5 | 23/2.3; 23/2.0 | yes |
| E-04 rate and uncertainty | about 1 ± 1.5 K/GPa | 0.87 ± 1.2 to 1.8 | 2/2.3; 2√2 to 3√2 K over 2.3 | yes |
| B-07 η | 0.096 | 0.096 | f3/f2 = 15.53/10.31 inverted | yes |
| E-06 frequency shift | 1.0% | 1.05% | 15.40/15.24 | yes |
| E-05 drop | about 25% | 25% | 1 − 0.09/0.12 | yes |
| Fig. 3(e) guide lines | about 154 and 150 K | about 155 and 150 K | pixel positions against the 120 and 160 K ticks | no, corrected |

## 3. Quotations

All 37 claim texts were matched against the paper text: 22 exactly, 10 as words only, 5 not found (A-02, A-06, C-02, E-05, F-03). The five were checked by eye against the extraction; they differ by ellipsis, formula placement, hyphenation or a page break. The symbols and numbers of the Major claims matched as words only (D-03, D-05, F-04) were checked by eye.

## 4. Consistency

The claim check reports no difference between the blocks, the registry and `claims.json`, and the appendix table agrees. Counts: 10 Supported, 19 Partially Supported, 6 Unsupported, 2 Contradicted; 0 Critical, 14 Major, 12 Minor, 1 Cosmetic, 10 with none.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | three changes set in near 150 K (second component, 1/T1T upturn, b below 1) and [42] agrees | partly | none: none of the three separates static short-range order from fluctuations or inhomogeneity | — |
| D-02 | Eq. (3) takes the field along c, the usual case in [23] | yes | answered with evidence: [29] finds it perpendicular to c, now stated to be for the ordered state | — |
| D-03 | the ratio stays between 1 and 1.5, the two limits of Eq. (3) | yes: an in-plane field gives the same range | none | — |
| D-04 | the G-component frequency offset shows an EFG change independently of Eq. (3) | yes: the offset comes from the same two-peak fit (B-06), and [42] finds smooth La(2) EFG parameters | none | — |
| D-05 | the argument is a reductio: zero covariance gives an impossible fall, so it is nonzero | no: the block called it circular | answered with evidence: reworded; a reductio cannot single out covariance among the model's assumptions. Verdict kept | — |
| D-06 | intertwining is established in the literature | yes, for long-range order | none: the paper presents it as its own finding and extends it to short-range order | — |
| D-07 | Sec. I bases the contrast on two La3Ni2O7 transitions that evolve differently under pressure | partly | answered with evidence: the same passage calls the second transition's nature unclear | — |
| E-01 | the signal is lost just below TDW at ambient pressure too, and the text says "appears" | yes | none: the abstract and conclusions drop the hedge | — |
| E-03 | agrees in sign and size with earlier work | yes | none: endpoint is unbracketed, no uncertainty | — |
| E-04 | the long- and short-range contrast holds anyway | yes | none: the 1 K/GPa value itself is unresolved | — |
| E-07 | simultaneous suppression under pressure is measured by µSR and transport | yes (F-01) | none: that does not cover the short-range regime | — |
| F-02 | competition is the accepted reading of transport data | yes | none | — |
| F-03, F-04 | F-04 is hedged "probably" | yes | none: the conclusions say the orders "appear to compete more strongly" | — |

No verdict or severity changed. No Critical findings.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | [29]'s field direction given without its regime | marked as the ordered state below T_DW; calculation axes stated; basis entry tidied | group_D, synthesis | D-02 | no |
| 2 | D-05 objection treated a reductio as circular | reworded | group_D, synthesis | D-05 | no |
| 3 | [42] lineshape statement not specific | NMR satellites, its T_DW; full text opened | group_D, ref_42, synthesis, citations | D-04 | no |
| 4 | D-07 did not meet the paper's own basis for the contrast | answer added | group_D, synthesis | D-07 | no |
| 5 | [23] marked "Does not support", although it supports the lineshape difference cited | "Supports in part" | ref_23, synthesis | D-07 | no |
| 6 | [53], [56] marked "Could not access" after full-text reading | "Does not support" | ref_53, ref_56, synthesis | E-05 | no |
| 7 | T* line in Fig. 3(e) read as 154 K | 155 K | extraction, methods, group_E, synthesis | E-04 | no |
| 8 | E-09 said the point falls on the ref. [18] circles | it sits about 5 K above their trend as drawn | group_E, synthesis | E-09 | no |
| 9 | [25] access was abstract only | full text | ref_25, citations, synthesis | F-03 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 ([44]), read as an abstract only; B-05 notes that the paper's attribution of the Bayer-Kushida relation to it is not checked.
