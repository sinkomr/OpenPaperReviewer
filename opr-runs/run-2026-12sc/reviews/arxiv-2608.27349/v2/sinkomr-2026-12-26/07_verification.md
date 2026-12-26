# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-018 | Williams, McQueen, Cava, The stoichiometry of FeSe | full_text (arXiv:0907.0174v1) | error | misattributed | venue and DOI replaced (Solid State Commun. 149, 1507; doi:10.1016/j.ssc.2009.07.011); statement unchanged |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008, C-009, C-011, C-015, C-016, C-017, C-019 (13 sources), and C-020, added in this phase. The record lookup on C-018 as first given reported a match on author and year but not title: its DOI belongs to a different paper. C-006, C-010, C-012, C-013 and C-014 remain unverified.

How the quotations were checked: C-001 to C-004 against the OpenAlex abstracts, the others against the fetched full texts.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03 | Fig. 3a = Fig. 2 (295 K) + 2.2e5, r = 0.9995 | 2.22e5 (residual sd 5.0e3), r = 0.99948 | difference and correlation of digitized points | yes |
| D-03 | integral rises, goes negative, returns near zero | +1.86e8 at 990 Oe, -1.85e8 at 4555 Oe, end 2e7; with offset 1.35e9, monotonic | trapezoidal integration | yes |
| D-03 | linear term "six times" the structure | 7 times the largest excursion | 1.35e9 / 1.9e8 | no; reworded |
| D-02, D-05 | r = 0.986, 0.92, 0.95 | 0.9855, 0.924, 0.948 | marker values | yes |
| D-05, I-2 | 25 K and 295 K "nearly identical" | peak-to-peak 3.36e5 and 6.24e5, ratio 1.86 | range of each trace | no: same shape, not same size; reworded |
| E-01 | Figs. 7-9 on the Fig. 2 sweep | r = 0.9996-1.0000, residual 72-96 a.u., lag 0.25-0.50 Oe, step 1.47 Oe; per-panel constant 2.7-3.8e3 | lag search on line vertices | yes; "one constant" reworded to one per panel |
| E-02 | median spacing 19 Oe; broad maxima 47-63 Oe | 19 Oe for windows of 21-121 points (15 for 11); spectral maximum 47-63 Oe at 41 points, 57-74 at 61 | moving-average high-pass, FFT | median yes; maxima depend on the window, reworded |
| C-05 | crystal minima about 1750 and 2350 Oe | 6.2 K: 1700-1825 Oe; 3.5 K: 2175-2300 Oe; both still falling at 1300 Oe | running median on Fig. 1 markers | yes |
| C-04 | g = 4.8 at 1400 Oe | 4.80 | hν/μB = 6721 Oe at 9.407 GHz | yes |
| E-06 | 6.6e-4 Oe per quantum in a 200 µm particle | 6.6e-4 Oe | 2.07e-15 / (π × 1e-4²) T | yes |
| E-06 | 25.5 Oe with paper's inputs | 25.5 Oe | 2e-15 / (μ0 π 1e-12 / 4) = 2026 A/m | yes |
| E-06 | 66-96 Oe for λ(0) = 400 nm | 66, 95 Oe (445 nm: 53, 77) | λ² = λ0² / (1 - (7/Tc)^4) | yes |
| F-01 | λ² ratio 2.3 | 2.31 | 1 / (1 - (295/340)^4) | yes |
| F-02 | 339 K; 371 K | 339.1; 370.9 | 295/0.87; 295/(7/8.8) | yes |
| F-03 | 51.6 meV | 51.6 meV | 1.76 × 1.381e-23 × 340 J | yes |
| G-02 | 37-fold | 36.9 | 295/8 | yes |

## 3. Quotations

Claim texts are matched against the paper's text by `build_claims.py`. The one warning (C-02) was checked by hand: the text layer joins "magnetic-field" across a line break; the sentence is verbatim on p. 2.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks after the changes; the synthesis table was updated for D-03. The validator compares the three.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | Crumbling and changed curves show the material changed | yes: change is not identification | none | — |
| C-02 | The same group's crystal study ties the curves to superconductivity | yes: it shows one direction only | none | — |
| D-02 | The claim is only that both are U-shaped | yes: held in part | wording on amplitude and minima | — |
| D-03 | Fig. 2 had its baseline removed and Fig. 3a restores it | partly: baseline unknown | verdict lowered, Contradicted to Unsupported; severity unchanged | Each Fig. 2 trace averages to about zero, so the plotted negative values do not fix the sign of dP/dH; the conclusion is unshown rather than disproved |
| D-04 | Offered only as "can be explained" | yes: depends on D-03 | none | — |
| D-05, D-09 | At 25 K the powder is curved while the crystal is flat above 8 K | yes: difference from the crystal is not evidence of superconductivity | none | — |
| E-02 | "Quasi-periodic" allows scatter, which Sec. 3.3 explains | yes: held in part | none | — |
| E-04 | Worded "can be caused" and "possible" | yes: Conclusion 4 asserts it | none | — |
| E-05 | An out-of-plane or effective λ could be near 1 µm | partly | answered: no direction is named, powder unoriented, no such value in the cited preprint; confidence stays Medium; C-020 added | — |
| E-06 | Vortices enter in bundles (Sec. 3.3), or grains are micrometre-sized | now yes | answered in the E-06 block | — |
| E-07, G-04 | Rest on several observations together | yes: each fails separately | none | — |
| F-01, F-02 | The estimate is explicitly approximate | yes: no measured input from the powder | none | — |
| G-01, G-02 | Two arguments support it (curve shape, vortices) | yes: neither holds | none | — |
| G-03, G-05 | Hedged "probable"; implication only | yes: both depend on G-01 | none | — |
| E-01, F-03, C-05 (Contradicted, Minor) | Windows are zooms; rounding; "in the region of" | yes: E-01 text says narrowing gave increased resolution on a grid that is unchanged; 54 against 51.6 is not rounding; 1300 Oe is outside both minima | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-018 given another paper's venue and DOI | replaced; status corrected | citations.json, 06 | B-03, D-06 | no |
| 2 | 25 K and 295 K traces called nearly identical and temperature-independent | same shape, 1.9 times different in size | group_D, 06 | D-02, D-05, D-09 | no |
| 3 | D-03 Contradicted although the review says the baseline is unknown | Unsupported | group_D, 06, claims.json | D-03 | yes |
| 4 | "Six times" for the linear term | about seven times | group_D | D-03 | no |
| 5 | Spectral maxima and "constant marker offset" stated too precisely | window dependence and per-panel constant stated | group_E, 06 | E-01, E-02 | no |
| 6 | λ comparison rested on one measurement; bundle reply not addressed | second measurement (C-020) and reply added | group_E, 06, citations.json | E-05, E-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the wrong C-018 venue or DOI outside this log and the correction note.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (background, A-02), C-010 (A-04 reference list), C-012 and C-014 (books; C-014 for the paper's vortex-diameter assumption), C-013 (dissipation background, C-02). No Critical or Contradicted finding rests on any of them.
