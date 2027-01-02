# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Chung et al., Soft Matter 3, 1163 (2007) | abstract | error | unsupported | patched: no longer cited for the wettability trend (B-05, B-06) |
| C-003 | Lama et al., Soft Matter 21, 7125 (2025) | abstract | error | unsupported | patched: "water" removed (F-01, deep-dive on [9]) |

Valid: C-001 (1 source; full text, Eq. 1.1). Records of all three match (verify_citations.py). Abstracts of C-002 and C-003 were re-read at OpenAlex. No new open-copy search: Phase 4 logged one.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, I-1 example | Π 0.46; point (0.52, 1.0) | 0.44; (0.50, 0.96) | 20(1 − cos 12°); ×1.14; ×2.2 | no, corrected |
| C-04 shift if r → 1 | ≤ 20 mN/m | 21 | 0.19 × 110 | yes |
| C-07 excess at r = 1.14, 1.05 | 0.93, 0.9 | 0.93, 0.90 | 2.2/1.14 − 1; 2.0/1.05 − 1 | yes |
| C-09 limit of fit | 1.52 | 1.51–1.53 | r(1 + 4 max δ/L), L 120–125 | yes |
| C-12 | 40%, 17%, 33% | 40%, 17%, 33% | 18/45; 10.2/60; 4 × 10.2/120 | yes |
| C-02 example | 0.33γ, 0.19γ | 0.33γ, 0.19γ | θY = 45°, r = 1.14 | yes |
| D-05 printed form | 3.35; 8.1; "0.6 to 8" | 3.35; 8.1; unbounded at pole | Eq. 3 with listed p̂ | range wrong, corrected |
| D-05/D-06 logistic form | 1.81, 1.89, 1.15 | 1.81, 1.89, 1.15 | logistic with listed p̂ | yes |
| A-08 Bo | 0.08–0.29 | 0.083–0.285 | ρgR²/γ, R = 0.78 mm | yes |
| A-11 diameters | 1.6–3 mm | 1.6–4.6 mm | spherical cap, 2 µL, 111° to 12° | no, corrected |
| A-02 r | 1.36, 1.29, 1.19 | 1.36, 1.29, 1.19 | sinusoid arc length, A = 6 µm | yes |
| A-09 loss | 8–15% | 7.5–15% | (2 − V)/2 | yes |

Figure values rechecked by eye on renderings: Fig. 2(e–g) (αR up to 2.2 at r = 1.14), Fig. 5(b–e) (traces give about 7, 3.5, 1.2 and 0.8 cm/s against 2.9, 1.8, 0.6, 0.4), Figs. S6–S10.

## 3. Quotations

All 49 claim texts were matched with build_claims.py against the plain pdftotext extraction: 44 exact, 3 as words only (A-06, A-10, B-03), 2 not found (D-03, E-06; no Critical or Major). All five were checked against page renderings and agree. Locations corrected: C-07 (the quoted wording is the abstract's; Sec. IV words it differently) and C-13 (p. 1, not p. 2).

## 4. Consistency

No claim differed between blocks and synthesis table before the corrections. claims.json did not exist; it was built from the registry and the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 (Critical) | Only αRΠ ≈ rΠ is claimed; δ is openly a residual; αR largest at low Π is stated | partly | answered with evidence | — (there αR ≈ 2r, Fig. 2g) |
| C-05 (Critical) | Sec. II D gives the isotropic baselines y = x/r | no | answered with evidence | — (lines not drawn; within 16% of diagonal) |
| C-07 (Critical) | Fitted curve at r = 1.05 peaks near 11% | no | answered with evidence | — (not the low-γ regime the claim names) |
| C-02 (Major) | rΠ is only an empirical axis | yes | none | — |
| C-03 (Major) | αRΠ is only a plotting variable | yes | none | — |
| C-06 (Major) | αR − r does grow with r and wetting | yes | none | — |
| C-09 (Major) | Text itself says αR is largest as rΠ → 0 | yes | none | — |
| C-12 (Major) | 20% refers to the dotted fit | partly | answered with evidence | — |
| C-13 (Major) | Fluids of different chemistry give similar αR | yes | none | — |
| D-06 (Major) | RMSE 0.11 is stated; regimes survive | partly | answered; Major kept (headline rule for a narrower form) | — |
| E-01 (Major) | Static αR of the Silwet solutions is in Fig. 4a | no | answered with evidence | — (Π co-varies; flat surface orders the same way) |
| E-04 (Major) | Wrinkled is faster in every moving pair | yes | none | — |
| E-08 (Major) | αR for these liquids is known from Figs. 2, 4a | no | answered with evidence | — (confounded with Π) |
| F-02 (Major) | The map estimates αR | yes | none | — |
| A-10 (was Major) | Fig. S8 shows only the initial spreading stage; reading may be up to 100 s | no | verdict Contradicted → Unsupported, severity Major → Minor | Fig. S8 caption (SI p. 7); Sec. II D, p. 3: a later plateau is possible; the drift 2.0–2.3 changes no trend |
| A-11 (was Major) | SI sizes are a slip; images carry scale bars | partly | severity Major → Minor | Figs. 2(a), S5: sizes fit 2 µL; αR is a ratio and drops span many periods, so every conclusion stands |
| D-05 (was Major) | Eq. 3 is a misprint; Fig. 4(b) is the fit | partly | severity Major → Minor | Fig. 4(b), p. 6: a corrected logistic form with the listed p̂ gives its isolines, so a correction to the equation leaves conclusions standing |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-10 overstated: the record shown is only the initial spreading stage | Unsupported, Minor | group_A, synthesis, methods | A-10 | yes |
| 2 | A-11 severity; diameter range omitted the 12° case | Minor; 1.6–4.6 mm | group_A, synthesis | A-11 | no (severity) |
| 3 | D-05 severity; "0.6 to 8" wrong | Minor; wording fixed | group_D, synthesis | D-05 | no (severity) |
| 4 | Legend finding was a misreading: Fig. 2 brightens colours with r | Removed | group_B, synthesis, extraction | B-05 | no |
| 5 | C-002, C-003 over-attributed | Statements narrowed | group_B, group_F, ref_9, citations | B-05, B-06, F-01 | no |
| 6 | C-05 example arithmetic | (0.50, 0.96) | group_C, synthesis | C-05 | no |
| 7 | Replies the paper offers were not addressed | Added | group_C, group_D, group_E, synthesis | C-04, C-05, C-07, C-12, D-06, E-01, E-08 | no |
| 8 | A-02 implied the ranges were inconsistent | Reworded to upper bounds | group_A | A-02 | no |
| 9 | Two claim locations | Fixed | registry | C-07, C-13 | no |
| 10 | Issue list | Old footprint issue (A-10, A-11) moved to minor points; sliding issue renumbered I-5 | synthesis | — | no |
| 11 | Citation verification "partial" although every cited source was opened | "all" | synthesis, run.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-002 and C-003 were read as abstracts only; the paper's relation vs ∝ 1/R⊥ attributed to [9] could not be checked, and no finding rests on it.
