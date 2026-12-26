# Verification log

Done in a fresh context: yes
Web access: yes

The checker had the phase files, the paper, page images and downloaded sources, not the reasoning behind the review.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Nicoul et al. 2011 | abstract | could not open (full text); abstract lacks the sound velocity | — | stays unverified; C-06 uses 3390 m/s as the paper states it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008 (7 sources).

Record lookup (`verify_citations.py`): 7 of 7 entries then listed matched; C-008 was added afterwards from the OpenAlex record. Quotations of C-001, C-002, C-003 and C-005 were found in the downloaded texts; C-004, C-006 and C-008 against OpenAlex abstracts. [36] (Musumeci) was mentioned in the review without a table entry and is now C-008. The paper's [9] and [12] are mentioned only as not opened; no statement rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-1: swing | 0.23 | 0.234 | vector-read points -0.474 (9.8 ps) minus -0.240 (5.3 ps), against Fig. 3i | yes |
| D-01, I-1: expected swing | 0.016, about 15 times | 0.016, 14 | 0.10 x 0.16; 0.23/0.016; Fig. 4c swing -0.74 to -0.90 | yes |
| I-1: range | 9-30 | 10-29 | 0.23/(0.15 x 0.16), 0.23/(0.05 x 0.16) | yes |
| I-1: upper bound | 0.48, 0.08 | 0.48, 0.077 | 0.41/0.85; x 0.16 | yes |
| D-01, I-1: diffuse signal | falls "by about half" | 41 % | (0.82-0.48)/0.82 | no, reworded |
| D-02: rise | larger than the 10 % region allows | 0.11 against 0.10 (0.15) | -0.357 minus -0.474 | no, reworded |
| B-01: thresholds, radius | 0.27 MJ/kg, 91 um | 0.269, 91.4; 51 % inside | 10.4 mJ/cm2 / (20 nm x 19.3 g/cm3); F0 = 386 mJ/cm2 | yes |
| B-01: losses | six of seven below 35 % | same | SI Tables 1, 4 | yes |
| E-02: period, loss, shift | 16.8/7.6 ps, 75-90/41 %, -7/0.5 % | same | Fig. 4a,c page image | yes |
| E-03 | 12.6 ps | 12.6 | 16.8 x 15/20 | yes |
| C-06 | 9.0 ps from v = 2990 m/s | 8.7 ps (9.0 is the simulated value) | 2 x 13 nm / 2990 m/s; SI Table 7 | no, corrected |
| C-06 | 11 ps | 11.3 ps | 2 x 16.9 nm / 2990 m/s | yes |
| C-05 | 7.2-7.8 ps, 2.8 standard errors | same | 2π/0.87, 2π/0.81; 0.04/0.0141 | yes |
| A-01 | at least 44 fs | 32 fs, up to 44 fs | the voltage term is an upper bound | no, corrected |
| A-03 | 16.9 nm | 16.9 nm | 0.41 x (0.257 x 1e5)^0.5 x 0.257 | yes |

Assumptions challenged. The signal-size estimate takes the Fig. 2f value as integrated intensity (Fig. 3a-d peak heights differ from it, consistent with that) and adds regions by probe share; both are now stated. The simulated swing is read along qz, a different observable; the solid fraction (Fig. 4e) swings by a similar amount and was added as a second basis. The 10 % absolute bound relies on the paper's share, part of which B-01 disputes; the argument with a share up to 0.48 relies on the simulated swing. Both dependences are stated.

## 3. Quotations

`build_claims.py --paper`: 30 of 30 claim texts exact. Quotations in the check blocks were read against the text for Critical and Major findings; none was wrong.

## 4. Consistency

No disagreement between blocks, synthesis table and `claims.json` was found before the changes below; `claims.json` was rebuilt after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | Antiphase diffuse liquid signal cannot come from tilt | partly | answered with evidence (noise, size; Fig. 4d,f) | — |
| D-02 | Both signals reverse between 10 and 14 ps | partly | answered with evidence; size wording corrected | — |
| D-03 | Simulations show liquid nuclei refreezing | yes | none | — |
| D-04 | The text says only "could occur" | yes, blocked by D-02 | none; the time scale still has no basis | — |
| D-06 | Simulations compare c-Au and p-Au under matched energy density | no | verdict lowered (Unsupported to Partially Supported) | p. 9, Fig. 5b: simulated p-Au evolves smoothly, so a contrast is shown for one grain structure; "essential" is not |
| B-01 | Method 3 fits the data with 35 % melted; fractions are estimates "to first order" | no | answered with evidence: it fits (-3 1 -1) only; an unsupported remark on hole size removed | — |
| E-02 | Agreement is qualitative; averaging and thickness explain differences | partly | verdict lowered (Contradicted to Partially Supported); peak shift dropped as evidence; severity stays Major | p. 8: "qualitative agreement", averaging and thickness; qualitative reproduction stands, period and oscillation size do not |
| F-01 | Chen et al. is indirect, a surface skin, no liquid signal | partly | answered with evidence; verdict and Critical stay. A narrower statement (observation with a liquid signal, p. 6) is not contradicted by Chen et al., but the paper's evidence does not establish it (D-01) | — |
| F-02 | The instrument itself is an advance | yes | none | — |

Chen et al. was re-read: it states melting and recrystallization of fs-excited single-crystal Au(111), with grain growth from about 10 to 20 ps. It contradicts "nor reported"; it does not settle "observed".

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Signal-size assumptions unstated; diffuse reply unanswered | stated and answered | group_D, 06 | D-01, D-02 | no |
| 2 | D-02 rise said to exceed the region's share | about equal to it; far above the simulated swing | group_D | D-02 | no |
| 3 | D-06 ignored the p-Au simulation | added | group_D, 06 | D-05, D-06 | D-06 yes |
| 4 | E-02 counted differences that averaging explains | removed | group_E, 05, 06 | E-02 | yes |
| 5 | F-01 did not answer the reply that Chen et al. is indirect | answered; Critical kept | group_F, 06 | F-01 | no |
| 6 | Hole size used against the melted diameter; ablation need not match melting | removed | group_B, 06 | B-01 | no |
| 7 | 9.0 ps attributed to the formula | 8.7 ps formula, 9.0 ps simulated | group_C, group_E | C-06, E-03 | no |
| 8 | Jitter lower bound used an upper limit | 32-44 fs | group_A | A-01 | no |
| 9 | Chen samples called free-standing | grown on mica | ref_chen2011 | F-01 | no |
| 10 | [36] missing from the citations table | C-008 added | citations.json, 01, group_C, 06 | C-02 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (Nicoul et al.), the 3390 m/s sound velocity used in C-06 as the paper states it. No Critical or Major finding rests on it.
