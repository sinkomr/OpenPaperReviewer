# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | He et al., Nat. Nanotechnol. 2022 | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-013 | Ko et al., Nat. Mater. 2023 | metadata | could not open | — | stays unverified; no verdict rests on it |

Valid: C-001 to C-011, C-014, C-015 (13 sources). Preprint quotations (C-001, C-003 to C-008, C-011, C-014) were matched mechanically against the saved copies. The abstracts for C-002, C-009, C-010 and C-015 were re-fetched from OpenAlex in this phase. The arXiv listing of the paper confirms "Nano Letters (in Press)" and CC BY-NC-ND 4.0.

## 2. Numbers

Points were re-extracted from the PDF's vector paths with new code.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, Fig. S1 circuit | 10 kΩ, scope node, 100 MΩ, gate | same | page 17 figure | yes |
| B-06, Fig. 2b levels | 5.694, 6.088, 6.576 V; base 5.593 V | 5.690, 6.090, 6.577 V; base 5.600, 5.592, 5.587 V | median of trace markers | nearly; corrected |
| B-06, jump times | 60.5, 8.75, 4.55 ms | 60.55, 8.74, 4.54 ms | midpoint of the samples either side | yes |
| B-06, RC fit | τ = 77 ms, Vc = 5.648 V, C 0.77 nF | τ = 65 ms, Vc = 5.654 V (per-panel base) to τ = 90 ms, Vc = 5.640 V (base 5.593 V) | least squares on ln t | no: τ is baseline-sensitive; range now given |
| B-08, Fig. 2c points | 450 ms at 5.75 V; 17.5 ms at 6.15 V; 9 ms at 6.65 V | 450.3, 17.5, 9.0 | axis ticks | yes |
| Topic 2, Merz fit 1.7 K | 6.8 ms, 0.42 V, 5.65 V, rms 0.097 | 6.82, 0.420, 5.647, 0.097 | refit | yes |
| Topic 2, RC with base fixed | τ 60 ms, Vc 5.75 V, rms 0.17 | 60.6, 5.750, 0.169 | refit | yes |
| Topic 2, Merz fit 35 K | 1.1 ms, 0.75 V, 5.34 V, rms 0.135 | 1.15, 0.742, 5.345, 0.135 | refit | yes |
| B-06, Fig. 2d t0 (5-100 K) | 3.2 ... 1.4 ms | 3.16, 2.73, 2.87, 1.38, 1.11, 0.96, 1.25, 1.44 | axis ticks | yes (1.7 K value read from the figure) |
| B-06, Eb/kB | 1.7 K; 34 K | 1.74 K; 34 K | Δln t0 / Δ(1/T) | yes |
| B-06, high-voltage floors | 7-9 ms, about 2 ms | same | figure page 22 | yes |
| B-03, branch ratio at 5.6 V | about 40 | about 30 (1.74e5/5.6e3) | Fig. 2a markers | no; corrected |

Other refit rows of Topic 2 were not recomputed.

## 3. Quotations

`build_claims.py --paper` on the 30 claim texts: 26 exact; C-01, C-04 and C-07 match as words only (symbols); B-04 not found because of the formula and the ellipsis, and was checked by hand against page 4. Record lookup (`verify_citations.py`): 14 match; C-001 differs only in year (arXiv 2020, journal 2021). No location errors found in the Critical or Major claims.

## 4. Consistency

`claims.json` was built from the registry and blocks; verdicts, severities and confidences agree with the synthesis table (checked by the validator).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-06 (with B-05, B-07) | tc at equal level falls on warming and the threshold drops, as activation predicts | only in part | answered in block and I-1 | — |
| C-08 | C3 symmetry forbids a dipole, so chiral scattering remains | no | answered in block and I-2 | — |
| B-08, B-09, B-11 | the line capacitance may be small, so RC is negligible | yes: Fig. 2b behaviour added | answered with evidence | — |
| B-10 | polarization flat while kinetics vary | yes, in B-10 | none | — |
| A-07 | the paper says "attributed" and notes complex stacking occurs | yes; the abstract says "confirmed" | none | — |
| C-02 | quadratic and exchange-odd checks are the usual ones | yes | none | — |
| C-05 | the main text says only "good" | yes; the abstract says "outstanding", a headline wording that must be weakened | none (Major kept) | — |
| D-01, D-02, D-03 | gate-offset control is still control of the signal | yes, as the supported narrower reading | none | — |

No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 2b levels slightly off; one τ quoted for a baseline-sensitive fit | 5.690/6.090/6.577 V; τ 65-90 ms | group_B, synthesis, figure | B-06 | no |
| 2 | Fig. 2b jump at 6.58 V coincides with the pulse end; not disclosed | stated; treated as an upper bound | group_B, synthesis, methods, figure | B-06, B-08 | no |
| 3 | "Rxx stays flat early, as expected if the gate has barely moved" is not diagnostic within the trace noise | replaced by the falling-edge comparison with Fig. 2a | group_B, synthesis | B-06, B-08 | no |
| 4 | RC limitation worded as fact in B-05 | worded as of unknown size | group_B | B-05 | no |
| 5 | Branch ratio at 5.6 V | about 30 | group_B | B-03 | no |
| 6 | Title said to assign chiral scattering | title refers to chiral Bloch electrons | synthesis | C-08 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (what ref. 24 reports) and C-013 (what ref. 10 reports). No verdict or severity rests on either.
