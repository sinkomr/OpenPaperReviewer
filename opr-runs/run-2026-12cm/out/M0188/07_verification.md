# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

All nine records matched in the lookup (C-009's title holds MathML and was compared by hand). No source is in error or could not be opened.

Valid: C-001 to C-009 (9 sources). Abstract only: C-001, C-004, C-005, C-006, C-008; their abstracts were fetched again from the OpenAlex index. Full-text quotations (C-002, C-003, C-007, C-009) were checked against the downloaded preprints.

Two entries were edited without being errors: the C-005 quotation had stopped before the expression it supports, and is now given in full with the index's TeX transcribed; C-009 is now also listed under B-03. A remark attached to C-008 ("higher capillary number") was not visible in its abstract and was removed. No open copy of C-001 or C-008 was found (`open_copies.py`: OpenAlex 0, arXiv 0).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03 Dukhin length | 850 nm | 848 nm | σ = √(8εkTn) sinh(eζ/2kT) = 6.7 mC/m²; σ/(en), n = 4.94×10²² m⁻³ | yes |
| C-03 2l/h0 | 8 to 35 | 7.6 to 34.7 | 1700/225, 1700/49 | yes |
| C-03 diffuse-layer length | 1.26 µm; 0.4 µm | 1.25; 0.40 µm | Bikerman form, both faces (fits used 1.23 and 0.38) | yes |
| C-03 speed drop, 1.35 mm | ×1.8 | 1.77 | 0.288/0.163 mm/s | yes |
| C-03 refit Δζ | -4.5→-8.2; 3.6→4.9 mV | same | rerun of the fit | yes |
| C-03, I-3 voltage ratio | 4.6→5.6, "more sublinear" | 5.2 after refit; higher ratio is less sublinear | U(1000)/U(100) with Δζ = -8.2 mV | **no** |
| C-05 film at rest | 134, 70, 92 nm | same | λ ln(64nkTγ²a/γ_s) | yes |
| C-02 ratios | 0.6, 1.6, 3.5; 0.4 to 4.4 | same | model rerun on digitized points | yes |
| C-02, D-05 peak | 0.32 mm/s "reproduces Fig. 4" | 0.318 (Fig. S2); Fig. 4 draws about 0.35 | 400-500 dpi render | **partly** |
| D-03 | 2.1 against 9.5 | 2.14 against 9.47 (0.01 cmc); 8.0 against 7.8 (0.1 cmc) | U and L_f = L_B - 2a | yes, but 0.1 cmc omitted |
| D-06 | 60 to 80 | 59 to 77 | 106, 138 µm/s over 0.68×2.6 µm/s (Fig. S2) | yes |
| D-01 Fig. 3b ratios | 1 cmc 1.2-1.45; 0.5 cmc absent | 1.15-1.35; 0.6-0.9, one 1.4 | pixel positions on log axes | **no** |
| D-02 | ×90; ×11 | 90; 11 (25 at 1 cmc) | 235/2.6; 2.9/0.26, 6.2/0.245 | yes |
| B-01 potentials | ζ_B, ζ_C of Fig. 2b inset and S4 | same within 1 mV; S3d + S3f reproduce S4 | read at 400-500 dpi | yes |
| B-03 Eq. (2) | -139 mV | 139 mV | θ = 0.048 | yes |
| B-04 Γ∞ ratio | 1.7 to 1.9 | 1.66 to 1.93 | 6.14/3.70, 6.14/3.19 | yes |

## 3. Quotations

All 30 claim texts were matched against the paper: 27 exact; B-04, D-07 and E-03 match as words only and their symbols were checked by hand (D-07, E-03 on the rendered p. 5; B-04 against the text layer). None was not found. D-06 cited a "Sec. S3F" that does not exist (S3E).

## 4. Consistency

No verdict, severity or confidence differed between blocks and synthesis before the corrections below. `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 | Like-charge reversal is new | partly | none (Major stands: the wording claims more) | — |
| B-01 | "Stronger" means relative to the wall; the trend is shown in the inset | yes, as strongest reading | severity lowered | p. 5 conclusion and p. 2 "marks the point where the EP contribution overcomes": two opposing effects and the reversal hold whichever potential moves |
| C-02 | One Δζ per concentration captures sign, voltage trend and a maximum | yes | none | — |
| C-03 | Fits are good without conduction | yes | numbers corrected; Major stands | — |
| C-05 | h0 is stated as following from Eq. (4) | partly | severity lowered | p. 3, Eq. (4); speeds in Figs. 2a and 4 put most films above about 110 nm, so only the thin end needs a caveat |
| D-01 | No adjustment, two decades, mostly within a factor 2 | partly | answered with evidence; Major stands | — |
| D-02 | The baseline is stated and standard | no | verdict raised to Supported, severity removed | p. 4: εΔζΔV/(ηL) and L/L_f; Fig. S3c colloids are 11 to 25 times slower; the order of magnitude holds, and a missing control is a note |
| D-03 | The 0.1 cmc series follows 1/L_f | no | verdict and severity lowered | Fig. 4 (0.1 cmc); p. 5 optimal length does not depend on the exponent |
| D-06 | Spherical theory is only used near L_B = 2a | partly | answered with evidence; Major stands, since p. 4 presents it as quantitative across confinement | — |
| E-02 | "Opens routes" is prospective | yes | none (no salt limitation is stated) | — |
| E-03 | Surfactant raises the potential relative to a bare bubble | no | verdict and severity lowered | p. 5 side remark, not repeated in abstract or conclusion; Fig. 2b has no surfactant-free point, so it is unsupported rather than contradicted |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Surface conduction said to make the voltage curve more sublinear | Less sublinear; ratio after refit 5.2 | group_C, synthesis | C-03 | no |
| 2 | 1/L_f judged on 0.01 cmc only | 0.1 cmc added | group_D, synthesis | D-03 | Contradicted Major → Partially Supported Minor |
| 3 | E-03 treated a concentration trend as refuting surfactant versus none | Rewritten | group_E, synthesis | E-03 | Contradicted Major → Unsupported Minor |
| 4 | D-02 did not credit the baseline stated on p. 4 | Added | group_D, synthesis, methods | D-02 | Partially Supported Major → Supported |
| 5 | Severity above the rubric's test | Lowered | group_B, group_C, synthesis | B-01, C-05 | severity only |
| 6 | Fig. 3b ratios partly wrong, 0.5 cmc missing | Re-read | extraction, group_D, synthesis | D-01 | no |
| 7 | Fig. 4 peak taken from own calculation | Both values given | group_C, group_D | C-02, D-05 | no |
| 8 | "Δζ not tabulated": two values are in Sec. S3E | Corrected | group_C, synthesis | C-06, C-07 | no |
| 9 | Unseen remark on C-008; incomplete C-005 quote; "Sec. S3F"; Eq. (S12) description | Corrected | citations, group_C, group_D, methods, synthesis | C-03, D-06 | no |

Final sweep: no source is marked as an error; the removed C-008 remark appears in no phase file.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The value θ = 0.076 that the paper cites to Blanc et al. could not be checked (abstract only) and is marked so. The disjoining-pressure and Bikerman expressions are the reviewer's recall, not an opened source.
