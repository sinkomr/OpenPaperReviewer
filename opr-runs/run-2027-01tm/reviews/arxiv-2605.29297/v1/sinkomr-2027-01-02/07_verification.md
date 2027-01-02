# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the paper, page renders and downloaded sources, not the reasoning behind the review)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Robredo et al. 2024 | full_text | error | other (entry reported incompletely) | patch statement, redo E-02 |
| C-010 to C-021 | checklist-card benchmarks | none | not opened | — | stay unverified; no finding rests on them |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-009, C-022 (9 sources). C-022 (ref. [62]) was used in Phase 3 without a table entry and has been added. C-009 was read as abstract only.

Record lookup (`verify_citations.py`): all records with a DOI or arXiv id match, after adding the year to C-008. C-019 has a URL only and was not looked up. Titles that the script could not find in the shortened references (C-006, C-010, C-012 to C-014, C-017, C-018, C-021) agree by hand with the returned records. Notices on records: the C-004 correction was opened and only adds an affiliation; notices on C-010, C-015 and C-018 concern checklist benchmarks that carry no finding.

Quotations: those of C-001 to C-009 were found in the downloaded copies (C-002 and C-005 by hand, because of line breaks).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, C-07, I-2: measured σxy at 10 K | 242 | 242 | 1.92e-6 / (8.9e-5)² Ω⁻¹cm⁻¹ | yes |
| I-1 table, C-04: measured σxy(T) | 245, 196, 169, 144, 119, 96, 76, 24 | 245, 196, 169, 144, 119, 96, 76, 24 | σint·y/(slope·ρxx) | yes |
| C-07, I-2: skew term | about 820 at 10 K; 320 at 220 K | 827; 323 | intercept·M/ρxx, intercepts −3.51 and −4.60 T⁻¹ | yes |
| C-04: skew jump at 100–120 K | −670 to −820 | −673 to −824 | as above | yes |
| C-02: slopes; rms of quadratic and two lines | 0.0277, 0.0387; 0.0055, about 0.006 | 0.02765, 0.03872; 0.0055, 0.0062 | least squares on read points | yes |
| C-03: Tian-type fits | 270; 190 and 360 | 275; 187 and 355 | y = c1·ρ0/ρ + c2·ρ; rms 0.029 for the single fit | yes; poor fit of the single line was not stated |
| C-05: σint/M | 433–437; 609–613 | consistent with slope × M | Fig. 4f values | yes |
| B-06: σxx | 8.8e3 to 1.12e4 | 8.85e3 to 1.12e4 | 1/ρxx, 113 and 89 µΩ·cm | yes |
| C-09: V^(1/3) | 8.14; 3.9 Å | 8.14; 3.9 Å | V = (√3/2)a²c | yes |
| C-08: side jump | 5–10 | 4.6 at 8.46 Å, about 10 at 3.9 Å | (e²/ha)·0.01 | yes |
| D-03: ratio Fig. 5d / 5a | 0.68–0.74 | 0.69–0.74 | point by point | yes |
| A-03: volume change | 2.7 % | 2.7 % | (1.0114)²(1.0038) − 1 | yes |

Figures 3, 4, 5 and 7 were looked at again; the values behind Critical and Major findings match.

## 3. Quotations

All 40 claim texts were matched exactly against the paper's plain text (`build_claims.py --paper`). The quotation on Co stoichiometry in A-04 was checked by hand and is verbatim.

## 4. Consistency

`claims.json` was built from the registry and blocks after the corrections; verdict, severity and confidence agree with the synthesis appendix. One registry error: C-07 pointed to a non-existent claim "D-09" (meant D-08).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | The M-scaling plot is an established method [54] | yes (C-001, C-002) | none | — |
| C-02 | Two slopes are visible in Fig. 4d | yes, a smooth curve fits as well | none | — |
| C-03 | In context 580 is the intrinsic part, so exceeding the total is no error | partly | answered: wording fixed; verdict rests on model dependence | — |
| C-04 | The jump is in the intrinsic part, which need not show in the total if skew also changes | yes, points do not require a break | none | — |
| C-05 | Fig. 4f shows a clear change of slope | yes, it restates the fit | none | — |
| C-06 | "Consistent with" is a weak claim | yes, the consistency rests on the imposed form | none | — |
| C-07 | The fit is approximate; 580 is large against side jump | partly | answered in the block; confidence High to Medium, since the choice between Contradicted and Unsupported is a judgement | — |
| D-08 | Exceeding magnetization scaling is a common argument for Berry curvature, and the claim is hedged | yes (Topic I-4) | none | — |
| E-04 | p. 7 says the chirality was calculated | partly | answered in the block; kept | — |
| E-05 | "Counterpart" is loose wording; no conclusion needs the pairing | no | severity lowered, Major to Minor | Conclusion, pp. 7–8: rests on "multiple band crossings extremely close to the Fermi energy" and on Weyl nodes generally, not on B+ or its pairing with B−; F-02 and F-04 are judged on other grounds, so every conclusion stands as judged after the sentence is corrected |
| E-06 | Crossings near EF make Berry curvature plausible | yes | none | — |
| F-01 | The text says only "possible" | yes, a smooth extremum is not evidence for it | none | — |
| F-02 | Offered as a likely mechanism, not a result | yes; abstract and conclusion go on to state control of Weyl topology | none | — |
| F-03 | Several correlated anomalies coincide near 100 K | yes (I-1, I-3) | none | — |
| F-04 | The ANE plainly depends on temperature | yes; the claim's substance is Weyl-topology control | none | — |
| F-05 | A temperature-tunable sign is still a starting point for thermopiles | yes, narrower statement given | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-007 entry reported as enforced semimetal at U = 0 only; it is so at U = 0, 2, 3, 4 eV | statement, quotation and citation status fixed | group_E, ref_64, synthesis, citations.json | E-02 | yes: Partially Supported (Minor) to Supported |
| 2 | E-05 severity did not meet the Major test | lowered to Minor; moved to section 4 | group_E, synthesis | E-05 | no (severity only) |
| 3 | C-07 confidence overstated | Medium; objection stated | group_C, synthesis | C-07 | no (confidence only) |
| 4 | C-03 wording; poor quality of the single Tian-type fit not stated | both stated | group_C | C-03 | no |
| 5 | E-04 said no method is given without noting the sentence on p. 7 | noted | group_E, synthesis | E-04 | no |
| 6 | "D-09" in the registry | D-08 | 02_claims_registry | C-07 | no |
| 7 | C-022 missing from the citations table; C-008 had no year | added | citations.json, synthesis | E-02, B-05 | no |
| 8 | Not noticed: Fig. 4d ordinate scale differs by about 4π from dividing by µ0M in tesla; σ values unaffected | added to minor points | synthesis | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the incomplete statement about C-007. No source was found to be nonexistent or misattributed.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 to C-021, the benchmark sources of the checklist cards. They are listed against the checklist only; no claim verdict or finding rests on them.
