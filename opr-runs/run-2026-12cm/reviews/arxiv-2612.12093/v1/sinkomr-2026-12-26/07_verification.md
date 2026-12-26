# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

15 entries (C-001 to C-010 and C-012 to C-016; C-011 is not used). `verify_citations.py` on `citations.json`: 15 DOI records match, 0 mismatches.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Chen et al. 2011, [32] | abstract | could not open (full text) | — | kept unverified; D-04 does not rest on it |
| C-013 | Eastman 1970, [28] | abstract | could not open (full text) | — | kept unverified; abstract gives no work-function value |

Searches for an open copy: C-009 as logged in Phase 4; C-013 in this phase (OpenAlex: none listed; arXiv title search: no candidate).

Valid: C-001 to C-008, C-010, C-012, C-014, C-015, C-016 (13 sources). Abstracts of C-001, C-002, C-003, C-005, C-006, C-007, C-008, C-012 were re-read via OpenAlex; quotations for C-004, C-010, C-014, C-015 were matched in the arXiv texts; C-016 was opened in its open-access publisher version.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, Topic 4: defect densities | 1e10, 3e10, 2e11 cm^-2 | 1.0e10, 2.9e10, 1.6e11 | 7.3e9 × 2.41^4 × (1/24, 1/8.5, 1/1.5) | yes (rounded) |
| I-1: 90 s against pristine | within combined scatter | difference 38, combined 51 ohm/sq | 468 − 430; (37² + 35²)^½ | yes |
| B-04, D-08: inset figures of merit | 35 and 17 | 35.4 and 16.5 | Eq. (2) with 280, 0.963 and 470, 0.953 | yes |
| Section 4: trilayer estimate | 95 ohm/sq | 94.9 | 1/(1/170 + 2/430) | yes |
| D-09: uncertainty | 41 ± 12 | 41.0 ± 12.3 | 25/85 and 0.5 % in T, in quadrature | yes |
| Topic 6: 30 s uncertainty | ± 9 | 47.6 ± 9.5 | 20/170 and 0.7 % in T | yes |
| Table 1 recomputation | as printed | 28.6, 27.6, 34.4, 47.6, 29.8, 20.5, 41.2, 41.0; 79.2, 17.4, 41.2, 116.2, 171.3 | Eq. (2) | yes |
| D-03 | −14 ohm | −14.1 | −4πk/(Gλ) | yes |
| D-05: curve values | 460, 310, 180, 135 ohm | 435, 307, 181, 134 | −4πk/(Gλ ln T) at T = 0.968, 0.955, 0.925, 0.90 | first value no (it was for T = 0.97) |

The inset readings behind B-04 were checked against the cropped Fig. 3(b) image. Eq. (1) was checked against a rendering of p. 9: it has no ln T.

## 3. Quotations

All 34 claim texts were matched against the paper's text: 31 exactly. A-03, D-01 and D-11 failed on line breaks or spacing only and match when spaces and hyphens are ignored.

## 4. Consistency

`claims.json` was built from the registry and blocks. Tier, verdict, severity and confidence agree with the synthesis table for all 34 claims.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| I-1 (C-05) | The wording is only "consistent with"; p. 4 states the two substrates; p. 12 says the defect contribution could not be quantified, temperature was not measured and heating effects are unclear | partly: the p. 12 caveat was not addressed | answered with evidence; verdict and severity kept | — |

Re-rating of C-05: the stated caveats concern the size of the defect contribution and heating, not the use of different substrates for Raman and resistance. P. 4 states the substrates as procedure, not as a limitation, and p. 12 ("as sheet resistance increased") and the Conclusion reason as if both came from the same films. The headline claim holds in a narrower form and needs evidence it lacks, so Partially Supported and Major stand. Confidence stays Medium: an expert could judge "consistent with" weak enough already.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-05 gave the curve value for pristine graphene at T = 97 %, not at its plotted 96.8 % | 435 (and 305) ohm | 03_scrutiny/group_D.md | D-05 | no |
| 2 | "Large enough to matter" had no calculation of resistance behind it | reworded as a judgement | 06_synthesis.md | C-05 | no |
| 3 | The paper's own p. 12 caveats were not set against I-1 | added to the C-05 block and I-1 | 03_scrutiny/group_C.md, 06_synthesis.md | C-05 | no |
| 4 | [28] had no citation entry; unverified sources not named in the limits | C-013 added; limits updated | 06_synthesis.md, group_C.md | C-03 | no |
| 5 | Several blocks had no Basis line | added | 03_scrutiny/ | Supported claims only | no |
| 6 | C-016 was recorded as abstract only; an open copy exists | opened; access now full_text | citations.json, 06_synthesis.md | none | no |
| 7 | "Table 1 values that were checked" | reworded to say how far the sources were read | 06_synthesis.md | D-10, D-11 | no |

Final sweep: no source was found to be in error, so none needed removing.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-009 ([32]), the k and G values used for the Eq. (1) curve (D-04); C-013 ([28]), the gold work function of about 5.1 eV (C-03), which rests on general knowledge.
