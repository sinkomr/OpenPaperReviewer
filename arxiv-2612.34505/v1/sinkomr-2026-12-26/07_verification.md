# Verification log

Done in a fresh context: yes (a separate agent with the phase files, the paper and the source copies, not the reasoning behind them; model claude-sonnet-5-6)
Web access: yes (used for the record lookup; source texts were the copies downloaded in this run)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Seifert et al., PRResearch 2020 [38] | full_text (preprint) | error | unsupported (recorded quotation did not state the 40 GHz range) | quotation replaced by one that does; A-05 wording narrowed |
| C-009 | Supplementary material [36] | none | could not open | — | stays unverified; publisher not retried (HTTP 403 earlier) |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). Records of C-001 to C-008 match the DOI registry (`verify_citations.py`). The recorded quotations of C-001 to C-007 and the new one of C-008 are in the source text. C-004's high-harmonic section was reread: it supports the statements attached to it (harmonics of exchange field and rates from a modulated bias), as theory, with harmonic amplitudes inserted by hand. C-008 supports a characterized 1-40 GHz range; it does not give the attenuation above 40 GHz, so C-008 now keeps status confirmed with the new quotation.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, Fig. 3d,e maps | 2f/1f 0.6 peak-to-peak, 0.9 positive peak | 0.62, 0.86 | own colour-bar inversion, 12-pixel median: 1f -5.2/+6.2 pA, 2f -1.8/+5.3 pA; (5.3+1.8)/(6.2+5.2), 5.3/6.2 | yes |
| B-03, Fig. 4b,c at -150, -100 mV | 0.44, 0.56 | 0.45, 0.56 | sqrt(4.5²+5.4²)/4 / sqrt(3.55²+1.7²); sqrt(2.4²+5.9²)/4 / sqrt(2.55²+1.2²) | yes |
| B-03, -350 to -200 mV | 0.22-0.27 | 0.22-0.28 | same method (0.28 at -350 mV) | corrected |
| B-03, 600-650 mV (added) | — | 0.18, 0.12 | same method; matches the map bias and Fig. 3b | added |
| A-04, fixed slope 14.15 GHz/T | Btip = -3 ± 2 mT | -2.8 ± 1.8 mT | f/14.15 - B0 with B0 = 0.338, 0.426, 0.500, 0.554, 0.640 T: -7, -2, -4, -5, +4 mT | yes; drift is -7 to +4, and the 1f slope uncertainty adds about ±5 mT (added) |
| E-05, I-4, 1f ΔIa polarity | about 4 times | 3.8 | 6.35 / 1.65 pA | yes |
| E-05, simulated Fig. 5b | ΔIa about equal at both polarities; positive-bias ΔIs +12 to +16 % | yes | read from the panel: ΔIa ~24 and ~25 %; ΔIs lobes ~+12 (1f), ~+16 % (2f×4); measured 1f at most +0.4 pA there | yes |
| E-06 | reversal shared at negative bias only | yes | measured ΔIs: ~0 up to 350 mV, then negative (1f +0.4 pA at 400 mV) | yes |
| B-02 | local exponents 1.6 and 0.8 | 1.54, 0.84 | ln(8.3/3.5)/ln(105/60); ln(20/8.3)/ln(300/105) | yes |
| A-05 | 2.59 T; 2.52 T | 2.591; 2.519 | 72.6/28.02; 36.3/14.5 + 0.016 | yes |
| E-01 | 2f/1f = A/4 | A/4 | (1 + A cos x)² | yes |

## 3. Quotations

All 31 claim texts were matched against the paper text with `build_claims.py --paper`: 27 exactly. A-01, A-03, A-05 and D-02 were not matched by the script; each matches in full once line-break hyphens and symbols are ignored. Quoted phrases from the paper in scrutiny blocks outside the claim lines were not separately checked.

## 4. Consistency

