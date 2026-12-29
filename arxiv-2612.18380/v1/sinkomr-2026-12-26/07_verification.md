# Verification log

Done in a fresh context: yes
Web access: yes (record lookups, OpenAlex, arXiv, one web fetch; Europe PMC full text of ref. 6 failed with a server error; publisher and repository hosts that were blocked were not retried)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Wang et al. 2019 | metadata | could not open | — | kept, marked unverified; no verdict rests on it |
| C-014 | Angel 2000 | metadata | could not open | — | kept, marked unverified; checklist benchmark only |
| C-017 | Erratum to ref. 2 | metadata | could not open | — | added; record statement only |
| C-018 | Kresse and Furthmüller (ref. 23) | metadata | could not open | — | added; printed-year remark only |
| C-019 | Blöchl (ref. 24) | metadata | could not open | — | added; printed-volume remark only |

Valid: C-001 to C-009, C-011 to C-013, C-015, C-016 (14 sources). All 19 records match on lookup. C-016 to C-019 were cited in phases 0, 1 or 6 without a table entry and were added. Sources behind Contradicted verdicts were reopened: C-002 (arXiv full text), C-003 and C-007 (abstracts), C-001 (abstract, and a web fetch of the article page).

## 2. Numbers

Least-squares refits used P residuals with σ_P = 0.1 GPa on the Table S2–S4 volumes divided by Z, third-order Birch–Murnaghan.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-09 β′ B0 at B0′ 3.7 | 103 ± 5 | 103.4 ± 5.1; V0 133.18 | refit; V0 held at 133.2: 102.3 | yes |
| C-09 free fit; secant | 107 ± 22; 107 | 106.6 ± 22; 107.0 | 2.4/ln(796.95/779.28) | yes |
| C-09 Table 3 residuals | 0.05–0.37 GPa low | 0.04–0.37 GPa low | EoS at 133.2, 88, 3.7 | corrected |
| C-10 γ′ | 80–100 | 80.1 (B0′ 4), 85.4 (B0′ 3), 99.0 (V0 held), free 84 ± 27 | refits | yes |
| C-11 γ″ | 99 ± 4; free fit degenerate | 99.3 ± 4.3; 26 ± 227; V0 held at 122.7: 103.9 ± 3.7, B0′ 3.58 ± 0.77 | refits | yes, but the V0-held fit reproduces Table 3 and was missing |
| C-12 order at B0′ 4 | 103, 80, 99 | 102.9, 80.1, 99.3 | refits | yes |
| C-07 two points | 50.9; 25–76 | 50.9; 25.4–76.4 (±0.1), 38.2–63.7 (±0.05) | 585.89 × ΔP / 2.30 | yes |
| D-05 Fig. 4 slope | −3.4 Å³ vs −8.3 Å³ | +47 meV at 2 GPa, +4 at 4 GPa: −21.5 meV/GPa = −3.4 Å³; Fig. 7 at 3 GPa 119.0 − 127.3 | 1 Å³·GPa = 6.2415 meV | yes |
| D-05 Table 3 EoS, 2→4 GPa | −95 meV | −94.6 meV | integral of ΔV | yes |
| E-02 residual density | 3.16–3.68; "about five times" | 3.16–3.68; other phases 0.52–1.37 | SI tables | range yes; ratio is 2–7, corrected |
| C-04 angle changes | ≤ 0.13° | 0.052, 0.127, 0.085°; principal strains −1.23, −0.97, −0.79 % | Table S4 cells | yes |
| D-09 elastic constants | Reuss 111, 131 GPa; eigenvalues 35.0, 20.8 | same | inversion of C | yes |
| B-03 distances | reproduce to 0.003 Å | differences up to 0.015 Å | Table 1 coordinates | corrected |
| B-04 coordination | Cu1 six, Cu2 five | same | Table 1 coordinates | yes |
| B-02, B-09, C-01, C-02, C-06 | 9.0 %; 0.03 %; c softest; 1.26/0.65 %; 24.3 % | same | SI tables | yes |

Fig. 4 and Fig. 7 were viewed to check the values read from them.

## 3. Quotations

