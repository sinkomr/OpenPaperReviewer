# Verification log

Done in a fresh context: yes (a separate agent with the skill, the review folder, the paper and the reanalysis files)
Web access: yes

## 1. Sources

Records checked with `verify_citations.py`; quotations matched against the downloaded source texts.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Fazio and van der Zant, Phys. Rep. 355 | full_text | error | other (quotation taken from the frustrated f = 1/2 case) | patched: zero-field quotation; D-01 sentence reworded |

Valid: C-001, C-003 to C-012 (11 sources). The three year "mismatches" reported for C-002, C-003 and C-008 are preprint year against publication year; C-003's journal reference and DOI were confirmed in the arXiv record. C-010 (Zenodo) has no Crossref record; its code was read locally, and its quotation was replaced by the line that supports B-03. C-012 (correction notice on [22]) was cited without an entry; it was opened and added.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01 harmonic estimate | 7, 9, 16, 26% | 6.8, 9.1, 16, 26% | ω² = E0 EJ γk/ħ²; bond ⟨δ²⟩ = √(E0/EJ)⟨√γk⟩/4, ⟨√γk⟩ = 1.92; 1 − exp(−⟨δ²⟩/2) | yes; derivation correct |
| D-01 "only a small effect" | stated generally | about 50% at EJ = 0.2 K | same formula, E0 = 1.6 K | overstated; restricted to high density |
| D-01, C-02 factor two at 1.2 K | 4.1 vs about 9 K | 4.14 vs 8.9 K | Eqs. 1–4, γB = 2.75, 242 Ω | yes |
| A-05 Sharvin | 258 Ω | 258 Ω (N = 50), 256 Ω (N = 50.5) | h/(2e²N) | yes; measured 242 Ω is slightly below |
| A-05 ξind, ℓ | 0.99, 0.60 µm | 0.99, 0.60 µm | formulas in the block | yes |
| A-02 | 2.38; +24%, −8% | 2.38; +24%, −8% | Eq. S3; relative to the 1.3 µm cooldown of Table S1 | yes |
| A-04 | 0.200, 0.397 K; 4.0 fF | 0.200, 0.397 K; 3.98 fF | Table 1 | yes |
| B-03 | 0.2 K for b = 400 nm; α 0.305 to 0.300 | same | `sample_400nm/sweeps.py` default, called without override by the figure-3 notebook | yes |
| B-04 | r = −0.48, −0.71, −0.86, +0.17, +0.55, −0.14 | same | `tools/more.py` rerun | yes |
| B-05 | α 0.24–0.33 | 0.237–0.326 | `tools/fits.py` rerun on `rho.npz` | yes |
| B-06 | 0.279, 0.026; 0.588, 0.087 | same | Fig. 9 labels | yes |
| B-07 (b = 200 nm) | 11.5 / 15.6 K, 1.36 / 1.46 K | 11.1 / 15.5 K, 1.34 / 1.45 K | own script from the raw traces at σN = 3.3 per kΩ | yes, within binning |
| C-01 | 47, 26, 78, 55% | 46.8, 25.8, 78.2, 55.4% | `fits.py`, `more.py` rerun | yes |
| C-02 | 1.00, 1.08 vs 1.14–1.21 K | 1.00, 1.08 vs 1.14–1.21 K | interpolation at ρs0 = 6 K | yes |
| E-07, E-09, I-2 slopes | 29 and 0.7 per volt, "40 times" | slopes reproduce; 3 per volt at −1.22 V, 14 at −1.40 V | `rho.npz` | ratio misleading: it divides by the slope beside the maximum, which vanishes; restated as about tenfold |
| E-07 stripe spacing | about 10 µm | 10–30 µm by eye | Figs. S20, S23, S24, 40 µm scale bar | no; corrected |

The reanalysis traces and `rho.npz` were reused; `analyze.py` was read but not rerun. The released b = 300 nm script's double rotation of the background (methods, topic 2) was confirmed in the code.

## 3. Quotations

`build_claims.py --paper`: 32 of 34 claim texts exact, 2 as words only (A-02, E-08), both checked by hand against pp. 4–5 and 12–13; none missing. Quoted phrases in the Critical and Major blocks and the defence replies were checked against pp. 9–13 and p. S10.

## 4. Consistency

Verdict, severity and confidence agree across blocks, synthesis table and `claims.json`. D-01 listed "Blocked by: C-04" and E-09 "Blocked by: D-01" (in the block), although neither fails only because of that claim: D-01's line was removed; E-09's was removed too. Dependencies stay in the registry.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Critical) | Stated as a hypothesis (p. 9) and with "suggest … may" (p. 13); expected near the transition; a similar array has a larger charging energy (C-008) | partly | answered with evidence; rating kept, confidence Medium. The abstract drops "may" and claims "throughout the superconducting phase"; no narrower quantum statement rests on the paper's own measurements | — |
| E-09 (Critical) | "May … amplify" (p. 13); the paper itself offers density inhomogeneity (pp. 11–12) | no | answered; slope argument weakened and its limit stated; rating kept | — |
| C-02 (Major) | Assumption stated (p. 9); short junctions argued at Vg,peak (p. 15) | partly | answered; kept: the abstract omits the condition and p. 15 covers only Vg,peak | — |
| C-04 (Major) | "Within standard junction models" is already a condition | yes | none: only the short-junction form is simulated | — |
| E-08 (Major) | "May then act as nucleation sites" (p. 12) | partly | none: pp. 12–13 state the attribution without hedging | — |
| C-01 (Contradicted, Minor) | The Monte Carlo carries the argument | no | answered | — |

No severity changed. A second reader who counts the body's "We hypothesize" as governing the abstract could rate D-01 as overstatement rather than failure; this is the most judgement-dependent rating in the review.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-002 quotation from the f = 1/2 case | zero-field quotation; wording | citations.json, group_D, synthesis table | D-01 | no |
| 2 | "Paper's EC implies only a small effect", without a range | limited to high density; low-end estimate and C-008 value added | group_D, synthesis, methods | D-01 | no |
| 3 | "40 times" slope ratio | about tenfold, with the measured-slope caveat | group_E, synthesis | E-07, E-09 | no |
| 4 | b = 400 nm transport treated as not usable for co-occurrence; Figs. S19 and S24 show it | three arrays, not two | group_E, synthesis | E-05 | no |
| 5 | "150 mK figure not located" in Léonard et al.; it is there | "Supports" | ref_29, synthesis | E-11 | no |
| 6 | Stripe spacing "about 10 µm" | 10–30 µm | group_E | E-07 | no |
| 7 | SI's V–I grounding test (p. S11) not mentioned | added | group_E, synthesis | E-11 | no |
| 8 | Paper's stated assumption and hedges not reported | added | group_C, group_D, group_E, synthesis | C-02, D-01, E-09 | no |
| 9 | Unsupported "Blocked by" lines | removed | group_D, group_E | D-01, E-09 | no |
| 10 | Correction notice with no table entry; "et al. et al." | C-012 added; fixed | citations.json, synthesis | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (C-002 is now corrected).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among those the review relies on. The paper's references [9]–[12], [18], [35], [43] and [59]–[66] were not read; no verdict rests on them.
