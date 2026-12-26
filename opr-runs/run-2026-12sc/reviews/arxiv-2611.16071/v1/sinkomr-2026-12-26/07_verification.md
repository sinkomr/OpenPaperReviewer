# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Chibotaru et al. 2000 | metadata | could not open | — | kept as unverified; no finding rests on it (D-09 is judged from the paper and C-010) |
| C-014 | JCGM 100:2008 | metadata | could not open (not opened) | — | kept as unverified; methods benchmark only |
| C-015 | Wilkinson et al. 2016 | metadata | could not open (not opened) | — | kept as unverified; methods benchmark only. The record lists an addendum (doi:10.1038/s41597-019-0009-6), which no statement depends on |

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-010, C-011, C-012, C-013, C-016, C-017 (13 sources).

Record lookup: 15 matches, 1 entry without a DOI or arXiv identifier (C-017). Recorded quotations were matched against the local copies; C-011 was re-read as its abstract on OpenAlex and C-016 in a plain-text extraction of the arXiv PDF. The passages of C-003, C-004, C-005 and C-012, which Major findings cite, were read in context. The dataset DOI in C-017 returned 404.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01 | B_eff at 14 T, 2.01°: 1.26 T | 1.264 T | 14 sin 2.01° / (1 − 0.00312 × 196) = 0.491 / 0.3885 | yes |
| D-01 | 6 K 2.01° curve reaches 2.10 T | 2.09 T | Fig. 3b cropped and enlarged; the thick yellow curve ends just short of 2.1 T | yes (now 2.09) |
| D-01 | 2.10 T needs 15.4 T | 15.4 T | root of 0.00652 B² + 0.03507 B − 2.09 = 0 | yes |
| D-01 | rms 0.021 (α = 0), 0.028 (α = 0.00312) | 0.021, 0.028 | rerun; varied normalisation, range and nearest-parallel angle | yes, but not robust (see 6) |
| D-01 | without 2.0°: 0.019, 0.016 | 0.018, 0.016 | same | yes |
| C-03 | margins 2.8, 2.2, 0.8 µA | same | 11.8 − 9.0, 9.6, 11.0 | yes |
| C-03 | B⊥ 0.42 T; 0.3 T at 8.6 T | 0.419 T; 8.60 T | 12 sin 2°; 0.3 / sin 2° | yes, for the nominal angle |
| C-05 | about 44 % of coloured area beyond data | 43 % | pixel check of map edge against trace ends, angles 1.3–90° | yes (now 43) |
| E-04 | rms 0.27 µA (22.6°), 5.5 µA (90°) | 0.27, 5.50 | Fig. 4b currents read from the image against digitised Fig. 2a | yes |
| E-07 | contour currents 5.3–6.8 µA | 5.28–6.83 | interpolation of Fig. 2a | yes |
| D-05 | 61 nm at 0.55 T | 61.3 nm | √(2.07×10⁻¹⁵ / 0.55) | yes |
| D-10 | 63 mT | 62.8 mT | 24.4 mT / 0.3885 | yes |
| D-02 | 2.0° about 0.07 above others at 0.25 T | 0.08 | α = 0 recomputation | yes, within reading accuracy |

## 3. Quotations

All 39 claim texts were compared mechanically with the plain-text extraction by `build_claims.py`: 31 exact, 3 matching as words only (B-03, C-05, C-06), 5 not found (A-01, C-02, D-05, F-02, F-04). The five were checked by hand against the text: they are split in the extraction by a column break, a figure caption, a footnote, reference superscripts or the radical sign, and no wording differs.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. The synthesis table was updated for C-05, D-01 and E-04; `validate_review.py` checks the three against each other.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 | p. 1–2 call the margin estimated and relative to an onset measured at low perpendicular field, and p. 2 states the assumption | yes, in I-1: the abstract and summary drop the condition | none (Partially Supported, Major). The B⊥ = 0.42 T comparison now carries the angle caveat | — |
| F-03 | Parallel-field photon counting at 5–6 T is already known (refs. 13, 14), and the paper supplies the orientation guidance | partly | answered with evidence: those results reach 5–6 T on other devices, not 12–14 T; Major kept | — |
| C-05 | The caption says "interpolated"; the uncovered area lies where the current has already fallen below the trace ends, far under the photon onset | no | severity lowered, Major to Minor | Fig. 2a: every 4 K trace but 2.0° ends at 4.5–5 µA and falls with field, against the dashed onset at ∼9 µA. The guidance on angles for any usable current is unchanged |
| D-01 | The paper says the 2.0° trace deviates and may be misaligned (p. 3); α is phenomenological; B⊥ dominance is claimed without it | partly | verdict lowered, Contradicted to Unsupported; severity lowered, Major to Minor | p. 3: α "accounts empirically", and "Small angular misalignments may also contribute"; p. 4 summary states the common B⊥ dependence without α. D-02 holds at α = 0, so every conclusion stands after the figure and the α sentence are corrected. The 6 K range is not answered and stays reported |
| E-04 | Eq. 1 with a bias that follows the current scale gives exactly the claimed link; the sixfold fall in amplitude rules out a fixed bias | no (the block allowed for a fixed bias) | answered with evidence and text corrected; Partially Supported, Major kept (headline claim standing in a narrower form: to 3 T, orientation and bias rule unstated); confidence High to Medium | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "Recomputed, α worsens the 4 K collapse" depends on the normalisation (own first value: 0.059 to 0.057) and on the nearest-parallel angle (1.3°: 0.023 to 0.017) | statement replaced by the dependence; verdict and severity revised | group_D, synthesis, methods | D-01 | yes: Contradicted to Unsupported; Major to Minor |
| 2 | The maps of Fig. 2b, c start near 1.3°, not the labelled 2.0°; not noted | added as a possible cause and as a caveat on B⊥ at 12 T | group_D, group_C, synthesis, methods | D-01, C-03 | no |
| 3 | Unmeasured map area rated Major without saying what currents it concerns | severity and reasoning revised; 44 % to 43 % | group_C, synthesis, methods | C-05 | severity only |
| 4 | E-04 allowed for pulses at a fixed bias, which the sixfold fall in amplitude excludes | alternative and summary rewritten; confidence Medium | group_E, synthesis | E-04 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (ref. 19 is about antivortices; a remark in D-09, which does not depend on it), C-014 and C-015 (benchmarks for uncertainty and data availability in the methods topics).