All 50 claim texts were matched against the paper's text: 48 exact. E-02 and E-06 did not match because of line-break hyphens; both were checked by eye on p. 15 and p. 29 and are verbatim. Citation quotations from OpenAlex-linked entries were matched against the abstracts or titles; all were found.

## 4. Consistency

`claims.json` was built from the registry and blocks; the script reports no problems, and the synthesis table matches. A-02's block referred to claim C-01 where it meant C-07 (fixed).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-11 | "These transitions" is collective; the body says γ″ has γ′'s polyhedra and a ~1 % step | no | verdict lowered to Supported (from Partially Supported, Major) | p. 17 and p. 23; coordination and volume do change strongly over the sequence, so the abstract sentence holds read that way |
| C-04 | The sentence is incidental; γ″ axes compress alike, as the paper says | partly | severity lowered Major → Minor | p. 21 (similar compressibility of the three axes) and p. 29 (conclusion rests on lattice-parameter compressibilities) |
| C-07 | Only few points; 0.21 GPa unrounded gives 53.9; DFT gives 64.7 | partly | answered with evidence | p. 25–26 states the few points, but the abstract and conclusion do not carry it |
| C-08 | Raw volumes differ; "might be overestimated" | partly | answered; stays Major | p. 26; the abstract says "significantly" |
| C-09 | Different weights or fixed parameters | yes: model-free secant and V0-held fit | none | — |
| C-10 | Constraints could give 94; only used to say stiffer than β | partly | severity lowered Major → Minor | Table 3 (p. 27) and conclusion (p. 29): γ′ is stiffer than β for every refit (80–99 against 54), so the conclusion stands with a wider uncertainty |
| C-11 | With V0 = 122.7 held, the data give 103.9 and B0′ 3.6 | no | verdict lowered to Supported (from Partially Supported, Major) | Table 3 (p. 27), V0/Z = 122.7(2); the abstract says "approximately 103", which also holds within errors at B0′ = 4 |
| C-12 | The abstract compares only the end points; the conclusion says only that high-pressure phases are stiffer | partly | answered; stays Major | p. 27–28 still asserts a systematic increase, and the 54 GPa start is C-07 |
| C-13 | The β gap is called small and typical | no | answered; stays Major | p. 26 does not cover the p. 27 "within uncertainties" |
| D-05 | Qualitative crossover survives; Fig. 4 and Fig. 7 may use different fits | partly | answered with evidence (β′ is the outlying curve); stays Major | — |
| D-08 | About 2 % in volume and 20 % in modulus is normal DFT agreement | partly | confidence High → Medium | — |
| E-02 | He scatters weakly; β′ is not larger than γ; large peaks suggest a model problem | partly | answered; confidence High → Medium | p. 15 gives no peak positions |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | γ″ analysis omitted that holding V0 reproduces Table 3 | added; re-judged | group_C, 05, 06 | C-11 | yes |
| 2 | B-11 read as "each transition" | re-judged | group_B, 06 | B-11 | yes |
| 3 | Severity of C-04 and C-10 above the rubric's test | Minor | group_C, 06 | C-04, C-10 | no |
| 4 | Two-point value stated without the rounding reply | reworded | group_C, 06 | C-07 | no |
| 5 | "about five times" overstated | "two to seven times", counter-arguments added | group_E, 06 | E-02 | no |
| 6 | Distance agreement overstated (0.003 Å) | 0.015 Å | group_B | B-03 | no |
| 7 | Wrong claim id in A-02 | C-07 | group_A | A-02 | no |
| 8 | Ref. 10 also cited on p. 5; ref. 8's abstract is about doped α-Cu2V2O7 | noted | ref_10, citations, 06 | — | no |
| 9 | Four cited sources missing from the table | C-016 to C-019 added | citations, 06 | — | no |
| 10 | D-04 rests on the curve D-05 questions | noted | group_D | D-04 | no |

Final sweep: no source was found to be in error, so none remains in use as such.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (negative thermal expansion, mentioned under E-04), C-014 (benchmark for checklist item P-16), C-017 to C-019 (record details of refs. 2, 23 and 24).
