# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so the whole method, Phase 7 included, was run in one agent, as SKILL.md allows. The checks below were re-run from the files and sources, not from memory, but the checker is the same agent that wrote the review.
Web access: yes

Run notes:
- No sub-agents were used (0).
- Interruption: during Phase 0, before any file had been written, the orchestrating session reported that a usage limit had reset and asked to continue without starting over. No phase files existed, so nothing was resumed or reused. The output folder did not exist at the start, so this is not a resumed run.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Cronenberger et al., PRB 103, 205208 (2021) and erratum PRB 106, 119901 (2022) | metadata | could not open | — | kept as unverified; E-01 does not rest on it (Eq. (8) checked by recomputation, method also traced to C-012) |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-012 (11 sources). Every one was opened in this run at the access level recorded; `scripts/verify_citations.py citations.json` reports all 12 records as matching (first author, year, title). Each quotation in `citations.json` was compared with the opened text. C-001, C-002, C-003 and C-006 were read as arXiv preprints, and this is stated in their entries. C-007, C-008 and C-012 are abstracts and are used only for what the abstracts say.

Statement-level checks:
- C-006 is cited for "about A = 100 µeV": confirmed in the opened text.
- C-001 is cited for three components and for the absence of an explicit A_Pb: the text was searched for "µeV" and "72" and has no such value.
- C-003 Eq. (16) phase factor: confirmed ("eiϕ is a phase factor determined the sample thickness").
- C-005 g-ranges: confirmed.
- C-002 summary: confirmed.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 | 185 MHz at 5 mT, 369 MHz at 10 mT | 184.7, 369.5 MHz | 2.64 × 13.996 MHz/mT × B | yes |
| B-03 | electron f0 ≈ 27 MHz from 2.5 mT point | 26.8 MHz | sqrt((92.4 × 2.75/2.64)² − 92.4²) | yes |
| B-03, D-08 | 0.68 mT residual field ↔ 25 MHz; 3.7 MHz for holes | 0.677 mT; 3.70 MHz | 25/(2.64 × 13.996); 0.677 × 0.39 × 13.996 | yes |
| B-08 | T2* 7.1, 10.6, 3.5 ns | 7.07, 10.61, 3.54 ns | 1/(π FWHM) | yes |
| D-04 | aloc 7.5, 9.1, 6.2 nm | 7.49, 9.10, 6.24 nm | sqrt(3.810 eV Å² /(0.2 Ea)) | yes |
| D-05 | σh1 14.8, σh2 26.4 MHz (A = 72 µeV) | 14.83, 26.38 MHz | Eq. (7), ħ = 6.582 × 10^-16 eV s | yes |
| D-05 | 20.6, 36.7 MHz (A = 100 µeV) | 20.60, 36.64 MHz | × 100/72 | yes |
| D-05 | h1 difference 6.5 vs combined 5.7 MHz | 6.5; 5.70 | sqrt(4.5² + 3.5²) | yes |
| D-08 | difference 12 vs combined 7.6 MHz | 12; 7.62 | sqrt(3² + 7²) | yes |
| D-06 | Gaussian FWHM 59 / 20 MHz; Lorentzian 34 / 9 MHz | 58.9, 20.0; 33.6, 9.2 | 2.355 σ0; 2 γ0 | yes |
| ref_30 | δe τs ≈ 2.6, 2.1, 3.5 | 2.61, 2.08, 3.47 | f0/γ0 | yes |
| E-01 | ΔFWHM ≈ 31 MHz for D = 0.5 × 10^-3 cm²/s | 31.3 MHz | D/(λ²/(16π n²)), λ = 765 nm | yes |
| E-01 | l ≈ 13–23 nm, 1.4–3.8 aloc | 13.2, 23.5 nm | sqrt(D T2*), T2* = 3.5, 11 ns; /9.1, /6.2 nm | yes |
| E-04 | αL ≥ 0.6, ≥ 45% absorption | 0.60; 1 − e^-0.60 = 0.45 | ln(1/0.3)/2 | yes |
| E-03 | 0.6/2 = 0.3; 0.4/9 = 0.044 | 0.30; 0.044 | Table II | yes |
| F-01 | 0.68, 2.2, 6.4 mT; ratios 13, 0.23, 5.8 | 0.677, 2.198, 6.41; 13.3, 0.227, 5.77 | f0/(|g| × 13.996 MHz/mT) | yes |
| F-01 | with Ref. [4] g: ratios about 14, 0.31, 8 | 14.3, 0.315, 7.99 | ge = 2.83, gh = 0.54 | yes |
| C-07 | log slopes 0.87, 1.09, 0.93 | 0.86, 1.09, 0.93 | ln(area ratio)/ln(19.4), values read from Fig. 6(b) | yes (read from plot) |

