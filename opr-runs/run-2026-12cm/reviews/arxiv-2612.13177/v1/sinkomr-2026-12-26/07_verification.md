# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open. Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-012, C-013 (11 sources; details in `citations.json`).

- Record lookup (`verify_citations.py`): all 11 match. The C-004 record year is 2025 (first arXiv version); the version read is v3.
- Quotations: all 11 were found mechanically in the source. C-001 to C-004, C-007 to C-009 and C-013 in the local copies; C-005, C-006 and C-012 against abstracts fetched in this phase (Crossref and OpenAlex, Europe PMC).
- Publisher versions of C-003, C-008 and C-009 were not opened; their arXiv copies were read.
- Refs. 43-44 of the paper were not opened and no statement rests on them. The paper's other background references were checked at most as records; no finding rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, D-02 | (ΩR)²/2 = 2.4e-7; 3-4 orders | 2.44e-7; 1.2e4 | Ω = 0.1 deg/µm, R = 0.4 µm; 3e-3/2.4e-7 | yes |
| C-04, I-1 | S3 = 0, u_y = −2xy, trace 0 for u = (x²−y², 2xy) | S3 = 1e-31; u_y ratio −1.0 | Sup. Eqs. 3-11. Eq. 3 uses a clockwise R with a_k at +k·120°; the script uses the same convention. ε_yy: −2x against +2x; trace 0 against 4x | yes |
| D-06, I-3 | Eq. 44 (1,−1) = −(2ttᵀ−\|t\|²I)/\|t\| | same | t = Ωr e_θ substituted | yes |
| D-06 | invariant laws: "principal axes rotate as −θ" | 321: one constant; ε_rr−ε_θθ = βΩr cos 3θ; principal axes rotate as −θ/2 | invariant linear maps solved numerically for 3, 321, 3m, −3m, 6mm (2, 1, 1, 1, 0 constants) | no: wording replaced |
| D-05 | linear coupling needs chirality (not challenged before) | 3m and −3m allow the same law as 321 | same calculation, t = n_z n_⊥ | paper's "forbidden in achiral structures" does not hold for trigonal classes |
| D-07, D-08 | r = 0.91, 0.86, 0.83, 0.93 (hexagon), 0.38, 0.34, 0.45, 0.49 (triangle); rms ratios 6.7-7.4, 7-12; centre trace +0.044 / −0.029 % | identical | digitisation script rerun on the Fig. 4 crop; crop and figure in `figures/` compared by eye: figure correct | yes |
| I-2, D-04 | rms ε_xx 0.12 to 0.07 %; √area 0.84 to 0.70 µm | 0.117 to 0.069 %; 0.84 to 0.70 µm | Fig. 3 script rerun; the Fig. 4 model maps give hexagon/triangle rms 0.72, 0.69, 0.57 (xx, yy, xy) | values yes; inference weakened |
| E-04 | 1.3 mm; 3.84 mm at 0.01; front height 0.24 nm at 1 mm, 1.5 nm at 6 mm | 0.24 and 1.46 nm | LΩ²r²/2, Ω = 0.1 deg/µm, r = 0.4 µm; lengths read in Sup. 13.3.1 and Table 2 | yes |
| E-07 | 4.4-fold (2.09 to 0.48 µm²) against 0.8 to 0.6 µm² | 4.35 against 1.33 | 2.09/0.481; 0.8/0.6. Model anchor (780/310 nm hexagon) is 0.724 µm² at s = 0.60 | yes; caveats added |
| E-03 | E(hex)/E(tri) 1.22 at L = 0, 0.85 at 4 mm | 1.22, 0.85 | c(1) = 0.818 c(0), ĉ = 4.17e-3 and 5.00e-3, w = 48.7 | yes |
| C-08 | 0.17 deg; fringe period 0.33 deg; visibility 0.4 | 0.168; 0.326; 0.39 | 1.4 µm × 0.12; d/W; Gaussian | yes |
| Section 4 | Sup. Fig. 5 uncertainty 0.00046 against 0.000045 | both found | paper text | yes |

On the like-for-like question (E-07): the model's 4.4-fold drop is from its exact triangle to the completed hexagon. The observed 0.8 to 0.6 µm² is the main text's approximate value for the triangular-to-hexagonal transition; the supplement says the BCDI stretch holds no exact triangle. The mismatch also shows in the triangular state itself (2.09 against about 0.8 µm²). The block now also records that the supplement's ratios agree roughly up to s ≈ 0.65.

