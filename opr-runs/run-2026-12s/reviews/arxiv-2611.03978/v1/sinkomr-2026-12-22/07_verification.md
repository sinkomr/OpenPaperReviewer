# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Zhang et al. 2020 [22] | full_text | error | misattributed | DOI ...0351-3 does not exist; patched to ...0351-1. Statements unchanged. |

Valid: C-001, C-002, C-004 to C-011 (10 sources). Records: identifier lookup matched for all after the correction; C-002, rate-limited on the first pass, matched on retry. Sources behind Major and Critical findings (C-002, C-003, C-006, C-007, C-009) were opened again, as were C-010 and C-011. All quotations were found in the fetched text except C-007, whose preprint has line numbers inside the sentence (read by eye). C-009 studies set-point artefacts in Fourier-transform maps; it supports the mechanism (tip height set by the integrated density of states), and the application to Fig. 3d is the review's own.

## 2. Numbers

Fig. 2 values were re-digitised independently from the vector paths of p.8.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05 κ/κN > 1.8 | -2.4 to +2.1 mV | -2.3 to +2.3 mV | gold curve, axis ticks | no, corrected |
| B-05 dips | 1.07 near ±3 mV | 1.07 at +2.8; 1.28 at -2.7 | local minima | no, corrected |
| B-05/B-07 4–6 mV median | 1.18 | 1.19 | median of interpolated curve | yes |
| B-07 (added) | — | median 1.65 for under 6 mV; >1.5 for ±2.5 and about ±3.3–4.1 mV | same | added |
| B-08 6–13 mV | median 1.07, about 1.0–1.16 | 1.07, 0.94–1.16 | same | yes |
| B-04 13–25 mV | median 0.92, 0.80–1.02 | 0.92, 0.79–1.07 | same | range corrected |
| B-09 | ≤1.02 | up to 1.07 (noise beyond 22 mV) | same | no, corrected |
| B-07 re-fit | 1.5 / 2.2 at centre; 1.1 / 1.4 at 4.5 mV | 1.53 / 2.22; 1.11 / 1.38 | ln G against step, 13 and closest 6 curves, normalised near -24.5 mV | yes |
| B-07 GN/G0 | 0.34 | 0.34 (0.25–0.35 across the two signs) | 26 µS / 77.5 µS | yes |
| B-07 one-channel estimate | 6.5 µS, 30× | 6.5 µS, 31× | 2·77.5·0.34²/1.66² ; /0.21 µS | yes |
| B-01 log steps | 0.49 … 0.26 | within 0.01 | mean G at -22 ± 2 mV | yes |
| Topic 2 current | about 0.4 µA | 0.44 µA | integral of top curve, 0 to 25 mV | yes |
| C-01 G at ±5.5 mV | 3.6 µS, 13 % | 4.3–4.8 µS, 16–24 % | top curve | no, corrected |
| D-04 block medians | -0.02 to -0.11 | -0.03 to -0.12 | colour-bar inversion of embedded Fig. 3d | yes |
| D-05 (added) 13.5–18 mV | — | -0.03 to -0.11 | same | added |
| D-05 current estimate | 1 nA, 20 % | 1 nA, 20 % | 0.2 µS × 5 mV / 5 nA | yes |
| D-06 pairs | +0.5, +0.25, -0.04, -0.06 | +0.53, +0.26, -0.06, -0.06 | same inversion | yes |
| A-01 ratios | 7.5, 10 | 7.5, 10 | 60/8, 60/6 | yes |

## 3. Quotations

All 29 claim texts match the paper text exactly (build_claims.py). The locations of C-03 and E-01 said "Abstract; summary"; the quoted sentences are in the abstract only (the summary has weaker wording). Corrected.

## 4. Consistency

claims.json is built from the registry and blocks; the validator compares it with the synthesis. No disagreement remains.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 (Critical) | The summary says only "place constraints", p.6–7 calls 6–13 meV a crossover region, and 13 meV agrees with ARPES [26] | partly | answered with evidence in C-03; Critical kept | — |
| B-05 | "reaching nearly twice" is true: κ does reach 2 below 6 mV | yes, narrower range stated | none | — |
| B-06 | κ is constant near 2 deep in the gap, and dips at dI/dV peaks can be Andreev physics | yes | none | — |
| B-07 | Over region I κ is mostly Andreev-like (median 1.65, >1.5 to about ±4 mV) | no | answered with evidence; strongest reading widened from ±2.5 to ±4 mV; Major kept, since 4–6 mV is quasiparticle-like | — |
| B-08 | Error bars show the excess over 1 is resolved | no | answered with evidence; Major kept (bars undefined; baseline departs from 1 by as much) | — |
| C-01 | Conductance is strongly suppressed below 6 mV | yes | none (numbers corrected) | — |
| C-02 | "of order 6 meV" and "consistent with" cover 3.5–6 meV | partly | answered: p.9 states "fully open below approximately 6 meV"; Major kept | — |
| C-04 | No peak is assigned, which is all the sentence says | no | verdict lowered Unsupported → Partially Supported; Major kept | p.6–7: the interval is read "rather than assigning individual spectral peaks", so the no-assignment part holds; the values still lack a rule |
| D-05 | Only "consistent with"; a set-point effect would not single out 6–13 mV | no | answered with evidence (13–18 mV behaves alike); "would" softened to "could"; Major kept | — |
| E-01 | The approach adds information even without a tight interval | yes | none | — |

No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Non-existent DOI for [22]; lookup failure put down to a rate limit | DOI ...0351-1; status corrected | citations.json, 01, 04/ref_22 | A-04, A-08, C-03 | no |
| 2 | Dips given as ±3 mV at 1.07; >1.8 range | corrected | 00, group_B, 06 | B-05, B-06 | no |
| 3 | B-07 understated the Andreev-like range | median 1.65 and ±4 mV added; 1/N caveat | group_B, 06 | B-07 | no |
| 4 | B-04 range; B-09 upper value | corrected | group_B | B-04, B-09 | no |
| 5 | C-01 conductance at ±5.5 mV | corrected | group_C | C-01 | no |
| 6 | Error bars of Fig. 2b not weighed | noted | group_B, 06 | B-08 | no |
| 7 | D-05 reply not answered; "alone would produce" too strong | evidence added, wording softened | group_D, 06 | D-05 | no |
| 8 | C-04 verdict | lowered | group_C, 06 | C-04 | yes |
| 9 | Claim locations | "Abstract" | 02, group_C, group_E | C-03, E-01 | no |
| 10 | Missed: Fig. 2 dashed lines at ±13.9 mV, text says 13 | added | group_C, 05, 06 | C-04 | no |
| 11 | "Method references ... paper does not take up" | the paper defers it (p.7) | 06 | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the wrong identifier outside this log and the citation note.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. References [28] and [36] of the paper were not opened; no verdict rests on them (A-08 states that the lower end of the STM range was not confirmed).
