# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001 to C-013 (13 sources). All 13 records match Crossref (`verify_citations.py`: 13 matches). All were read as arXiv preprints from the copies downloaded for this run. Each recorded quotation was matched in its source (C-011 across a column-break hyphen). The passages behind Critical and Major findings (C-003, C-004, C-005, C-009, C-010, C-013) were reread; for C-001, C-002, C-007 and C-008 a text search again found no treatment of dephasing.

Found on rereading C-011 and added (F-04): its abstract calls the spin–orbit effect on the electronic structure negligible.

Refs. 19, 20, 22, 23, 27, 30 and 35 of the paper were not opened. No verdict or finding rests on them; the exponents 1/2 and 3/4 are used as the paper states them.

## 2. Numbers

The refit was repeated with new code from a new vector export of page 6 (own path parser; dot sets taken from drawing order; axes from tick marks; red curves grouped and refitted with Eq. (1), residual 0.1–0.3% of cusp height).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Topic 2, published-curve p (1.1–1.3 GPa) | 0.29, 0.32, 0.38, 0.44, 0.42 | 0.29, 0.32, 0.38, 0.44, 0.42 | slope of ln Lφ against ln T | yes |
| Topic 2, published-curve Lφ(0.5 K) | 724, 729, 724, 739, 707 nm | 723, 726, 726, 736, 704 nm | refit of red curves | yes (≤ 3 nm) |
| Topic 2, data p and Lφ against window | tables | same to 0.01 and 1–2 nm | only with σ0 at the curve's value for four traces that have no point within 2 mT | yes, but the method was described wrongly (correction 1) |
| Same, nearest point as σ0 for those traces | — | 1.2 GPa p = 0.00, 0.29, 0.49, 0.69; Lφ 289–817 nm; others change ≤ 0.04 | as above | added |
| Topic 2, B² background | p = 0.49, 0.67, 0.75, 1.04, 1.08 | 0.49, 0.67, 0.75, 1.04, 1.08 | σ0 as above, free B² term | yes |
| B-03, curve below data | 10–60% beyond 0.1 T; 25–65% at 0.5 K, 1.2–1.3 GPa | −2% to 35% at 0.1 T, 14–65% at 0.2 T; 0.5 K: 30–35% at 0.1 T, 57–65% at 0.2 T | (data − curve)/(σ0 − data minimum) | partly (correction 2) |
| C-06, Lφ range by window | 360–590 nm (0.04 T), 344 nm at 1.05 GPa, 500–1250 nm (0.1 T), ±20–30% | 478–666 nm, 833–1245 nm, ±15–25%; 1.05 GPa not refitted | Topic 2 table | no (correction 3) |
| B-03 mean free path | l = 3.15 µm, Lφ/l = 0.22, τφ/τtr ≈ 0.1, 17 µT | same | l = vFτ; τφ/τtr = 2(Lφ/l)²; ħ/4el² | yes |
| B-03, sheet conductance | 3×10⁻⁵; 0.1–0.2 e²/h at 1.2–1.7 GPa | 3×10⁻⁵; 0.08–0.17 e²/h | σ × 1.7 nm ÷ e²/h | partly (correction 4) |
| B-05, Fig. 1e | zero at σ ≈ 27, α/σ 5.5×10⁻⁴ to 1.11×10⁻³ | same (points checked on the rendered figure) | slope 0.0020, 38 − 0.021/0.0020 | yes |
| D-07, I-2, relative cusp height | 8–25% | 9–17% (1.1–1.3 GPa, refit data), about 15% at 1.5 and up to about 35% at 1.05 GPa (read from Fig. 2) | cusp height/σ(0) | no (correction 5) |
| E-02, E-04, α and σ ratios | 3×10³, 5×10³ | 3.0×10³, 5.2×10³ | 1.8×10⁻²/6×10⁻⁶; 39/0.0075 | yes |
| F-02, F-03 | D = 0.071 m²/s; τφ 3.4–9 ps; 0.07–0.19 meV | same | vF²τ/2; Lφ²/D; ħ/τφ | yes |

