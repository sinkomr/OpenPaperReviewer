# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Baxter et al. 2021 | full_text | error | unsupported | Removed as support for efficiency-versus-energy and energy-scale practice; kept for halo parameters |

Valid: C-001 to C-007, C-009 to C-011 (10 sources). The record lookup's year mismatches (C-003, C-005, C-006, C-010, C-011) are preprint year against journal year; for C-010 the reference text is a page description, not an author list.

C-001 and C-002 were reopened as downloaded in this phase and their figures viewed. The other full texts were read from the copies fetched earlier in this run, at the quoted passages. C-007, C-009 and C-010 were read at their arXiv abstract pages.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05 | 225 eV becomes about 205 eV | 204.75 eV | 225 x 0.91 | yes; the conclusion "mainly criterion" depended on this input, see 6 |
| A-07 | die 47 5-6% above; average "about 17% above" | 5.6%; 37.5/31.1 = 21% above, 17% improvement | 33/31.25; 225/6 | wording corrected |
| A-08 | first bin differs 3.5 standard errors | 3.5 | 3.5 / sqrt(0.8^2 + 0.6^2) | yes |
| A-08 | trigger at about 150 eV | 149 eV (die 47); 169 eV for 37.5 eV | 4.5 x 33; 4.5 x 37.5 | yes |
| A-08 | points are counts times one factor, about 1.06 x 10^4 | 1.055 x 10^4; 73 points, 819 events | 1/(0.025 x 3.79e-3); vector paths re-extracted from p. 4 | yes (first bin 120 or 121 depending on axis fit) |
| A-09 | 46% | 46.1% | 3.79 / (290 x 0.68 / 24) | yes |
| B-01 | 6.1 x 10^4; 7.9 and 5.4 | 6.10, 7.92, 5.36 | counts / exposure in window | yes |
| D-01 | 4.8, 2.5e-5, 1.3e-5, 1.18e-7, 4.5e-3, "within 12%" | same values; largest ratio 1.125 | rerun of the review's script | "12%" corrected to 13% |
| Topic 3 | within about 15% at 3 and 10 GeV/c2 | up to 18% (charge radius, 10) | recomputed limits against Fig. 3 vector curves | corrected to 20% |
| Topics 1, 2 | scale and turn-on effects | same | rerun of the review's script | yes |
| D-06 | 498 and 357 eV | 498, 357 eV | kinematics at 793 km/s | yes |
| Topic 4 | stopping length 1.6 x 10^3 km (millicharge) | 1.6 x 10^3 km | rerun of the review's script | yes |

## 3. Quotations

All 29 claim texts were matched against the paper text: 25 exact, 2 as words only (E-01, E-02: the dash in "matter–nucleus"), 2 not found (A-10, D-07: line-break hyphenation; compared by eye with the text, not Major). The source quotations in `citations.json` were matched against the source texts or abstract pages.

## 4. Consistency

`claims.json` was built from the registry and blocks; the synthesis table was updated with the two changes below. No other differences were found by the scripts.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Major) | The abstract means first with all three properties together; CDMS II bounds are recasts at several GeV/c2 | recasts yes; joint reading no | answered with evidence (Fig. 3 caption states silicon priority alone); confidence High to Medium; severity kept | — |
| A-08 (Major) | Efficiencies follow the earlier paper, whose LED efficiency is flat; exposure is corrected for trigger efficiency; first-bin noise uncertainty is disclosed; threshold is 5 resolutions | partly; the source's Fig. 11 was not mentioned | answered with evidence: Fig. 11 reaches about 0.23 keV under the earlier filter, not 155 eV; severity kept | — |
| A-05 (Major) | The claim is that a multi-channel filter is implemented; the paper says it improves resolution and states the 5-resolution criterion | the resolution gain yes | severity lowered to Minor | Measurement section, p. 4: "this procedure provides a better baseline resolution since it accounts for the noise correlation" and "corresponding roughly to 5 times the baseline resolution, is adopted". The method claim is not a headline claim and survives; the undemonstrated threshold is carried by A-08 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The fall from 225 to 155 eV was said to be mainly the criterion; this holds on the paper's 9% but not on the source's "~6 times", where the two shares are about equal | Reworded to "part of" | group_A, synthesis | A-05, A-08 | no |
| 2 | A-05 rated Major, duplicating A-08 | Minor | group_A, synthesis | A-05 | severity only |
| 3 | E-01 did not address the joint reading of the abstract | Added; confidence Medium | group_E, synthesis | E-01 | confidence only |
| 4 | The source's flat efficiency down to about 0.23 keV was not reported | Added | group_A, ref_21, methods, synthesis | A-08 | no |
| 5 | C-008 cited for practice it does not recommend | Removed for that use; P-12 now rests on reviewer judgement and C-005 | checklist, methods, citations | A-08 (not its basis) | no |
| 6 | "About 17% above" for a 17% improvement | Reworded | group_A | A-07 | no |
| 7 | Agreement of recalculated limits slightly overstated | 13% at 1 GeV/c2, 20% up to 10 GeV/c2 | group_C, group_D, methods, synthesis | D-01, C-01, C-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source for a statement it does not support.

## 7. Outcome

Citation verification: all
Claims: 29 (19 Supported, 8 Partially Supported, 1 Unsupported, 1 Cannot Evaluate). Findings: 0 Critical, 2 Major, 8 Minor.
