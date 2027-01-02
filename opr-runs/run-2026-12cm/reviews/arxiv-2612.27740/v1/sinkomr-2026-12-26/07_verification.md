# Verification log

Done in a fresh context: yes (a separate agent with the phase files, not the reasoning behind the review)
Web access: yes

## 1. Sources

Records: `verify_citations.py` on `citations.json` gave 11 matches of 11 (authors and year; titles with markup in the record compared by hand). Quotations: the ten from arXiv copies matched their texts mechanically; the Uchida abstract was re-read through OpenAlex.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Baykusheva et al. 2022 | full_text | error | other | patched: the sample is a bulk LBCO crystal, not a "film of similar composition" |
| C-003 | Uchida et al. 1991 | abstract | error | unsupported | patched: weight below 1.5 eV is not a measured absorption at 1.55 eV; E-05 now rests on C-001 and the paper's p. 6 |

Valid: C-002, C-004 to C-011 (9 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-06, I-4 | Eq. (27) bracket −1.27 eV³ | −1.27 | −8(1.13²)(3.23) + 24(1.13²)(0.5) + 16(4.1)(0.25) | yes |
| F-06 | −31.9 eV³ with the other sign | −31.9 | −33.0 − 15.3 + 16.4 | yes |
| F-06, I-4 | shift −2 to −3 meV | −1.6 to −3.4 meV | bracket × J1(A/2)²/Ω², A = 0.22, 0.32 | corrected |
| F-06 | −40 to −85 meV | −40 to −85 | −31.9 × the same factor | yes |
| F-06 | +12 to +26 meV; 4\|V\|²∆/(∆² − ħ²Ω²) | +12 to +26 | \|V\|² = 2 tpd² J1²; second-order perturbation theory redone | yes |
| F-07 | p_y − d and p_x − d differences | as stated | from Eqs. (21)–(23) | yes |
| F-02, I-3 | 13 MV/cm; eEa/ħΩ 0.32 and 0.22; factor about 2 | 13.3; 0.32; 0.22; 2.2 | E = (2I/ε0c)^½, I = F/(1.064 × 40 fs), a = 3.78 Å | yes |
| E-01, I-1 | about a quarter at 0.5 ps; decay about 0.35 ps; below 10⁻²⁰ | 0.24; 0.354 ps; 2 × 10⁻²³ | 18/74; 0.5/ln(74/18); exp(−0.5²/2σ²), σ = 49 fs | yes |
| E-01, I-1 | 74 meV (0 ps), 18(5) meV (0.5 ps) | about 74 (curve), about 18 (point) | Fig. 4c at 600 dpi | yes; wording now says which is curve and which point |
| F-05 | analytic about 38 meV; about 70% | 38; 0.69 | Supp. Fig. 13, 38/55 | yes |
| D-02, I-2 | CT width narrows by about 0.1 eV; XAS +103(19) meV | yes | Supp. Fig. 12, Fig. 2d | yes |
| A-04 | 114 fs | 114.2 | (40² + 15² + 100² + 35²)^½ | yes (random) |
| D-04 | 3.3% | 3.3% | 72/2180 | yes (random) |
| A-03 | 1.1 mJ/cm² absorbed; order 100 K in-train | 1.13; about 140 K | 10 × 0.85 × (1 − e^(−53/370)); 2q(t/πκc)^½ | yes (random) |
| D-06 | x = 0.40 value 74(6) meV | about 73(6) | Fig. 4f | corrected (random) |
| C-04, C-05 | Fig. 3d and 3f values | agree within reading error | Figs. 3d, 3f | yes (random) |

## 3. Quotations

All 41 claim texts were matched against the paper's text: 39 exact. C-03 and E-03 are split by a page break and were checked by hand: both are verbatim and correctly located. Quotations added in this phase ("an effective increase in hole concentration", "the sign and approximate magnitude") are verbatim from p. 6.

## 4. Consistency

`claims.json` was built from the registry and blocks with `build_claims.py`. The synthesis table, headline table, issue headings and group counts were updated to match the two changed claims. `run.json` said `partial` for citation verification while the synthesis said `all`; every source is confirmed or corrected, so both now say `all`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Major) | Reduced Ud and added holes would soften the exciton, so populations cannot cause the hardening; the model peak follows the pulse | no | answered with evidence in the block and I-1: the paper ascribes its own positive tail to populations, and the closed cluster keeps no excitation. Stays Major | — |
| E-05 (Major) | The caption is a model schematic | no | answered: the caption and Methods speak of the observed increase. Stays Unsupported, Major | — |
| D-02 (Major) | A loss feature without a final-state core hole does not move with small detuning; shifts occur where XAS does not shift | partly | answered with evidence: no incident-energy dependence shown; the low-doping CT shifts are about two standard errors. Stays Major | — |
| D-08 (Major) | The cluster calculation links the peak shift to Cu–O dressing | yes (F-05, F-06, D-02) | none | — |
| E-03 (was Major) | The sentence is hedged and limited to effective photo-doping, meaning added hole concentration; Ud screening is treated separately | partly | severity lowered to Minor | p. 4–6: "suggesting", "effective photo-doping", "an effective increase in hole concentration". The stated exclusion needs only a caveat about electron–hole pairs; the wider population question is already carried by E-01, so no conclusion changes through E-03 |
| F-01 (was Major) | The claim is qualitative; the paper prints 50 against 72(5) meV and claims sign and approximate magnitude | no | verdict raised to Supported, severity removed | p. 6 and Fig. 5b,d: hardening and fluence trend are shown, and the smaller size is stated by the paper. The unstated amplitude conversion does not affect sign or trend and is carried by F-02 |
| F-02 (Major) | Parameters are from earlier work, and the trend holds for any amplitude ∝ √F | no | answered: this protects the trend, not the approximate magnitude. Stays Major | — |
| F-05 (Major) | The paper says higher-order terms matter, and the many-body Floquet result does not depend on the projection | yes | none; the explanation and the Methods reading of it still need the missing link | — |
| F-06 (Major) | A red-detuned drive does produce level repulsion | yes | none; the claim is made "within this expansion", whose formulas give the other sign | — |
| G-01 (Major) | The abstract states a route, not a demonstrated capability | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-001 sample called a film of similar composition | bulk crystal of a related cuprate | group_A, 05_methods, 06_synthesis, citations.json | A-03 | no |
| 2 | Absorption at 1.55 eV inferred from the Uchida abstract; "finds" for a statement the source asserts | reworded; rests on C-001 and p. 6 | group_E, ref_32, 06_synthesis, citations.json | E-05 | no |
| 3 | F-06 shift range misrounded | −1.6 to −3.4 meV | group_F, 06_synthesis | F-06 | no |
| 4 | D-06 value 74(6) | 73(6) | group_D, 00_extraction | D-06 | no |
| 5 | 18(5) meV called a fitted shift | curve and data point distinguished | 06_synthesis | E-01 | no |
| 6 | Authors' replies missing | added to blocks D-02, E-01, E-03, E-05, F-01, F-02; I-1 and I-2 extended | group_D, E, F, 06_synthesis | as listed | see 7, 8 |
| 7 | E-03 rated Major | Minor; old I-3 moved to Minor points, issues renumbered | group_E, 06_synthesis, claims.json | E-03 | severity |
| 8 | F-01 rated Partially Supported, Major | Supported; new I-3 covers F-02 alone | group_F, 06_synthesis, claims.json | F-01 | yes |
| 9 | run.json citation line said partial | all | run.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the two misread statements.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Uchida et al. was read as an abstract only, and the arXiv-read sources were not compared with their published versions.
