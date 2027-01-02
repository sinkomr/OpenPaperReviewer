# Verification log

Done in a fresh context: yes
Web access: yes

Scope: the Phase 7 agent had the phase files, the paper, the downloaded sources and the skill, not the reasoning behind the review.

## 1. Sources

No source had the result error or could not open. Eight outside sources are in `citations.json`; the record lookup matched all eight.

Valid: C-001 to C-008 (8 sources). Reopened in this phase: C-001 (72.2 meV, 80-atom cell with one Mn, 5.0 muB, "net contribution from Mn will depend on the doping"), C-002 (virtual-crystal, molecular-field spin splitting; MnGa acceptors), C-003 (F1 = 43.44 T, F2 = 54.30 T, two nested ellipsoids, densities of 5-6e18), C-005 (Mn surfactant, beam pressures, below 5 at.% in the film), C-006 (150 C growth, no 300 C growth statement), C-008 (2 K mobilities, MBE on GaAs(111)B). C-004 (abstract only) and C-007 rest on their recorded quotations; no Major finding or Contradicted verdict depends on them.

[21] of the paper appears only in the Phase 1 triage table and was marked "matches" without an entry. A lookup of arXiv:2206.10023 returns a 2022 preprint against the 2023 journal year; the row now says only that the preprint was found. Nothing in the review rests on it.

## 2. Numbers

Fig. 4e is vector art: its curve points were read from the page's paths (spacing 2.14 T). Other values were read from 300-600 dpi renders.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01 maxima | 12.8/19.3 T; 12.8/21.3 T | 12.3-12.8/19.2-19.5; 12.8-13.0/21.3-21.4 | curve points and parabolic interpolation | yes, within 1 T |
| D-01, D-03 widths | 7.5 (0 %), 12, 8.5, 8 T | 7.45, 11.6, 8.3, 8.0 T | full width at half maximum | yes |
| D-01, D-02 | 12.8 T maximum "no taller than" 36 T feature | 0.30 against 0.29 | relative heights | wording corrected |
| D-04 carrier count | 7.4e17; 3.5e17 | 7.39e17; 3.5e17 | 2(k1^3+k2^3)/6pi^2, k = sqrt(2eF/hbar) | yes; undoped ratio of 1.5 added |
| D-04 sum rule | about 45 %, 20 % | 1.45, 1.24 | (F1^1.5+F2^1.5)/2F0^1.5, F0 = 15 (n/4.5)^(2/3) | yes |
| D-05 | ratios 1.50, 1.67 give 22, 29 meV; 17-27 meV | 21.9, about 29; 16.8-26.3 | Fig. S3e points; ratio 1.50 +/- 0.14 | yes |
| D-06 full alignment | 17, 66 meV | 17.3, 65.8 | 72 x c/(1/48) | yes |
| D-06 moment at 0.5 % | 6.3 muB | 6.37 | 5 x 22/17.3 | corrected to 6.4 |
| D-06 moment at 1.9 % | 2.2 muB | 2.20 | 5 x 29/65.8 | yes |
| D-06, B-01, B-05 Fig. 3b | 2.55 (1.0-4.1), 0.6, 0.3, 0.1, 0.2 | 2.54, 0.60 +/- 0.21, 0.31 +/- 0.10, 0.09 +/- 0.09, 0.2 | plot reading | yes |
| C-01, C-02, C-05 Fig. 4c,d | n and mobility per film | as stated | plot reading | yes |
| A-02 shifts | 0.04, 0.095, 0.16, 0.026 deg/% | same | Table 1 and Fig. 1b (57.91, 58.99 deg) | yes |
| A-04 c axis | 25.46, 25.07 A | 25.46, 25.07 | c = 16 d, Cu K-alpha assumed | yes |
| A-08 enrichment | 3 times; 18-23 % against 4-5 % | 2.5-3 times; 17-23 % against 5 % | Fig. S2c | corrected |
| A-10 | channelled not below random | about 48 against 51 at the Cd step | Fig. 2c | wording corrected |
| B-01 Brillouin | 3.1 muB | 3.1 | 5 B_5/2(1.68) | yes |
| C-05 ratios | 1.5, 2.1, 5.5, 4.1 | 1.46, 2.11, 5.47, 4.14 | four pockets at each film's F | yes; wording clarified |
| E-05 | about 1e20 cm-3 | about 5e20 for 1 % of Cd sites, two electrons each | Cd density about 2.4e22 | reworded to several 1e20 |

