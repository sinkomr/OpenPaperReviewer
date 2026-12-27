# Verification log

Done in a fresh context: no (a single agent ran all phases in one context; the tool offered no sub-agent for this run, so this phase is a self-check by the same agent that wrote the review and may share its blind spots)
Web access: yes

## 1. Sources

Sources whose result is "could not open" or error (all others in `citations.json` are valid: opened, record matches, statement attributed to them checked against the text read).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Abeykoon et al., PRL 111, 096404 (2013) | metadata | could not open | none (record matches; title concerns a nickelate) | kept as unverified; C-04 does not rest on it |
| C-010 | Kukreja et al., PRL 121, 177601 (2018) | metadata | could not open | none (record matches; locator shared by the paper's [49] and [63]) | kept as unverified; E-04 notes the shared locator |
| C-012 | Tumbleson et al., Sci. Adv. 11, eadt5680 (2025) | metadata | could not open | none (title concerns nematic order in magnetic helices) | kept as unverified; synthesis section 6 |
| C-013 | Zafar et al., PRR 8, L032024 (2026) | none | could not open | none (not found) | kept as unverified; A-04 states it was not reached |
| C-014 | Crawford et al., PRB 49, 9198 (1994) | none | could not open | none (not found under this locator) | kept as unverified; A-04 states it was not reached |
| C-015 | Gotze and Sperl, PRE 66, 011405 (2002) | metadata | could not open | none (locator of the paper's [62] resolves here) | kept as unverified; E-04 notes the mismatch |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-011 (9 sources). `verify_citations.py` was run on `citations.json` (13 matches by record, 2 without identifier: C-013 and C-014). No Critical or Contradicted verdict rests on an unverified source: E-08 and E-09 (Critical) have basis "paper:" locations only.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-05; synthesis | mean gamma 1.8 | 1.81 | (2.45 + 1.27 + 1.33 + 1.52 + 1.66 + 2.15 + 1.946 + 1.967 + 1.716 + 2.090) / 10 = 18.10 / 10 | yes (the six 100 K values are read from Fig. 4(j), +/-0.05) |
| C-01 | 2 beta = 0.372 +/- 0.044 | 0.372 +/- 0.044 | 2 x 0.186, 2 x 0.022 | yes |
| C-01 | beta1 gives M squared exponent 0.50 +/- 0.12, 1.0 sigma from 0.372 | 1.00 | (0.50 - 0.372) / sqrt(0.044^2 + 0.12^2) = 0.128 / 0.1278 | yes |
| C-01 | beta2 gives 0.668 +/- 0.014, 6.4 sigma above 0.372 | 6.41 | (0.668 - 0.372) / sqrt(0.044^2 + 0.014^2) = 0.296 / 0.0462 | yes |
| C-07 | 0.186 differs from 0.334 by 6.4 sigma | 6.41 | 0.148 / sqrt(0.022^2 + 0.007^2) = 0.148 / 0.0231 | yes (this was a stray "21 sigma" in the first draft; corrected, see section 6) |
| C-07 | difference 0.064, quadrature uncertainty 0.064 (1.0 sigma) | 0.0639; 1.00 | sqrt(0.022^2 + 0.06^2) = 0.0639; 0.064 / 0.0639 | yes |
| C-02 | 0.186 is 2.0 sigma below 0.231 and 2.8 sigma above 0.125 | 2.05; 2.77 | 0.045 / 0.022; 0.061 / 0.022 | yes |
| B-04, B-05 | 0.25 +/- 0.06 is 0.3 sigma from 0.231 and 1.6 sigma from 0.345 | 0.32; 1.58 | 0.019 / 0.06; 0.095 / 0.06 | yes |
| B-06 | 0.334 +/- 0.007 is 1.6 sigma below 3D XY (0.345) and 4.7 sigma below 3D Heisenberg (0.367) | 1.57; 4.71 | 0.011 / 0.007; 0.033 / 0.007 | yes |
| B-06 | 0.36 +/- 0.08 within 1.6 sigma of 0.231 | 1.61 | 0.129 / 0.08 | yes |
| B-08; synthesis | T3D 225 K against 227 K, +/-0.03 K each, about 47 sigma | 47.1 | 2 / sqrt(0.03^2 + 0.03^2) = 2 / 0.0424 | yes (a first draft said 65 sigma; corrected, see section 6) |
| D-02 | baseline excess 9.5 and 6.2 times the contrast at 200 and 210 K | 9.52; 6.17 | 0.0847 / 0.0089; 0.0728 / 0.0118 | yes |
| D-05 | tau grows by a factor 3.0 from 200 to 220 K | 3.03 | 658.5 / 217.5 | yes |
| D-05 | more than an 8-fold drop in tau from 190 to 200 K | 8.3 (lower bound) | 1800 s window / 217.5 s | yes (lower bound, since tau at 190 K exceeds the window) |
| A-05 | 0.9 degrees is 18 times a 0.05 degree scatter, 9 times a 0.1 degree scatter | 18; 9 | 0.9 / 0.05; 0.9 / 0.1 | yes (the first draft said "about ten times"; corrected) |
| D-07 | slow amplitude 0.81, 0.50, 0.39 | 0.81, 0.50, 0.39 | 1 - (0.19, 0.50, 0.61) | yes |

## 3. Quotations

All 51 claim texts were compared with the paper text (and, for supplement claims, the supplement text) after removing hyphenation and spacing artefacts. 47 matched exactly; B-01, C-05, D-13 and F-01 differ only in hyphenation at line ends ("low-angle", "in-plane", "compressed-exponential") or because the sentence runs across a page break or contains an ellipsis the registry marks. Quotations from sources (citations.json) were compared with the extracted text of each source; the Cr speckle control, the Vale class assignment and the Dean timescales are verbatim.

## 4. Consistency

Verdict, severity and confidence were compared between the scrutiny blocks, `claims.json` (generated from the scrutiny files by a parser) and Appendix A of the synthesis (generated from `claims.json`). No differences. Counts recomputed from `claims.json`: 13 Supported, 24 Partially Supported, 14 Unsupported; severities: 2 Critical, 18 Major, 18 Minor.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| E-08 (Critical) | "Time-resolved" refers to XPCS, the locking to canting is established in earlier work, and the static exponent match plus Eq. 4 shows the imprinting. | yes, in the E-08 block: XPCS records the magnetic speckle only; the locking half rests on earlier work (C-006), which the paper takes as given; no lattice-dynamics observable. The claim was kept as one sentence in the registry because its demonstration, not the locking, is the claim; the locking half alone would be Supported by C-006 | none |
| E-09 (Critical) | The sentence is hedged ("suggest", "possible") and consistent with the findings. | yes: the block treats the hedge, notes that the title and Abstract turn it into the conclusion, and sets confidence to Medium | none; severity Critical follows the rubric rule for an unsupported headline |
| B-02 | The authors call the assignment speculative and the width and offset trends are suggestive. | yes (the block quotes their own hedge) | none |
| B-03 | The composite fit describes the curve well and gives TN and T3D with small errors. | yes, Topic 4: fit-only errors, 47 sigma disagreement within Table I | none |
| B-04 | The exponent 0.25 is "close to" 2D XY and no more is claimed. | yes: 0.3 sigma from 2D XY, 1.6 sigma from 3D XY | none |
| B-08 | The 240 K value agrees with the magnetization transition quoted in the literature. | yes, in the block (the literature value was not opened, noted) | none |
| C-01, C-03 | A direct M-squared plot is not possible from different specimens; matching exponents is the usual route. | yes: that is the limit stated and the reason for Partially Supported | none |
| C-02 | The exponent is inside the 2D XY h4 range. | yes: agreed, but the range is wide and the window and baseline are loose | none |
| C-04 | The Fig. 3(c) label is a typographical slip and the c-axis does depart from a linear baseline below TN. | yes: the block lists four independent reasons beyond the label (offset fixed at 1.0, beta 0.258 +/- 0.11, scatter above TN comparable to the signal, baseline departure at 330-340 K) | none; verdict kept on those reasons |
| C-07 | The rotation exponent matches the narrow-component exponent within 1 sigma. | yes: agreed, and it is 6.4 sigma from the (3 2 -4) exponent | none |
| D-01 | Compressed exponents, Q dependence and slowing are all seen. | yes: the first two are credited (D-03, D-04, D-06, D-07, D-08 Supported); only the critical slowing part is partial | none |
| D-02 | The baseline choice affects only unresolved curves and the stated value is a convention. | yes: SM Fig. 9 baselines 6 to 10 times the contrast; the SM does not say which g_inf enters each ISF | none |
| D-05 | Four monotonic points toward T3D indicate slowing. | yes: no data above 220 K, no divergence fit, tau non-monotonic over the full range, falling contrast at 215-220 K | none |
| D-09 | A 1 h wait and stationary intensity are the standard way to ensure equilibrium. | yes: stationary mean intensity is not a stationary correlation; slow times exceed the wait; Cr source shows non-thermal low-temperature dynamics | none |
| D-10 | Gamma above 1 is the accepted signature of collective, stress-driven dynamics. | yes: credited in part; ballistic drift and aging are untested alternatives (C-004: several regimes) | none |
| D-11 | The Q dependence is observed and the authors call the assignment only "suggestive". | yes: the observation is credited (D-07 Supported); the 3D assignment depends on B-02 | none |
| D-12 | The sentence says "likely". | yes: still the fast channel is measured at one temperature, far from TN | none |
| E-02 | Eq. 4 is a general result that frames any XPCS interpretation. | yes: no prediction compared with data and no lattice observable | none |
| E-03 | In equilibrium an uncoupled classical subsystem relaxes as a Debye process. | yes: inertial dynamics give a Gaussian with no coupling | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | First draft of A-06 said other dips of comparable depth appear at about 175 K | Re-examined the enlarged Fig. 3(b) inset: distinct dips at 210 K and 240 K (240 K deepest) above the noise at 160-205 K; A-06 rewritten (Supported), A-07 rewritten (Partially Supported, Minor) | group_A.md | A-06, A-07 | yes (before: both Partially Supported or Unsupported; after Supported and Partially Supported) |
| 2 | Draft D/B text gave 65 sigma for the T3D disagreement | Recomputed as 47 sigma | group_B.md, 05_methods.md, 06_synthesis.md | B-08 | no |
| 3 | Draft C-07 gave 21 sigma between 0.186 and 0.334 | Recomputed as 6.4 sigma | group_C.md | C-07 | no |
| 4 | SM Fig. 11 alpha at 210 K misread as 1.07 | Zoomed: 1.967 | group_D.md | D-04 | no |
| 5 | A-05 said 0.9 degrees is "about ten times" the scatter | 18 times the 0.05 degree scatter and 9 times the 0.1 degree scatter | group_A.md, 06_synthesis.md, claims.json | A-05 | no |
| 6 | Shpyrko (C-003) described as having a static charge-peak control over >20,000 s and as supporting thermal drive | The control is a static lattice Bragg speckle over 5 hours; the source reports non-thermal dynamics below 100 K | group_D.md, 01_checklist_and_references.md, ref_48.md | D-09 | no |
| 7 | B-05 said Fujiyama "argues against the XY description" and misquoted the source | Reworded: BKT-type and Ising-type divergences "show fatal contradictions"; 2D Heisenberg is favoured | group_B.md | B-05 | no |
| 8 | Reference [37] row in Phase 1 did not state that its title concerns a nickelate | Title added | 01_checklist_and_references.md | C-04 | no |
| 9 | B-02 and C-04 blocks above 350 words | Trimmed to 333 and 343 words | group_B.md, group_C.md | B-02, C-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source has status removed or corrected; sources with status unverified are used only as noted in section 1.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (Abeykoon, the cited basis of the c-axis baseline, C-04), C-010 and C-015 (the mismatched locators of [49], [62] and [63], E-04), C-012 (Tumbleson, reference triage), C-013 and C-014 (Zafar and Crawford, the cited support for the c-axis anomaly, A-04). None of these carries a Critical or Contradicted verdict.
