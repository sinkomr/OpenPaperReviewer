# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Kuijf et al., arXiv:2511.13475 | abstract | error | misattributed | year changed from 2026 (date of v3) to 2025 (arXiv record); statement unchanged |

Valid: C-001 to C-008 (8 sources). Records looked up with `verify_citations.py`: all nine match after the C-009 change (one lookup failed on one run and matched on the next). Quotations rechecked against the saved copies of C-001, C-003, C-006, C-008, C-009 and, for C-004, C-005, C-007, against abstracts fetched again from OpenAlex. C-002's quotation was confirmed in the saved copy. Sources cited in phases 1 to 6 all have an entry.

## 2. Numbers

Recomputed with independent scripts: matrices digitised again from the images embedded for Fig. 4, using the colour bar embedded for Fig. 5; C built by photon-by-photon recursion; Eq. (28) refitted by projected gradient with columns summing to 1.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Fidelities at η = 0.90 (SP, LP th, NN) | 95.3, 81.9, 93.5 % | 95.4, 81.8, 93.4 % | mean over n = 0..7, columns normalised | yes |
| Fidelity sweep, LP th, η 0.85–0.95 | 87.7, 85.0, 81.9, 78.2, 74.0 | 87.6, 84.9, 81.8, 78.1, 74.0 | same | yes |
| Fidelity sweep, NN | 90.6, 92.3, 93.5, 94.0, 93.8 | 90.6, 92.2, 93.4, 93.9, 93.6 | same | yes (≤0.2) |
| Mean T_cc sweep, LP th / NN | 0.585–0.485 / 0.680–0.848 | 0.584–0.485 / 0.679–0.844 | n = 0..29, stated extension | yes (≤0.004) |
| Sensitivity of that sweep to the extension | — | n = 0..15 only gives the same NN means; SP shifts by about 0.015 | refit without extrapolation | — |
| Sensitivity to the constraint | — | non-negativity alone gives NN 0.847 at η = 0.90; the paper's 0.806 is matched with columns summing to 1 | refit | — |
| T66 (NN) over η | 0.33–0.81 | 0.33–0.80 | refit | yes |
| Fit residual at η = 0.90 | 7–14 % | 7.0, 13.1, 13.8 % | relative Frobenius | yes |
| Limit on F_m, m = 2..5, η = 0.90 | 0.653, 0.525, 0.405, 0.332 | same | max over c = 0..28 of C_cm / Σ_{n<30} C_cn; unchanged for 16 or 60 photon numbers | yes |
| Limit at η = 0.95 | 0.768, 0.651, 0.530, 0.414 | same | same; at η = 0.925 m = 4, 5 still exceed (0.464, 0.353) | yes |
| NN F_m in Fig. A5 | 0.672, 0.58, 0.48, 0.38 | 0.67, 0.58, 0.485, 0.38 read from figure | — | yes |
| T_syn C vs nominal; measured vs T_syn C | 99.6 %; 95.4 % | 99.6 %; 95.3 % | Table I errors, remainder on diagonal | yes |
| P(≥8 given n = 9), measured / nominal | 0.64 / 0.39 | 0.65 / 0.39 | digitised | text changed to 0.65 |
| Mean outcome at n = 7 | 6.29 / 5.72 | 6.27 / 5.72 | digitised | text changed to about 6.3 |
| B-01 count rate | 440 kHz | 440 kHz | 10 MHz × (1 − e^−0.045) | yes |
| B-05 noise RMS | 0.784 mV | 0.784 mV | AR(7) impulse response | yes |
| B-06 dark probability, 100 ns | 1e-5 | 1e-5 | 100 s⁻¹ × 100 ns | yes |
| MLP accuracy at 200k, Fig. A3 | about 71 % | about 71 % | read from figure | yes |

## 3. Quotations

All 33 claim texts were matched against the paper's text: 27 exact, 1 as words only (B-06), 5 not found by the script (A-03, D-02, D-03, E-05, G-04). A-03, D-02, D-03 and G-04 match once line-end hyphens are removed; E-05 contains a formula and was checked against the page. No quotation was changed.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and `claims.json` after the changes below; `claims.json` was rebuilt from the registry and the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (was Major, I-2) | The claim says only that TC can be evaluated against Π, which is so. Table I is labelled synthetic and no experimental number rests on it. | no | verdict changed to Supported; finding kept as a note | Sec. III.B: the synthetic map "is distinct from the operational photon-number response", which "is reconstructed independently using QDT"; Sec. III.C: the split into C and T is left "undetermined". Fidelities, T_eff and F_m come from Π measured on real waveforms, so each conclusion stands whether or not T_syn C matches it. |
| D-03 (Major) | The claim is worded as fidelity "to the nominal detector response", and Sec. III.C says deviations may be absorbed into the inferred readout. | partly | answered in the block; severity kept, confidence lowered to Medium | The wording makes the value conditional but gives no uncertainty, and the gain runs from 3 to 20 points over η = 0.85–0.95. |
| E-01 (Major) | The maps are stated to be relative to C_ref, with the same caveat in Sec. III.C. | partly | answered in the block; kept | The caveat is raised for LP NN against SP; the Conclusion repeats 53.3 % to 80.6 % without it, and the F_m limit shows that no T reproduces the NN data with C(28, 0.90). |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-01 judged a capability statement as failing for a comparison the claim does not say was made | Supported, severity none; I-2 removed from Major and kept as a note | group_D, synthesis, claims.json | D-01 | yes: Partially Supported, Major → Supported |
| 2 | D-03 confidence High although the severity rests on a judgement experts might weigh differently | Medium | group_D, synthesis, claims.json | D-03 | no |
| 3 | Authors' reply not addressed | added to D-03 and E-01 blocks | group_D, group_E | D-03, E-01 | no |
| 4 | C-009 year | 2025 (v3 2026), status corrected | citations.json, synthesis | D-05 | no |
| 5 | Two digitised values | 0.65; about 6.3 | group_D | D-01 | no |
| 6 | "Not measured" and one plain-language sentence were loosely worded; different test sets for the MLP values not said | reworded | synthesis | C-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error other than the corrected form of C-009. `05_methods.md` records that Phase 5 changed no verdict; that statement refers to Phase 5 only.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Sources read only as abstracts (C-004, C-005, C-007, C-009) are marked so.
