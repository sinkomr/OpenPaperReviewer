# Verification log

Done in a fresh context: no. No sub-agent tool was available in this session, so the whole method, Phase 7 included, ran in one agent, as SKILL.md allows. The checks below were done by re-opening sources and re-running calculations and text comparisons with scripts, not from memory, but the checker is the same agent that wrote the review.
Web access: yes

This run was not resumed: the output folder did not exist at the start.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Zhang et al., PRB 94, 174509 (2016) | abstract | could not open (full text) | – | Kept as unverified; C-03 states that the WSi comparison was not verified and its verdict does not rest on it |
| C-008 | Erbe et al., PRA 22, 014072 (2024) | abstract | could not open (full text) | – | Kept as unverified; A-02 verdict rests on recomputing Eq. (1), not on the source |

Valid: C-001, C-002, C-003, C-004, C-005, C-007 (6 sources). Records of all eight were re-checked with `scripts/verify_citations.py` on `citations.json` (8 matches, no notices). Each confirmed quotation was re-read in the source as fetched in this run (C-001 iopscience HTML; C-003 arXiv PDF text; C-002, C-004, C-005, C-007 OpenAlex abstracts). C-002, C-004, C-005 are confirmed only for what their abstracts say; the review states this wherever they are used.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01 | x ≈ 0.12–0.50 from rate windows | 0.121–0.502 | n_Mo/n_Si = (r_Mo/r_Si)(10.28/95.95)/(2.33/28.09) = 1.292·r ratio; r ratio 1/1.3 = 0.769 → 0.994 → x = 0.502; 4.5/0.8 = 5.625 → 7.27 → x = 0.121 | yes |
| A-03 | d ≈ 46 nm (θ) or ≈92 nm (2θ) | 46.0 / 91.9 nm | λ = 0.15406 nm, Δ = 0.096° = 1.676×10⁻³ rad; d = λ/(2Δθ) = 46.0; d = λ/Δ(2θ) = 91.9 | yes |
| A-04, C-02 | 61 nm film ≈128 µΩ·cm | 128 | 21 Ω × 61×10⁻⁷ cm = 1.28×10⁻⁴ Ω·cm | yes |
| C-02, C-10 | ρ from Table II (µΩ·cm) | 408/375/399; 454/428/432; 512/385/349; 659/545/547; 453/430/397; 714/553/596; 1635/1852/1778 | R□ × d(nm) × 0.1 | yes |
| C-10 | 42 nm x ≈ 0.5: 273 µΩ·cm | 273 | 65 × 42 × 0.1 | yes |
| C-10 | factor ≈2.8 / ≈2.2 | 2.77 / 2.18 | 714/258; 596/273 | yes |
| C-11 | R□ 1.54→30 nm changes ≈29× | 28.7 | 3589/125 | yes |
| C-08 | ratio ≈2 at 42 nm | 2.0–2.1 | 65/33, 65/31 | yes |
| E-01 | SiO2/Si3N4 0.93–1.11 | 0.94, 0.99, 1.11, 0.99, 1.08, 0.93, 1.04 | column ratios of Table II | yes |
| E-02 | Al2O3 +21–39% (1.54–2.9 nm), +9% (1.92), −10% (1.0) | 1.39, 1.21, 1.09, 1.24, 0.90 | Al2O3 / mean(SiO2, Si3N4): 1766/1265.5; 2744/2275; 2360/2155.5; 4638/3728.5; 16350/18147.5 | yes |
| F-03 | Δ = 0.955 and 0.986 meV | 0.9555, 0.9858 | 1.76 × 8.617×10⁻⁵ eV/K × 6.3 K, × 6.5 K | yes |
| F-03 | LK 42–79 pH/□ | 42.3, 79.4 | ħ = 6.582×10⁻¹⁶ eV·s; ħ·200/(π·0.99×10⁻³) = 42.3 pH; ħ·360/(π·0.95×10⁻³) = 79.4 pH | yes |
| F-03 | ≈66–105 pH/□ from Fig. 1 | 66.3, 104.8 | ħ·312/(π·0.99×10⁻³); ħ·475/(π·0.95×10⁻³) | yes |
| D-02 | inversion 0.24 K | 0.24 | 6.52 − 6.28 | yes |

Values read from Figs. 1 and 4 by eye (≈5% on a log axis) were re-read on a 300 dpi rendering; none of the Contradicted findings depends on that precision (C-01 and C-02 rest on Table II values).

## 3. Quotations

