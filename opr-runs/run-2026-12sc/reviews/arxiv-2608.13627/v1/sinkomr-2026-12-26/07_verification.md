# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open. Records of all seven were confirmed by identifier lookup. Each recorded quotation was found in the local copy of the version read (C-002 and C-003 only after removing the two-column layout). C-001, C-002, C-005 passages behind Major findings were searched again.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). Journal versions were not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, C-06 | T1 56.6, 59.8, 60.0 us | 56.6, 59.8, 60.0 | 1/(1/60+1/T_P), T_P = 1e3, 2e4, 3e5 (Fig. 3f, order-of-magnitude reading) | yes |
| I-1, C-06 | 51.5, 59.6, 60.0 us | 51.5, 59.6, 60.0 | same, T_P = 361, 8030, 1.14e5 (Fig. S4c) | yes |
| I-1, C-03 | needed T_P 84, 104, 217 us; 4 to over 1000 times | 84, 104, 217; 4.3 to 1380 | 1/(1/T - 1/60), T = 35, 38, 47 | yes |
| C-06 | Fig. S4 locations differ about 4-6 times | 1.6-3.6 times | 1300/361, 13000/8030, 2.29e5/1.14e5 | no, corrected |
| I-2, C-01 | ratios about 2.7 to 9 | 2.7 to 9.4; L3 1.03 | Fig. 3c crop: 66/7, 60/22, 30/29 | yes |
| A-08 | mode 0.5 GHz below sweet spot | 0.34 GHz | 6.10 - 5.76 (Fig. 4a) | no, corrected |
| E-01 | resonators over about 1 GHz | 0.77 GHz | 7.82 - 7.05 | no, corrected |
| A-02 | agreement within 2e-4 | max 2.45e-4 (45 entries) | Chebyshev recursion, 0.5 dB | no, corrected |
| A-04 | C1 1.12 pF, L2 2.03 nH | 1.119 pF, 2.028 nH | g/(Z0 wc), g Z0/wc | yes |
| B-03 | per-Clifford error 0.09, 0.16, 0.12% | 0.09, 0.16, 0.12 | (1 - p)/2 from curve points at m = 440 | yes |
| I-5 (now I-3) | linewidth spread 2.7 and 4.2 | 2.66, 4.20 | 6.85/2.58, 12.61/3.00 | yes |

The Fig. S4 entries behind C-10 (Contradicted) were reread and match.

## 3. Quotations

All 38 claim texts were matched mechanically: 36 exact, 1 as words only (C-11, checked by hand: verbatim), 1 not found (A-05, checked by hand: verbatim, broken by a line-end hyphen).

## 4. Consistency

No difference between scrutiny blocks, synthesis table and claims.json after rebuilding claims.json from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-06 | Lumped L, C do not scale with wavelength; CPW broadband filters are far longer | no | verdict lowered (Unsupported to Partially Supported), severity lowered (Major to Minor) | p. 3 and Fig. 1b,c, with [C-003] (37.5 mm): compactness holds qualitatively; only "substantially" and "comparable performance" are unquantified |
| A-08 | Mode is used on purpose for reset, narrow, and away from the operating point | partly | verdict lowered (Contradicted to Partially Supported), severity lowered (Major to Minor) | Fig. 4a (T1 about 30 us at the sweet spot and on both sides of the dip), Fig. 4c and p. 6 (reset by Z pulse): no reported result changes; a usable-band statement is needed |
| C-01 | Multimode limit for L3 is lower than the bar | yes | answered with evidence: the same physics lengthens the HPF limit [C-005], so the gain is not quantified; severity kept | — |
| C-02 | As for C-01 (Fig. 3g no-filter curve) | partly | answered: paper's stated comparison is Eq. (3); confidence lowered to Medium | — |
| C-03 | Simulation and mean T1 both rise with order | yes | none | — |
| C-04 | All groups are on one chip | no: the review wrongly inferred separate dies | verdict lowered (Unsupported to Partially Supported); severity Major kept | pp. 2 and 4: one P-HPF chip carries 5- to 11-order filters; chip-to-chip variation is excluded, group-to-group frequency and loss are not |
| C-06 | "Trends" means the direction, which agrees | partly | verdict lowered (Contradicted to Partially Supported); severity Major kept | p. 5 with Figs. 3b and 3f: both rise monotonically; magnitude still not reproduced |
| E-01 | The paper distinguishes itself from the bulky diplexer | partly | answered; block reworded to credit p. 1 | — |
| E-02 | Ideal single-edge filter has no second passband corner (Figs. 3d, S4b) | yes | none | — |
| E-05 | The architecture is stated as envisioned, with validation open | no | severity lowered (Major to Minor) | p. 6 last paragraph ("remain to be addressed") and Fig. 4d caption ("Envisioned"): no demonstrated result depends on the saving |
| E-06 | Discussion says validation remains | yes | none: the abstract states unification without that caveat | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Order groups said to be separate dies; the paper puts them on one chip | Removed; alternatives restated as within-chip | group_C, 05_methods, 00_extraction, 06_synthesis | C-03, C-04 | yes, C-04 |
| 2 | Model-trend verdict rested on an untested equal-loss assumption and ignored the direction agreement | Partially Supported, Medium | group_C, 06_synthesis | C-06 | yes |
| 3 | LPF mode placement over-rated; 0.5 GHz detuning wrong | Partially Supported, Minor; 0.34 GHz | group_A, 05_methods, 06_synthesis | A-08 | yes |
| 4 | Compactness over-rated; [C-001] used as a comparator though it is not a CPW filter | Partially Supported, Minor; [C-003] | group_A, 06_synthesis, citations | A-06 | yes |
| 5 | Footprint and wiring over-rated | Minor | group_E, 06_synthesis | E-05 | no (severity only) |
| 6 | Single-mode limit's effect on HPF ratios missed | Added with [C-005] | group_C, 06_synthesis, citations | C-01, C-02 | no |
| 7 | Fig. S4 location factor, resonator span, prototype tolerance wrong | Corrected (section 2) | group_A, group_C, group_E, 06_synthesis | A-02, C-06, E-01 | no |

Main problems in the synthesis renumbered: old I-3 and I-4 moved to Minor, old I-5 is now I-3. No source was marked as an error, so none needed removing.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Not checked: journal versions; Pozar (the paper's Ref. [43]), on which no verdict rests; the correction to the paper's Ref. [15]. Fig. 3f values are order-of-magnitude readings (orders 7 and 9 may differ by a factor of a few from those used, which does not change I-1).
