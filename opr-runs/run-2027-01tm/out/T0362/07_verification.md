# Verification log

Done in a fresh context: yes
Web access: yes

Record lookup (verify_citations.py): 9 of 9 records match. Recorded quotations of C-001, C-002, C-004, C-005, C-006 and C-009 were matched against the copies read; C-003 was checked by eye on its pages 3 and 4. C-007 and C-008 were not reopened: they rest on the abstract quotations recorded in Phase 4.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Zhang et al. 2011 | full_text (arXiv v3) | error: no band-gap values for these alloys found | unsupported | statement removed from B-01; verdict unchanged |

Valid: C-002, C-003, C-004, C-005, C-006, C-008, C-009 (7 sources). C-002 was valid as a source, but the review had misapplied its number (correction 1). C-007 stays unverified: its abstract does not settle the statement it is cited for, and no finding rests on it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-2: Hall density | 1.5e13 cm^-2 | 1.53e13 | 14/(1.602e-19 x 570) = 1.53e17 m^-2 | yes |
| C-03, I-2: two Dirac surfaces at 0.05 eV | 6e11 cm^-2 | 5.7e11 | k = 0.05 eV/(hbar x 4e5) = 1.90e8 m^-1; n = k^2/(4 pi) = 2.9e11 per surface | yes (ratio 26) |
| C-02: energy to hold 7.5e12 per surface | 0.26 eV | 0.256 eV | 0.05 x sqrt(7.5e12/2.87e11) | yes |
| C-03, I-2: "0.19 eV above E_DP, 8e12" | 8e12 | 0.19 eV is not E_F at pn thick's conduction edge (that is 0.14 - 0.045 = 0.095 eV) | whole gap 0.215 eV gives 1.06e13; 0.32 eV gives 2.3e13 | no; corrected |
| F-03: shunt ceiling s | 7.3e-5 S | 7.3e-5 S, 19% of 1/2600 ohm | 7.3e-4 x 0.1 | yes |
| F-03: sigma_twin = s a/h | h = 34 nm: 2.1e-4 S | 2.1e-4; h = 21 nm: 3.5e-4; h = 5 nm: 1.46e-3 | 7.3e-5 x 100/h | yes |
| F-04: mobility | 142; 40; 280 cm^2/Vs | 141.5; 41.6; 283 | sigma/(3.22e17 x 1.602e-19) | yes |
| F-03: monotonic argument | ratio cannot rise with B for one carrier sign | holds | ratio is a mean of mu_i weighted by n_i mu_i/(1+mu_i^2 B^2); weights of high-mu carriers fall fastest | yes |
| F-02: Eq. (6) units | T m/C, not ohm | T m/C = ohm/m; a factor w gives ohm | B w/(n e h) | yes; wording now "ohm per metre" |
| F-02: third curve of Fig. 8 near threshold | 7.3e-5 S | mu(14 T) about 124 x 1.36 = 168, near the flat curve (175) | sigma_xx = 3500/(3500^2+600^2) | consistent |
| D-03: bond length from stated formulas | 4.76 A | 4.76 to 4.78 A | 4.118/0.866; 2 x 2.389 | yes |
| D-03: alternative fit "3a/2, a = 2.75 A" | 2.75 A | matches neither the bond (2.89 A) nor lattice constant 4.12 A | 4.118 = sqrt3 x 2.38; 2.389 = in-plane distance | no; corrected |
| C-04: HLN at 0.5 T | -0.53 e^2/h | -0.528 | -(0.83/pi) x 2.00 | yes |
| D-05: spacing | 100 nm | 100 nm | 1/sqrt(1e10 cm^-2) | yes |
| F-03: Fig. 6e shows twin across "full thickness" 34 nm | 34 nm | about 21 nm | 2 nm scale bar against film height | no; corrected |

## 3. Quotations

All 36 claim texts were matched against the paper's raw text: 32 exact, 1 as words only (E-05), 3 not found (A-03, B-07, C-06). E-05, A-03, B-07 and C-06 were checked by hand and are verbatim; they are split by hyphenation, a page break or a float.

## 4. Consistency

