# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error that affects what it is cited for, and none could not be opened at least as an abstract.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | — | — | — | — | — |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011 (11 sources). Records were looked up with `verify_citations.py`: 10 matched; C-001 differed only in the spelling of the first author (Głodzik), now written as in the record. Quotations were compared mechanically with the downloaded copies; those for C-003 and C-011 fail a plain match because of two-column layout and were found after rejoining the lines. C-004 was reached only as an abstract (OpenAlex record, no open copy listed); its quotation was rechecked there. C-003 statements for E-01, E-04 and E-06 were reread in the published text.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 amplitude and window | 113 µV; FWHM 196 µV | 113.1; 196 | A = 80·√2; lock-in weight ∝ √(A² − v²), half maximum at ±√3A/2, FWHM = √3·A | yes |
| B-01 transfer factor | 0.32 (260 µeV), 0.06 (200 µeV) | 0.32, 0.065 | 2J1(kA)/(kA), k = 2π/d, kA = 2.73 and 3.55 | yes |
| B-02, I-4 substrate artefact and dip | bump 0.03; dip 0.04–0.08 arb. u. | 0.027; 0.04–0.075 | Fig. 4d: bare Nb 0.005 against baseline −0.022; edge 0.28 and 0.25 against 0.205, centre 0.18 against 0.135 | yes |
| B-05 maxima | about ±0.13–0.15 meV | about −0.16, +0.14 | Fig. 4d read | yes |
| C-05, Eq. (C5) | vx,y = −3Jsy l/4 from Eq. (C4); vy,0 sign opposite | same | ∂dy/∂qx = −Jsy(l − l/8 − l/8) = −3Jsy l/4; ∂d0/∂qy = (√3/2)Js0(cos a + cos b)(√3 l/2) = −3Js0 l/4 with cos(2π/3) = −1/2; d0(0) = 3Js0/2, vy,z = −3Jsz l/2 agree | yes |
| C-07 (new) node types | type I statement not previously tested | 2 nodes type I (ratio 0.15), 8 type II (7.4, 7.8) | Nodes of the 4×4 Bloch form of Eq. (9) with Fig. 6 parameters; ratio² = v0ᵀ(MᵀM)⁻¹v0; ten nodes match Fig. D2a | new |
| D-01, Fig. 6a peaks | about ±0.07 meV | about ±0.07 | figure read | yes |
| D-03 | edges about 6 and 5, centre about 3 at EF without spin–orbit coupling | 6.3, 5.2, 3.2 (with it: 6.5, 5.3, 3.3) | Fig. D3a,c read | yes |
| D-05 | energies differ about sixfold | 6.0, 6.2 | 0.78/0.13; 1.18/0.19 | yes |
| 05_methods, cell area | 5.78 Å² per Co | 5.78 | 3aNb × √2 aNb / 8 | yes |

## 3. Quotations

All 38 claim texts were matched against the paper's text: 35 exact, 2 as words only (B-05, B-08, symbols) and 1 not found (D-05, split across a page). B-05, B-08 and D-05 were compared by hand with the layout text and are verbatim.

## 4. Consistency

No claim differed in verdict, severity or confidence between block and synthesis table before the corrections. `claims.json` did not exist and was built by `build_claims.py` after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 (was Unsupported, Critical) | The claim says the feature is rationalized by model calculations, not that the double peak alone proves tilt; spin–orbit coupling is needed for the full-window edge enhancement, and with it in-plane nodes are tilted | only in part | verdict lowered to Partially Supported; severity lowered to Major | App. D, discussion of Fig. D3a against D3c (p. 26), and Sec. 2.4: the fitted model with tilted cones gives the best agreement; Sec. 2.2: nodes and tilt follow from spin–orbit coupling. The conclusion survives as consistency, not identification |
| E-01 | The paper says "evidence", raises the non-topological reading itself and names what would test it (Sec. 3) | yes | none | — |
| E-03 | The symmetry argument of Sec. 2.2 establishes the route theoretically | yes, block accepts the route as theoretically motivated | none | — |
| E-04 | Fig. 6b includes holes and shows brighter boundaries; App. D shows enhancement on both edge orientations | no; synthesis wrongly said no defects were simulated | text corrected; confidence High to Medium; verdict and severity kept | — |
| A-06 | Sec. 2.1 words it as a prediction; out-of-plane is 0.304 meV/atom higher, and only that matters for the nodes | only the first part | answered with evidence; kept, since the abstract and Sec. 2.3 state it as fact | — |
| B-01 | 80 µV may be a misprint, or the resolution means the instrument's | yes | answered with evidence (width of bare-Nb coherence peaks); kept | — |
| B-02 | Raw substrate data are flat; the artefact is a bump, the island feature a dip; the method is used elsewhere | yes | none | — |
| B-05 | The dip recurs on five islands and along a line | yes | none | — |
| C-07 (was Unsupported, Major) | The fitted model of the present system gives type-I nodes | no | tested by calculation and found false for 8 of 10 nodes: verdict changed to Contradicted, severity kept | — |

Severity changes: E-02 Critical to Major, for the reason and passage in the first row.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-02 rated as not standing in any form | Rated Partially Supported, Major; no Critical finding remains; summary, Sec. 3 and Sec. 9 rewritten | group_E, 06_synthesis | E-02 | yes |
| 2 | Node types of the fitted model not computed | C-07 Contradicted; new calculation reported | group_C, 05_methods, 06_synthesis | C-07 | yes |
| 3 | "No simulation with interior defects" although Fig. 6b has holes | Reworded | group_E, 06_synthesis | E-04 | confidence only |
| 4 | Small in-plane anisotropy (0.013 meV/atom) offered as weakening the in-plane premise | The relevant 0.304 meV/atom out-of-plane difference stated | group_A, 05_methods, 06_synthesis | A-06 | no |
| 5 | "Other spin–orbit values give a zero-energy peak instead" | Limited to one edge orientation | group_E, 06_synthesis | E-02 | no |
| 6 | Spelling of first author of C-001; C-003 note | Updated | citations.json, ref_24, 06_synthesis | C-01, E-03 | no |
| 7 | Verification line said partial although all 11 sources are confirmed | Set to all | run.json, 06_synthesis | — | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-004 was read only as an abstract; it supports the "about 100 µeV" instrument figure in B-01, whose verdict rests on the paper's own modulation setting.
