# Verification log

Done in a fresh context: yes
Web access: yes (record lookups run in this phase; source texts were the copies downloaded in this run)

## 1. Sources

No source was found in error. None of the three unverified sources (C-025, C-026, C-027) carries a negative verdict.

Valid: C-003, C-009, C-010, C-011, C-012, C-013, C-014, C-019, C-020, C-021, C-023, C-024 (12 sources). All 15 records matched in `verify_citations.py`. Supporting passages were searched for in the downloaded text of C-003, C-009, C-010, C-011, C-012, C-013, C-014, C-019, C-021, C-023 and C-024; C-020 rests on the recorded abstract quotation and its record match. Read at full-text level as recorded, as arXiv versions where the table says so.

## 2. Numbers

The review's scripts were rerun. Their printed values match the quoted ones unless noted.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04 | 5.6 nm⁻², 0.41 µB (0.36–0.50) | 5.56 nm⁻², 0.41 (0.36–0.50) | A = (√3/2)(0.428)² = 0.1586 nm²; 9/1.02 = 8.82; 8.82×0.1/0.1586; 2.0, 2.3, 2.8 / 5.56 | yes |
| C-04 | 3–4 times | 3.4–4.3 | 1.4/0.41, 1.8/0.41 | yes |
| C-04 | hexagonal-cell reading ≈1.2 µB | 1.24 (1.08–1.51) | n = 5.56/3; 2.0–2.8 / 1.85 | yes; range added |
| C-04 | 8 µB/nm² needed for 1.5 µB | 8.3 | 1.5×5.56 | yes |
| C-01 | r = 1.00, 6%, 0.93; dc slope 1.12–1.14; divisor 49 nm | same | `fwd.py`, `dc.py` | yes |
| C-01 | edge peaks 2.1–2.7 µT, predicted 2.0 | 1.8–3.4 µT, 1.95 | `edge.py` profiles | no; corrected. The script also mis-detects the scale bar (429 px/µm; about 145), so its widths and lobe areas are wrong; none was quoted |
| D-01, I-2 | 139, 161, 167, 192 nm; 14, 90, 128, 166 T/m | same | `null2.py` (`null.py` is an earlier version with other settings) | yes; the digitized Fig. 3c gives 137 nm, now disclosed |
| D-05 | processed Fig. 3b ≈170 nm, "close to Fig. 3c processed the same way" | 173 nm; Fig. 3c as published 137 nm | `v_size.py` | numbers yes, comparison wrong (see 6) |
| E-01, E-02 | paper 0.67, 0.81, 0.80, 0.96–1.00 | same | `rev2.py` | yes |
| E-01, E-02 | uncoupled grains 0.41–0.92, 0.95–1.00 | 0.10–0.46 (first two pairs), 0.66–0.97 (next three) | `v_adj.py` | no (see 6) |

## 3. Quotations

All claim texts were compared mechanically with the paper's plain text by `build_claims.py --paper`; 26 of 30 matched exactly. A-01 (numbers and symbols), B-02 (split by a page figure), B-05 and D-05 (end-of-line hyphens in "normal-to-plane" and "non-negligible") were checked by hand and are verbatim. Quotations in the synthesis were checked against the paper's text by eye.

## 4. Consistency

Blocks, synthesis appendix and `claims.json` agree after the changes; `claims.json` was built from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 (Critical) | Adjacency in Fig. S7 is far above what unconnected switching gives, especially early on | no; the review's null was not matched to the data | verdict lowered to Partially Supported; severity to Major | Figs. 4, S7 and p. 5: 67% and 81% of new area touches old at 4% and 9% old coverage, against 10–46% for the matched nulls; so reversal is not at random places, though wall motion is not shown |
| F-01 (Critical) | Neighbour-correlated reversal and same-order sizes are both shown | partly | verdict lowered to Partially Supported; severity to Major | Figs. 3, 4, S7: a narrower, compatible-with form stands |
| E-01 (Major) | The sentence reports predominance along edges, which the data show | no | severity to Minor, confidence to Medium | p. 5, Figs. 4, S7: predominance holds and exceeds chance; what remains is a missing null and omitted fields |
| E-04 (Major) | The claim is a qualitative reproduction; S8 shows contiguous growth | partly | verdict to Partially Supported; severity to Minor | p. 5, S VII, Fig. S8; no conclusion rests on a quantitative match |
| F-02 (Major) | The sentence is a physical rationale in the conclusions, not a measured result | no | severity to Minor | p. 5, Conclusions: no other result depends on it; a "may" would fix it |
| D-01 | The paper notes that sensor size limits resolution (p. 4) | yes | none: the conclusions go on to ignore it | — |
| D-05 | Fig. 3c does look coarser than Fig. 3b | yes, but with a wrong comparison | verdict and severity kept; reasoning corrected | — |
| C-04, C-05 | "Per unit cell" might mean the three-layer cell | yes | none; range for that reading added | — |
| F-03 | The difference from the Cr films is visible | partly | verdict kept; "blocked by" removed, text revised | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The adjacency null differenced binarized images (Fig. S7 thresholds the difference image), had 2–4 times the data's old coverage in the first two steps, and used half the dilation used on the data. "Uncoupled grains give the same signature" was false for the early steps | Null rebuilt with matched area fractions; random-placement test added; Topic 4, Groups E and F and the synthesis rewritten | 03 E, F; 05; 06 | E-01, E-02, E-04, F-01, F-03 | yes: E-02 Unsupported/Critical → Partially Supported/Major; F-01 Unsupported/Critical → Partially Supported/Major; E-04 Unsupported/Major → Partially Supported/Minor; E-01 Major → Minor |
| 2 | D-05 compared the filtered random map with the reconstruction filtered a second time | Compared with the reconstruction as published (173 against 137 nm) | 03 D; 06 | D-05 | no |
| 3 | Edge-signal peak range too narrow | 1.8–3.4 µT; supported Ms range stated as order 2–4 µB/nm² | 03 C; 06 | C-01 | no |
| 4 | Null-test pipeline not reproducing the authors' size for Fig. 3c was not disclosed | Disclosed | 03 D; 05 | D-01 | no |
| 5 | F-02 severity overstated | Minor | 03 F; 06 | F-02 | severity only |
| 6 | Transport coercive field given only as the figure reading | Quoted text value added | 03 B; 06 | B-06 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-025 (ref. 25, abstract only; lattice constants not seen, not used for the recalculation), C-026 (ref. 26, abstract only; the V moment it may report was not seen, so C-05 rests on C-003), C-027 (MuMax3, record only; checklist).

Limit of this check: the rebuilt adjacency null is still a simplified model written in this phase, with no spatially correlated switching fields and no drift between scans.
