# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source is in error or could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-008 (8 sources). Records matched by identifier lookup (the reference texts for C-002 and C-008 were reported "title not found" for a formatting difference; titles agree by hand). Quotations matched in the PMC page (C-001), the arXiv PDFs (C-002, C-003, C-004, C-007, C-008) and the OpenAlex abstracts (C-005, C-006). No notice search beyond the lookup was made.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-1 fault shifts (first draft) | ∓0.13, ∓0.21, ∓0.29 (centroids) | same centroids; peak maxima 0 | the draft's model reset AB blocks to the host registry, so its peak maxima do not move; replaced, see §6 | no |
| D-02, I-1 fault shifts (now) | ±0.048, ±0.108, ±0.18 | same | random ±1 site steps, 60 gaps, 150 sequences, peak maximum | yes |
| D-02 mirror symmetry | I(2,1+δ) = I(1,1−δ) | holds | F(−k,−l) = F*(k,l); k mod 3; l mod 2; checked numerically on a random sequence | yes |
| D-02 uniform shear | −0.05, −0.10 | same | Δl = −kγ | yes |
| D-02 θ as shift | 0.09, 0.07, 0.03 | same | tan θ / tan 15° × 1/3 for θ = 4.2, 3.3, 1.4° | yes |
| D-04 gradient | about 7×10² m⁻¹ | 6.6×10² m⁻¹ | 2.8° = 0.049 rad over 74 µm | yes |
| C-06, I-5 signal ratio | 1:5:22 | 1:5.3:21 | 0.105, 0.56, 2.25 ×10⁻⁵ rad | yes |
| C-06 chance ordering | 1 in 3 | 1/3 | 2 monotonic orders of 6 | yes |
| B-07 separation | 66 µm | 65 µm | II (40, −52), III (−25, −55), ±5 µm | yes, within reading error |
| C-03 spread between fields | 12 and 9 points | 12, 9 | 49−37, 71−62 | yes |

## 3. Quotations

All 39 claim texts were matched against `paper_raw.txt`: 36 exact, D-02 on words (symbols checked by hand, verbatim), A-07 and D-08 not found because they are from the SI, where both were confirmed by hand. The S9e label is a subscript (P3₁2) in the PDF, and Fig. S9e shows the doubled cell. The Fig. S2 legend and caption conflict was confirmed on the page.

## 4. Consistency

No disagreement between blocks, synthesis table and `claims.json` after the rebuild.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 | "Shear" is the average registry shift of a faulted stack (p. 5) | now yes | answered: the paper assigns εyz, a strained state and gradients. A uniform c-axis strain plus shear could mimic the pattern only with a tuned ratio, and a sublattice cannot keep a c spacing different from its host | — |
| D-03 | Domains are accommodated by the shifts in S7 | yes | none | — |
| D-04 | θ differs between spots, hence a gradient (SI 3.4) | yes | none | — |
| E-01 | Kerr rotation probes σxy(ω), and it differs between places of different stacking | no | verdict lowered (Unsupported to Partially Supported), severity lowered (Critical to Major), confidence High to Medium | Results, p. 2 (same symmetry constraints as σxy), Fig. 1, refs. 20 and 21 (p. 4): a narrower statement about differing electronic response survives; reshaped bands do not |
| E-08 | B-07 shows something local sets the sign | yes | none | — |
| E-04 | Offered only as symmetry-allowed channels | yes | none: no term is written and the ingredients are not shown | — |
| D-06 | Alternating 02l contrast is not a tilt envelope (SI 3.5) | yes | none; faults remain unsimulated | — |
| D-07 | Hedged as "most likely"; SI says neither model is complete | yes | none: later conclusions rely on it | — |
| D-09 | III shows a much larger modulation (Fig. 3d) | yes | none | — |
| D-10 | θ and fractions are measured | yes | none | — |
| C-03 | The ordering holds in both fields of view (SI 3.2, Fig. S5d) | partly | severity lowered (Major to Minor) | SI 3.2 and Fig. S5d, p. S10: the order I < II < III, which later conclusions use, survives; what is missing is an uncertainty. The claim of scaling is judged under C-06 |
| C-06, E-03 | The trend is the same in two fields | yes | none: three points and a T-modulated quantity | — |
| E-02, E-05, E-07 | Stated as a route and supported by cited work | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The fault model behind D-02 reported peak centroids; its peak maxima, which a Voigt fit follows, did not move | New model with free site registry and peak maxima; added the mirror symmetry, the comparison with measured θ and the authors' likely reply | group_D.md, 06_synthesis.md, 05_methods.md | D-02 | no |
| 2 | E-01 rated as if nothing narrower stood | Rewritten; moved from Critical to Major; findings renumbered | group_E.md, 06_synthesis.md, citations.json | E-01 | yes |
| 3 | C-03 rated Major for a missing uncertainty | Minor | group_C.md, 06_synthesis.md | C-03 | severity only |
| 4 | Citation status given as partial although every source relied on was opened | all | run.json, 06_synthesis.md | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among those the review relies on. C-004, C-005, C-006 and C-008 were read at abstract level. The paper's other references were not relied on.
