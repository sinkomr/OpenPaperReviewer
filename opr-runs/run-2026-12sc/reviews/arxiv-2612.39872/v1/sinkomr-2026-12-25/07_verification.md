# Verification log

Done in a fresh context: yes
Web access: yes (sources were re-read from the copies fetched during this run; records were looked up by identifier)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Perelshtein et al., arXiv:2111.06145 | full_text | error (in the statement attached to it) | other | F-04 statement corrected: the 3.1 ± 0.7 dB figure is single-frequency squeezing, not a level for modes 2 GHz apart |
| C-010 | GUM | none | could not open (not attempted) | | stays unverified; no verdict rests on it |
| C-011 | paper's ref. [51] | none | could not open (not attempted) | | stays unverified; C-10 does not rest on its content |
| C-012 | paper's ref. [52] | none | could not open (not attempted) | | stays unverified; C-10 does not rest on its content |

Valid: C-001, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (8 sources). The record lookup reported a year mismatch for C-001, C-003 and C-007: the references give the journal year and the identifiers give the earlier arXiv year. Both years are now in the references. The C-006 quotation did not support the statement it backs (an uncertainty budget) and was replaced by one from the same source that does.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02 lossless maxima | 9.3, 10.4 dB | 9.37, 10.36 dB | (√G+√(G-1))² at G = 10^0.43, 10^0.51 | yes |
| E-02 source levels from Fig. 8f | 16, 17 dB | 16.1, 17.2 dB | 1 + 41.8 (10^(0.29) - 1), same at 0.35 | yes |
| E-02 alternative N_sys | about 3.5 | 3.5 | 1 + 2N = (8.65 - 1)/(1.95 - 1) | yes |
| E-02 alternative squeezed level | about -0.5 dB | -0.51 dB | 1 + 8.05 (10^(-0.0061) - 1) | yes |
| E-02 linear band average | -3.8 dB | -3.76 dB | vector trace of Fig. 8a through Eq. 22 | yes |
| E-02 sensitivity | 0.01 dB gives about 1 dB | -4.87 / -2.88 dB | offset of ∓0.01 dB applied to the trace | yes |
| E-02 omitted and over-limit fractions | 33 % (0-200 MHz); about a tenth below -12 dB | 33 %; 10.9 % | same trace | yes |
| E-01 | mean -0.061 dB; 6 % above 0; 6.5 % below floor | same | same trace | yes |
| E-04 sub-bands | -4, -2.4, -1.3 dB | -4.0/-4.3, -2.4, -1.3 dB; -0.4 dB (800-880), -2.1 dB (880-1000) | linear averages | yes, but the 800-1000 figure hides a recovery at the band edge |
| E-05 high-gain gap | about 7 dB | 7.4 to 8.5 dB | data +0.4 (mean of dB) or +1.6 (linear) minus model -6.9 | yes |
| B-03 | 6 dB | 6.02 dB | 10 log10 4 | yes |
| B-04 | -0.105 dB | -0.105 dB | 1 - 0.5/20.9 | yes |
| B-05 | N_eff 1.86e6; 6.9σ | 1.86e6; 6.9 | 2 × 2500 × 372.9; 0.010 √N / (2 × 0.986) | yes |

Figures re-inspected at 300 dpi: Fig. 8 (p. 12), Fig. 3a (p. 6), Fig. S.1 (p. 15). The readings behind E-02, B-06 and D-02 hold.

## 3. Quotations

All 33 claim texts were matched against the paper text: 31 exact. C-08 and F-03 were not matched mechanically (page and column breaks) and are verbatim on hand check. One quotation was misapplied: F-01 and synthesis I-4 used Sec. VI C's "the exact microphysics at work is unconfirmed" as if it referred to breakdown; it refers to the structure of coherent deamplification against mode separation. Replaced by App. E. The same sentence as used in C-05 is in context.

## 4. Consistency

No differences found among blocks, synthesis table and claims.json after the changes below; claims.json was built from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 (Critical) | Excess noise from the pumped device raises the amplified port | yes (E-02 alternatives, I-1): the paper neither states nor budgets it, and it would need to be far above the lossless signal | none | — |
| E-01 (Major) | The large amplified-port rise shows two-mode squeezing | yes; controls still missing for a 0.06 dB effect | none | — |
| E-03 (Major) | Vacuum dependence follows from the coherent data and theory | yes: not measured | none | — |
| E-04 (Major) | Sub-vacuum noise is still present where the digitizer stops; ripple interplay is stated | no | verdict raised to Supported, finding removed | Fig. 8a-b (below vacuum at 880-1000 MHz) and Sec. VI E ("extending to the limits of our acquisition system bandwidth"; interplay with gain ripple). The data show no end of the band before 1 GHz; continuation beyond is E-07 and the level is E-02 |
| C-03 (Major) | 0.5 dB more pump turns the port from below to above vacuum | yes: two points do not locate a critical setting | none | — |
| C-04 (Major) | The method led to sub-vacuum noise, and Sec. VI E says coherent tone is not itself a squeezing measurement | yes: optimum never compared | none | — |
| D-02 (Major) | Self-calibrating source at the right plane | yes | none | — |
| E-05 (Major) | The paper says it uses the model, and the low-gain average is near it | yes: high-gain case and trace shape disagree | none | — |
| E-06 (Major) | Squeezing is lost at the higher gain, as idler leak would do | yes: the paper's own leak model predicts about -7 dB there | none | — |
| F-01 (Major) | App. E names the asymmetry leak as most likely, with other active mechanisms | partly; the review had cited Sec. VI C | answered with evidence (App. E); severity kept because the abstract states the joint cause flatly | — |
| F-02 (Major) | "Promising" is hedged and dynamic range is cited | yes: rests on an unestablished level and untested properties | none | — |
| F-04 (Major) | A 1 GHz sampled spectrum is broader than earlier ones | yes | source statement corrected | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-04 finding answered by Fig. 8 and Sec. VI E; "weakens toward the edge" overstated | Verdict and severity changed; block, I-4, sections 2, 4, 9, appendix A rewritten; dependency E-02 changed to E-01 | group_E, 02, 06 | E-04, E-07 | E-04: Partially Supported/Major to Supported |
| 2 | Sec. VI C quotation applied to breakdown | Replaced by App. E | group_F, 06 | F-01 | no |
| 3 | Perelshtein squeezing figure misdescribed | Statement corrected | group_F, 01, 06, citations | F-04 | no |
| 4 | A-02 summary said squeezing where one source shows entanglement | Reworded | group_A | A-02 | no |
| 5 | C-006 quotation did not support the statement | Replaced | citations | D-02 | no |
| 6 | Sources named but without entries (GUM, [51], [52]) | Entries added as unverified | citations, 06 | C-10 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (GUM), named as the standard-practice benchmark for an averaging rule and uncertainty budget (05_methods); C-011 and C-012 (refs. [51], [52]), noted in C-10 as not opened. No verdict depends on any of them.
