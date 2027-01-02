# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error or could not be opened among C-001 to C-010. Two sources the review relied on by title only were missing from the table and were added.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | George, Chem. Rev. (2010), ref. 17 | metadata | could not open | — | entry added, unverified; used only for its title (F-01) |
| C-012 | Akinwande et al., Nature (2019), ref. 18 | metadata | could not open | — | entry added, unverified; used only for its title (F-01) |

Valid: C-001 to C-010 (10 sources). Record lookup: 10 of 10 matched (C-008's title compared by hand). Quotations of C-001, C-002, C-003 and C-006 matched the saved preprint text; C-004, C-005 and C-007 to C-010 abstracts were re-fetched from OpenAlex and agree. Eq. (3) was checked on the page image. C-008's publisher open-access PDF returned HTTP 403; no Critical or Major finding rests on it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 | 19–36% lost vs 1–3% | 18.5–35.6% vs 1.5–3.0% | 1 − N/135 | yes |
| A-02 | z ≈ 4.7 | 4.67 | pooled p = 243/270 | yes |
| B-04 | E1 SD without outliers 0.29 V | 0.28 V | from mean, SD, N and four read values | corrected |
| B-04 | rms offset 0.9 V | 0.87 V | √((135·0.38² − 110·0.08²)/25) | yes |
| D-06 | 54% | 54.3% | (2406 − 2077)/(2683 − 2077) | yes |
| D-02 | 34 ± 86 | 34 ± 85.7 | √(68² + 52²) | yes |
| D-06 | 277 ± 89 | 277 ± 88.5 | √(429²/27 + 150²/22) | yes |
| A-07 | Rsh 2.3, 2.6 kΩ | 2.30, 2.59 kΩ | 1/(e n µ) | yes |
| D-04 | 23%, 17%, 10%, 1% | 22.6, 17.4, 10.3, 1.3% | ratios of means | yes |

## 3. Quotations

All 35 claim texts were matched with build_claims.py: 33 exact; A-06 matched as words only and D-09 was not found, both because of extraction layout. Both were read in the layout text (pp. 4 and 7) and are verbatim. Locations of the Major claims were checked against the pages.

## 4. Consistency

claims.json was built from the registry and blocks. The synthesis Appendix A was updated to match the changed blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Criteria are predefined and about 90–130 devices remain | yes, I-1 | none | — |
| B-04 | Narrowing is 3.5-fold even without E1 outliers | partly: exclusions and chip count remain | none | — |
| C-02 | All plotted E2 devices are below 0.25 V | partly: missing devices and sweep conditions remain | none | — |
| D-04 | E3 recovery is stated by the paper itself; Cg was measured per strategy | E3 point and Cg use were misstated | text corrected; Major kept for unstated replication | — |
| D-05 | It is hedged ("likely"; p. 7 "may originate") and no result rests on it | no | severity lowered Major → Minor | §3 p. 7, "This behavior suggests that … may originate from disorder"; the mobility results stand, only the abstract's "likely" needs softening |
| D-06 | p. 7 says "partially recovers" | yes: the abstract ignores that limit | none | — |
| D-08 | "Preservation" means maintained above 2000 across recipes | no | severity lowered Major → Minor | §3 p. 7, same sentence; abstract and §4 make no before/after claim, so dropping the phrase leaves every conclusion |
| E-02 | "Stability" means Dirac-point spread and hysteresis, as in the abstract and §1 | no | verdict lowered Unsupported → Partially Supported; Major kept | abstract and §1 "Dirac point stability"; Fig. 3: the narrower short-term statement stands |
| E-03 | 2700 is the mean printed on p. 7, as "exceeding 2000" is read in D-07 | no | objection to 2700 reduced to a wording caveat; claim now blocked by C-02; Major kept; confidence High → Medium | §3 p. 7 (2713, SD 245); the hysteresis part still needs C-02's evidence |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Capacitance differences between recipes listed as an open alternative, and per-strategy CV called unstated, although p. 7 states it | Stated that per-strategy CV data were used but not shown | 00, group_A, group_D, 06 | A-05, A-07, D-02, D-04, D-05 | no |
| 2 | D-05 linked ref. 21's seed-dependent k to capacitance; the devices are back-gated, so the encapsulation is not the gate dielectric | Removed | group_D | D-05 | no |
| 3 | Ref. 25's 98% yield used to suggest rejection is not intrinsic to seeding, without its far looser resistance limit | Caveat added, inference withdrawn | group_A, 06 | A-02 | no |
| 4 | All missing hysteresis devices attributed to the acceptance cuts | "missing from the statistics" | 06 | A-02 | no |
| 5 | E1 SD without outliers 0.29 V | 0.28 V | group_B | B-04 | no |
| 6 | F-01 judged Partially Supported with no narrower statement established, from titles and an abstract | Cannot Evaluate, Low | group_F, 06, citations.json | F-01 | yes |
| 7 | Refs. 17 and 18 missing from the citations table | Added as unverified | citations.json, 06 | F-01 | no |
| 8 | Defence pass outcomes | See section 5; D-08 confidence High → Medium, E-02 High → Medium; old I-3 and I-4 moved to minor points | group_D, group_E, 06 | D-05, D-08, E-02, E-03 | E-02 |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 and C-012 (refs. 17, 18), used only for what their titles suggest in F-01.
