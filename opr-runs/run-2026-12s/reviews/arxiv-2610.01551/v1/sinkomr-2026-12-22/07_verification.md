# Verification log

Done in a fresh context: yes
Web access: yes (partly: vendor specification pages were blocked by network settings)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | MPMS3 sensitivity specification | none | could not open | — | kept, marked unverified; no verdict rests on it |

Valid: C-001 to C-007 (7 sources). C-001 text and Figs. 3 and 5 re-read; C-002 abstract and introduction; C-003 to C-007 abstracts re-fetched and quotations matched. Records of C-001 to C-007 matched by identifier (C-006 after one rate-limited attempt). C-002 is cited for a 1% volume change that it states from its own refs 6 and 7. A web search summary agreed with the order of magnitude in C-008, but no specification page was opened, so it stays unverified.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, I-1, 200 K | 45° 0.0088; range 0.0051–0.0071 | 0.0086–0.0088; 0.0050–0.0071 | Fig. 2a re-read at 700 dpi; mean (0.0071+0.0051)/2 = 0.0061 | yes |
| B-03, I-1, 350 K | 45° 0.0020; range 0.0033–0.0037 | same | Fig. 2a re-read | yes |
| I-1 excess | ≈3 emu/mol, 5×10⁻⁴ µB | 2.7, 4.8×10⁻⁴ | (0.0088−0.0061)×1000; /5585 | yes |
| B-03, Topic 2, 20 K peak | 1 kOe peak departs from mean | not diagnostic | 0.040cos²40° + 0.012sin²40° = 0.0285 against 0.029 | no; removed |
| B-07 | S2a 0°, 90° near zero; Fig. 2a 0.003–0.006 | same | figures re-read | yes |
| I-3, Topic 1 mass and moment | 2.6 µg, 1.8×10⁻⁹ mol, 4×10⁻⁹ emu | same | 3.5×10⁻⁷ cm³ × 7.34 g/cm³ / 1411.6 g/mol; ×2 emu/mol | yes |
| I-2, E-03 volume step | 0.1–0.15% | ≈0.13% | 2×0.0035/9.06 + 0.008/15.56 | yes |
| B-05 | 3.6, 6.4, 6.4 emu/mol | same | 1.28×0.0028×1000; 0.2×0.0032×10⁴; 0.1×0.0032×2×10⁴ | yes |
| B-11 χ0 sign | curve matches −5.4×10⁻⁴ | curve pixels 0.0097, 0.0068, 0.0052, 0.0034 at 100–300 K | computed with −: 0.0096, 0.0067, 0.0051, 0.0034 | yes |
| C-05 | factor ≈24 | 24.3 | 8500/350 | yes |
| A-02, D-04 | 3.244, 3.4776 Å; Al6 5.01 Å | same | from Table S2 | yes |

## 3. Quotations

All 43 claim texts were matched mechanically: 42 exact. C-03 was not found only because the caption hyphenates "Temperature-dependent" across a line; checked by hand, verbatim.

## 4. Consistency

No difference between scrutiny blocks and the synthesis table was found before the changes below. `claims.json` was rebuilt from the registry and blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 (Critical) | Mounts differ and backgrounds were not subtracted, so absolute values are not comparable; only the step matters | partly | answered with evidence: the step argument does not depend on offsets | — |
| D-05 (Critical) | Structure and magnetism change in the same temperature window | yes (D-06, E-04) | none | — |
| E-03, E-04, E-05 (Critical) | T′ is orientation dependent and the lattice changes nearby | yes (I-2) | none | — |
| E-06 (Critical) | Temperature tunes the distances | yes (block: no independent control) | none | — |
| B-02 (Major) | Reproduced on two platforms | yes | none | — |
| B-04 (Major) | Worded "suggestive" | yes | none | — |
| B-07 (Major) | Different mounts without subtraction give different baselines | no | verdict changed to Cannot Evaluate; severity kept | SI, Fig. S2 caption states no subtraction; the controls still cannot be compared quantitatively |
| B-09 (Major) | A secondary trend on which no conclusion rests | no | severity lowered to Minor | Results p. 5 and Fig. 2b: the field-sensitivity argument rests on the step size; abstract and summary do not use a T′ shift |
| B-10, B-14 (Major) | Offered as suggestions | yes | none | — |
| C-01 (Major) | A broad, weak slope change is visible near 310 K | no | wording narrowed; verdict and severity kept | — |
| D-01, D-06, D-07 (Major) | Seen on warming and cooling | yes | none | — |
| E-07 (Major) | No symmetry change is shown | yes | none | — |
| E-08, E-09 (Major) | Worded as opportunity | yes (blocked by E-03, E-04) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-07 called Contradicted, though differing baselines do not show that offsets were applied | Cannot Evaluate, Medium confidence | group_B, synthesis | B-07 | yes |
| 2 | B-09 rated Major | Minor; moved to section 4 | group_B, synthesis | B-09 | severity |
| 3 | 20 K peak presented as further evidence, though within the angle tolerance | removed | group_B, methods, synthesis | B-03 | no |
| 4 | B-03 missed the offset-independent step argument and assumed the 0°/90° data correct when attributing the excess | added argument; attribution made conditional | group_B, synthesis | B-03 | no |
| 5 | "No identifiable feature" at 310 K overstated | "faint change of slope" | group_C, synthesis | C-01 | no |
| 6 | E-01 faulted as too broad although worded "typically" | Supported | group_E, synthesis | E-01 | yes |
| 7 | E-02 judged from abstracts alone | Cannot Evaluate | group_E, ref_8, ref_12, synthesis | E-02 | yes |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (instrument sensitivity), used in Methods Topic 1 and I-3 for the remark that the diffraction-size crystal's moment would be near or below instrument resolution. No verdict rests on it.
