# Verification log

Done in a fresh context: yes
Web access: yes (some publisher hosts blocked by the session network policy)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Mathayan et al. 2021 | abstract (re-opened) | error | unsupported | patched: "more favourable light-ion conditions" is not in the abstract; wording changed, B-03 verdict kept |
| C-015 | Dobrovodský et al. 2026 | metadata | could not open | — | left unverified; no verdict rests on it |
| C-016 | Noga et al. 2017 | metadata | could not open | — | left unverified; no verdict rests on it |
| C-001 | record of the paper's [1] | metadata | could not open (record lookup only) | — | entry added |
| C-020 | record of the paper's [20] | metadata | could not open (record lookup only) | — | entry added |

Valid: C-006, C-007, C-008, C-009, C-011, C-023 (6 sources), and C-013 after correction. The record lookup matched all 11 entries. C-009 (E-01, Contradicted) was re-read in the saved full text: it uses operando KPFM and NDP on Si-LiPON-LiCoO2, with Li profiles changing at buried interfaces and later cycles repeating. C-006 and C-009 quotations were found in the saved texts. C-007, C-008, C-011 and C-023 were checked against the quotations recorded in Phase 4, not re-opened.

## 2. Numbers

Fig. 3 was digitised again, independently (colour masks on the embedded image, axes from tick positions, hidden stretches interpolated; black is the least covered curve, about 70%).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04, I-1: integrals, 1e17 /cm2 | 5.19, 5.24, 5.09, 4.98 | 5.20, 5.23, 5.07, 4.98 | ∫ at.%/100 d(depth), 0-6500e15 | yes |
| I-1: ratio to NDP | about 23 | 23 | 5.2e17 / 2.21e16 | yes |
| C-04: +1 V vs first 0 V | loss 10%, gain 11% | loss 10.5%, gain 11.1% | positive and negative parts of the difference / integral | yes |
| C-04: vs second 0 V | gain 14% | 14.0% | same | yes |
| C-06, I-3: 0 V runs differ | 4-6% | gain 4.0%, loss 6.6% | same | yes, within digitisation error |
| C-07: -1 V vs second 0 V | 4-6% | gain 3.6%, loss 5.4% | same | yes |
| C-01: location of change | loss 1500-3000e15, gain 3500-6000e15, largest 4000-5000 | -4.1e16; +5.1e16; bins at 4000-5000 largest | 500e15 bins | yes |
| B-04: Co in Fig. 2 | about 3e17 /cm2 | 2.9e17 | 0.19 × 1.5e18 | yes (read from image) |
| B-04: equivalent LiCoO2 thickness | 7 nm | 7.1 nm | 2.21e16 / 3.1e22 cm^-3 | yes |
| C-05 | 2.06e15; 1.0e14; 1.65e-5 C | same | 0.093 × 2.21e16; × 0.05 cm2; × 1.60e-19 C | yes |
| I-7: charge density | 330 uC/cm2; 9-90 uF/cm2 | 330; 8.9-89 | 1.65e-5 / 0.05; ε0 εr / 1 nm | yes |
| B-03: 120e15 at/cm2 | about 10 nm | 12 nm | 1.2e17 / 1e23 cm^-3 | yes |
| new, B-04: if NDP value were 6Li | 2.9e17 /cm2 | — | 2.21e16 / 0.076 (natural abundance, recalled, not checked against a source) | — |

## 3. Quotations

All 24 claim texts were matched against the paper's text: 23 exactly. C-01 did not match because page furniture and the Fig. 2 caption split it; checked by hand (p. 4-5), verbatim. Other quoted strings in the scrutiny blocks, synthesis and methods were matched; one in I-3 joined words from the abstract in a different order and was shortened.

## 4. Consistency

claims.json was rebuilt from the registry and blocks after the edits; the synthesis table was updated for D-05, B-06 and C-07. No other differences found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 / I-1 | The NDP value is the 6Li density; total Li is about 13 times larger | partly (asked in "would settle") | answered with evidence; verdict kept, as p. 4 says total lithium | — |
| C-05 | The fraction is what matters; arithmetic is right | yes | none; the paper calls the absolute value physically significant (p. 5), so Major stays | — |
| B-06 | Fig. 3 places the 0 V peak nearer the electrolyte | partly | confidence High to Medium; verdict and severity kept | Fig. 3, 0 V curves (lowers confidence only) |
| C-01, C-03, I-2 | Figs. 2 and 3 have offset depth scales | yes | none; after removing a shift of about 600e15 the gain still extends past the LAGP peak | — |
| C-02 | Integrals agree "within experimental uncertainty" | yes: no uncertainty given, spread 5% | none | — |
| C-04, C-07 | -1 V moves Li the opposite way to +1 V | no | answered with evidence (same drift between 0 V runs); C-07 confidence High to Medium | — |
| D-01, D-02, D-03 | Return at 0 V excludes permanent loss; interphase question is left to future work | yes | none; the p. 7 caveat covers only prolonged cycling or higher voltage | — |
| B-03 | General capability of the technique, with citations | yes | none | — |
| D-05 | The claim rests on ERDA conservation and reversibility, not on a second NDP run | no | verdict Unsupported to Partially Supported; severity stays Major; confidence High to Medium | p. 5, "Integration of the lithium signal across the LCO and LAGP layers": conservation to about 5% holds within the depth window |
| E-01 | [9] is faradaic cycling, not low-voltage polarization | yes | none; the sentence as written makes no such distinction | — |
| E-02 | Worded as insight, not measurement | yes | none; it is stated in the abstract as a demonstrated result | — |

No severity was changed. There are no Critical findings; the choice of Major rather than Critical for D-01 depends on accepting "a reversible bias-induced Li redistribution in this stack" as a narrower form of the headline claim, which is a judgement an expert could weigh differently.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-05 judged mainly on NDP, which its sentence does not require | verdict and confidence changed | group_D, synthesis, claims.json | D-05 | Unsupported to Partially Supported |
| 2 | Blocked-by on claims that fail for their own reasons | removed | groups C, D, E, claims.json | C-03, D-05, E-02 | no |
| 3 | [13] conditions described as more favourable | reworded; C-013 marked corrected | synthesis, group_B, ref_13, citations.json | B-03 | no |
| 4 | 6Li reading of the NDP value not weighed | added | group_B, synthesis | B-04, C-05 | no |
| 5 | B-06 confidence did not reflect the Fig. 2 / Fig. 3 disagreement | High to Medium, defence added | group_B, synthesis | B-06 | no |
| 6 | -1 V opposite-sign shift not mentioned | added; High to Medium | group_C, synthesis | C-07 | no |
| 7 | Record lookups for [1], [20] had no citation entries | added | citations.json, synthesis | — | no |

Final sweep: the one unsupported description of a source was searched for and no remaining use was found.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-015 and C-016 (setup papers the paper cites for ToF-ERDA; B-03 does not rest on them); C-001 and C-020 (bibliographic details of the paper's [1] and [20] only).
