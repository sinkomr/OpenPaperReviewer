# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source is in error or could not be opened among those a finding rests on. C-009 to C-012 were already marked unverified (record only) and stay so; no new attempt was made on hosts the network policy had refused.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Lajeunesse et al. 2004 | metadata | could not open | — | stays unverified |
| C-010 | Legros 2002 | metadata | could not open | — | stays unverified; Table 3 used as printed |
| C-011 | Man et al. 2021a | metadata | could not open | — | stays unverified |
| C-012 | Lajeunesse et al. 2005 | metadata | could not open | — | stays unverified |

Valid: C-001 to C-008 (8 sources). Abstracts of C-001 to C-004 were fetched again from OpenAlex; quotations of C-005 to C-008 were matched against the downloaded arXiv copies. `verify_citations.py`: 11 records match; C-002 is reported not found because the script truncates its DOI, and a Crossref query returns the same authors, title, volume, page and year.

The C-005 record was correct, but the review had misread what it implies for A-01 (correction 1).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05 | cone holds 1.5 V0 | 1.52 | 0.79 × 2.4² / 3 | yes |
| D-05 | about 1.25 at a ≈ 1 | 1.25 | 0.65 × 2.4² / 3 | yes |
| D-02 | prefactor 14–17 % low | 14 %, 17 % | (3/0.7)^1/2 = 2.07, (3/0.754)^1/2 = 2.00, against 2.40 | yes |
| D-03, D-04 | 2.0; 1 %, 5.7 %, 4.8 % | 1.995; 1.1 %, 5.7 %, 4.8 % | tan 37°, 35.6°, 38.2° | yes |
| D-06 | 1.84 | 1.84 | [3/(2 tan 23.9°)]^1/2 | yes |
| E-02 | 14 %, 10 % near 4.5, 5 % at 8.5 | 13.8 %, 9.3 %, 4.9 % | eqs. (4.4), (4.6), a_c = 0.7 | yes |
| F-03 | 0.379, 0.491, 0.580, 0.543 | same | eqs. (4.9), (4.10) | yes |
| G-01 | Lmax over fit 0.97–3.6; four outside ±50 % | same | Table 3, ρ = 2500, 0.27 E0^0.28 | yes |
| G-03, G-04 | median 0.18, range 0.095–0.39, fit 0.102 | same (geometric mean 0.17) | H/(L² + H²)^1/2; least squares through origin | yes |
| G-04 | ratio differs about 4 times | 4.1 | 0.74 / 0.18 | yes |
| C-02 | drawn lines in Fig. 4 at 32–36° | 36–39° (± 2°) | pixel slopes on a 300 dpi render | no, corrected |

The traced curve values behind F-03 (a Minor finding) were not re-traced.

## 3. Quotations

All 38 claim texts were matched by `build_claims.py`; 36 exactly. B-01 and G-02 were checked by hand. B-01 is verbatim; the PDF breaks "granular-jet-like" across a line, which defeats the match. G-02 is at p. 23, but the registry text had lost the subscript of E0 (it read "𝐸 0.56"); it now reads "𝐸 00.56", as B-06 writes E0^0.28, and stays unmatched because the extraction splits the subscript onto another line.

## 4. Consistency

Scrutiny blocks, synthesis appendix and `claims.json` (built from the blocks) agree after the corrections. C-03 and D-01 listed C-02 as blocking although their findings do not depend only on it, so the field was removed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | θ2 is nearly independent of a "to leading order", mean 38.2 ± 2.8°; Fig. 2a shows a straight static interface; θ2 may depend on material | yes, in I-1: the trend in Fig. 5b exceeds the quoted spread and is not stated | none (Major) | — |
| C-03 | p. 12 calls it a geometric interpretation | yes: in regime II it is the definition of θ2, and the abstract and §6 present it as rationalising the plateau | none (Major) | — |
| D-01 | (3.8) is stated to be a geometrical closure with both quantities inferred from the deposit (§3.3, p. 13) | yes, in part: the abstract and §6 still present it as rationalising the transition | none (Major; a headline claim that stands only in narrower form is Major) | — |
| D-02 | the low prefactor is attributed to the departure from a cone (p. 14); only its order of magnitude is claimed (§6) | yes: the exponent stands, the conical premise does not | none (Major, headline claim) | — |
| D-05 | the cone is an idealisation and mass and energy fits work (Figs. 6b, 7b) | yes: a 1.5 times volume excess is not slight, and it is the same finding that narrows D-02 | none (Major) | — |
| F-06 | μeff is a collapse-integrated estimate, dissipation is not partitioned, and the abstract and §6 claim only an effective coefficient | partly | severity lowered to Minor | §4.3, p. 19: the caveat is stated; F-05 and F-01 stand |
| G-04 | the comparison is called a first-order observation, not a validation, and the field coefficient is said to be smaller | yes, in the G-04 block: the caveat does not say the alignment follows from the shared mass, and the abstract still calls the dissipation trend a useful reference | none (Major) | — |

Verdicts of the lowered findings are unchanged.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-01 judged the gate speed against (gd)^1/2; the cited criterion is V ≥ 0.4 (gH0)^1/2, not met by the tallest columns | block rewritten; citation quote and note, reference file, synthesis updated | group_A, ref_5, citations.json, synthesis | A-01 | yes: Supported to Partially Supported, Minor |
| 2 | Fig. 4 line angles given as 32–36° | 36–39° (± 2°) | group_C | C-02 | no |
| 3 | "rise steadily" overstated Fig. 5b in the figure caption (image unchanged) | caption gives the values | synthesis | C-02 | no |
| 4 | G-02 claim text lacked the subscript of E0 | restored | registry, group_G | G-02 | no |
| 5 | Severity of F-06 (defence pass) | Major to Minor; synthesis problem on μeff moved to Section 4, field comparison renumbered I-3 | group_F, synthesis | F-06 | no |
| 6 | Blocked-by C-02 on C-03 and D-01 | removed | group_C, group_D | C-03, D-01 | no |
| 7 | Methods note implied Sarlin et al. themselves varied the channel width | they report a check | 05_methods | A-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (B-04 plateau value, eq. (3.13) credit, Fig. 3 comparison data as printed), C-010 (all field values in G-01, G-03, G-04, taken from the paper's Table 3), C-011 (C-04, not relied on), C-012 (A-02, not relied on). No Contradicted verdict or Critical severity rests on any of them.