## 3. Quotations

All 46 claim texts match the paper's text mechanically. Short quotations in the blocks, methods and synthesis were also searched. "is not definitive on its own" (D-08) fails only on a ligature and is verbatim on p.9. Two synthesis quotations were not verbatim ("twice the bulk", "adds no scattering") and were replaced by the paper's words; one A-09 paraphrase in quotation marks was unquoted. "up to about 5 %" is the review's proposed wording, not a quotation. Source quotations in `citations.json` were matched for C-001, C-003, C-005, C-006 and C-008.

## 4. Consistency

No claim differed in verdict, severity or confidence between its block, the synthesis table and `claims.json`. `claims.json` was rebuilt with `build_claims.py --write`; only the A-10 summary changed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Compositions are openly calculated from flux; XRD keeps shifting; EDS agrees at 5 %. | partly | answered with evidence: the disclosure (p.4, Table 1, Methods) does not reach the abstract or Sec. 4; the 8 % RBS spectra give no Mn content | — |
| A-11 | The Cd-rich work [18] failed and (112) was rough. | yes | none: [18] differs in buffer, thickness and system | — |
| A-14 | An 8 % film has RBS data and XRD shows single peaks. | partly | answered: Fig. 2c is not analysed for Mn | — |
| C-02 | p.2 defines high mobility as 1e3-1e4, which 3500 meets. | partly | answered: no transport above 8.3 %, so nothing is shown above 15 % | — |
| D-01 | Two films show resolved maxima with dips; the undoped film shows one. | partly | answered: processing not given, one undoped film, Mn origin untested | — |
| D-04 | It is stated as a hypothesis and called not definitive. | yes | none: Sec. 4 still says the data are consistent with Dirac-cone splitting, which the moment and carrier checks weaken | — |
| D-06 | M at up to 31 T exceeds M at 1 T; the applied field supplies part of the splitting; the dilute point (2.5 muB) agrees. | yes, mostly | wording: 6.4 muB holds if all the splitting is Mn, as SI Note 3 assumes; at 1.9 % the text's agreement with Fig. 3b fails without rescaling | — |
| D-08 | Worded as preliminary and "not definitive on its own". | yes | none: the link to Mn still needs narrowing | — |

Re-rating on the rubric's tests gave the same severities. No verdict, severity or confidence changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Moment at 0.5 % given as 6.3 muB, without its assumption | 6.4 muB, conditional on the whole splitting being Mn; 1.9 % disagreement without rescaling added | group_D, synthesis, methods | D-06 | no |
| 2 | Carrier count omitted that the undoped film already gives 1.5 | added | group_D, synthesis | D-04 | no |
| 3 | "no taller than" for 0.30 against 0.29 | "about as tall as"; dips and undoped control noted | group_D, synthesis | D-01 | no |
| 4 | Mn enrichment figures slightly high | 2.5-3 times, 17-23 %, 3.5-5 times | group_A, synthesis | A-08 | no |
| 5 | "not below the random one" overstated | a few per cent below at most | group_A, synthesis, claims.json | A-10 | no |
| 6 | RBS of the 8 % film not acknowledged | acknowledged; disclosure of flux-derived values noted | group_A | A-02, A-14 | no |
| 7 | The paper's own meaning of "high" mobility not answered | added | group_C | C-02 | no |
| 8 | Carrier-ratio calculation did not say which frequency | clarified | group_C | C-05 | no |
| 9 | Interstitial density estimate low | several 1e20 | group_E | E-05 | no |
| 10 | Two non-verbatim quotations and one quoted paraphrase | replaced or unquoted | synthesis, group_A | A-08, C-07, A-09 | no |
| 11 | [21] marked as matching without an entry | row reworded | 01_checklist_and_references | none | no |
| 12 | C-002 note did not cover the acceptor and proportionality statements | note extended | citations.json | E-01, D-06 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-004 was read as an abstract only; C-001, C-002, C-003, C-005, C-006 and C-007 as arXiv versions.
