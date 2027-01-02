# Verification log

Done in a fresh context: yes
Web access: yes (record lookup with `verify_citations.py`; sources were checked in the copies downloaded in this run)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Ortiz et al., Chem. Mater. 35, 9756 | full_text | error | unsupported | The review said the compound is strongly anisotropic in plane; the recorded quotation compares in-plane with out-of-plane. Patched: the statement is limited to the in-plane direction dependence of the ordered state (Fig. 8, with a new quotation); B-03 argument survives |

Valid: C-001, C-003, C-004, C-005, C-006, C-007, C-008 (7 sources). All 8 records match. All 8 recorded quotations were found in the downloaded text (C-002's was then replaced, as above). The sources are arXiv copies; published versions were not opened.

## 2. Numbers

The refit was repeated with separately written code: curves read from Fig. 7(a-e) with `pdfplumber`, 400 field points from -3.98 to 3.98 T, 60 random starts per form, axis zero checked against the antisymmetry of the data.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, Eq. (1) rms/max at 50, 75, 100 K | 0.54, 0.56, 0.36% | 0.55, 0.57, 0.37% | independent refit | yes |
| D-04, two ordinary terms at 50, 75, 100 K | 0.56, 0.41, 0.30% | 0.58, 0.43, 0.32% | independent refit; parameters agree | yes |
| D-04, 5 and 10 K (Eq. 1; two terms; arctan) | 1.4, 0.65; 1.9, 1.4; 1.1, 0.47% | 1.37, 0.68; 1.88, 1.43; 1.09, 0.51% | independent refit | yes |
| D-05, tanh amplitudes at 5, 50, 100 K | 0.0046, 0.12, 0.27 µV/K | 0.0046, 0.116, 0.275 | independent refit | yes |
| B-03, Q2 change at 50 K, 90° and 0° | 35%, 49% | 35%, 49% | vector paths: 0.81→0.53; 0.80→0.415 | yes |
| B-03, Q1 change at 50 K, 90° and 0° | 91%, 11% | 91%, 11% | 0.55→0.05; 0.55→0.49 | yes |
| B-03, 10 K change at 90°, Q2 and Q1 | 15%, 74% | 15%, 74% | 0.148→0.126; 0.115→0.030 | yes |
| B-03, "most at θ = 0°" at 10-100 K in Q2 | all of 10-100 K | not at 10 K, 4 T | 160° curve 33%, 0° curve 27% | no, corrected |
| E-03, Eu polarization at 0.49 T, 100 K | about 1% | 0.99% | x = 7×9.27e-24×0.49/(1.38e-23×100) = 0.023; (4.5/10.5)x | yes |
| D-02, I-1, Hall term share at 50-75 K | about 1% | 1-2% | 50 K: 7e3 S/m×0.53 µV/K = 0.0037 of 0.21; 75 K: 3e3×0.9 µV/K = 0.0027 of 0.29 | 75 K yes, 50 K no; corrected |
| D-01, αxy at 5 K, difference and sum | 0.017, 0.024 | 0.017, 0.024 | 2.4e6×8.4e-9 ∓ 5.2e4×7.0e-8 | yes |
| C-02, θ = -5° over 90° at low field | about a quarter to a third | about 0.26 to 0.43 | 5 K: 0.0024/0.009; 10 K: 0.0085/0.020 | no, corrected |
| Topic 5, αxy from SA and ratio to kB e/(h d) | 0.2; a tenth of 2.6 | 0.18; 2.56 | 0.26e-6×7e5; kB e/(h×1.3 nm) | yes |

## 3. Quotations

All 33 claim texts were matched mechanically against the paper's text: 30 exact. B-06 (supplement caption), E-03 and E-06 (superscripts) were not matched and were checked by hand: all verbatim. D-04's second location was narrowed: the Conclusion repeats the statement in a shorter form, without "well-defined amplitude and characteristic field".

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. No mismatch between blocks, synthesis tables and `claims.json` after the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-03 (Critical) | The wording is hedged ("most likely") and the abstract says the origin remains open | partly | answered with evidence; severity kept. The abstract's sentence is a different claim (E-04) and neither identifies the term as anomalous nor attributes it to Berry curvature, so it is not a narrower form of E-03 | — |
| D-04 (Major) | The paper calls the decomposition empirical and phenomenological; two-carrier mobilities of the reviewer's fit are not tied to transport | yes, in I-2 (non-uniqueness only) | none. The claim goes further than the label: it says a component is resolved with a well-defined amplitude and field | — |
| E-02 (Major) | "Support" is weaker than "prove", and the abstract claims only consistency | yes, I-1 and E-04 | none | — |
| B-03 (Major) | The sentence names no preferred direction, and both crystals are anisotropic | no | answered in I-3 and the B-03 block; severity kept because "systematic" and the form of the anisotropy assigned to the compound must be narrowed; confidence lowered to Medium | — |
| F-02 (Major) | A platform "for exploring" does not require the anomalous effect to be proven | yes, in its narrower reading | none; Blocked by E-02 added | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-002 cited for strong in-plane anisotropy on a quotation about in-plane versus out-of-plane | Statement limited to the ordered state; new quotation; status corrected | citations.json, group_A, group_B, 01, 05, 06, ref_26 | A-03, B-03 | no |
| 2 | B-03 confidence High on a judgement experts might weigh differently; authors' reply not addressed | Medium; reply addressed | group_B, 06, claims.json | B-03 | confidence only |
| 3 | "Most at θ = 0°" not true at 10 K | Qualified | group_B | B-03 | no |
| 4 | Hall term "about 1%" at 50-75 K | 1-2% | group_D, group_E, 06 | D-02, E-02 | no |
| 5 | C-02 ratio range did not cover its own block's 0.4 | A quarter to two fifths | group_C, 06, claims.json | C-02 | no |
| 6 | F-02 lacked its blocking claim | Blocked by E-02 | group_F, claims.json | F-02 | no |
| 7 | E-03 "Strongest reading" read as if a narrower form of the claim stood | Reworded to match the Critical rating | group_E | E-03 | no |
| 8 | D-04 second location overstated | Narrowed | registry, group_D, claims.json | D-04 | no |
| 9 | Verification line "partial" though every source the review relies on was opened; [28] missing from the list of unread references | "all"; [28] added | 06, run.json | — | no |

Final sweep: after corrections, a search of the phase files found no remaining use of C-002 for the unsupported statement (its citation note records the old wording).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources in the citations table. The paper's other references were checked at most as records, and no finding rests on them.
