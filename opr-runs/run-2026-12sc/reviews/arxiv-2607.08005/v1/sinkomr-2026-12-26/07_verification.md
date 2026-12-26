# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Kemp et al. 1959 | metadata | could not open | — | stays unverified; no verdict above Cannot Evaluate rests on it |
| C-007 | Arajs et al. 1965 | metadata | could not open | — | same |
| C-008 | Arima et al., arXiv:2501.17465 | full_text | error | unsupported | 500–600 G value in D-05 removed from this source and cited to C-001 and Fig. 6c; D-05 verdict unchanged |
| C-009 | Yoshida et al. 2024, Physica C | metadata | could not open | — | E-04 stays Cannot Evaluate |
| C-010 | Di Giorgio et al. 2016 | metadata | could not open | — | D-06 rests on the paper's own lack of evidence |
| C-011 | Qin et al. 2002 | metadata | could not open | — | no verdict rests on it |
| C-012 | Snezhko et al. 2005 | full_text | error | unsupported | D-04 reworded: the proximity-effect explanation is reported for an earlier study; verdict unchanged |
| C-013 | Liu et al. 2022 (record of reference 26) | metadata | could not open (not sought beyond the record) | — | only the record is used |

Valid: C-001, C-002, C-003, C-004, C-005, C-014 (6 sources). Cached copies were searched for the statements attached to C-001, C-002, C-003, C-005, C-008 and C-012; C-004 was read on PubMed Central through a fetch tool that returns extracts; C-014 on its arXiv abstract page.

C-013 and C-014 were added: the synthesis cited the DOI record of reference 26 without an entry. The record lookup flags the year for C-001, C-003, C-005, C-012 and C-014. In each case the arXiv preprint predates the journal year (C-005 has no journal version cited); not a citation error.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-07, I-1 | Maxwell limit 1.02, 1.29; 12.1, 15.2 W/(K m) | 1.021, 1.286; 12.05, 15.17 | (1+2f)/(1−f), f = 0.007, 0.087; ×11.8 | yes |
| B-07, I-1 | observed ratios 1.92, 3.11 | 1.92, 3.11 | 22.6/11.8, 36.7/11.8 | yes |
| B-07, I-1 | N ≈ 0.04 (8.7 vol%), 0.008 (0.7) | 0.045, 0.0077 | N = f/[(1−f)(ratio−1)] | no for 8.7 vol%: corrected to 0.045 |
| B-07 | N ≈ 0.17 from 10 K moment | 0.167 | 0.087 × 10/5.2 | yes |
| I-1 | about 0.4 µΩ cm | 0.41 | 2.44e-8 × 2/11.8 Ω m | yes |
| B-06 | 25–35% below plain Pb | 24–36% | 1 − (2.7 to 3.2)/4.2 | yes (rounded) |
| C-01 | 7.22; about ±25 points | 7.22; +26/−25 | 23.1/3.2; 23.2/3.1, 23.0/3.3 | yes |
| C-04 | plain Pb 181% | 181% | (11.8−4.2)/4.2 | yes |
| C-03 | 2.4 | 2.40 | 719/300 | yes |
| D-03 | saturated Fe 2650 G; 3.7 × Hc | 2645 G; 3.68 | 0.123 × 21.5 kG; 2730/741 | yes |
| D-03 | about 1.7 times Pb–Sn (6.2, 8.7 vol%) | 1.59–1.75 | 1000/630, 1100/630 | roughly: now 1.6–1.7 |
| B-01 | Hc(2 K) = 741 Oe | 741 | 803 × [1−(2/7.2)²] | yes |
| D-02 | 100 to 1000 times | 98–1137 | ratios of Fig. 6b to 6a values | yes |

Figures 4 and 6 were looked at again: the κ values and the Fig. 6d points behind the Major findings agree with the renders. The bound in B-07 was also checked for scope: Maxwell's formula is a dilute result for separated particles, not a rigorous upper bound, and the wording was corrected.

