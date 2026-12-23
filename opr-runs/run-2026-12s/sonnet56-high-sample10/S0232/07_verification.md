# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Henderson et al. 2023 (ref. 21) | full text | error | unsupported | F-01 had hopfion rings attributed to it; moved to a new source (C-016); monopole strings stay |
| C-011 | Milde et al. 2013 (ref. 10) | abstract | error | unsupported | same F-01 sentence |
| C-007 | Zheng et al. 2022 (ref. 66) | full text | error | unsupported | B-02: "metastable in simulations" reworded to what the source says |
| C-008 | Zhang et al. 2024 (ref. 67) | full text | error | unsupported | E-07: "without monopoles" reworded to "does not treat monopoles" |
| C-009 | Yu et al. 2024 (ref. 57) | abstract | error | unsupported | C-03 bimeron wording; "thin plate" and microscopy removed (D-06, F-05, ref_57); full text refused (403), not pursued |
| C-014 | Henderson et al. 2022 (ref. 56) | full text | error | unsupported | E-06: the reported transition is a square-lattice one; now stated |

Valid: C-002, C-003, C-004, C-005, C-006, C-010, C-012, C-013, C-015 (9 sources), and two added here, C-016 (ref. 5) and C-017 (ref. 32), both read in abstract.

Records: all 17 matched with `verify_citations.py` (two lookups that returned HTTP 429 on a repeat run had matched on the first). The DOIs of C-005 and C-008 first typed into `citations.json` in this phase were wrong and were replaced from the Phase 1 record list before anything relied on them. The ref. 39 correction named in `01_checklist_and_references.md` is a record notice with no statement resting on it, so it has no table entry; its DOI resolves to an author correction of ref. 39 in Crossref.

Access: quotations in `04_references/` were checked against the copies saved in this run; abstracts of C-009 and C-011 were fetched again from Europe PMC, that of C-013 from Crossref.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| group A, C-05, B-04, methods, I-2 | shortest sampled period along the beam about 0.7 µm | 0.70 µm at in-plane q0 only; 0.17 µm at the grid edge | 2π/(0.0052 sin 10°) = 6958 Å; edge q = 64 × 3.3×10⁻⁴ = 0.021 Å⁻¹, 2π/(0.021 sin 10°) = 1713 Å | **No**: corrected |
| group A, I-2 | 1.7×10⁷ unknowns, 5×10⁵ pixels | 1.68×10⁷, 5.1×10⁵ | 128×128×512×2; 31×128² | yes |
| group A, methods | illuminated volume ≈ 10⁹ × reconstructed | 1.4×10⁹ (1.2×10⁹ clipped to the face) | π×2000²×3000 µm³ / 27 µm³ | yes |
| I-6, group E | helix period 32 nm vs 121 nm | 32.0 nm; 120.8 nm | 4πA/D; 2π/q0 | yes |
| group E | Ms 6.6 × the measured | 6.61 | 1×10⁶ / (1900×10³/4π = 1.51×10⁵ A/m) | yes |
| D-02, D-03 | mean \|Q\| 0.20, 0.14, 0.03, 0.14 | 0.195, 0.136, 0.032, 0.14 (medians 0.185, 0.08, 0.03, 0) | Supp. Table I columns a–d | yes; the reading of column d was incomplete |
| D-05, I-4 | regions 36–40 nm, 2.5 voxels | about 30–53 nm, 2–3.5 voxels | Fig. 5 crop, 121 px = 140 nm; boxes and circles 26–53 px | partly: corrected |
| D-06 geometric note | 1 + 2 − 3 = 0 per hexagonal cell | three +1 and three −1 zeros | numerical winding numbers of a triple-q Bloch superposition | yes |
| A-04 | 2π/(3.3 µm⁻¹ × 128) = 14.9 nm | 14.87 nm | — | yes |

Figures looked at again: Figs. 3, 4, 5 and Supp. Fig. 2. Fig. 4 has ring-like domains joined to outer stripes, as E-01 says.

## 3. Quotations

All 43 claim texts were matched against the paper's text: 39 exact, 4 (A-01, A-04, F-02, F-05) with numbers and symbols ignored; those four were checked by eye and are verbatim apart from extraction of subscripts and symbols. None missing. Other quoted strings in the phase files that do not match the paper are quotations from outside sources or figure notes, apart from a bracketed edit ("eliminate[s] the structures") in Phase 0.

## 4. Consistency

`claims.json` was built from the registry and the blocks. No mismatch between blocks and the synthesis table; D-05's confidence was changed in both.

