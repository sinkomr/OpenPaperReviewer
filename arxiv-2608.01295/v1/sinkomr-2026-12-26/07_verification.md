# Verification log

Done in a fresh context: yes (separate agent that did not see the reasoning behind the review)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Hsu et al., Nat. Commun. 17, 3760 | full_text (arXiv:2505.19011v2) | error | unsupported | The review said the source warns that low-field extrapolation overestimates Hc2. It warns that a normal-state resistance taken above Tc (e.g. 50 K) overestimates Hc2. Rewritten in C-02, I-3 and ref_37.md; verdict unchanged |
| C-018 | Zhang & Yan, review of bilayer nickelate films | full_text (arXiv:2605.11584v1) | error | other | Record had no authors; added |
| C-020 | Shi, Y. et al. (the paper's reference 41) | metadata | could not open | — | No open copy in OpenAlex or an arXiv title search; kept as unverified |
| C-021 | Taniguchi et al. (the paper's reference 47) | metadata | could not open | — | Same searches; kept as unverified |

Valid: C-001, C-003 to C-006, C-009 to C-017, C-019 (15 sources). C-019 (the paper's reference 5) was mentioned in D-09 without an entry; its preprint was opened and the entry added.

`verify_citations.py`: 19 of 19 records match after the C-018 fix. The one notice is the author correction on C-006, already recorded. All 16 quotations recorded before this phase were found verbatim in the local copies.

Sources reopened for content: C-001 (both versions: no statement that Fermi-surface topology is insufficient or that correlations are needed; biaxial compression "strongly enhanced" the Jahn–Teller splitting; its only remark on correlation is about the DFT method), C-002, C-004, C-005, C-009 (Fig. S6 viewed: RH negative at every temperature, about −0.2 to −0.37×10⁻³ cm³/C at the lowest), C-011 (no Jahn–Teller statement), C-019. C-003, C-016, C-017 and C-018 were checked by text search around the statement used.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, I-3 | H∥ab shift 0.2 K (90%), 0.4 K (50%) | about 0.1–0.2 K; 0.42 K | Marker centres in the embedded Fig. 3c raster (220 ppi, about 6 px/K): 0.5–1 px and 2.5 px. The paper's fits imply 45.8×(9/144.2)² = 0.18 K and 42.4×(9/88.7)² = 0.44 K | yes, within ±0.1 K |
| C-02 | 193 / 144 / 111 T for ΔT = 0.1 / 0.18 / 0.3 K | 193 / 144 / 111 T | 9/(ΔT/45.8)^½ | yes |
| C-02 | Pauli 84 T; ratio 1.7 | 84.3 T; 1.71 | 1.84×45.8; 144.2/84.3 | yes |
| C-04 | d = 3.99 nm; 3.0–5.2 nm | 3.99; 2.97–5.15 nm | √12Φ0/(2π·1.98 nm·144.2 T), scaled by √(ΔT/0.18) | yes |
| C-07 | ξ = 1.98 nm | 1.98 nm | (Φ0/2π·84.1 T)^½ | yes |
| A-07 | 1.66%, ±0.4 points | 1.66%, 0.44 | 0.34/20.52; 0.09/20.52 | yes |
| A-08 | about 2σ below | 2.1σ | (7.0 − 6.31)/0.33 | yes |
| B-07 | n ≈ 1.9 | 1.93 | 1 + ln(2.35/1.8)/ln(80/60) | yes |
| D-01 | −0.83×10⁻³ cm³/C | −0.83×10⁻³ | −0.75 µΩ·cm / 9 T | yes |
| E-02 | "0 to about 20 K" (summary) against "0 to about 30 K" (body) | 0 to about 32 K near 3.76–3.79 Å | Fig. 4d viewed | no; summary and synthesis corrected |

The C-05 refit of digitised points was not repeated; it supports a Minor finding only.

## 3. Quotations

All 50 claim texts were compared with the paper. After removing symbols and page-number lines, 48 match. C-01 and C-02 do not match mechanically because of stacked superscripts; both were read against p. 6 and are verbatim. No quotation was found mislocated.

## 4. Consistency

No verdict, severity or confidence differed between the scrutiny blocks and the synthesis table. `claims.json` was built from the registry and the blocks after the changes below. Two statements in `05_methods.md` and one in the synthesis said Hall coefficients were five-sample averages; only the exponent fits (ED Fig. 9) use five samples.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | As-grown films superconduct with zero resistance (Fig. 1e) | yes, A-02 (this does not measure stoichiometry) | none | — |
| B-05 | A Sr-free substrate isolates strain from doping | yes, B-05 (oxygen not matched) | none | — |
| C-01 | The square-root form is the standard 2D GL law and the points are compatible with it | no | answered with evidence: compatibility is not a test; marker shifts are at figure resolution | — |
| C-02 | RN is "extrapolated", and Hc2 above the Pauli value is reported elsewhere | partly | answered with evidence in C-02 | — |
| C-03 | The paper limits 2D behaviour to near Tc, and the angular data show it | partly | severity lowered, Major to Minor | p. 6 and Fig. 3d: the angular analysis establishes quasi-2D behaviour near Tc and the text leaves low temperature open, so the conclusion stands once the temperature-dependence argument is dropped |
| C-04 | NdAlO3 excludes Sr doping independently of d | yes, C-04 | none: d is still offered as the exclusion of interfacial superconductivity of any kind | — |
| D-04 | Negative RH is seen in both superconducting films and at optimum oxygen content elsewhere (reference 55) | partly | answered with evidence: added to I-2; "intrinsic" to strain remains unshown | — |
| D-10 | The claim reports an observed evolution, not a cause | yes, D-10 | none: reference 17 shows the sign on LaAlO3 is not fixed by strain | — |
| E-03 | DFT supplies a structural route through Jahn–Teller splitting | yes, E-03, E-04 (it gives negative RH for LaAlO3, unlike the film here) | none | — |
| E-04 | Reference 45 notes limits of DFT for correlated systems | no | answered with evidence in E-04 | — |
| E-05 | "Distortion" means octahedral tilting | no | answered with evidence in E-05 | — |
| E-06 | The SDW premise is cited literature | yes, E-06 (p. 10 says the paper's comparison supports it) | none | — |
| E-07 | The discussion is hedged ("might", "likely") and names future probes | partly | answered with evidence in E-07: abstract is unhedged | — |
| E-08 | Cited work shows strain changes band structure and magnetism | no | answered with evidence: the claim is that this work establishes it | — |
| E-10 | NdAlO3 gives 60 K against 56 K on SrLaAlO4 | yes, E-10 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Reference 37 misdescribed (low-field extrapolation) | Rewritten to what it says; added that its own 106 T exceeds the weak-coupling value | group_C, ref_37, synthesis, citations | C-02 | no |
| 2 | C-03 rated Major although the near-Tc conclusion stands | Severity Minor; moved from issue I-3 to the minor list | group_C, synthesis | C-03 | severity only |
| 3 | Hall coefficients described as five-sample averages | Removed | 05_methods, synthesis | D-05 to D-07 (context) | no |
| 4 | E-02 summary disagreed with its own block | 0 to about 30 K | group_E, synthesis | E-02 | no |
| 5 | E-07 said the theory source "says otherwise" | It does not say it | group_E, ref_45 | E-07 | no |
| 6 | Unlisted sources (references 5, 41, 47); statements touching 41 and 47 not identified | Entries added; statements named in section 6 of the synthesis | citations, synthesis, group_D | D-03, D-09, C-07 | no |
| 7 | Reference 37's 2D evidence not placed at 35 K | Stated | group_C, synthesis | C-08 | no |
| 8 | Fairness: reference 55 finds negative RH at optimum oxygen content | Added to I-2 | synthesis | D-04 | no |
| 9 | Replies not addressed (C-01, E-04, E-05, E-07, E-08); figure resolution | Added | group_C, group_E | — | no |
| 10 | Wording: author names in triage; an uncited source-as-example; "tabulated" for plotted; search result wording; B-08 reference numbers | Fixed | 01, 05, group_A, group_B | A-12, B-08 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its old form.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-020 (reference 41): the /RH/ comparison with that film data set (D-03, taken from the paper's Fig. 3e) and the comparison of coherence length with the group of films that includes it (C-07, judged against references 18 and 37). C-021 (reference 47): the bulk ambient-pressure RH curve in Fig. 4c and the paper's reading of it (p. 7–8). No Contradicted verdict and no Critical or Major finding rests on either.
