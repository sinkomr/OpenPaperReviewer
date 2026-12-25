# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Yue et al. 2019 | abstract and introduction | error | unsupported | patched: the review said "surface magnetization"; the source has a ferromagnetic axion insulator with surfaces set by crystal symmetry and magnetization direction |
| C-011 | Wan et al. 2026 | metadata | could not open | — | stays unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-010 (9 sources). `verify_citations.py` on the citations table gave 11 record matches, with a correction notice on C-006 (not opened). The quotations of C-001 to C-010 were found in the preprint texts retrieved earlier in this run. The three reference records whose lookup was rate-limited in Phase 1 ([28], [44], [48]) were found by DOI lookup.

## 2. Numbers

No Critical or Major finding and no Contradicted verdict exists. Five review numbers were recomputed, using the review's scripts.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03, node energies at V = ∓1 | +0.014, −0.015 | top gap centre +0.014, bottom −0.015 | diagonalization, Nz = 21, at M̄ | yes |
| B-05, ξ at η = 0.02 and 0.005 | 7.29, 8.27 | 7.29, 8.27 | Eq. (8), Lx = 40, Lz = 30, E = 0.05; edge column, layers 1–15 | yes |
| B-01 and D-09, marker | C(0) = 0.832, sum 1.0000; 0.795 at E = 0.6 | same | Eq. (7); 21 and 60 layers, 31×31 | yes |
| §4, ρxy from Fig. 4 at Γϕ = 1 | 0.35 (E = 0.3), 0.6 (E = 0.01) | 0.35, 0.62 | σ read as (1.03, 1.38) and (1.0, 0.78); ρxy = σxy/(σxy² + σxx²) | yes |
| §4, σxy with Ly in place of Weff, E = 0.3 | about 1.3 | 1.32 | ρxx = 1.38/(1.03² + 1.38²) = 0.466; × 80/99 = 0.377; 0.348/(0.377² + 0.348²) | yes |

Further checks made here: ∓1.0151 puts both nodes at E = 0; with it the E = 0.6 marker total on 40 layers is 0.779 (0.804 at ∓1); at E = 0.01 the Ly substitution gives σxy ≈ 1.15; six-terminal runs at E = 0.05 on 144×24 bars gave 0.93 (Lz = 7) and 0.88 (Lz = 11) with Weff, 1.22 and 1.35 with Ly. The bare surface weight 0.978 quoted in the old A-03 block gave way to the direct result.

## 3. Quotations

All 39 claim texts were compared with the paper's text: 27 exact and 8 matching as words only (symbols). Four were not matched by program (A-04, A-07, C-04, D-10) and were checked by hand: each differs only by line-break hyphenation. Locations checked against the text. The Fig. 6 caption statement used by D-07 is as the review reports it.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks after the changes. No mismatch with the synthesis table remains.

## 5. Defence pass

There is no Critical or Major finding. The severity choices were re-read against the rubric.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 (was Partially Supported, Minor) | The potentials are written "≃ ∓1"; values within 2% align the nodes | no | verdict raised to Supported | Sec. II and Fig. 1 caption ("≃", "≈"); ∓1.0151 aligns both nodes, so the claim holds as written |
| B-05 | ξ is quoted at the stated η and size, and reproduces exactly | yes | kept Partially Supported, Minor (a missing dependence on broadening); confidence High → Medium, since experts may weigh it differently | — |
| C-05 | The width follows the cited formula [C-002]; L is a detail | partly | kept Partially Supported, Minor; block now states the side-gap point and the cited formula | — |
| C-05, could it be Major? | Side facets are gapped below \|E\| ≈ 0.1, so Ly would give σxy ≈ 1.15 at E = 0.01 and C-03 would need narrowing | yes, now | stays Minor: in the reviewer's bars Ly overshoots 1 (1.22–1.35 at E = 0.05) and Weff approaches it (0.88–0.93). This rests on small bars with assumed probe geometry | — |
| D-04 | Fig. 4c shows finite σxx for the clean device | yes | none; Unsupported, Minor | — |
| D-07 | App. C says the finite-device response is examined separately by transport | yes | none; Partially Supported, Minor | — |
| Hall resistance not quantized (C-05, E-01) | The paper states that conductivities come from inverting ρ (Sec. IV) and claims quantized conductivity | yes | none; no headline claim needs narrowing | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-03 judged the claim as if V were exactly ∓1 | Supported; kept as a note | group_A, synthesis, methods, claims.json | A-03 | yes: Partially Supported/Minor → Supported |
| 2 | Source [C-009] misdescribed | reworded; citation marked corrected | group_B, group_E, checklist, synthesis, citations.json | B-08, E-02 | no |
| 3 | [C-003] statement on ρxy read as if about this setting | said to concern that source's own model | group_C, synthesis | C-05 | no |
| 4 | C-05 missed that Weff counts gapped side facets at low E, and that the formula is the one in [C-002] | both added | group_C, synthesis, methods, citations.json, ref_24 | C-05 | no |
| 5 | D-09 did not test the potentials as a cause of 0.795 against 0.76 | added the 0.779 result | group_D, synthesis, methods, claims.json | D-09 | no |
| 6 | B-05 confidence | High → Medium | group_B, synthesis, claims.json | B-05 | no |
| 7 | Methods omitted the small-bar dependence on Lz | added | methods | C-05, D-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (the paper's method reference for the layer marker and ΔT). No verdict rests on it; both quantities were recomputed. The counts after verification are 35 Supported, 3 Partially Supported, 1 Unsupported; 4 Minor, none Major or Critical.
