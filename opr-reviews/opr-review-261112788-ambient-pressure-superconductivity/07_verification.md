# Verification log

Done in a fresh context: no. This run had no tool for spawning sub-agents, so the whole method, including this phase, was run by one agent in one context, as SKILL.md allows. A checker that remembers the reasoning may see what it expects; the steps below were done mechanically where possible (scripts for quotations and numbers) to limit that.
Web access: yes

Run notes: the run was not resumed (the output folder did not exist at start). No sub-agents were used.

## 1. Sources

No source returned an error. One source could not be opened beyond its record:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Liu et al., Nat. Mater. 24, 1221 (2025) (paper's Ref. 39) | metadata | could not open (not attempted beyond record) | — | kept as unverified; only its correction notice is reported, and no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources). Each was reopened or its saved text re-read in this phase, and the quotation in `citations.json` was compared with the text: C-001 (arXiv PDF text, p. 3), C-002 (abstract), C-003 (Crossref abstract), C-004 (nature.com abstract), C-005 (arXiv PDF, Sec. II), C-006 (arXiv abstract), C-007 (OpenAlex abstract), C-008 (nature.com full text, Hc2 section). Records for all 44 paper references were checked with `scripts/verify_citations.py` (44 matches).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-09 | 3.83 Å | 3.828 Å | 18.0299 sin 98.635° = 17.826; 21.806 sin 96.773° = 21.654 | yes |
| B-06 | 12.89, 9.605 | 12.894, 9.605 | 7.5 + (w/15.999)/[(100−w)/1049.29] | yes |
| B-07 | valence ≈ +1.05 | +1.0525 | (2×9.605 − 3×5)/4 | yes |
| B-03 | ratios 0.947, 0.934, 0.921, 0.906; corrected n = 5 0.913 | 0.9467, 0.9338, 0.9213, 0.9064; 0.9128 | c_red/c_ox; 39.53/(2×21.654) | yes |
| C (density) | 7.04 g/cm3 | 7.041 | 2 × 1089.29 / (N_A × 513.81 Å3) | yes |
| C-10 | 0.028 and 0.056 mg | 0.0282, 0.0563 | V × 7.04 g/cm3 | yes |
| C-04, C-08 | N ≈ 0.31; cube 0.39; platelet 0.17 | 0.308; 0.40 (formula), 0.39 (exact, C-005); 0.167 | 4ab/[4ab + 3c(a+b)]; t = 0.01 mg/(ρ × 200²) = 35.5 µm | yes |
| C-04 | corrected 0.40-0.54 (50 Oe), 0.52-0.71 (10 Oe) | 0.40-0.54; 0.52-0.71 | 0.65 × (1−N), 0.85 × (1−N), N = 0.17-0.39 | yes |
| C-08 | thin platelet with N ≈ 0.1 | 251 × 251 × 23 µm for 0.01 mg | N ≈ 4t/(3L + 7t) < 0.1 → t < 0.09 L; L²t = 1.42×10^6 µm3 | yes |
| D-04 | 0.55-0.56 | 0.549, 0.560 | 1 − 41/91; 1 − 40/91 | yes |
| D-05 | 71.5 | 71.5 | 1.43 × 50 | yes |
| F-02 | γ = 2.41 | 2.409 | 5.3/2.2 | yes |
| F-04 | ξab 2.95 nm, ξc 1.22 nm | 2.950, 1.225 nm | [Φ0/(2π × 17.19 × 2.2)]^1/2; /2.41 | yes |
| F-06 | 61.6-62.5 T; Pauli 31.6 T | 61.6 (Tc 16.78), 63.1 (Tc 17.19); 31.6 | 0.693 Tc S∥; 1.86 × 17 | yes |
| F-05 | c/2 = 1.64 nm; gap 0.65 nm; s/√2 = 1.16 nm | 1.638; 0.652; 1.160 | Table 1 c and z(Ni05) | yes |

## 3. Quotations

All 62 claim texts were compared by script with the reading-order text of the PDF (pdftotext without layout), with whitespace, chemical subscripts and super/subscript markers normalised. 51 matched directly. The 11 others were checked by eye against the rendered pages: the differences are PDF extraction artefacts (words hyphenated across line or page breaks, "specificheat" for "specific-heat", "threedimensional", superscript Hc2 symbols placed on separate lines, a page break inside the C-05 sentence). One deliberate edit: in B-03 and G-02 the citation superscripts attached to numbers ("n = 225, 326" is "n = 2^25, 3^26" in the PDF) are rendered as "n = 2, 3" and "n = 5 16"; B-03 drops the reference markers, which is noted here. All quoted locations were checked against the pages.

## 4. Consistency

Verdict, severity and confidence of every claim were generated into `claims.json` and Appendix A of the synthesis by script from the Phase 3 blocks, so they agree. The C-08 change (below) was made in the Phase 3 file and propagated by regeneration. The group summaries' counts were checked against the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-04 (Major) | "The abstract says shielding fraction above 60 %, which is literally what the raw ZFC signal of the best crystal at 10 Oe shows, and the specific heat independently gives 56 %." | yes, in C-04 and D-10: the body calls it the "superconducting volume fraction", it is uncorrected and normalised by uncertain masses; the Cp agreement is credited and is why the verdict is Partially Supported, not lower | none |
| C-08 (Major) | "The crystals are thin platelets; the masses (≈ 0.01 mg) show they are much thinner than the 'typical' dimensions, so N is small." | partly: the masses do allow a platelet with N ≈ 0.1-0.17, so the paper's own data do not fix N | verdict lowered from Contradicted to Unsupported; severity kept Major because the headline shielding figure depends on it |
| C-10 (Major) | "'Typical' dimensions and 'roughly' a mass are approximate." | yes: the discrepancy is a factor 1.4-5.6, beyond "roughly"; whichever value is wrong, either N or the normalisation is affected | none |
| B-07 (Major) | "TGA 9.6 is close to 10 within the usual accuracy of TGA, and XRD shows a single square-planar phase; 'essentially' allows small deviations." | yes: no uncertainty is given, the value is below nominal, and the paper itself invokes oxygen inhomogeneity and over-reduction | none |
| G-06 (Major) | "Without substitution, the nominal valence 1 + 1/n is fixed by n; n = 4 here and n = 5 in Ref. 15 both superconduct, so n does tune into the SC regime." | yes: the narrower platform statement is credited; tuning is not shown because both Tc are equal and no valence is measured, and the paper itself suggests partial reduction may set a common oxidation state | none |
| G-01, A-04 (Contradicted, Minor) | "These phrases describe the situation before the very recent Refs. 15 and 32." | yes: the sentences as written say "so far" and "previously accessible only as thin films", and the paper itself cites the bulk reports | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-08 was Contradicted on the stated dimensions, but the paper's masses allow a thinner geometry with smaller N | Verdict lowered to Unsupported, reasoning added | 03_scrutiny/group_C.md, claims.json, 06_synthesis.md | C-08 | yes (Contradicted → Unsupported; severity Major unchanged) |
| 2 | Registry changes during Phase 3 (recorded here for completeness): D-09 split into D-09 and D-10; headline flags of B-04 and E-03 set to no because neither statement appears in the title or abstract | Already applied in Phase 3 | 02_claims_registry.md | B-04, D-09, D-10, E-03 | no tier, verdict or severity was changed to satisfy the validator |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked as an error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (paper's Ref. 39), used only to report that its record carries a correction notice (01_checklist_and_references.md, 06_synthesis.md §6). No verdict rests on it.