All 46 claim texts were compared by script with a fresh `pdftotext` (raw mode) extraction of the PDF, after Unicode NFKC normalisation and removing whitespace and hyphens. 43 match exactly. Three differ only through PDF layout and were checked by eye: E-03 is verbatim but interrupted in the text layer by Table II; F-01 contains Eq. (3), rendered as "ℏR□ / π∆" from a typeset fraction; and D-04 had a straight apostrophe in "Finkel’stein", now corrected to the paper's character in the registry, group_D.md and claims.json. Locations were checked against the page images.

## 4. Consistency

The verdict, severity and confidence of every claim were compared by script between the Phase 3 blocks (source of claims.json) and the Appendix A table of the synthesis: no differences. Headline flags match the registry. Verdict counts: 15 Supported, 20 Partially Supported, 5 Unsupported, 6 Contradicted, 0 Cannot Evaluate; severities: 2 Critical, 7 Major, 22 Minor.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-01 (Critical) | The range refers to the 21 ultrathin films (d = 2–6.1 nm) of the conclusion, not to the thick or substrate-series films. | yes, in C-01: even in that window Table II lists 2269–2744 Ω at 2.4 nm, Fig. 4 shows ≈2200 Ω/□ at 2.0–2.3 nm, and no shown film in that window is near 110 Ω/□ (lowest ≈207) | none |
| C-02 (Critical) | ρ depends on nominal thickness; with the true thickness the thin films might fall inside 125–478. | yes: the paper computes ρ from the same nominal d (Eq. (2), Fig. 4 caption "nominal QCM thicknesses"), and its own numbers give 545–1852 µΩ·cm; the review cannot assume thicknesses the paper does not report | none |
| A-01 | Rate-based composition is common practice for co-sputtering, and the formula follows Ref. 16. | yes, in A-01: the formula is accepted (A-02); the claim is about the films' composition, which comparable work measures [C-001] | none |
| A-03 | XRR on "selected samples" did confirm QCM thicknesses; values were presented at NANO-2026. | yes: no values or fits appear in this paper and Ref. 22 is not available; verdict is Partially Supported, not Unsupported, because the thick-film fringe period is consistent with ≈45 nm | none |
| B-01, B-02 | The body already says nanocrystalline inclusions cannot be excluded at x = 0.143; the halo at x = 0.35 is clear. | yes, in B-02: the abstract's "confirms … across the full composition range" is stronger than the body; one pattern is shown | none |
| D-02 | The 0.24 K inversion is within the uncertainty of composition and transition width. | yes, in D-02/D-03: no uncertainty is reported; the overall decrease is accepted as the narrower form, so the rubric gives Major rather than Critical | none |
| E-02 | The abstract says "at the lower thicknesses", and the body explains the 1 nm exception. | yes, in E-02: the narrower statement (1.54–2.9 nm, single films) is what stands; the rubric's rule for a headline claim in narrower form gives Major | none |
| F-06 | The claim is limited to "our deposition process" and the paper flags the composition–thickness coupling itself. | yes, in F-06: the qualitative map is credited; the quantitative "basis for selection" is what is not established | none |

No verdict, tier or severity was changed in Phase 7. The two Critical severities follow the rubric rule that a headline claim that does not stand is Critical; the synthesis (Sec. 3.1) states plainly that correcting the two ranges would not affect the qualitative trends.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 quotation used ' instead of the paper's ’ in "Finkel’stein" | Character corrected | 02_claims_registry.md, 03_scrutiny/group_D.md, claims.json | D-04 | no |
| 2 | Phase 5 cited two checklist-card benchmarks (XRR round robin; four-point-probe review) under citation ids although they were not opened | Ids removed; the text refers to the card items only | 05_methods.md | none | no |
| 3 | Phase 5 Topic 6 contained a sentence about how the inconsistencies came about | Sentence replaced by a factual list of the text artefacts | 05_methods.md | none | no |
| 4 | Blocked-by entries on D-06 and E-04, which fail partly for their own reasons | Removed | 03_scrutiny/group_D.md, group_E.md | D-06, E-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error), and no citation id other than C-001 to C-008.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (Zhang et al., WSi) — the "comparable to amorphous WSi" part of C-03, stated as unverified; C-008 (Erbe et al.) — cited only as the paper's source for Eq. (1), which the review checked by recomputation. Sources reached only as abstracts (C-002 Bosworth, C-004 Semenov, C-005 Kubo, C-007 Mooij) are confirmed for their abstract statements only.
