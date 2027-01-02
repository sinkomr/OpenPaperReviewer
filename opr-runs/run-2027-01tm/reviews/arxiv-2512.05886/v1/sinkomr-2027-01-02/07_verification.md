# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open.

Valid: C-001 to C-007 (7 sources). All seven records match (Crossref or arXiv), and all seven supporting quotations were found in the copies read. The paper's other references are listed in the triage table as records only; no statement of the review rests on them. Checklist item P-17 is marked in the file as unverified judgement and cites no source.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, I-2 | 75→85 and 75→95 eV: 0.33–0.37 and 0.64–0.71 period | 0.33–0.37, 0.64–0.71 | 0.5123 √(hν − 4.5 + V0) × c/2π, V0 10–20, c 7.8–8.32 | yes |
| B-03 | c ≈ 12 Å needed for one period | 11.96 Å (V0 15) | 2π / Δk | yes |
| B-04 (new) | 75–115 eV about 1.3 periods | 1.33 | as above, c 8.32 | yes |
| B-03 | "A" curves match Fig. 1(d) near 0.6–0.65 of Γ–A | −0.26, −0.94, −1.10, −1.81 eV at 0.65 (drawn −0.25, −0.92, −1.10, −1.79) | pixel reading of Fig. 1(d) plus 0.22 eV | yes |
| B-06 | shift 0.22 eV | 0.22 | Γ tops in Fig. 1 against Fig. 2 | yes |
| D-02 | Γ–M inner slab band 0.29, 0.33, 0.38, 0.45 | same | green pixels in the embedded Fig. 4 image | yes |
| D-01 | Γ–K edge "within reading error" of the continuum, one weak exception at −0.6 eV | LV maximum at 0.33, 0.40, 0.46, 0.51 against continuum 0.27, 0.31, 0.35, 0.39 | smoothed MDCs of the embedded image, both polarizations | **no** |
| B-03 | Takane 70 = Γ, 90 = A as corroboration | their spacing is 0.5 period; the estimate gives 0.72 | as above | caveat added |

## 3. Quotations

All 25 claim texts were matched mechanically: 19 exact, 3 as words only (A-01, A-02, A-04), 3 not found (A-03, B-05, D-07). The last three were checked by hand and are verbatim across line and page breaks. The E-03 block's new quotation (p.4) and the Takane phrase added to A-03 were checked in the texts.

## 4. Consistency

`claims.json` was built from the corrected blocks; the synthesis table was updated to match. The group D verdict count was updated.

## 5. Defence pass

Severities below are the ratings after this pass.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (was Critical, Unsupported) | Along Γ–K a branch lies outside the continuum and follows a slab band | no; the review said the edge was on the boundary | verdict lowered to Partially Supported, severity to Major | Fig. 4(a), LV half, −0.3 to −0.6 eV. A narrower statement (candidate surface state along Γ–K) survives; kz independence is still not shown |
| D-02 (was Contradicted, Major) | Slab bands capture the weight along Γ–K | in part | verdict lowered to Partially Supported | Fig. 4(a), both halves; fails along Γ–M, Fig. 4(b) |
| B-03 | The 85 eV curves are computed at an intermediate kz; only the label is wrong | no | answered: accepted for 85 eV, not for 95 eV; severity kept | — |
| B-04 (was Major) | The supplement covers more than a full period | no | severity lowered to Minor | Figs. S1–S2: persistence over kz holds without the Fig. 2 sentence; red-arrow weight lies above the Γ envelope of Fig. 1(d) |
| B-05 (was Major) | M and M′ differ at general kz; no conclusion uses the difference | in part | severity lowered to Minor | Fig. 2(a) red-arrow weight lies beyond both curves and Fig. 4 uses the projected continuum |
| A-03 | "Trivial" refers to surface states or to the chirality of a Dirac node | in part | answered; confidence lowered to Medium; severity kept | — |
| A-04 (was Major) | The sentence is motivation only | no | severity lowered to Minor (verdict kept) | Figs. 2–4: every conclusion is drawn from the paper's own spectra |
| B-07 | Blue features are assigned to kz broadening by the paper itself; Γ–K LV branch | in part | block updated with the branch; rating kept | — |
| C-01 | kz broadening is expected at these energies | yes | none (headline rule) | — |
| D-03 | 24 layers counts each Mg–Bi pair once | no | wording softened; rating kept | — |
| D-07 | Fig. S4 shows detached pairs | yes | none | — |
| E-03 | p.4 names an apparent inconsistency with previous studies | no; the review said none was named | block corrected; rating kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Γ–K momentum reading missed a branch outside the bulk continuum | new readings, new figure `figures/fig4a_lv_mirrored.png`, no Critical finding remains | group_B, group_D, synthesis, methods | D-01, D-02, B-07 | D-01 Unsupported→Partially Supported; D-02 Contradicted→Partially Supported |
| 2 | Severities that fail the rubric's test | B-04, B-05, A-04 to Minor | groups A, B, synthesis | B-04, B-05, A-04 | no |
| 3 | Layer count called a mismatch | depends on an unstated counting convention | group_D, methods, synthesis | D-03 | no |
| 4 | "No earlier discrepancy is named" | p.4 passage added | group_E, synthesis | E-03 | no |
| 5 | Takane assignment presented as firm corroboration; 85 eV overlay treated as wrong | caveats added | group_B, synthesis | B-03 | no |
| 6 | Takane's "topologically trivial origin" phrase not reported; A-03 confidence High | phrase added; Medium | group_A, ref_13 | A-03 | no |
| 7 | C-007 record year against arXiv identifier | journal DOI used; arXiv URL kept as the copy read | citations.json | D-07 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-002 to C-005 and C-007 were read as preprints. The lattice constant behind the kz estimate is a computed value or an assumed range, not a measurement. Figure readings are from the paper's images, not raw data.