On the length comparison (E-04): 1.3 mm against 850 µm is a factor 1.5, and the supplement gives the imaged spicule as about 1 mm. This does not contradict "on the order of a millimeter". L is measured from a base assumed flat.

## 3. Quotations

All 40 claim texts were matched by `build_claims.py`: 36 exact, 1 as words only (E-07, page number inside the sentence), 3 not found. The three were checked by hand and are correct: A-04 and C-05 differ by line-break hyphens ("left-handed", "non-random"), E-03 by math symbols. Other quoted strings in the phase files were searched in the paper text; two loose paraphrases set as quotations (synthesis F-01, block D-04) and one reviewer phrase in quotation marks (synthesis section 1) were corrected.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks; verdict, severity and confidence were then compared with the synthesis table by script: no differences.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-06 | "Pristine" means unextracted from its silica, which protects the protein and allowed in situ crystallography | partly | verdict lowered to Partially Supported; severity Major stays (native strain not shown) | p. 5, points (ii)-(iii): silica protects the macromolecules; measurement inside the glass is established |
| C-01 | Lattice and shape are threefold, so one reflection suffices | yes (I-1) | none | — |
| C-03 | Stated as an assumption and tested in Sup. 5 | yes | none; conclusions speak of the resolved strain without it | — |
| C-04 | u_x passes a necessary condition far better than random fields | partly | verdict lowered to Partially Supported; Major stays | Sup. Sec. 5.3 and Sup. Fig. 12: p = 0.056 and 0.014; the narrow statement about u_x holds |
| C-06 | "Intrinsic" means not tied to point defects or growth irregularities | yes: that contrast does not exclude preparation strain | none | — |
| D-04 | Worded "suggesting"; all elastic routes are excluded | yes | none; the Fig. 3 amplitude hint weakened | — |
| D-06 | Hedged "may"; a phenomenological bond-length model with unoptimized values | partly | verdict Contradicted to Unsupported: the objection rests on this review's symmetry argument, not on paper data or an opened source; Major stays | p. 9 "it may couple"; Sup. Sec. 11: "not optimized values", microscopic origin may change them. The coupling remains not established |
| D-07 | Absolute scaling was not enforced | yes: the triangle's pattern also disagrees | none | — |
| D-08 | Agreement is "within one order of magnitude" (p. 9) | yes | none; conclusions drop the qualifier | — |
| E-02 | It is a stated model premise ("requires", "within our model") | yes | none; conclusions do not carry the premise | — |
| E-04 | The claim is an order of magnitude; dependence on stiffness is stated; four values analysed | partly | severity lowered Major to Minor | p. 11 (length scales with the stiffness ratio; "on the order of a millimeter"); Sup. Sec. 13 opening (stiffness not measured, "not a fit"); 13.3.1. The claim holds as a model estimate |
| E-07 | Sup. 13.3.1 states the mismatches and the agreement of area ratios | yes: the Conclusions omit them | none; block now credits the agreeing ratios | — |
| F-01 | "Can act" claims possibility; the abstract says "candidate mechanism" | yes | none | — |
| F-02 | Twist and strain are both measured | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-06 rated against the whole claim | narrower form stated | group_A, synthesis | A-06 | Unsupported to Partially Supported |
| 2 | C-04 gave no credit to the random-field test | narrower form stated | group_C, synthesis | C-04 | Unsupported to Partially Supported |
| 3 | D-06 "Contradicted" without paper data or outside source | re-judged | group_D, synthesis | D-06 | Contradicted to Unsupported |
| 4 | Symmetry description: principal axes "as −θ"; "fixed by the lattice, not the radius" | 321 one-constant law and cos 3θ result given | group_D, synthesis | D-06 | no |
| 5 | D-05 missed that achiral trigonal classes allow the coupling | added | group_D, synthesis, methods | D-05 | no |
| 6 | E-04 said 0.05 was presented "because" it gives a millimetre and weighted 1.3 mm against 850 µm heavily | reworded | group_E, synthesis | E-04 | severity Major to Minor |
| 7 | E-07 said area ratios disagree without saying where they agree | added | group_E, synthesis | E-07 | no |
| 8 | Fig. 3 amplitude ratio presented as a hint against ΩR scaling | shape effect in the model maps explains most of it | group_D, synthesis | D-04 | no |
| 9 | Loose quotations (section 3 above) | corrected | group_D, synthesis | D-04, F-01 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several sources were read at abstract level only, as recorded in `citations.json`.
