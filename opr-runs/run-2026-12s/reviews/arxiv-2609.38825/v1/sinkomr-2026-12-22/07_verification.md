# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records of C-001 to C-009 match on identifier lookup (9 of 9). Sources were read from the arXiv copies downloaded in this run; quotations were matched against those texts.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Devereaux and Hackl 2007 | full_text | error | other | quotation was not verbatim (the word "theoretical" was dropped across a column break); replaced, source still supports its use |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009 (8 sources).

C-001 was checked beyond the quotation: its Fig. 5 was compared with Fig. 1b of the paper. Bands near 380, 500, 550–600, 640 and 725 cm⁻¹ and a plateau to about 775 cm⁻¹ correspond to 47, 62, 68–75, 80 and 90 meV with a plateau to 96 meV. The finding holds. The same source assigns them to multiphonon processes, and its highest first-order mode in Table S1 is 367.50 cm⁻¹ (385 calculated).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04, B-08 | optical 33.8–45.3 meV; 2ω 67.7–90.5 | 33.81–45.27; 67.6–90.5 | linear spin waves with Table S1, K = 50 µeV | yes |
| B-06 | saddle (0.62, 0.37)π at 82.3 meV; M at 88.3 | same; 82.29, 88.26 | zeros of the gradient of 2ω_op on a grid | yes |
| B-06 | form factor vanishes at M | only if the two diagonals are projected equally | F(M) ∝ Λ₂ − Λ₁ | no: corrected |
| C-03 | parallel detection: maxima ±55.6° | ±55° for op+op; maximum along b for the ac+op edge | q-sum of \|F\|² in two energy windows | in part: corrected |
| C-03 | unpolarized: maximum along b | along b | same | yes |
| C-03 | about 400 at +55° against 70 | 395 against 85 (op-ac); 315 against 70 (op-op); extinction 90° from the maximum | Fig. 1e read again | no: corrected (the two bands had been mixed, and the extinction angle was wrong) |
| B-07 | ≤ about 0.03 meV; about 300 times below 10–15 meV | 4 × 7.7 µeV = 0.031 meV; 320–490 | only J⊥ terms couple the layers; generous bound | yes |
| B-09 | 7.7 µeV, not 3.9 | 7.72 and 3.86 | 115.8 µeV/T × 0.4 T / (4 × 1.5) and half of it; bonds counted once, 4 diagonal neighbours per Cr | yes |
| E-05 | envelope 0.89, 0.73, 0.60 at 0.5, 0.8, 1.0 T | 0.890, 0.731, 0.598 | [1 − (B/2.1)²]² | yes |
| E-05, E-04 | line half-way near 0.45 T, floor by 0.8 T | same | Fig. 4c read again | yes |
| D-02, D-03 | one phonon to 2.0, one to 0.3; drops 40–65 % | A3g 2.0, A1g 0.27; 0.60, 0.46, 0.35 | Fig. 2c,d read again | yes |
| A-04 | 91–96 meV | 91.1–95.5 | 2 × 367.5 and 2 × 385 cm⁻¹ | yes |
| E-01 | ratio 14–19 | 19 at 0.1 mW, about 14 at 1 mW | Fig. 3d | yes |

## 3. Quotations

All 36 claim texts were matched against the paper's text: 29 exact, 1 as words only (C-04), 6 not found by the script (B-02, B-05, B-06, D-04, E-04, E-05). The six were checked by hand against the text: each is verbatim and correctly located; the misses come from superscripts, hyphenation at line ends and interleaved figure labels.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and `claims.json` after the rebuild. `claims.json` was rebuilt with `build_claims.py`. Also corrected: the Phase 1 record-check sentence (the lookup of [28] had succeeded on retry) and the record-check line of `ref_54.md`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 (Critical) | bands respond unlike phonons in polarization and at high field; lower edge at 46 meV matches | partly | answered in the block; kept | — |
| D-04 (Critical) | bands fall further than phonons and stay low while phonons recover (Fig. 2c,d) | no | answered in the block; kept; confidence High → Medium (judgement experts may weigh differently) | — |
| F-01 (Critical) | exciton studies read static alignment, not the dynamical correlator | yes | kept: blocked by A-04 and D-04 | — |
| B-01 | unadjusted positions do lie near two measured bands, and the shift is stated | partly | verdict Contradicted → Partially Supported; severity Critical → Major | p. 4, "Aside from a ∼ 10 meV shift"; a narrower form stands (positions, not line shape), so the headline rule gives Major |
| C-03 | an oblique polarization selection in detection would give a one-sided pattern from the same vertex | partly | verdict Contradicted → Unsupported; severity Critical → Major; confidence Medium | p. 8 describes excitation optics only and Eq. S12 keeps the outgoing polarization free; the claim may be true but is not shown. A repeat with a defined analyzer would supply the evidence; A-04 does not fail on this alone |
| E-05 | the text says the peak falls before Bsat because of detuning | no | severity Major → Minor | p. 7, "The peak diminishes before Bsat"; only the caption needs correcting |
| F-03 | it is an outlook proposal, and the thin limit is called demanding | no | severity Major → Minor | p. 7, Outlook, "reaching the atomically thin limit is demanding"; all results stand with a caveat, and the missing assignment is counted at A-04 |
| D-01 | the residue is acknowledged (p. 4) | partly | kept Major: the Abstract says "vanishes" | — |
| E-04 | the text attributes the faster decay to detuning | yes | kept Major: "identical" and the confirmation drawn from it do not stand | — |
| B-07 | J⊥ is treated as phenomenological (SI S8) | yes, with the larger value | kept | — |
| A-01, A-03, B-02, C-04, D-02, D-03, E-01, E-06 | no passage of the paper answers the objection | — | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-01 rated Critical although a narrower form stands | Partially Supported, Major | group_B, synthesis, claims.json | B-01 | yes |
| 2 | C-03 omitted that an oblique detection selection reproduces the pattern; counts and angles misstated | Unsupported, Major, Medium; numbers corrected | group_C, synthesis, methods, claims.json | C-03 | yes |
| 3 | B-06 said the form factor vanishes at M in general | stated the condition | group_B, synthesis | B-06 | no |
| 4 | E-05, F-03 severity too high | Minor | group_E, group_F, synthesis, claims.json | E-05, F-03 | severity only |
| 5 | A-04, D-04 did not answer the field-selectivity reply | added | group_A, group_D, synthesis | A-04, D-04 | confidence of D-04 |
| 6 | C-008 quotation not verbatim | replaced; status corrected | citations.json, ref_23, synthesis | B-10 | no |
| 7 | record-check statements out of date | updated | phase 1, ref_54 | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none.
