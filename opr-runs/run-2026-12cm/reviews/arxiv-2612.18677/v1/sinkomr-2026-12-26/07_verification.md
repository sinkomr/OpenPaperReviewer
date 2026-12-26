# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): 10 of 10 records match. Abstracts of C-001 to C-007 were re-read (OpenAlex; arXiv for C-005) and the recorded quotations hold. C-004 was raised from abstract to full text. No source was found in error.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Pielić et al. 2024 | abstract | could not confirm the use | none | kept unverified; no finding rests on it |
| C-008 | Dennert et al. 1992 | metadata | could not open | none | kept unverified; C-02 checked by geometry |
| C-009 | Müller et al. 1996 | metadata | could not open | none | kept unverified; analogy only (B-05) |
| C-010 | Yoon et al. 1998 | metadata | could not open | none | kept unverified; analogy only (B-05) |

Valid: C-001 to C-006 (6 sources).

No Critical severity or Contradicted verdict exists. The one Major finding (D-05) rests on the paper alone.

## 2. Numbers

Fig. 2 was re-cropped at 450 dpi. Doses in MLE = 0.111 × pS·t (in 1e-7 mbar s).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, bare √3 onset | 0.055 to 0.11 MLE | 0.056 to 0.11 | grey point 0.5, first √3 1.0 | yes |
| D-05, bare wall onset | 0.61 to 0.67 | 0.61 to 0.67 | last √3 5.5, first wall 6 | yes |
| D-05, bare c(4×2) onset | 2.0 to 2.2 | 2.0 to 2.22 | last wall 18, first c(4×2) 20 | yes |
| Table 2 doses | 3.3, 3.3e2, 3.3e3, 1.3e4, 8.0e4 | same | 0.111 × 30, 3000, 30000, 1.2e5, 7.2e5 | yes |
| D-05, √3 ratio | 30 to 6e3 | 30 to 6e3 | 3.3/0.11 ; 330/0.055 | yes |
| D-05, wall ratio | 5e3 to 2e4 | 5.0e3 to 2.2e4 | 3.33e3/0.67 ; 1.33e4/0.61 | yes |
| D-05, c(4×2) ratio | 6e3 to 4e4 | 6.0e3 to 4.0e4 | 1.33e4/2.22 ; 8.0e4/2.0 | yes |
| D-05, pressure extrapolation | up to 150 times | 150 | 3e-5 / 2e-7 | yes |
| C-03, through-origin slope | 0.0311 ± 0.0004 | 0.0311 ± 0.0004 | six points re-read from Fig. 2c | yes |
| C-03, free fit | 0.024 ± 0.007, intercept 0.10 ± 0.10 | 0.024 ± 0.007, 0.105 ± 0.098 | same points | yes |
| C-03, preparations missing from Fig. 2d | pS·t = 8, 10.5, 12, 13.5, 14, 16.5, 17.5, 70 | same | all points of Fig. 2a against Fig. 2d | yes |
| C-02, coverage of drawn model | 0.385 ML | 0.385 | 5/13 and (1/3)(1/6.5 + 1) | yes (arithmetic only) |
| C-04, curve at pS·t = 5e-7 | 0.335 ML | 0.335 | 0.5(1 − e^−1.11) | yes |

## 3. Quotations

All 26 claim texts were matched against the paper's text: 22 exact. B-01, B-07, C-01 and E-01 were not matched because of symbols; checked by eye against the text and verbatim. Two registry texts had lost superscripts in extraction (D-05 "104", C-04 "107") and now read 10⁴ and 10⁷, as printed.

## 4. Consistency

`claims.json` was built from the registry and blocks. Verdicts, severities and confidences agree with the synthesis table. E-02 listed D-05 under Blocked by although its failure (no repeats) does not depend on the factor; the line was removed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-05 / I-1 | "Approximately 1e4" is an order of magnitude. Dense-phase brackets contain it; Fig. 3c-e were each obtained at about 6e3 to 4e4 times a bare-Ir dose giving the same pattern; Fig. 3b is only partial intercalation (p. 7), and the p. 7 "factor of 100" is a step between two graphene doses. | no; the review had read the "100" as evidence of a smaller √3 step | answered with evidence; reasoning corrected; verdict and severity kept | — |

Re-rating of D-05 on the rubric's tests alone: the claim is about "the same structure", including √3. Table 2 has nothing between 3.3 MLE (nothing) and 330 MLE (√3), so no passage of the paper shows the factor for first √3 order, which lies between about 30 and 6e3. The headline number must be stated for the dense phases or per phase, and the barrier conclusion survives: Major. This is a judgement: a reader who takes the figure as a loose order of magnitude could rate it Minor, so confidence stays Medium.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The p. 7 "factor of 100" was presented as the paper's own smaller step for √3; it is the graphene dose increase from the c(4×2)-equivalent dose | Argument rests on the unsampled √3 onset (ratio 30 to 6e3); authors' reply added | group_D, 06_synthesis, 00_extraction | D-05 | no |
| 2 | "Each graphene phase was prepared once": Table 2 has two √3 doses | "No dose repeated; one dose each for the denser phases" | group_E, 05_methods, 06_synthesis | D-05, E-02 | no |
| 3 | E-02 marked blocked by D-05 | Removed | group_E | E-02 | no |
| 4 | [60] described from its abstract | Full text searched: nothing on sticking or kinetics | ref_60, group_C, citations, 06_synthesis | C-05 | no |
| 5 | Lost superscripts in two claim texts | 10⁴, 10⁷ | 02_claims_registry, claims.json | D-05, C-04 | no |
| 6 | [43] missing from the list of abstract-only sources | Added | 06_synthesis | none | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (reference triage only); C-008, C-009, C-010 (the Ru and Rh analogies cited by the paper in B-05, and the origin of the spacing formula in C-02, which was checked from geometry instead). No Critical or Major finding rests on any of them.