## 5. Defence pass

Each Critical or Major finding was also re-rated on the rubric's tests. No severity changed.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-06 | The body only suggests mediation (p. 4), with a trend and a simulation | partly | answered: the Abstract states it without the hedge (D-06, I-1) | — |
| D-07 | SM pp. 15–16 says vortices "may act" | no | answered: p. 5 states the lowering flatly, no energy computed | — |
| A-06 | The method paper was tested on phantoms and says reconstructions hold the structures common in the sample | partly | answered with evidence in I-2 | — |
| B-01 | Same; Fig. 3e shows a closed ring; phantoms show similar structures qualitatively | partly | answered: no phantom for skyrmioniums or bundles (I-2) | — |
| F-02 | "Across the equilibrium phase" describes the technique; no earlier report | yes | none: p. 6 places the Q = 0 objects in the 0.025 T disordered state only | — |
| B-02 | Ordering (p. 3) is a perturbation and the ordered reconstruction lacks the objects (p. 4); ref. 66 shows tilt decay | no | answered: separate preparations, no counts; summary reworded | — |
| B-04 | Fig. 2a shows the nested contours | yes | none | — |
| B-06 | SM p. 14 reports bound merons of opposite Q | yes | none: no Q is given | — |
| C-01 | Fig. 3, Supp. Fig. 2 and Fig. 4 agree | yes | none | — |
| C-03 | Polarity develops at merging points, as in ref. 57 | yes | none: p. 1 requires \|Q\| = 1/2 | — |
| C-05 | Depth slices of a 512-layer volume; the method paper showed depth-resolved defects | yes | wording corrected (depth sampling, no scale in Fig. 3) | — |
| D-02 | Ordered 0.025 T values are all ≤ 0.07; column d has median zero | partly | answered; strongest reading and summary corrected | — |
| D-03 | At fixed preparation the means move as claimed; panel e is a skyrmion-depleted slice (pp. 15–16) | no | answered with evidence; verdict kept (few regions, d and e disagree) | — |
| D-04 | Fig. 5b visibly has more complete skyrmions than 5a | yes | none: no total charge is tabulated | — |
| D-05 | Fractional charges are physical (ref. 32, cited p. 2) | no | answered with evidence (C-017); confidence High → Medium | — |
| E-01 | Fig. 4b, c show a ring around a core; "similar" transitions | yes | none | — |
| E-07 | Disorder is in the simulation and in cited literature (refs. 56, 68) | yes | none: not varied here, no dynamics | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "Shortest sampled period about 0.7 µm" holds only at in-plane q0 | stated as 0.7 µm at the lattice peak, 0.17 µm at the detector edge | group_A, B, C; 05; 06 | A-02, B-04, C-01, C-05 | no |
| 2 | I-2 said Figs. 2 and 3 have depth structure of tens of nm; Fig. 3 has no depth scale | Fig. 2a 72 nm, Fig. 3 no scale | 06, 05, group_C | C-05 | no |
| 3 | I-2 left out the method paper's statement that structures common in the sample appear | added, with the limit of its tests | 06 | A-06, B-01 | no |
| 4 | D-02/D-03 treated column d as contrary and the field trend as unseparated | means, medians and panel e stated | group_D, 05, 06 | D-02, D-03 | no |
| 5 | Region size for vortex charges | 30–50 nm, 2–3.5 voxels | group_D, 05, 06 | D-05 | no |
| 6 | D-05 did not face the cited work on fractional charges | ref. 32 added; strongest reading "not shown to be" a vortex charge | group_D, 05, 06, ref_32 | D-05 | confidence High → Medium |
| 7 | Hopfion rings attributed to C-001 and C-011 | ref. 5 added | group_F, ref_05 | F-01 | no |
| 8 | Source overstatements or omissions (C-007, C-008, C-009, C-014) | see section 1 | group_B, C, D, E, F; ref_56, 57, 66 | B-02, C-03, D-06, E-06, E-07, F-05 | no |
| 9 | B-02 summary said no perturbation experiment | separate preparations, no counts | group_B, 06 | B-02 | no |
| 10 | Small wording: Fig. 3b has two compact and one elongated region; "crystal" for "sample"; Appendix C mentioned a search for published critiques with no record | corrected or removed | group_C, 06 | C-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Five of the 17 were read in abstract only (C-009, C-011, C-013, C-016, C-017). Several of the others were read as preprints of the published versions (URLs in `citations.json`).
