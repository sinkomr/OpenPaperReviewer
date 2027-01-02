# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error and none could not be opened, so there is no row to list.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). Records: `verify_citations.py` reports 6 matches (first author and year; titles with MathML compared by eye). It lists the 2021 correction on C-002, which was not opened. Quotations: C-001, C-002, C-004, C-005 found in the downloaded preprint text; C-003 and C-006 found in the OpenAlex abstracts. C-001 was also re-read for the 5 K refinement. The Sn critical field under A-02 is a flagged recollection, not a cited source; no verdict rests on it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-02, F-06 | degeneracy; M/H = 0.388 µB/T for H ∥ c | 0.3883-0.3885 at 0.01-3 T | own code (local-field alignment, random starts); analytically the energy is invariant under rotation about (h_a, h_b, 0) | yes |
| F-02 | nearest state 32 and 22 degrees | 32.2, 22.4 | cos θ = 0.0837/(2·0.002·2·12.25), θ = 31.4 | yes |
| F-03 | ac angle 0, 34, 49 degrees for J2 = 0.0015-0.0025 | 0, 32, 48 | formula used h_a alone; the net field is (h_a, h_b) | no, corrected |
| F-03 | Hsat about 18 T | 18.0 T | 2·2·0.149·3.5/(2·0.05788) | yes |
| F-06, F-07 | Fig. 11 reproduced for a, b | zero-field/plateau 0.32, 0.96 vs 0.30, 0.95 read | pixel reading of Fig. 11 at 300 dpi; H ∥ c reads 0.74 | yes |
| F-09 | M = 6.84 of 7 µB at 17.6 T | 6.84 | review script rerun | yes |
| C-04 | misfits of 3-7 error bars | 3.5-6 | (220) xx, zz; (200) xz, zx read from Fig. 5 | yes |
| C-05 | (300) tension about 2σ | 1.9σ | (0.39 − 1/3)/0.03 | yes |
| C-07 | 59 degrees | 58.8 | atan(4.3/2.6) | yes |
| C-08 | about 40 degrees | 41 | (0.777, 0.174, 0.607)·(0.43, 0.77, 0.47) = 0.75 | yes |
| D-03 | canting about 1 degree | 1.0 | 3.47 meV/(2·100 meV) | yes |
| F-07 | slope about a third | 0.33 | 0.21/0.5585 = 0.376 µB/T (χ read from the block); 0.12/0.376 | yes |

Model check in detail. Eq. (2)-(3) were implemented as printed, with unit vectors in the staggered term. Neighbour counts, double counting, or S in place of Ŝ only rescale parameters and cannot remove the rotational symmetry. All sign patterns of σ and τ were tried with H ∥ c. The only alternative near the refined ac angle that gives an H ∥ c flop (σ = + − + −, τ = + + − −) has bc below 1 degree, flops near 0.05 T and starts at 0.78 of the plateau for H ∥ a against 0.30 in Fig. 11. The printed assignment with a branch that keeps c along the field gives 0.73 of the plateau for H ∥ c, matching Fig. 11 (0.74).

## 3. Quotations

`build_claims.py` compared all 43 claim texts with the paper: 41 exact, 1 as words only (G-01, checked: symbols only), 1 not found (B-04). B-04 was checked by hand: it is verbatim in III p. 3-4 and is split in the text extraction by the captions of Figs. 2 and 3.

## 4. Consistency

No difference between scrutiny blocks and the synthesis table was found before the corrections. `claims.json` was built from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 | Most elements of seven reflections match; (010), (110), (300), (210) agree well | yes | none | — |
| C-05 | Angles at 7.5 and 2 K are consistent and the ac value sits between earlier ones | yes (C-06) | none | — |
| C-08 | The sentence itself says the b component is smaller, and p. 5 gives 15 against 50 degrees | no | verdict Contradicted to Partially Supported; severity Major to Minor | III p. 5 and V p. 9 disclose the b difference. The kind of structure agrees, and Wilde's fit with 12 K a and c values is nearly as good, so no result of this paper changes. |
| C-09 | SNP removes absorption, the main source of the dispute | yes | none | — |
| D-03 | The conclusion says "within the sensitivity of the experiment"; strong Mn exchange makes a response unlikely | partly: no limit and one temperature remain | none | — |
| D-04 | Mn orders at 320-350 K, so 1.5 T cannot plausibly disturb it | yes: plausibility is not a measurement | none | — |
| E-04 | Fig. 8a shows the b-axis peak; the conclusion claims flops only along a and c | no | severity lowered | V p. 9 ("for fields applied along the a and c axes"): no conclusion uses an H ∥ b flop; the assignment and the Fig. 9a points need a correction. |
| F-01 | Eu2+ is L = 0, and V already allows for additional terms | yes | none: the stated reason is symmetry, and an allowed term could change what the staggered fields are needed for | — |
| F-02 | Fields are "essential", which is not a claim of sufficiency; another τ pattern may be meant | yes, alternative now tested | none (narrower form already stated) | — |
| F-03 | J1 is fixed by the saturation field; parameters are called phenomenological (IV p. 8) | yes | none; formula corrected | — |
| F-06 | The code may use another τ or an extra term | yes, now tested | confidence Medium to High | — |
| F-09 | The statement is hedged and the conclusion says the model does not account for Hc2 | no | severity lowered | V p. 9 ("nor does it account for the Hc2 anomaly") and open question (2): the conclusions do not rest on F-09. |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-08 judged Contradicted without the paper's own b caveat or Wilde's nearly equal alternative fit | Partially Supported, Minor, Medium; alternative fit added | group_C, ref_16, 06 | C-08 | yes |
| 2 | E-04 rated Major although no conclusion uses it | Minor | group_E, 06 | E-04 | no |
| 3 | F-09 rated Major although the conclusion states the limitation | Minor | group_F, 06 | F-09 | no |
| 4 | J2 sensitivity used h_a alone and called the rounding range "widened" | \|h\|; ac angle 0 to about 48 degrees | group_F, 06 | F-03 | no |
| 5 | H ∥ c explanation rested on inference only; the best alternative sign pattern was not reported | Fig. 11 initial values and the τ = + + − − test added; F-06 confidence High | group_F, 05, 06 | F-02, F-06 | no |
| 6 | Synthesis issues and references to them | Major issues renumbered I-1 to I-4; C-08, E-04, F-09 moved to section 4 | 06 | — | no |
| 7 | Citation verification recorded as partial though all six sources were opened and confirmed | all | 06, run.json | — | no |

Final sweep: no source is marked as an error, so no use of one remains.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-003 and C-006 were read as abstracts only; C-001, C-002, C-004 and C-005 as preprints.
