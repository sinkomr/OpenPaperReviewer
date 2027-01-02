# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened at the level recorded in `citations.json`.

Valid: C-001 to C-013 (13 sources). Record lookup (`verify_citations.py`): 13 match (C-008's reference was compared with the record title by eye: the same). Quotations found in the downloaded full text for C-001, C-002, C-003, C-004, C-008, C-010, C-013, and in the abstract (OpenAlex) for C-005, C-006, C-007, C-009, C-011, C-012. C-006 was raised from abstract to full text (Europe PMC, PMC3190625). C-002's layer table (parity and gap) was read on the page image; C-003's phase values and unit note were read in its text.

Two blocks described references [6], [9] and [10] without their having been opened; those descriptions were removed.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-1 | Fig. 4c, 18 points per edge | same within 1° and 2 nm | own digitisation of the embedded figure, separate square fit for overlaps | yes |
| D-02, I-1 | outer r = −0.32, p ≈ 0.2; ρ = −0.18 | r = −0.31, p = 0.22; ρ = −0.19 | Pearson, Spearman, permutation | yes |
| D-02, I-1 | inner r = −0.62, p ≈ 0.007; ρ = −0.28, p ≈ 0.25; r = −0.40 without 160 nm | −0.62, 0.0075; −0.27, 0.28; −0.40 | same | yes |
| D-02 | rises in 8 of 17 steps (outer), 6 of 17 (inner) | 8 (9 if the 13.5 and 14.4° pair is not tied), 6 | neighbours in order of width | yes, within reading error |
| D-03 (added) | three narrowest 49/43° against 20/14° | 49.2/42.9 against 20.5/14.4 | means; exact rank-sum over C(18,3) = 816, two-sided p ≈ 0.03 and 0.02 | yes |
| B-01, B-03, I-3 | Fig. 2f: 54/39, 32/21, 30/9° at 11.6, 14.5, 17.4 nm | same within 1° | figure at 3× embedded resolution | yes |
| C-01, I-2 | 1e-7 A; 7e-7 T; 1.5e-7 N/m; 6e-4° | 1.02e-7; 6.8e-7; 1.5e-7; 5.8e-4° | formulas in C-01 | yes; plotted values are 4.2–5.0 orders larger |
| E-03 | ξ ≈ 105 nm; exp(−w/ξ) = 0.22, 0.09, 0.009 | 105 nm; 0.219, 0.089, 0.0095 | ħvF/(Δ/2) | yes |
| A-06 | 4 QL gap 5 meV, non-trivial at 2 and 4 QL | same | Liu et al. table | yes |

The estimate is robust: raising tip moment and Q tenfold and lowering k threefold gives about 0.2°, still below the plotted values.

## 3. Quotations

All 29 claim texts were matched against the paper's text by `build_claims.py`: 25 exact, 1 as words only (D-02), 3 not found (B-01, E-05, F-02). The four were checked by hand; they differ only by line-break hyphens or symbols.

## 4. Consistency

Blocks, synthesis table and `claims.json` (rebuilt from the registry and blocks) agree.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | Both parameters were swept, and the companion preprint used a non-magnetic tip and trivial plates | yes | none | — |
| C-01 | The discussion allows defect or strain magnetism, which the edge-current estimate does not bound | partly | answered: limit of the estimate stated | — |
| D-02 | The arrows and caption mean a trend, and plates differ in other ways | yes | none | — |
| D-03 | The three narrowest rings are higher on both edges | no | answered with numbers; confidence High → Medium | — |
| E-03 | "Suggesting" is hedged | yes; it rests on the missing trend | none | — |
| F-02 | Pored plates are a usable platform | yes (A-07) | none | — |
| A-01 | The recipe gives pored plates | yes | none | — |
| A-02 | Fig. 4b and the spread of widths show a range of pores | yes: range is not reproducibility | none | — |
| B-01 | Both values are raised at 11.6 and 14.5 nm | yes | none | — |
| B-03 | 17.4 nm was a compromise, and all plates share it | partly | severity Major → Minor | p. 3: 17.4 nm "was selected for all subsequent measurements", so the comparison between plates in Fig. 4c and every conclusion drawn from it do not depend on the amplitude being optimal; only the justifying sentence needs correcting |
| B-04 | Lift mode is standard practice | yes (C-006) | none | — |
| C-05 | Fig. 2h shows a bright central feature | yes | none | — |
| E-01 | Magnetic origin is only said to be supported | yes | none | — |
| E-04 | Ring theory does predict edge mixing | yes (C-001) | none | — |

B-02 (Contradicted, Minor) was also re-read: the paper says "beyond roughly 20 nm", and both values are lower at 26 nm, so the verdict was too strong.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 judged Contradicted though the inner value and the outer value above 23 nm do fall | Partially Supported, Medium confidence | group_B, synthesis | B-02 | yes |
| 2 | B-03 rated Major | Minor; I-3 retitled | group_B, synthesis | B-03 | severity |
| 3 | D-03 did not answer the narrow-ring group difference | Added to D-02, D-03 and I-1; confidence Medium | group_D, synthesis | D-02, D-03 | confidence |
| 4 | Lift and amplitude sweeps said to be on one plate; the images show apparently two | Reworded | group_B, methods, synthesis | B-05 | no |
| 5 | Companion edge contrast given as "degrees or less"; its text quotes about 1–4° and reports no enhancement on trivial plates | Reworded | group_C, ref_15, synthesis | C-01 | no |
| 6 | Estimate did not state what it leaves open | Added: bounds edge current only; holds after division by 57.3 | group_C, methods, synthesis | C-01 | no |
| 7 | Refs [6], [9], [10] described from titles, without being opened | Descriptions removed | group_C, group_E | C-02, E-01 | no |
| 8 | Jaafar et al. recorded as abstract only | Read in full | citations, checklist, methods, synthesis | B-04, B-05 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. [15] was read as a differently titled arXiv version. Figs. S2 and S3 were not available.
