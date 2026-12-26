# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Yohannes et al. 2023 | full_text | error | other | patched: the quotation had dropped "non-" from "non-superconducting"; statement (A-07) unchanged |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-009, C-010 (9 sources). The record lookup matched all 10. Quotations were compared with the copies the review had read (C-001 by eye, its two-column layout defeats a text match).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, median of Fig. S7 +0 MHz titles | 48.15 ns | 48.15 ns | median of 20 titles | yes |
| B-01, sampling of Fig. S7 | draft: assumed 30 points, 10 ns-80 us | 19 points, 8 ns-32 us, 5 per decade | marker positions in the PDF; refit matches titles to about 2 ns for 19 of 20 | no, replaced |
| B-01, B-05, exponential fit of model trace | about 21-26 ns | 23 ns at median parameters; per-qubit median 22 ns | Eq. (S16), c = 0, on the recovered times | replaced |
| B-01, threshold times (new) | - | 1/e about 55 ns; below 0.1 about 75 ns | median of per-qubit log-time interpolation | - |
| B-05, envelope model time | 28.9 ns | 28.9 ns | 1/(kappa_r/2 + 1/24.6 us) | yes |
| B-06, dephasing needed | 21 to 48 ns at 6e7 s^-1 | 23 to 48 ns | Lindblad on recovered times | start value replaced |
| A-03, Purcell limit at idle | 0.5 ms | 0.52 ms | kappa_r (g/D)^2 = 1.9e3 s^-1 | yes |
| A-06, tolerance | 8.32-12.48; finite line 8.0-12.4 MHz | same | 10 x 50/R0; Eq. (S5) scan | yes |
| C-02, temperatures | 30.6, 28.0-33.2, 35.8 mK | 30.6, 28.0-33.2, 35.8 mK | h f / (k ln((1-p)/p)) | yes |
| D-04, lifetime needed | about 2.4 us | 2.4 us | 1 - exp(-0.4/tau) = 14.84/95.97 | yes |
| D-04, Purcell decay | about 20 us, 2% | 21 us, 1.9% | 200 MHz (assumed), g 5.9, kappa_r 8.6 | yes |
| D-04, +/-200 MHz lifetimes | 6-24 us | 4.5-23.8 us, median 14.6 | Fig. S7 titles | no, corrected |
| B-07, detuning ranges | 2.13, 0.63 GHz | same | g sqrt(kappa_r x 1 ms) | yes |

## 3. Quotations

All 30 claim texts were matched by script: 24 exact, 2 as words only (A-06, C-03), 4 not found (B-05, D-03, E-03, E-04). All six were checked by hand against the text and are verbatim, split by line or page breaks. The quotations in the D-04 block and of Fig. 4 values agree with the paper.

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json`, which was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | The claim is about Purcell decay through the dissipator and isolation from external circuitry; flat off-resonance T1 and on-chip loads show both. No claim of zero coherence cost is made; a dissipator-free control is optional for it. | no | verdict lowered to Supported; finding removed | p. 3 (T1 nearly frequency independent beyond about 500 MHz), Fig. 2a, Fig. S8, Fig. 1c, Eq. (2) |
| B-01 | 48 ns is approximate and defined by a stated fit; the raw points fall to 1/e at about the same time; the fit's limits are disclosed. | no: the draft's "property of the fit more than of the decay" did not survive the raw points | verdict lowered to Supported; finding removed, kept as a note | SM IV B ("approximately described by the exponential fit"), SM VI and p. 4 (distortion may bias the fit), Fig. S7 +0 MHz points (1/e median about 55 ns) |
| C-02 | p. 4 states the assumptions; the word is "effective". | yes | none: the abstract omits the assumptions and the two preparations give 30.6 and 35.8 mK | - |
| D-02 | p. 4 and the conclusion say leakage removal is on Q0. | yes | none: the abstract's "over multiple transmon qubits" covers leakage removal | - |
| E-02 | Twenty qubits on seven lines behave alike; no extra port or control is needed. | yes (strongest reading) | none: one chip, unstated selection, no full-array or coherence data | - |

Severity changes: A-03 Major to none; B-01 Major to none (both by verdict, as a Partially Supported headline claim must be Major).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-007 quotation reversed the source's meaning | quotation fixed | citations.json, 06_synthesis.md | A-07 | no |
| 2 | A-03 judged on a control the claim does not need | verdict revised | group_A.md, 05_methods.md, 06_synthesis.md, claims.json | A-03 | yes, Partially Supported to Supported |
| 3 | B-01 overstated; assumed time sampling was wrong | rewritten from recovered points | group_B.md, 05_methods.md, 06_synthesis.md, claims.json | B-01 | yes, Partially Supported to Supported |
| 4 | Model-trace fit values used assumed sampling | recomputed | group_B.md, 06_synthesis.md | B-05, B-06 | no |
| 5 | "Secondary bump" stated for all resonant traces | "many" | group_B.md | B-03 | no |
| 6 | +/-200 MHz lifetime range | 4.5-24 us | group_D.md | D-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none.
