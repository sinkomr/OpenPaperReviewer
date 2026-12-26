# Verification log

Done in a fresh context: yes
Web access: yes (many hosts refused by the network policy)

## 1. Sources

No source was found in error. Record check: C-001 to C-004 match Crossref. C-003, C-004 and C-002 abstracts were reopened on OpenAlex and their quotations found; C-001's quotation was found in arXiv:1702.01186v3.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Images Scientific web page [40] | none | could not open | — | I-1 keeps Medium confidence and says so |
| C-006 | NASA lesson 824 [42] | none | could not open | — | no verdict rests on it |
| C-007 | Incalza thesis 2023 [29] | none | could not open (host refused in Phase 4) | — | no verdict rests on it |

Valid: C-001, C-002, C-003, C-004 (4 sources; C-002 to C-004 abstract only).

## 2. Numbers

Fig. 5 and Fig. 4c,d values were extracted again from the PDF's vector objects with new code.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02, I-1 | 1.65e12 before decay; about 52 d | 1.647e12; 51.9 d | solid angle 1.586 sr, f = 0.2525; 9.25e6 Bq/cm^2 x 0.2525 x 7.05e5 s; ln(1.647/1.27) x 138.4 d / ln 2 | yes |
| A-02 geometry | 1/(2π) doubles an isotropic source | Eq. (1) read on the page | isotropic emission sends half the activity forward | yes |
| B-01 | 8.49 Mrad | 8.485 | 1.27e12 x 1762 eV x 1.602e-19 / (8.45 x 5e-7) | yes |
| B-02 | about 4.6e-7 (analytic); 4.9e-7 to 8.5e-7 | 4.4e-7; 4.86e-7, 8.51e-7 | Rutherford plus NRT, Nb and N; 5.672e-7 x 30/35, x 30/20 | yes |
| C-01, I-2 | ΔTc -0.033, -0.11, +0.013, +0.033 K | same | Fig. 4c markers, 93.35 pt/K | yes |
| C-03 | irradiated Isw 16.7-18.3, controls 18.5-20.2 µA | same; changes +0.31, +0.70 against +0.27, +0.33 | Fig. 4d markers, 5.38 pt/µA | yes |
| D-04, D-08 | twelve shifts, -0.027 to +0.015 | all twelve the same | Fig. 5a crossings, first and last crossing, smoothing | yes |
| D-08 | bars -0.051 to +0.024; label -0.04 misplaced | same | Fig. 5d bars and ticks, 10.18 pt per 0.02 | yes |
| D-03 | seven of eight slopes reproduce | yes; Control 1 before 0.755, 1.574, and 1.166 with window from 1e2 | Fig. 5b fits | yes, explanation added |
| D-02 | shifts 0.31, 0.65, 0.36, 0.56 µA; 2.6 to 4 times | shifts same; factor 2.6 to 4.4 | 10^(shift x after slope) | factor corrected |
| D-02 | y labels of third panel wrong | only the bottom label | floor counts and ticks give 14.24 pt per decade; labels 10^2 to 10^6 are consistent with it | corrected |
| E-03 | 12-14 Mrad(Si) | 12.2 at 600 MeV cm^2/g (recalled) | 1.27e12 x 600 x 1.602e-13 J/MeV x 1000 g/kg / 1e4 | yes |

## 3. Quotations

All claim texts were matched by `build_claims.py` against the paper's text. B-01 and C-04 were not matched (line-break hyphenation) and are verbatim on hand check. A-02, B-02, D-03, D-04, E-06 match as words only; their numbers were checked by hand. D-06 and D-07 use an ellipsis to select one item of the abstract's list. Quotations in the source notes are the same as in `citations.json`.

## 4. Consistency

No difference found between blocks, synthesis table and `claims.json` before the changes below; `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02, B-01, B-02 (I-1) | Forward emission is a stated assumption, and the dose is given "for the estimated fluence" | yes: an assumption is not evidence, and the dose is presented as that of the exposure | none | — |
| C-01, C-02 (I-2) | Sec. III-B reports the small decrease and only minor changes; 1 % of Tc does not affect operation at 4.2 K | partly | answered in C-01 and I-2; confidence lowered to Medium; severity kept, since Partially Supported on a headline claim is Major | — |
| D-07 (I-3) | Normalization is stated and "response" means bias dependence | yes: the conclusions speak of photon-counting functionality and use | none | — |
| E-01 (I-4) | "Under the tested exposure conditions"; dose still multi-Mrad if halved | yes | none | — |
| E-02 (I-4) | "Support", with other species and energies left to future work | yes: efficiency and cold, biased operation are not covered | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 judged two assertions with one verdict | split: D-04 "remain small" Supported; D-08 the stated range Contradicted, Minor | registry, group_D, synthesis, methods | D-04, D-08 | yes: D-04 Contradicted/Minor to Supported; D-08 new |
| 2 | E-06 Supported although its numbers could not be checked | Cannot Evaluate, Minor, confidence Medium (was Low) | group_E, synthesis | E-06 | yes |
| 3 | E-07 confidence High on an abstract | Medium; low-field reply added | group_E, synthesis | E-07 | no |
| 4 | C-01, C-02 confidence High on a judgement that could be weighed differently | Medium | group_C, synthesis | C-01, C-02 | no |
| 5 | All y labels of the third Fig. 5b panel called wrong | only the bottom label; DCR factor 2.6 to 4.4 | group_D, synthesis, methods | D-02 | no |
| 6 | D-03 did not say how the 1.17 bar arises | added: reproduced with a window from 1e2 Hz | group_D, synthesis, methods | D-03 | no |
| 7 | D-06 dismissed low-bias counts in Irradiated 1 as due to a lower sweep start | described, with the limited overlap; added to minor points | group_D, synthesis | D-06 | no |
| 8 | D-05 omitted that Fig. 5d's own bars put Irradiated 1 outside the controls | added | group_D | D-05 | no |
| 9 | Chip-half allocation stated as fact | stated as implied by Sec. II-B | group_A, synthesis, methods | A-01 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [40] (the source's specification and rating convention; I-1 depends on the convention), [42] (the silicon dose scale, E-03), [29] (He-ion conditions and doses, E-04, E-05).
