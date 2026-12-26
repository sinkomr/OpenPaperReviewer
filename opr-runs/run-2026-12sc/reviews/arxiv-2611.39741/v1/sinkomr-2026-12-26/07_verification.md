# Verification log

Done in a fresh context: yes
Web access: yes (record lookups run in this phase; source texts read from the copies downloaded in Phase 4)

## 1. Sources

No source has the result error or could not open.

Valid: C-001 to C-009 (9 sources). `verify_citations.py` gave 9 record matches. Each recorded quotation was found in a plain-text extraction of the downloaded copy. Passages also reread for this phase: C-001 (disorder and power laws), C-004 (transport Tc and zero resistance), C-005 (spectra start at 200 cm-1), C-007 (Ag selection rules, XY spectra).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-10, I-5: pink B1g at 50 cm-1 | 0.048 | 0.043 | pixel colour on 600 dpi render; ticks 0.00 and 0.10 located | no, corrected |
| D-10, I-5: excess at 50 / excess at peak | about 0.7 | about 0.6 | (0.043 − 0.010)/(0.089 − 0.035) = 0.61 | no, corrected |
| D-10, I-5: clean d-wave ratio | 0.4-9% | 0.4-18% | circular pocket, ∆0 = 72.6 and 98.4 cm-1, HWHM 0-40 cm-1 | no, corrected (first value used β only) |
| D-10: B2g pink excess maximum | near 35 cm-1 | near 35 cm-1 | 0.050 − 0.018 = 0.032 at 35; 0.009 at 150; 0.005 at 200 | yes |
| B-06, I-3: level at 300-400 cm-1, 0 and 6 T | 0.041, 0.016 | ≈0.040, ≈0.0155 | read by eye from a 600 dpi render of Fig. 2f | yes; 0.041/0.016 = 2.6, stated 2.5-fold |
| B-06: level at 160-190 cm-1 | 0.079, 0.015 | ≈0.077, ≈0.015 | same render | yes, within ±0.002 |
| I-3: Zeeman energy and kB T | 0.69 meV; 11 meV | 0.69; 11.2 | 2 × 0.0579 meV/T × 6 T; 0.08617 × 130 | yes |
| B-03 | 1.96 | 1.96 | 21.95/11.20 | yes |
| D-03 | 30-40% above BCS | 28-37% | tanh(1.74·√(1/0.89 − 1)) = 0.546; 6.7/4.9, 8.6/6.7 | yes, approximately |
| D-06 | 3.7; 5.1 | 3.73; 5.05 | 2∆/(0.08617 × 56) | yes |
| I-6 thresholds | 131, 178 cm-1 | 131, 178 | 2∆0(1 − r)/(1 + r) | yes |

A-01 symmetry statement: with x along Ni-O and the Amam a, b axes at 45 degrees, an Ag tensor diag(α, β) gives xy ∝ (α − β)/2 and x′y′ = 0. It agrees with Table 1 and Fig. 4a of C-007.

## 3. Quotations

All 33 claim texts were matched mechanically: 30 exact, 1 as words only (D-10), 2 not found (D-05, E-05). The three were read against p. 2 and p. 7 and are verbatim across line and page breaks. Short quotations in the synthesis were also matched.

## 4. Consistency

No differences between scrutiny blocks, synthesis and `claims.json` after the rebuild. Citation verification was recorded as partial although all nine sources are confirmed; it is now all.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 (Critical) | The abstract's "point to" is a hypothesis ("may"), and Fmmm has approximate C4 symmetry, so the tetragonal calculation applies | partly | answered with evidence: the peak lies in Amam, where p. 10 says the phase is only subleading. Rating kept: no narrower identification is evidenced | — |
| E-04 (Critical) | Only "a plausible ingredient" is claimed | yes, I-2 | none: proximity in pressure is not evidence about pairing | — |
| B-04 (Major) | Symmetry, energy and pressure window separate it from known features | yes, I-4 | none | — |
| B-06 (Major) | The fitted weight separates peak from continuum, and contrast falls | yes, I-3 | none | — |
| B-07 (Major) | Only "a magnetic component or coupling" is suggested | yes, through B-06 | none | — |
| C-04 (Major) | Field sensitivity and weak softening, not symmetry alone | yes, I-4 | none | — |
| D-05 (Major) | Fit details are in Secs. D-F | yes, I-6 | none | — |
| D-07 (Major) | B1g is depleted and B2g has no linear rise | yes, I-6 | none: compatible with, not proof of, no nodes | — |
| D-08 (Major) | One shared fit reproduces both channels | yes, I-6 | none | — |
| D-09 (Major) | The B2g data alone exclude a clean d-wave | yes, I-5 | none | — |
| D-10 (Major) | Disorder or broadening makes d-wave B1g linear, and B2g is incompatible anyway | no | verdict lowered to Partially Supported; severity kept | p. 7 and Fig. 3c: the B2g data show no linear rise, so incompatibility holds there; the B1g curve's broadening is not stated |

No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-10 omitted that C-001 says disorder makes B1g linear, and that B2g incompatibility holds | reasoning, I-5 and methods revised | group_D, 06, 05 | D-10, D-09 | D-10 Contradicted to Partially Supported |
| 2 | Pink-curve value and ratios (section 2) | corrected | group_D, 06, 05, 00 | D-10 | with 1 |
| 3 | E-01 omitted that C-004 gives a maximum Tc of about 62 K for zero-resistance samples | stated; reference judgement now "supports in part" | group_E, 06, ref_2, citations | E-01 | Contradicted to Partially Supported |
| 4 | D-13 judged "broadly converge" as if it said all | narrowed reading; unread comparisons named | group_D, 06, ref_20 | D-13 | Contradicted to Partially Supported |
| 5 | C-01: absence of progressive suppression between 14.3 and 16.8 GPa was treated as contradiction; no spectra lie between | reworded | group_C, 06 | C-01 | Contradicted to Partially Supported |
| 6 | C-03 and I-1 did not answer the paper's C4 argument; I-1 attributed the cited study to the authors' group | answered; wording made neutral | group_C, 06 | C-03 | no |
| 7 | D-09 called the B2g trace flat; it rises from about 0.018 to 0.024 | stated | group_D | D-09 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. References [12], [14], [15], [17] and [19] were not checked for their gap results; D-13 says so and no verdict rests on them.