No verdict, severity or confidence differed between blocks and synthesis table before the changes below. `claims.json` was built from the registry and the corrected blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | 3f appears in the same field window as 1f and 2f and at many biases | partly | wording corrected; Major kept: one drive frequency | — |
| C-03 | A drive harmonic would give 2f the 1f bias dependence; it does not | only in passing | severity lowered to Minor | Fig. 4b,c (p. 4): 2f/1f varies several-fold and ΔIs differs in sign at -250 mV, so the conclusion "points to the electron transport" stands, with the caveat that the harmonic is not bounded |
| C-04 | The paper claims only qualitative agreement | yes | Major kept: the model gives no 3f (p. 5) and the headline says "explained by" | — |
| C-06 | The model shows 2f without multiphoton processes | yes | Major kept: the statement covers higher harmonics, 3f included | — |
| D-02 | Retraction explains the shifted maxima | yes (D-03) | Major kept: 3f has no data beyond ±300 mV | — |
| D-03 | Constant-current retraction is real and higher harmonics depend nonlinearly on drive | partly | severity lowered to Minor | p. 4: the two-torque reading rests on the ΔIs sign reversal, which does not depend on why the maxima shift; "arises" needs to become "may arise" |
| D-06 | ΔIs reverses sign for all three harmonics (p. 4, Fig. 4c) | no: block said 3f data could not show it | block and I-3 corrected; Major kept (headline; 3f points scattered, model gives no 3f) | — |
| E-02 | The claim is explicitly qualitative and Eq. (1) ties AT to the rf amplitude | no | severity lowered to Minor | p. 5 "good qualitative agreement" and Eq. (1) text: after stating the bias difference and that linearity is automatic, no conclusion changes; the model's limits are carried by C-04 and E-05 |
| E-04 | The paper only "indicates" and names candidate terms | yes | Major kept: no term is computed | — |
| E-05 | Only a "general trend" is claimed; slower 2f onset is acknowledged | yes | Major kept: polarity asymmetry and ΔIs shape are not discussed by the paper | — |
| F-01 | The summary conditions the extension on spin-polarized electrodes dominating | yes | Major kept: the abstract states applicability to quantum dots without that condition | — |
| F-03 | A single spin has no collective trajectory; motion argued against | partly | severity lowered to Minor | p. 5 (contrast with spin-torque oscillators), pp. 3-4 (maps, displacement), Fig. 4b,c: the contrast drawn stands with the caveat that drive harmonics are not bounded |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Drive harmonics treated as a fully open alternative although Fig. 4 largely disfavors them for 2f | I-1 rewritten; blocks amended; 4 severities lowered (section 5) | group_C, group_D, group_E, group_F, 05_methods, 06_synthesis | C-03, D-03, E-02, F-03, C-04, F-01 | no |
| 2 | AT described as a free or chosen amplitude; the paper says it is proportional to the rf amplitude | reworded (value is in the unread supplement) | group_C, group_E, 06_synthesis | C-04, E-02 | no |
| 3 | "3f rests on one weak feature" ignored the 3f bias series of Fig. 4b,c | reworded | group_A, 06_synthesis | A-02 | no |
| 4 | 3f sign argument tied to a single scattered point at -250 mV | restated as a difference in bias dependence | group_A, 06_synthesis | A-02 | no |
| 5 | D-06 block omitted that 3f ΔIs changes sign | corrected | group_D, 06_synthesis | D-06 | no |
| 6 | Fig. 4 ratio range 0.22-0.27; bias of the maps not stated | 0.22-0.28; 650 mV and the matching Fig. 4 ratio added | group_B, 06_synthesis | B-03 | no |
| 7 | A-04 uncertainty omitted the 1f slope | added | group_A, 06_synthesis | A-04 | no |
| 8 | [38] quotation did not state 40 GHz; "chain rated to 40 GHz" overstated the source | quotation replaced; wording narrowed | citations.json, ref_38, group_A, 06_synthesis | A-05 | no |

Final sweep: no source is marked removed; the one corrected use of [38] appears nowhere else in its old form.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009, the supplement [36]. The paper's displacement estimate (C-01, Cannot Evaluate) rests on it, and it could contain a drive-harmonic test or simulation parameters that would change points under C-04, E-02, E-05 and A-02.