## 3. Quotations

Every claim text in `claims.json` (41) was compared with `paper.txt` by a normalized string match, ignoring whitespace, hyphenation and punctuation. All 41 match. C-07 crosses a page break, so the page number "9" falls inside the extracted text; the wording is verbatim. Locations were checked against the PDF pages. Table-row quotations (B-08, D-03) reproduce the Table I rows.

## 4. Consistency

`claims.json` was generated from the scrutiny blocks, and the synthesis Appendix A table was compared with it entry by entry. No claim's verdict, severity or confidence differed between the three. Group summaries were recounted. Group D's first summary line was miscounted (4 Supported); it was corrected to 5.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| E-05 | The two geometries share identical excitation, so any light-induced effect is common. Point-like localized scatterers radiate equally forward and backward. Absorption is the only asymmetric factor, and its rise with energy matches the trend. | Partly. The identical excitation is credited as a strength. The point-scatterer argument does not remove the homodyne-phase dependence of the detected amplitude (C-003 Eq. 16), and the phase per path is not stated. The magnitude check (αL ≥ 0.6 at "weak absorption") is unaddressed. | none; verdict kept, with Medium confidence |
| D-07 | "Both" means consistency with two quantities reported separately (σ0 used in fits, and f0 in Fig. 3). | yes. Eq. (2) defines one from the other, so they are one comparison. | none |
| D-05 | Agreement within a factor 2 is good for such models (Ref. [28] itself finds a factor 1.5). | yes. Used in the review as the scale of model uncertainty; the verdict says "of the same order" and keeps Partially Supported for the stated "consistently" plus the unverified A. | none |
| D-04 | Hydrogenic estimates are standard ([15], [28], [34], [35]). | yes. The verdict is about unpropagated assumptions, not the method. | none |
| F-01 | The paper says comparison is "not straightforward"; the claim is only "suggest". | yes. The review credits the shared number of components and judges the narrower statement. | none |
| C-08 | Linear area is the standard SN criterion for resident carriers. | yes. Accepted for holes; electrons fail on the paper's own statement that they are affected by light. | none |
| C-06 | The 210 W/cm2 point has an error bar overlapping 5.5 ns; the trend from 7 to 210 is the claim. | yes. The strongest reading states the rise to 210 and the drop at 350. | none |
| B-04 | Electrons are localized (E-01) with a different f0 and Ea from either hole group. | yes. Localization is accepted; the degree relative to holes is not fixed, given the paper's own factor-3 inconsistency. | none |
| E-04 | Absorption is the natural explanation and is stated as "seems reasonable". | yes | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Group D summary counted 4 Supported | 5 Supported | 03_scrutiny/group_D.md | none | no |
| 2 | ref_30 first used T2* for τs in δe τs | used τs = 1/(2πγ0), giving 2–3.5 | 04_references/ref_30.md | B-05, D-06 (notes only) | no |
| 3 | Phase 1 Part B mentioned an uncited review (Sinitsyn & Pershin) not in the citations table | removed | 01_checklist_and_references.md | none | no |
| 4 | group_C cited Ref. [19] from record only, with no citations entry | removed the mention | 03_scrutiny/group_C.md | C-08 | no |
| 5 | F-01 ratio range given as 4–13 | 3–14, including the alternative g-factors | 03_scrutiny/group_F.md, 06_synthesis.md | F-01 | no |
| 6 | citation ids renumbered (C-012/C-013 → C-011/C-012) to remove a gap | renumbered | 03_scrutiny/group_E.md | E-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source was found in error; C-011 is unverified and is not the basis of any verdict.

No tier, verdict or severity was changed to satisfy the validator.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (Ref. [39] and its erratum), cited only as background for the diffusion method in E-01; E-01's verdict rests on recomputing Eq. (8) and on C-012.