## 3. Quotations

All 39 claim texts were matched against the text extraction: 37 exact, B-01 as words only (a page break and symbols fall inside it), D-05 not found. D-05 was checked by hand (§2.4, p. 7) and agrees apart from "Pb-Fe", whose hyphen the extraction drops at a line break. Neither is Critical or Major.

## 4. Consistency

After the D-03 change, verdict, severity and confidence agree between the blocks, the Appendix A table and `claims.json`, which is built from the blocks. E-08's Basis line named a claim id as a paper location; it now reads "paper: §3, §2.4".

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-06 | From 3.6 vol% on κini is mostly lower than plain Pb, and "mainly reflects κph" is reasonable below Tc | yes: not monotonic, no separation, and C-09 rests on it | none | — |
| B-07 | "Tends to increase"; elongated or connected Fe could exceed the sphere value | partly | answered: N needed against N from Fig. 6a; the dilute-limit scope of the formula is now stated | — |
| C-01 | 719% is simply the largest measured value; 415% and 578% also beat 300% | partly | answered and added to I-2; severity kept (headline, one specimen, no uncertainty) | — |
| C-04 | §2.3 says "3N purity Pb" | yes | none: the abstract drops the qualifier and must be narrowed (headline rule) | — |
| C-08 | High κfin with low κini is observed whatever the cause | yes | none: the stated cause must be removed | — |
| C-09 | κ rises above Hc and falls below it, as claimed | yes, B-06 and B-07 | none | — |
| D-03 | 4πMr is defined as the Fig. 6b value, and the plotted ordering and excess over Pb–Sn stand | no | severity lowered from Major to Minor (verdict kept) | §2.4, p. 7 and Fig. 6 caption state the definition and protocol; Fig. 6c shows the ordering and the excess at 6.2 vol% and above, so that conclusion survives with a caveat. The link to κ is rated under D-07 to D-09 |
| D-07 | Plain Pb is volatile; field-cooled moments show the Fe is magnetized | partly | answered in the block; severity kept: no non-magnetic particle control, and another field history | — |
| D-08 | Pb–Fe does saturate at 0.7–0.8; "linear" is loose description | yes | none: Pb–Sn points at 550–630 G span 0.20–0.86, so neither the linear rise nor the threshold holds | — |
| D-09 | Pb–Sn at 625 G already has enhanced 4πMr | partly | answered in the block: those points lie below the paper's own 700 G threshold | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-03 severity too high | Major to Minor; I-5 heading and §4 updated | group_D.md, 06 | D-03 | no (severity only) |
| 2 | 500–600 G attributed to C-008 | cited to C-001 and Fig. 6c | group_D.md | D-05 | no |
| 3 | Proximity-effect explanation attributed to C-012 as its own | reported as an earlier study's | group_D.md | D-04 | no |
| 4 | Maxwell result worded as an upper limit | dilute-limit scope stated | group_B.md, 05, 06 | B-07, C-08, C-09 | no |
| 5 | N ≈ 0.04 | 0.045, formula given | group_B.md, 06 | B-07 | no |
| 6 | "highest factors occur at small 4πMr" was imprecise | the two highest factors lie below 700 G | 06 | D-09 | no |
| 7 | Reference 26 note incomplete and uncited | 169174 and 169164 identified, C-013 and C-014 added | 06 | — | no |
| 8 | Defences not written down | added to C-01, D-07, D-09; dependence of the record on one specimen clarified in I-2 | group_C.md, group_D.md, 06 | C-01, D-07, D-09 | no |
| 9 | E-08 basis entry | fixed | group_E.md | E-08 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the two misattributed statements.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 and C-007 (κ of pure Fe: E-06 Cannot Evaluate; B-07 does not depend on them); C-009 (priority for V: E-04 Cannot Evaluate); C-010 (vortex clusters: D-06); C-011 (background on magnetic pinning); C-013 (article number of reference 26, confirmed at record level only).
