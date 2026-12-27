# Verification log

Done in a fresh context: yes
Web access: yes (limited by the network policy to some hosts)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Baer et al. 2019 | abstract | error | unsupported | patched: the list of required XPS items is now marked as the review's judgement |
| C-013 | Lu and Lo 2002 | metadata | could not open | none | stays unverified; D-09 confidence already Low |
| C-014 | Kruhlov et al. 2026 | abstract | could not open | none | stays unverified; the abstract does not address the mechanism, E-06 rests on the estimate |
| C-015 | Yen et al. 1967 | abstract | could not open | none | stays unverified; C-06 rests on C-001 |

Valid: C-001 to C-011 (11 sources). Notes: C-002 flags a year mismatch only because the arXiv record is 2022 and the journal 2024 (journal record confirmed by Crossref). C-006 title is not repeated in the record check's match but agrees by hand. C-012 carries an erratum (doi:10.1116/6.0000822), not read; no Major or Contradicted finding rests on it. Lookups that returned HTTP 429 on the first run (C-006, C-013) matched on retry. Quotations for C-007 and C-011 were replaced by more specific ones from the reopened full text.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-12, C-14 (200) excess | 0.06, 0.29, 0.10, 0.20, 0.17, 0.17, 0.16° | same | β cosθ against 4 sinθ; 200 minus the 111-220 line, Fig. 2c values | yes |
| C-12 instrumental width | changes by ≤0.02° | ≤0.021° | quadrature subtraction of 0-0.4° | yes |
| C-14 spread of β cosθ | 0.4-0.6° | 0.37-0.69° | max minus min per film | no; now 0.4-0.7° |
| C-14 FWHM 200/111, 500-900 °C | 1.23-1.38 (as dep. 1.14) | same | Fig. 2c ratios | yes |
| C-08 111/200 areas | 0.11 to 0.45, peak 0.59 | 0.11, 0.37, 0.59, 0.50, 0.43, 0.40, 0.46 | height ratio x FWHM ratio | yes |
| C-08 powder ratio | about 0.6 | 0.67 | kinematic estimate, approximate form factors | yes, within its accuracy; 500 °C (0.59) does not exceed it |
| B-14 slopes | -0.83 to -0.65 T/K | -0.831 to -0.652 | linear fit to Fig. 1d points | yes |
| B-14 Hc2(0) | 1.31-1.41 T | 1.30-1.40 T | 0.69 x Tc x slope | yes |
| F-01 gains at 400 °C | +0.06 K, -4 % | +0.06 K, -3.7 % | Figs. 1b, 1c | yes |
| B-09 | 29 % | 29.0 %; 7.45 Ω/□ from Fig. 1a | (10.48-7.44)/10.48 | yes |
| C-05 | 4.2385, 4.2415, 4.2431 Å | consistent with the panel | read from Fig. 2b | yes |
| B-15 L_k | 6.1 to 3.5 pH/□ | 6.08, 5.71, 5.39, 5.14, 4.45, 4.06, 3.49 | 1.38 Rs/Tc | 900 °C yes; one value 4.0 now 4.1 |
| D-01 | 52 % | 51.6 % | (0.314-0.152)/0.314 | yes |
| E-06 | suppression ≤2.1 % | 0.2-2.1 % | Eq. (1) of C-007, L = 5-10 | yes |

Figure images viewed again: Figs. 1d, 2a, 2b, 2c. The extra line near 39.6° at 400 °C is plainly visible in Fig. 2a.

## 3. Quotations

All 56 claim texts were matched by script: 53 exact, 1 as words only (A-03, a page number splits the sentence), 2 not found (C-03, D-04, hyphenated line breaks). The three were compared by hand and are verbatim. The other quotations from the paper that Major findings rest on (Sec. 1 p. 3, Sec. 3.2 p. 7, Sec. 4 p. 9) were found in the text.

## 4. Consistency

No claim differed between scrutiny block, synthesis table and `claims.json` before the changes below. `claims.json` was built from the registry and blocks and rebuilt after the changes.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-14 | Tolerance is what Fig. 1d measures; no higher Hc2(0) is claimed | partly | verdict Partially Supported to Supported; severity Major to none; confidence High to Medium | Sec. 4, p. 9 ("magnetic-field-dependent transitions shifted toward higher temperatures") and Fig. 1d: at each measured temperature the annealed films need more field, so the claim stands; the flat Hc2(0) estimate is kept as a caveat |
| F-01 | Compatibility is stated for anneals after deposition or at thermally compatible stages | partly (mentioned, discounted) | verdict Partially Supported to Supported; severity Major to none | Sec. 1, p. 3 ("immediately after TiN deposition or at thermally compatible intermediate stages"), Sec. 4 ("after deposition"): the route is claimed with that condition, and it holds |
| E-08 | Only "consistent with", and overlap is conceded | partly | severity Major to Minor | Sec. 3.3, p. 9 ("individual contributions cannot be isolated"); Sec. 4 does not repeat the two stages, so no conclusion changes |
| C-02 | The line could be a holder or substrate artefact | yes, as a possibility; the paper says nothing about it | none | — |
| C-08 | The body says preferred orientation is unconfirmed | yes: the abstract still asserts it | none | — |
| C-14 | Fig. S5 may treat widths differently | yes; instrumental width tested | confidence High to Medium (S5 unseen, no width uncertainties) | — |
| C-16 | "Reduced" means relative to 400 °C | yes; added sentence | blocked-by C-14 added; confidence High to Medium | — |
| E-01 | Sec. 4 says contributions cannot be isolated | yes; added sentence | none: the abstract ignores the limitation | — |
| E-05 | 200 and 220 narrow from 400 to 500 °C; the paper hedges which defects | now answered | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-14 rated against a claim (higher Hc2(0)) the paper does not make | Supported; caveat moved to minor points | group_B, synthesis, methods, claims | B-14 | yes |
| 2 | F-01 discounted a condition the introduction states | Supported; caveat moved to minor points | group_F, synthesis, methods, claims | F-01 | yes |
| 3 | E-08 rated Major although the paper hedges it | Minor; blocked-by E-05 added | group_E, synthesis, claims | E-08 | severity only |
| 4 | C-14 and C-16 confidence too high | Medium; blocked-by C-14 on C-16 | group_C, synthesis, claims | C-14, C-16 | no |
| 5 | C-012 cited for more than its abstract says | narrowed and marked judgement | methods, checklist, synthesis appendix, citations | methods | no |
| 6 | Orientation requirement read as coming from C-011 | marked judgement | methods | B-14 | no |
| 7 | Small numbers and wording (spread 0.4-0.7°, L_k 4.1, B-11 and E-05 summaries, "MBE-grown", "not shown" for the (111) statement) | fixed | group_B, C, E, synthesis | B-11, B-15, C-13, C-14, E-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the unsupported statement. No findings I-5 or I-6 are referred to anywhere.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (D-09, what Lu and Lo report on oxygen removal), C-014 (E-06, what Kruhlov et al. say on Coulomb repulsion), C-015 (C-06, second source for 4.240 Å).
