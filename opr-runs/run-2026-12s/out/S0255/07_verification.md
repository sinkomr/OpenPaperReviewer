# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Cham et al. 2022 | full_text | error | misattributed | patched: the H∥a saturated-state frequency is now stated as derived by the review from the source's equation of motion |

Valid: C-001, C-002, C-003, C-005 to C-010 (9 sources). All ten records matched on lookup (C-006 carries a published correction whose content was not read). C-001's quotation was trimmed to the source's exact words. C-005, C-008 and C-009 rest on abstracts, re-read through OpenAlex; no Critical finding or Contradicted verdict rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-13 map at D = 0 against Fig. 4c | +17, +30, about 0 at n = −6, 0, +6 | +17, +30, −3 | pixel colour matched to colour bar; 4c reads +14, +30, +34 | yes |
| D-12 map at D = −0.28 | +24 to −6 for n = −3 to +3 | +24 to −6.5 | same | yes |
| D-12 D sweep at n = 0 | about 55 points | 57 | −25 to +32 | yes |
| D-12 density in field units | 0.54 V/nm | 0.54 V/nm | e·6×10^16 m^-2/(2ε0) | yes |
| A-02 bottom-gate edge | Δn = 12.1×10^12, ΔD = 1.10 | 12.1, 1.095 | ε0·3.9·160 V/(e·285 nm); 3.9·160/(2·285) | yes |
| A-02 top-gate edge | ΔD = 1.50; about 8% | ΔD = 1.59; 7.7% | corners (−6.62, 0.16), (−5.25, −1.44); 1.36/17.6 | ΔD no (corrected); 8% yes |
| D-04 ratio of crossing D values | about 4 to 6 | not meaningful | the ratio ignored D ≈ −0.09 at zero gates; crossings are at −0.40 and −0.15 V/nm | no (replaced) |
| D-04 map value at the crossings | +20 to +30 | +18, +26 | (VBG, VTG) placed on the map | corrected |
| D-03 Fig. 3a against 3b | 25/18, 33/22, −12/−30, 25/18 | same | figure re-read | yes |
| M-05 softest mode, H∥a, 3 T | 67 GHz, 0.28 meV | 66.9 GHz, 0.277 meV | 28·sqrt(1.827·3.127) | yes |
| M-05 zero field; H∥c at 3 T | 0.10; 0.13 meV | 0.104; 0.126 meV | macrospin, same fields | yes |
| M-06 Fig. 2c fall by 40 K | about a third | 36% (x), 24% (y) | 390 to 250 and 295 | corrected to a quarter to a third |
| M-05 Fig. 2b against Fig. 1b | 28 against about 27 at 2 T | same | figure re-read | yes |
| E-03 layers; screening density | 38; 5.5×10^12 cm^-2 | 37.9; 5.5×10^12 | 30/0.791; ε0·(1 V/nm)/e | yes |

## 3. Quotations

All 49 claim texts were matched against the paper's non-layout text: 47 exactly. B-05 and D-02 failed only on line-break hyphenation ("back-and-forth", "bottom-gate") and were checked by hand: verbatim and correctly located.

## 4. Consistency

No verdict, severity or confidence differed between the scrutiny blocks and the synthesis table. `claims.json` was rebuilt from the registry and the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| M-06 | Fig. 2c is a magnon-only ratio; MRR divides by total resistance and carries an NMR background, so only the trend can be compared, and it agrees | only the background part | verdict lowered to Partially Supported; severity Critical to Major | pp.8–9 (PMR weakens, is masked by NMR; relative strength of mechanisms still open) and Fig. 2c (p.7): the calculated effect does weaken with T, so that narrower statement survives |
| D-03 | Fig. 3b shows the same direction of gate dependence as Fig. 3a; offsets come from separate sweeps | partly | verdict lowered to Partially Supported; severity Major kept | Fig. 3a,b (p.10): signs and directions agree at all four settings, so the qualitative dependence survives; amplitudes do not |
| M-07 | The paper says other mechanisms' strength remains to be quantified | yes (block) | none | — |
| M-04 | The paper notes accuracy drops after saturation (p.7) | yes; the caveat concerns accuracy, and the conclusions ignore the gap reopening | none | — |
| M-05 | The model is meant for the field-dependent rise, with similar size at 2 T | yes | none | — |
| D-12 | Fig. 4a shows D ordering; D is the larger lever | yes; block now also cites the (−0.2, 8) trace | none | — |
| D-13 | The n cut may use another definition of n | yes: p.11 says the AFM definition is shown | none | — |
| D-04 | Crossing voltages may differ because n differs | no | evidence replaced; verdict and severity kept (map zero contour depends on n) | — |
| A-02 | Two gates give two independent combinations; formulas are in the supplement | yes | none | — |
| E-05 | Spin-filtering NMR agrees with prior work | yes | none | — |
| F-05, M-11, D-11 | The evidence is in the supplement | yes: that is why they are not judged as shown | none | — |
| F-06 | Magnetic-response parameters are fixed across D (p.14) | no | block now says so; verdict kept, since other parameters are refitted and no competitor is tested | — |
| F-04 | The sentence is a stated circuit result (p.15) | yes: ten layers against about 38 | none | — |
| D-06 | Fig. 3c,d show the field dependence of the top gate | yes: an observation, not accumulation | none | — |
| E-03, E-04, G-02 | Fig. 5 and the p.17 text are illustrative arguments | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Saturated-state formula attributed to C-004 | stated as the review's derivation; C-004 corrected | group_M, ref_19, synthesis, citations | M-04, M-05, M-07 | no |
| 2 | M-06 comparison was not like for like | lowered | group_M, synthesis | M-06 | yes: Contradicted/Critical to Partially Supported/Major |
| 3 | D-03 Contradicted although trends are confirmed | lowered | group_D, synthesis | D-03 | yes: to Partially Supported |
| 4 | D-04 crossing-D ratio ignored the zero-gate offset; map values at the crossings were not placed correctly | replaced | group_D, synthesis | D-04 | no |
| 5 | Disagreement of Fig. 4b with Figs. 3b, 4a, 6b at the same settings was missed | added | group_D, synthesis, methods | D-03, D-12 | no |
| 6 | Top-gate edge ΔD and two map corners slightly off | corrected | group_A, extraction | A-02 | no |
| 7 | F-06 omitted that magnetic parameters are fixed; F-02 model value | added; corrected | group_F | F-02, F-06 | no |
| 8 | C-001 quotation not exact | trimmed | citations, ref_4 | M-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Full texts of C-005, C-008 and C-009 were not read; only their abstracts support the statements attached to them.
