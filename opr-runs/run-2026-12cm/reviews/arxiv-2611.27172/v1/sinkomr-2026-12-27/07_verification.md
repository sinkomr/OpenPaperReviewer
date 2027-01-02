# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the review's outputs, not the reasoning that produced them)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Crocker et al. 2000 | abstract | error | unsupported (two added details) | patched wording in B-08 and E-05 |
| C-008 | Keblinski and Thomin 2006 | abstract | error | unsupported (one added detail) | patched wording in E-03 |

Valid: C-001, C-003, C-004, C-005, C-006, C-007, C-009 (7 sources). All nine records matched on DOI lookup. Abstracts were reopened through OpenAlex; the full texts of C-001, C-004, C-006 and C-009 were searched for the recorded quotations in the copies held from Phase 4.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04 bound at 4.67 s | 0.0043 | 0.0043 | 2 x 0.01 / 4.67 | yes |
| A-04 bound from Fig. 3(b) | about 0.005 | 0.0046 | Rayleigh fit to histogram, sigma_1 = 0.17 at 0.93 s (reproduces bar heights), scaled by (4.67/0.93)^-1.14 | yes |
| A-04 readings of Fig. 1(b) | 1.2, 0.12, 0.087 | 1.18, 0.118, 0.087 | axis pixels | yes |
| C-01 K and Eq. 7 | 8.4e-8; 0.30 and 0.072 s^-1 | same | direct evaluation; units give s^-1 | yes |
| C-01 quasi-steady part | 0.016 s^-1 "at the first point" | 0.016 at 0.93 s; 0.32 at 0.046 s | 3 sigma H d / (4 r^2 t) | value yes, time wrong |
| C-03 exponent and ratios | 4.2; 1.9 to 2.2; 2.4 | same | (2.9/1.6)^2.4; digitized points | yes |
| B-02 fits | slopes and chi^2 | same | script rerun; error bars remain by eye | yes |
| B-03 impulse exponent | t^-5/2 | t^-5/2 | dG0/ds | yes |
| B-03 sustained Stokeslet switched off | not considered | t^-3/2 | integral of tau^-5/2 from t to infinity | no: verdict changed |
| B-08 diffusion time | 12 us | 12.4 us | (1.6 x 2.2 um)^2 / 1e-6 | yes |
| B-08 Gaussian regression | k d/t | same | E[x given d] = Cov/Var x d | yes |
| D-03 density | 0.011; L = 27.3; N = 49500 | same | N pi/6 / L^3 | yes |
| A-06 | 0.39, 0.12 | same | (1/1.6)^2, (1/2.9)^2 | yes |

## 3. Quotations

All 31 claim texts were matched mechanically: 25 exact, 2 as words only (C-02, E-06), 4 not found (A-02, A-04, B-02, B-03). The six were compared by hand with the layout text and are verbatim up to symbol extraction, at the stated locations.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` after the repairs.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-08, B-04, E-01, E-02, E-03 | The model treats t as time since the start of forcing, and -0.8 differs from the memoryless -1 | partly | answered: Eqs. 3-4 force up to t; departure from -1 has an untested ordinary cause (B-02) | — |
| B-03 | Fig. 3 names an unforced unsteady Stokeslet, which does decay as t^-3/2 | no; the review said the exponent was wrong | verdict lowered from Contradicted to Unsupported; still Critical | Fig. 3 caption, p. 3: the benchmark is right for unforced decay; the contrast still fails because the data are forced (p. 7) |
| C-03 | Fig. S4 may agree at larger r; near-field and binning effects | partly | confidence High to Medium; verdict and severity kept | p. 5 (Fig. S4 cited, not supplied) |
| C-01 | The dashed lines follow the data; level is absorbed by fitted nu | yes | none | — |
| B-02 | t^-0.8 follows the data within most error bars | yes | wording: chi^2 contrast holds at 1.6 sigma only | — |
| C-04 | H = 0.43 +/- 0.02 is in Fig. S5 | yes | none | — |
| C-05 | "Effective" viscosity, order of magnitude only | partly | confidence High to Medium | p. 7 (nu about 1e-6) |
| C-06, C-07 | Memory does anticorrelate the thermal force | yes, I-6 | none | — |
| A-04 | A mislabelled unit or lag; conclusions use sign and shape | partly | severity Major to Minor | p. 2: the text draws only positivity and algebraic decay from Fig. 1(b) (A-02, A-03), and Fig. 3 does not use these values |
| D-03 | A misprint in N or box | partly | severity Major to Minor | pp. 5 and 8 state Phi = 0.12; the control only removes coupling, and no conclusion changes if the number is a misprint |
| E-05 | A Markovian model gives t^-1, not the measured -0.8 | no | answered in block; headline yes to no (a discussion remark, not in title or abstract), so severity Critical to Major | p. 6: stated as "suggests"; the abstract does not make this claim |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | t^-3/2 called the wrong exponent for point-force vorticity | It is right for a Stokeslet switched off; finding now rests on the quantity being forced | group_B, synthesis (former I-2 merged into I-1) | B-03 | yes: Contradicted to Unsupported |
| 2 | E-05 marked headline | Not headline; Major; own issue I-7 | registry, group_E, synthesis | E-05 | severity |
| 3 | A-04 and D-03 rated Major | Minor; moved to section 4 | group_A, group_D, synthesis | A-04, D-03 | severity |
| 4 | Confidence too high | Medium | group_C, synthesis | C-03, C-05 | confidence |
| 5 | Quasi-steady value placed at the first point | at t = 0.93 s | group_C | C-01 | no |
| 6 | "A t^-0.8 line follows from kinematics" | near t^-1 | group_C | C-01 | no |
| 7 | "M ~ t^0.86 gives t^-0.86" without its assumption | adds "if D12 ~ t" | group_B, synthesis | B-08 | no |
| 8 | Noise-offset fit presented as better at both radii | better at 1.6 sigma only | group_B, synthesis | B-02 | no |
| 9 | Source details not in the abstracts | reworded | group_B, group_E, citations | B-08, E-03, E-05 | no |
| 10 | Omitted: a Stokeslet estimate at d/t, and magnitude averaging | added | group_B, group_C, synthesis | B-08, C-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source statement marked as an error. `00_extraction.md` question Q-6 is an open question from Phase 0 and is answered by correction 1.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Crocker, Atakhorrami, Lukić, Viñales and Keblinski were read as abstracts only.
