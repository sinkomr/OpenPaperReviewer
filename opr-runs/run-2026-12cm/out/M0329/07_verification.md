# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

No source was found in error.

Valid: C-001, C-002, C-003, C-004, C-006, C-007 (6 sources). The record lookup (`verify_citations.py`) gave 6 matches and reported the correction notice on C-001. Quotations and the statements attached to them were checked against the copies downloaded in this run; C-001, on which the Contradicted verdict of F-03 rests, was reread at the passages on field sweeps, the S-to-vortex transition and the vortex-state focus. The publisher copy was not retried (HTTP 403 earlier); the published text and correction remain unread. The C-006 quotation was extended to the sentence part that names the higher-order modes, which is what C-12 uses. Ref. 47 is named only as not read; no statement rests on it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-08, I-1: ratio at 2.73 GHz, half-widths 2/6/12 MHz | 4.6 / 4.1 / 3.7 | 4.6 / 4.8 / 4.0 | mean S / mean vortex, vector paths of Fig. 2(f) | 6 and 12 MHz: no; corrected |
| C-08: floor-subtracted | 5.6 / 4.9 / 4.3 | 5.6 / 5.9 / 4.8 | (S − 0.069)/(V − 0.054) | partly; corrected |
| C-08: near 2.72 GHz | samples 7.8, 7.9; about 8 | 7.2-8.0; 6.2 raw, 8.1 subtracted (±4 MHz) | same curves | yes |
| C-07: ratio at 2.84 GHz | about 11, 20 subtracted | 11.6, 20.3 | 1.770/0.153 (±6 MHz) | yes |
| C-08: decibels | 13 dB | 13.3 dB | 20 log10 4.6 | yes |
| C-14: simulated ratios | 3 at 2.73, 15 at 2.84 | 2.6 at 2.73, 57 at 2.744, 12 at 2.84, over 30 at 2.83 and 2.845 | thick curves of Fig. 2(f) | incomplete; corrected |
| C-14: imaging ratios | 2.6-3; 8 | 2.5; 7 | rms behind/before: 0.297/0.117; 0.449/0.063 | about; corrected |
| D-01: imaged transmission, S, 2.62 GHz | 0.36 | 0.23 | same method | no; now "roughly 0.2-0.4" |
| B-03: in-plane measures | 1.5, 2.6, 1.9 | 1.5, 2.7, 1.9 | 80/52; 40/15; 11.4/5.9 | yes |
| B-01: out-of-plane ratio | 8.6 | 8.6 | 89/10.3 (values not re-digitised) | yes |
| D-04: film resonance at k = 1.82 rad/µm | 2.57 GHz | 2.572 GHz | sqrt(2.84² − 5.317² × 0.205/4) | yes |
| B-08: exchange field at A = 4.2 pJ/m | 22.1 mT | 22.0 mT | 2 × 4.2e-12 × (19.9e6)² / 1.511e5 | yes |
| Methods: CoFeB exchange length | 4.4 nm | 4.39 nm | sqrt(2 × 16e-12 / (µ0 × 1.15e6²)) | yes |

## 3. Quotations

All 46 claim texts were matched by script: 44 exact; B-01 and D-04 were not found because of a hyphenated line break ("outof-plane", "out-ofplane") and are verbatim by hand check of the abstract and the Fig. 3 caption.

## 4. Consistency

`claims.json` was built from the registry and the blocks. After the changes below, the synthesis table was rewritten for B-02, C-06, C-14, E-04 and E-05; no other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | "Weakly modulated" is a comparison; the vortex-state bands stay close to the bare film | in part | verdict raised to Supported (no severity) | Fig. 4(b) and Sec. p. 5-6: vortex fundamental starts just above the bare-film resonance (2.57 vs 2.53 GHz) against 2.71 GHz for the S state; the comparison holds although the in-plane field is still sizeable (kept under B-03) |
| B-03 | The text names the out-of-plane figures (±89, about ±10 mT) | yes | none: the in-plane depth is not covered by them and the conclusion says "strength" or "depth" without a component | — |
| C-06 | The same sentence names 2.73 and 2.84 GHz; each stop band lies inside a passband of the other | no | verdict raised to Supported (no severity) | Abstract; Sec. p. 5 (both transmit at 2.62 GHz); Fig. 4 marked bands: the complementary function at the named frequencies is shown |
| C-08 | 8 is reached at the vortex minimum after background removal | yes, now with corrected numbers | none: processing and frequency are unstated, and at 2.73 GHz the plotted value is about 4 to 5 | — |
| C-14 | At 2.84 GHz all three methods, and the simulation at its own stop windows, give a factor near ten | in part | answered with evidence; confidence lowered to Medium; severity kept, since the complementary contrast needs both windows | — |
| E-01 | The finite-array simulation reproduces the S-state signal below 2.67 GHz; Ref. 26 established the mechanism with mode profiles | no (sub-2.67 GHz point) | answered with evidence; that objection dropped; Major kept for the missing mode identification in the S state | — |
| E-04 | The sentence concerns 2.7 and 2.8-2.85 GHz, where bands and data agree; low-frequency signal appears in the Fig. 2(f) simulation | no | severity lowered Major → Minor | Fig. 2(f), thick S-state curve, and Sec. p. 6: the frequency agreement stands; only the mode label lacks support |
| E-05 | The paper itself reports the static upshift of the fundamental mode | yes | severity lowered Major → Minor | Sec. p. 6, "upshifted by about 0.2 GHz": texture sets the gap frequencies either way; only the attribution to coupling strength needs a caveat |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 counted a relative statement as not shown | Supported, no severity | group_B, synthesis, methods | B-02 | yes: Partially Supported (Major) → Supported |
| 2 | C-06 did not credit the two named frequencies and marked bands | Supported, no severity; wording note in section 4; former I-2 removed | group_C, synthesis, methods | C-06 | yes: Partially Supported (Major) → Supported |
| 3 | C-08 ratios for 6 and 12 MHz windows | recomputed values | group_C, synthesis | C-08 | no |
| 4 | C-14 omitted that the simulation exceeds ten at its stop windows; imaging values | rewritten; confidence High → Medium | group_C, synthesis | C-14 | no |
| 5 | E-01, E-04 treated sub-2.67 GHz transmission as unexplained without noting that the finite-array simulation reproduces it | objection removed or narrowed | group_E, synthesis, methods | E-01, E-04 | no |
| 6 | E-04, E-05 rated Major | Minor; E-04 now blocked by E-01 | group_E, synthesis | E-04, E-05 | no (severity only) |
| 7 | D-01 imaged ratio | "roughly 0.2-0.4" | group_D | D-01 | no |
| 8 | C-006 quotation did not show higher-order modes | quotation extended | citations.json, ref_52 | C-12 | no |
| 9 | Cross-references made stale by the above; findings renumbered I-1 to I-3 | updated | group_A, methods, synthesis | — | no |

Final sweep: no source was marked as an error, so none needed removing from the phase files.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-004 was read as an abstract; C-001, C-002, C-003, C-006 and C-007 as preprints. F-03 rests on the preprint of Ref. 26, whose published, corrected text may differ.
