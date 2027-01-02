# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-016 | Nguyen et al. 2018 ([16]) | metadata | could not open | — | stays unverified; C-06 rests on the paper itself |
| C-017 | Cole and Cohen 1969 ([13]) | abstract | could not open (no permittivity in the abstract) | — | stays unverified; no verdict rests on it |

Valid: C-001 to C-015 (15 sources). All 17 records matched by `verify_citations.py`; the one notice is the author-name correction on C-012.

How checked: the recorded quotations of C-001 to C-006, C-008 to C-012, C-014 and C-015 were matched mechanically against the copies downloaded in Phase 4. The abstracts behind C-007 and C-013 were re-fetched from OpenAlex. C-001, the only outside source behind a Major finding (E-05), was read again around its solidification statistics.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, regime-I steps (from the inset) | 0.4, 0.55, 0.5 MHz | same | levels about 5347.45, 5347.05, 5346.5, 5346.0 | yes |
| C-03, shift at start of regime II | 30 MHz, 45 % | 30.5 MHz, 45 % | 5347.5 − 5317; 30.5/68 | yes |
| C-03, regime-I total | 2 % of full scale | 2.2 % | 1.5/68 | yes |
| C-08, gap between 20 nm and 0.5 µm | about a third of full shift | 36 % | 38 % − 2 % (Fig. 2b) | yes |
| I-3, differential and common Q ratios | 1.9, 1.4 | 1.93, 1.41 | 0.89/0.46; 0.38/0.27 | yes |
| I-3, gain over Fig. 5 value | about 1.3 | 1.31 | 0.89/0.68 | yes |
| B-04, slopes | 80, 63, 74, 53, 17, 3 %/µm | 80, 67, 72, 54, 17, 3 | differences of Fig. 2b points | yes, within reading error |
| B-03, shift from 5 to 10 µm | about 1 MHz | 1.0 MHz | 0.015 × 68 | yes |
| B-03, permittivity ratio | 1.25; measured 1.18, 1.16 | 1.26; 1.18, 1.16 | 0.244/0.194; 80.28/67.99; 82.13/70.92 | yes |
| D-01, electrostatic estimate | of order 1 nm | about 3 nm | 13 nm × (0.19/0.057) × (0.37/5); neon surface tension recalled | no; corrected to "a few nm" |

## 3. Quotations

All 41 claim texts were matched by `build_claims.py`: 39 exact, 2 (B-02, B-03) matching only when numbers and symbols are ignored. Both were read against page 2 and page 3 and agree. Neither is Major.

## 4. Consistency

`claims.json` was built from the registry and blocks after all changes; the appendix table of the synthesis was updated to match. No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | The text says only "consistent with" uniform wetting, and Sec. III and VI concede nonuniformity | partly | none: the abstract states it without the caveat | — |
| C-03 | Each dose plateaus, and saturation may lie in doses not shown | yes, in I-1 | none | — |
| C-08 | Films between 20 nm and 0.5 µm may be unstable, so doses jump across | yes (alternatives) | none: the paper does not say so, and the freezing study, whose stated central question includes regime I, has no liquid below 0.8 µm | — |
| E-05 | Sec. IV limits the order of magnitude to 1-10 µm and states the wider spread above it | no | answered with evidence; kept Major because the abstract and VI drop the restriction; confidence High → Medium; the outliers near 1 µm are now described as outliers | Sec. IV answers it only in the body |
| F-03 | Fig. 5 may be another cooldown; the rise is measured within one data set | yes, in the block | none: the common mode rises only 1.4 times against "resonators" doubling | — |
| F-05 | YBCO is typically conductor-limited, and small surface participation makes a dielectric limit implausible | partly | answered with evidence; confidence High → Medium; kept Major because participations and a loss test are not given | — |
| F-02 | Liquid points lie on the solid-film curve at the same thickness, and no headline claim needs a liquid trend | no | verdict Contradicted → Unsupported; severity Major → Minor | Fig. 4: squares coincide with the circles above 0.8 µm. The abstract and VI claim a rise with added neon, which the solid data carry (F-01, F-03) |
| B-03 | Uniformity is stated as an assumption, Table I checks the model, and reduced sensitivity above 10 µm is acknowledged | partly | severity Major → Minor | Sec. III and IV, App. B Table I; Fig. 3a's liquid branch suggests f0(T) was removed. Thinning, weak correlation and Q trend survive with caveats; 20 nm and the spread are rated in C-03 and E-05 |
| B-04 | The curve is steepest near 1 µm as drawn, and the window is what matters | partly | severity Major → Minor | Abstract and Sec. III, "thickness-sensing window near 1 µm" with Fig. 2b: true for t·df/dt, so no conclusion changes |
| E-04 | "Most precise" is said against t > 10 µm, among films that all exceed 0.8 µm | no | verdict Contradicted → Partially Supported; severity Major → Minor | Sec. IV, "while thicker liquid films (t > 10 µm, for which sensitivity is also reduced)"; the order-of-magnitude statement is read off the solid axis of Fig. 3b |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-02 rated as contradicted by data that only sit on the plateau | Unsupported, Minor | group_F, 06 | F-02 | yes |
| 2 | E-04 ignored the comparison the sentence makes | Partially Supported, Minor | group_E, 06 | E-04 | yes |
| 3 | B-03, B-04 rated Major although conclusions stand with caveats | Minor; old issue I-2 moved to minor points, later issues renumbered | group_B, 06 | B-03, B-04 | severity only |
| 4 | E-05 presented outliers as the spread at fixed thickness and omitted the Sec. IV restriction | reworded; confidence Medium | group_E, 06 | E-05 | no |
| 5 | E-08 said [11] spreads more than this paper finds; Fig. 3b's scatter is comparable | reworded | group_E, 06, ref_11 | E-08 | no |
| 6 | Electrostatic estimate "of order 1 nm" | "a few nm" | group_D, 06 | D-01 | no |
| 7 | Baseline described as possibly uncorrected without noting Fig. 3a | noted | group_B, 05, 06 | B-03 | no |
| 8 | F-05 did not weigh the conductor-loss reply | added; confidence Medium | group_F, 06 | F-05 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- C-016 ([16]): the paper's heat-flux threshold for oscillating films (mentioned under C-06; no verdict rests on it).
- C-017 ([13]): the neon permittivities 1.19 and 1.24 used in the thickness model (B-03; no verdict rests on them).
- The neon surface tension used in the D-01 estimate is recalled; no verdict rests on it.
