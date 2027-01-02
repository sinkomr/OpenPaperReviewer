# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Sun et al., arXiv:2010.00160 | full_text | error: the field-suppressed step blamed on inhomogeneity is not in this work | unsupported | recited to C-003 (Drozdov et al.), which says it; C-01, C-06, E-01, synthesis I-1, ref_29, ref_9 patched; argument survives |
| C-005 | He et al., PNAS 2024 | full_text (PMC text) | error: a predicted cell and a 67.5 Å³ volume were attributed to the text read and were not found in it | unsupported | B-01 narrowed to "predicts this structure type"; B-04 now says the number is the paper's attribution; C-005 removed from B-04 basis |
| C-001 | Song et al., arXiv:2510.01273 | full_text | error: C-07 gave only the lower Hc2 ranges and omitted 187 T (GL), 258 T (WHH) for another cell | other | added to C-07 and ref_23; C-07 verdict unchanged (it concerns extrapolation from 8 T) |

Valid: C-002, C-003, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013 (10 sources). Records: all 13 match by identifier lookup after journal and preprint years were separated in the reference strings. C-013 was not opened before this phase; its abstract was opened now, and its record carries a correction and an addendum, not opened; only a checklist benchmark uses it. C-009, C-010, C-011 and C-013 were checked at abstract level.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05, B-06 | excess 0.7–1.9 % | 0.73–1.94 % | V(267) = 117.18 + 19/27 × (115.3 − 117.18) = 115.86; 116.7 and 118.1 over it | yes (S9 values read on the page image) |
| B-05 | EoS 116.1 Å³, 0.5–1.7 % | 116.14, 0.48–1.68 % | third-order BM, V0 50.4 × 4, B0 159.8, B′ 4 | yes |
| B-06 | 11.2–12.4 H per metal; x = 0: 10.3–10.5 | 11.24, 12.44; 10.26, 10.48 | (0.75 V − V(metals of La2Sc or LaSc2))/1.59, divided by 3; V/4 − 12.86 over 1.59 | yes |
| C-03 | onset spacing 17 K vs 9–10 K | 17.1; 9.0–9.5 | 270.6 − 253.5; 273 − 264 and 267.5 − 258 (dashed lines, S6a) | yes |
| C-03 | S6a average 264 K | 263.8 | (258 + 269.5)/2 | yes |
| E-01, I-1 | Path 2 370 → 80 mΩ at upper step | about 345 → 100 | read from Fig. 1b cooling trace at 300 dpi | no, corrected |
| A-03 | fields 64 and 43 µm | 64, 43 | scale bar over image width, Fig. S3 | yes |
| C-08 | GL 111 T inside 95–136 T | yes; both are GL fits (90 % and 50 % criteria) | Drozdov Fig. 2 caption | yes |
| B-03 | 23.85–24.16 | 23.85–24.16 | (V − 12.86 − 16.36)/1.59 | yes |
| C-07 | 159 T, 115 T | 158.7, 115.0 | 0.69 × 0.85 × 270.6; 0.85 × 270.6/2 | yes |

## 3. Quotations

All 37 claim texts were matched against paper.txt: 32 exact, 5 as words only (A-02, A-05, B-04, B-05, B-07; none is Critical or Major), 0 not found. The Major claims (B-06, C-03, E-01, E-02) match exactly. The quotation from [C-002] used in B-08 was found in the source.

## 4. Consistency

claims.json was built from the registry and blocks by build_claims.py. No verdict, severity or confidence differed between blocks and the synthesis table.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-06 | The assignment is worded as tentative, and p7 says the composition is undetermined; the lower step's excess over binary LaH10 is a second line of support. A limitation the paper states is at most Minor. | partly: both points are weighed in the block | none. The abstract drops "tentatively" and the paper's enhancement and tuning conclusions use the Sc-containing assignment, so Major stands under the headline rule | — |
| C-03 | p16 defines onsets as cooling–warming averages (initial Tc2 as the highest value); Fig. S6a gives 264 K by that rule, matching the initial run. The 253.5 K value is one cooling trace with a derivative criterion. | no, only partly | answered with evidence in the block: the two 14-day cooling traces themselves differ (about 258 and 253.5 K), and the upper onset differs in the opposite direction. Major stands, Medium confidence | — |
| E-01 | The lower step is about 30 % of the drop on Path 2 against about 5 % on Path 1, as expected if it belongs to the cubic phase (Fig. 1b, Fig. 3). | no | answered with evidence: added to E-01 and I-1; step heights depend on geometry, contacts are undefined, one cell. Major stands | — |
| E-02 | The same step-share contrast; the paper claims only that the maps are "consistent with" the two responses (p5). | no; the block said the correspondence was "partly not borne out" | block reworded to credit the contrast. Verdict and severity kept: the contrast is compatible with the assignment but the Pt1–Pt3 region is weak in both maps and Fig. S5c numbers the electrodes differently, so the "structural basis" still has to be narrowed | — |

No verdict, severity or confidence was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Inhomogeneity step attributed to Sun et al. | recited to Drozdov et al. | group_C, group_E, 06, ref_29, ref_9 | C-01, C-06, E-01 | no |
| 2 | Path 2 reading 370 → 80 mΩ; authors' best point missing; "partly not borne out" | about 345 → 100 mΩ; step-share contrast added | group_E, 06 | E-01, E-02 | no |
| 3 | Summary said 264 K is "not reproduced by a second trace of the same day", though Fig. S6a gives 264 K | "depends on which 14-day trace is used"; averaging rule and S6a caption noted | group_C, 06 | C-03 | no |
| 4 | Song Hc2 ranges incomplete | second cell added | group_C, ref_23 | C-07 | no |
| 5 | Numbers attributed to He et al. text | narrowed | group_B, ref_21 | B-01, B-04 | no |
| 6 | "slope here equals" LaH10 (−0.85 vs −0.83 T/K) | "is close to" | group_C | C-08 | no |
| 7 | Synthesis said the abstract states the assignment without hedge | says the abstract uses only "assigned to" | 06 | B-06 | no |
| 8 | C-013 unverified; arXiv landing page not opened; status lines provisional | abstract opened; landing page opened (v1 only, no withdrawal); status updated | 06, 01, citations.json | — | no |

Final sweep: after corrections, a search of the phase files found no remaining use of C-004 for the inhomogeneity step, or of C-005 for the unfound numbers.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Journal versions of the arXiv sources were not read.