No disagreement between blocks, synthesis appendix and claims.json after the corrections; claims.json was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-05 (Critical) | Abstract and summary say only "consider" and "upper bound"; DFT shows states at the boundary | partly | answered with evidence: the claim as quoted (p. 1) says "demonstrate ... in films", and no measurement requires twin conduction; cautious wording now noted | — (Sec. V gives a ceiling only, so the reply does not answer it) |
| B-06 | E_DP and E_F inside the gap do "suggest" it; Weyrich-type ceilings allow these densities | partly | answered: STS is room temperature and top surface, no R(T) shown; Weyrich comparison restated; Major kept | — |
| C-01 | Table II densities came from Hall data for all films; Ref. 26 shows a negative sign for pp | yes, partly | wording narrowed to "in this paper"; Major kept (headline) | — |
| C-02 | Densities are comparable to Weyrich and within two surfaces of its ceiling | no | verdict changed from Unsupported to Partially Supported; severity kept Major, since the surface-state label is what C-03 uses | Table II with Sec. III reference to [17], [23]: the comparison of values holds |
| C-03 | Room-temperature STS need not give low-temperature or bottom-surface band positions | partly | answered: caveats and Ref. 26 pattern added; exclusivity still untested; Major kept | — |
| C-04 | Ref. 26 shows parallel-field anisotropy in a similar film | no | answered: two-dimensional transport does not identify surface states; Major kept | — |
| D-05 | "~1e10" is an order-of-magnitude figure from the STEM work | yes | none: no counting method, and it fixes a/h | — |
| E-02 | The number follows from integrating Fig. 6h over the gap | yes | none: window and area are not given. Cannot Evaluate was considered; the narrower statement (states at E_F) keeps it Partially Supported, Major | — |
| E-04 | Sec. V states the condition (full suppression, "In this case") and the abstract says "discuss" | yes, partly | none: the abstract's "facilitating a transition" is not tied to any real twin; headline rule keeps Major | — (p. 7 to 8 state the condition but not that a twin meets it) |
| F-02 | mu is an effective, field-dependent mobility (p. 7, citing [35], [36]) | no | verdict changed from Contradicted to Partially Supported: the quoted claim (twin carriers add to sigma_xx) is not contradicted by mu(B); Major kept, the bound needs a multi-carrier treatment | Sec. V, p. 7, sentence on monotonic decrease of mu |
| F-03 | The paper calls it an upper bound and h an estimate from images | yes | answered; Fig. 6e thickness corrected; Major kept | — |
| F-04 | "as high as" already means a ceiling | yes | none: conditional on a, h, carrier sign and a DFT density | — |
| F-06 | Calculations and a bound are themselves new understanding, including possible topological states | partly | none: blocked by F-05 as worded ("contributions ... to carrier conduction"); Major kept | — |

No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | I-2 implied Weyrich's ceiling is exceeded; 1.5e13 over two surfaces is below about 1e13 per surface | restated, including that the source does not exclude surface carriers | group_C, group_B, ref_23, synthesis, citations | C-02, C-03, B-06 | C-02: Unsupported to Partially Supported |
| 2 | "E_F at the conduction edge (0.19 eV above E_DP)" was wrong | replaced by the whole-gap case and its limits | group_C, synthesis | C-03 | no |
| 3 | F-02 Contradicted judged the model's data fit, not the claim as quoted | re-judged, confidence Medium | group_F, methods, synthesis | F-02 | Contradicted to Partially Supported |
| 4 | Fig. 6e was taken to show a twin across a 34 nm film; it is about 21 nm | ceilings given for 21 and 34 nm | group_F, methods, synthesis | F-03, F-04 | no |
| 5 | D-03 offered a second spacing fit that matches no known length | replaced by sqrt3 a and a with a = 2.38 A | group_D, synthesis | D-03 | no |
| 6 | Zhang et al. cited for a 0.2-0.3 eV gap scale | removed | group_B, ref_4, citations, synthesis | B-01 | no |
| 7 | "Only perpendicular-field data" omitted the cited Ref. 26 test; "shown for one film" omitted Ref. 26 | added or narrowed | group_C, ref_26, methods, synthesis, citations | C-01, C-04 | no |
| 8 | Eq. (6) unit given as T m/C without naming it; smearing wording in E-01; mobility at 5 nm rounded 285 | ohm per metre; wording; 283 | group_F, group_E, methods | F-02, E-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the removed statement.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (Cha et al. 2012), read as an abstract; only the remark in synthesis section 6 that it was read as an abstract. No verdict or severity rests on it. Refs. 30, 32, 33, 35 and 36 are the paper's citations, not opened and not relied on.
