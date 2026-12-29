# Verification log (done in a fresh context)

Done in a fresh context: yes (the checker had the phase files and sources, not the reasoning that produced them)
Web access: yes

## 1. Sources

No source ended as error or could not open. The APS page of ref. 55 refused access in an earlier phase and was not retried; its published abstract was read from the OpenAlex record.

Valid: C-001 to C-012 (12 sources). Records matched by `verify_citations.py` (12 of 12). C-001 to C-011 were checked against the saved full texts of the arXiv versions; C-012 against its arXiv abstract page.

Bookkeeping changes to the table: C-008 and C-010 given their publisher DOIs (the arXiv records are dated 2024, so the year did not match); supporting quotations of C-003, C-009 and C-011 replaced with ones that state the point they are cited for; C-012 added for ref. 32, whose date the synthesis mentioned without an entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01 | ~10³ less time | 1.2–1.6 × 10³ | 35² = 1225; 40² = 1600 | yes |
| B-05 | branch slope ~150 meV per V/nm | ~150 (E1), ~130 (band insulator) | (21.8−12.3)/(0.077−0.014); (25−10.7)/(0.367−0.256), read from Fig. 3d | yes |
| B-05 | δD/ε0 ~0.02 V/nm, ~3 meV | 0.02; 3 | 3/150 = 0.02; 0.02 × 150 = 3 | yes |
| B-03 | gap ~3.5 meV below peak | 3.3–3.4 | ED Fig. 6c: 19 − 15.5; 29 − 25.7 | yes |
| C-04 | 21 meV ≈ 240 K; kT 1.3–1.7 meV | 244 K; 1.29, 1.72 | 21/0.08617; 0.08617 × 15, × 20 | yes |
| F-05 | ħ⁻² is surplus | surplus | (e²/ω)·v²·δ·d²k/(2π)² has units C²/(J s) = S | yes |
| C-02 (figure) | "no peak, only a flat spectrum", change "abrupt" | not so | Fig. 2g at 400 dpi: rounded step remains at 15 K; half-height ~18, 17.5, 14, 13 meV at 5, 10, 15, 21 K | no, corrected |
| D-03 (figure) | shoulder ~1/3 of maximum in both devices | ~1/3 Device 1, ~1/5 Device 2 | Fig. 2e,g; Fig. 3b; ED Figs. 5, 8 | partly, corrected |

## 3. Quotations

All 40 claim texts were compared with the paper's text. `build_claims.py` matched 36; D-05, E-01, E-02 and G-05 matched once line-break hyphens were ignored. All are verbatim; page locations agree with the PDF.

## 4. Consistency

`claims.json` was built from the registry and blocks with `build_claims.py --write` (0 problems), and the synthesis table was updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 | The sentence describes a uniformly layer-polarized state, which has one gap; domains of two polarities are a different thing | no | verdict raised to Supported (Major removed); domains moved to E-04 | p.11, Fig. 4: the claim is about the state as defined, and it holds |
| E-03 | Transport excludes the topological states, a layer-polarized state gives one gap, resistance falls on both sides of D = 0; "hallmark" does not claim uniqueness | in part | verdict lowered to Supported (Major removed) | p.11, Fig. 2d, Fig. 4: the splitting with the insulating transport is the LAF signature; what remains concerns the identification (E-04) |
| E-04 | Same as E-03, plus earlier work on tetra- and pentalayer | in part | none; kept Major, answered with evidence: spin not measured, mixed domains not tested, pentalayer only | — |
| C-02, C-03 | Fig. 2g: the edge moves down step by step while the band-insulator edge does not | no | answered with evidence (curves pivot near 19–20 meV); description corrected; confidence High → Medium; severity kept | — |
| D-03 | A shoulder is not a peak and is below the stated 50% threshold | no | answered in the block; confidence High → Medium | — |
| B-05 | The main text states the broadening cautiously; the correlated nature rests on transport and temperature contrast | no | severity lowered Major → Minor | p.6, Fig. 2d,f,g: no headline or substantial conclusion depends on the attribution |
| F-03 | The comparison is limited to resonance energies and their evolution; no D-to-Δ mapping is claimed | no | severity lowered Major → Minor | p.12 and Methods (Optical conductivity): the qualitative pattern, which the conclusion uses, stands |

The E-03 and E-04 split is a judgement that experts might weigh differently.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-02 judged the model sentence for something it does not say | Supported; domain alternative moved to E-04 | group_E, synthesis, methods | E-02 | yes: Partially Supported/Major → Supported |
| 2 | E-03 narrowed although the paper's transport and Fig. 4 answer the alternatives for the claim as worded | Supported; "blocked by" removed | group_E, synthesis | E-03 | yes: Partially Supported/Major → Supported |
| 3 | E-04 listed as blocked by E-03 | Block rewritten with the authors' reply and its limits | group_E, synthesis | E-04 | no |
| 4 | Fig. 2g described as flat at 15 K with an abrupt change | Gradual movement of the foot of the edge and pivot described | group_C, synthesis | C-02, C-03, C-05 | no (confidence Medium) |
| 5 | Shoulder size overstated for Device 2 | Values given per device | group_D, synthesis | D-03 | no (confidence Medium) |
| 6 | B-05 severity too high | Minor | group_B, synthesis, methods | B-05 | severity only |
| 7 | F-03 severity too high | Minor | group_F, synthesis | F-03 | severity only |
| 8 | 19 meV called unverified | Confirmed from the published abstract; G-04 confidence High → Medium | group_G, ref_55, synthesis, citations | G-04 | no |
| 9 | H-03 block stated what unopened works report | Reworded as the paper's attribution | group_H | H-03 | no |
| 10 | Verification line "partial" with no unverified source | "all" | synthesis, run.json | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources the review cites. Limits: published full texts were not opened (arXiv versions read); the correction to ref. 25 was not read; most of the paper's own reference list was checked for records at most or not at all; Supplementary Table 1 was not available; the D-08 novelty search was not repeated.