## 3. Quotations

All 36 claim texts were matched by `build_claims.py`: 29 exact, 1 as words only, 6 not found. The seven not exact (B-04, A-05, C-07, D-04, D-05, F-06, F-07) were checked by hand against the text: the differences are symbol spacing, line-end hyphens and page or figure breaks. Quotations from the paper used in Critical and Major findings and in the defence passes were found at the stated pages.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks, and the synthesis table was compared with it by script. The only differences were the seven claims changed in this phase (A-05, B-03, B-05, C-04, E-02, F-01, F-02), and the table was updated. Topic 2 left out 1.05 GPa while C-06 quoted a refitted value for it (correction 3).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | Eq. (1) is offered only as an effective low-field description; high-field departures are expected | partly | verdict lowered to Partially Supported; severity Critical → Major; confidence Medium | p. 4, "effective phenomenological description of the low-field behavior": an effective length at a common procedure survives (p stays lower at 1.1–1.15 GPa for windows ≥ 0.04 T); absolute Lφ does not |
| C-04 | The text says p is "consistent with" electron–electron dephasing | no | verdict lowered to Partially Supported; severity Critical → Major; confidence Medium | p. 6: consistency holds for the authors' fit; mechanism and diffusion stay unshown |
| D-03 | Worded as "suggests" | yes (alternatives listed) | none | — |
| D-04 | p changes near Pc | yes | none | — |
| D-07 | Lφ and relative cusp height persist | yes (conducting fraction) | none | — |
| E-02 | Means coherence, and α's fall is reported openly | no | verdict Contradicted → Partially Supported; severity stays Major (the fall of α is unexplained and bears on D-07) | pp. 6 and 9: sign and Lφ preserved |
| A-05 | The 3D remark is set aside and unused | no | severity Major → Minor | p. 4 switches to the quasi-2D model; abstract and conclusion never use 3D |
| B-05 | "∝" is loose wording; proportionality holds across pressures | no | severity Major → Minor | Fig. 3c, p. 6: the relation the discussion uses is the across-pressure one |
| F-01, F-02 | Only a side estimate of E_SO uses τtr | no | severity Major → Minor | pp. 9–10 and p. 4: abstract results do not use it; strong SOC rests on Winter et al. |
| B-01, B-06, C-01, C-02, C-03, C-05, C-06, D-01, D-02, D-05, E-03, E-04, F-05, F-06 | as in each block's strongest reading | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Refit said σ0 was the measured zero-field value for all traces; four used the published curve's value | Method restated; sensitivity and free-σ0 behaviour added | 05_methods, 06_synthesis | B-03, C-03, C-05 | no |
| 2 | Range by which the curves miss the data | Restated with the field at which each figure holds; near-zero mismatch added | group_B, 06_synthesis | B-03 | no |
| 3 | Lφ ranges in C-06 did not match Topic 2; value for unfitted 1.05 GPa | Replaced by Topic 2 values; 1.05 GPa removed | group_C | C-06 | no |
| 4 | Sheet conductance range | 0.08–0.17 e²/h | group_B | B-03 | no |
| 5 | Relative cusp height 8–25% | about 9–35% | group_D, 06_synthesis | D-07 | no |
| 6 | Ref. 15's statement on spin–orbit coupling missed | Added to F-04; C-012 cited for the one-valley remark | group_F, ref_15, citations.json, 06_synthesis | F-04 | no |
| 7 | Defence pass (section 5) | Verdicts and severities changed; synthesis problems reordered | group_A, B, C, E, F, 06_synthesis, claims.json | A-05, B-03, B-05, C-04, E-02, F-01, F-02 | B-03, C-04, E-02 |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions were not opened; all readings are of preprints.
