# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error. Record lookup (`verify_citations.py`): 9 of 9 records match. It also reported a publisher correction on C-010, which the review had not noted.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Okumura et al. 1992 | metadata | could not open | — | stays unverified; D-07 stays Cannot Evaluate |
| C-010 | Spangenberg et al. 2021 | abstract | could not open (abstract does not state the fit function) | — | stays unverified; correction notice added |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008 (7 sources). C-001 (the A-02 Contradicted verdict) was rechecked in the arXiv text (stress relaxation on a dynamic mechanical analyzer), and the published abstract read through OpenAlex names no other technique. C-003 (used in a Major issue) was rechecked against its abstract; a search for an open copy found none. C-008's repository copy is on a host this session does not allow and was not sought elsewhere.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, Topic 1 | 6e5 e/A^2 | 6.1e5 | 8.9e-12 A x 133e-6 s / 1.6e-19 C = 7.4e3 e; / (2.7 A)^2 = 1.0e3; x 600 | yes |
| I-2, D-02 | about 5 s, 2.6 frames | 4.95 s, 2.6 | ln 116 - (423e3/8.314)(1/558 - 1/578) = 1.60; /1.9 s | yes |
| C-04 | overlap 0.85 | 0.854 | sigma = 0.8/2.355 = 0.34 nm; exp(-0.27^2/(4 sigma^2)) | yes (as arithmetic; see section 5) |
| D-05 | 426 and 590 kJ/mol | 426, 590 | R ln(116/23)/(1/558 - 1/568); R ln(335/4.1)/(1/558 - 1/578) | yes |
| D-06 | Ealpha 638; more than three orders | 638; 3.6 orders | 58.5 x 2.303 x 8.314 x 570; log10(4 s / 1e-3 s) | yes |
| A-05 | 0.80 nm; depth about 1 um | 0.80 nm; 0.98 um | 0.51 x 2.51 pm / 1.6e-3; 2.51 pm / (1.6e-3)^2 | yes |
| B-03 | about +0.02 at third to fourth points | about +0.01 at the third; +0.022 is the second | Fig. 2(b) at 400 dpi | no, corrected |
| I-1, B-01 (added here) | 16% above 3e3 s, 10% above 1e4 s | rough digitization of the Fig. 3(e) tau_slow curve | share of curve area within the plotted 10-1e5 s range | new estimate |

## 3. Quotations

All 35 claim texts were compared with the paper's text: 29 matched exactly and 1 as words only (A-04). The other five (A-01, B-03, C-07, C-09, E-04) matched once hyphenation, spacing and symbols were removed. Source quotations for C-001 and C-002 matched the downloaded texts; C-005's was confirmed by eye (two-column layout). Abstract quotations for C-003, C-004, C-006 and C-008 were checked against OpenAlex or the Phase 4 record.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and `claims.json` after the corrections; `claims.json` was rebuilt with `build_claims.py --write`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | The sentence is a count under a stated criterion; the unequal baseline is deliberate and stated; most slow times are not constants | no | verdict raised from Partially Supported to Supported, severity Major to none, confidence High to Medium; the objection stays under C-01 | II, p. 2 and SM II define both functions and the reason; Fig. 3(e) shows most slow times near the window. This also matches D-01, judged Supported "for this classifier". The count of 61% stands as written |
| C-01 | Fig. 1(b) and the residuals show two steps; stacking and alternation are acknowledged | partly | none to the verdict; the plateau argument narrowed to a minority of positions | IV states the alternatives, but the abstract and V do not carry them |
| C-02 | Large drift would destroy the persistence of the fluctuation maps | no | severity lowered to Minor | SM III B (tau_V 1100-4800 s at 533-553 K) and SM III C (half-to-half rho = 0.44 at 558 K): large domains and large drift are unlikely, and the headline "nanometer-scale volumes" does not depend on the sub-nanometer figure |
| C-03 | The spread of f does not narrow with thickness, as stacking would require; the test is called supporting only | no (spread argument) | none; the block now answers it | Fig. S2(d), SM I. The test still cannot exclude small stacked regions at one temperature with unresolved slow times, and the abstract and V speak of nanometer-scale volumes |
| C-04 | Shuffled control, patches in tau_slow, split-half result discussed | partly | severity lowered to Minor; overlap argument restated | III B and SM III C; the abstract and V do not rest on spatial heterogeneity. The f-V association is judged under E-02 to E-05 |
| D-02 | At 563-568 K the fast time is well above the frame interval, yet the fraction already falls; IV states the detection limit | no | none to the verdict; argument narrowed and the reply stated | IV states the limit, but the abstract and V conclude a change to one component without it |
| D-03 | Truncation to 300 frames answers exactly the acquisition-time question | partly | severity lowered to Minor | III C and SM II: 55-56% and 38-39% against 11%. Temperature order remains a caveat |
| E-02 | Surrogate and FDR tests; stronger correlation in shorter segments; weakness stated | partly | none | — (no test of a V-dependent fit bias; the cross-half values do not exclude one) |
| E-03 | f is the weighting of the two components, and the correlation holds among two-component positions | no | reasoning revised, blocked-by E-02 added; Major kept because it inherits E-02 | — |
| E-05 | The bound argument shows a change beyond noise | yes, in E-05 and I-3 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-01 treated a count under a stated procedure as not established; summary called the baseline asymmetry the main reason against the headline | B-01 Supported; summary and I-1 reordered so that time averaging and projection lead | group_B, 05, 06 | B-01, C-01 | yes |
| 2 | B-03 residual values misassigned | values restated | group_B | B-03 | no |
| 3 | Drift treated as wholly unconstrained | paper's own bound added | group_C, 05, 06 | C-02 | severity |
| 4 | C-03 said no thickness trend of any kind is expected; the spread of f should narrow | restated | group_C | C-03 | no |
| 5 | C-04 said overlap alone makes shuffling the wrong null and explains the correlation | restated | group_C | C-04 | severity |
| 6 | D-02 said the fraction is expected to fall whatever happens physically, without the 563-568 K counterpoint or Sec. IV | narrowed | group_D, 06 | D-02 | no |
| 7 | D-03 severity carried D-02's concern | lowered | group_D, 06 | D-03 | severity |
| 8 | E-03 rested partly on a narrower reading of "linked" than the paper's | revised, blocked-by added | group_E | E-03 | no |
| 9 | Beam paragraph omitted that the cited abstract finds the stretching exponent independent of dose rate | added | 05, 06, citations | C-01 | no |
| 10 | Correction notice on [16] missed | recorded | 01, 06, citations | A-03 | no |
| 11 | "et al. et al." in the sources table | fixed | 06 | — | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (Okumura 1992, metadata only): D-07, Cannot Evaluate. C-010 (Spangenberg 2021, abstract only): that [16] used a one-component fit, part of A-03, which rests on [17] and [18]. Also unchecked: the 50% error statement attributed to [24] (C-008), used under C-09.
