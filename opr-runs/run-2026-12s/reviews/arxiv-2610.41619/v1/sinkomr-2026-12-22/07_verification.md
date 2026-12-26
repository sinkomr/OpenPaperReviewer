# Verification log

Done in a fresh context: yes
Web access: yes (some hosts outside the session's network allowlist could not be reached)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Xu et al. 2000 | metadata | could not open | none | keep as unverified; no verdict of Contradicted or Critical rests on it |
| C-009 | Nataf et al. 2017 | metadata | could not open | none | keep as unverified |
| C-011 | Bloch 1966 | metadata | could not open | none | keep as unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-010 (8 sources). Records of all 11 match the registry lookup (`verify_citations.py`); the recorded quotations of the 8 valid sources were matched mechanically against the downloaded texts. C-002 was re-read at the passage on the B, D and E phases. C-007's quotation was replaced by the sentence giving dJc/dV, the value the review uses.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-01 | 0.100 GPa^-1 | 0.0996 | 2 × 2.66e-28 m³ × 2.40e-5 / (0.8 meV) | yes |
| F-01 | 0.086, 0.093 | 0.086, 0.093 | V0 ΔL/(J ΔC) with ΔC = 0.854, J = 0.54 or 0.5 meV | yes |
| F-01 | 0.081, 0.13 | 0.081, 0.13 | 0.10/(1 ± 0.23) | yes |
| E-02 | J1 change 0.40, J4 0.86-0.81, 0.22-0.25 r | 0.41-0.46, 0.81-0.86, 0.21-0.25 r | reviewer scripts rerun | no; corrected |
| Methods, Topic 4 | classical within 7% | up to 8% | 0.864/0.800 | no; corrected |
| F-03, F-04 | 1.5 at K = 15; K ≈ 21 for 2.1; exponent 1.2-2.2 | same | 0.10 × 15; 2.1/0.10; 0.081 × 15, 0.13 × 17 | yes |
| F-05 | 8.1e-5 | 8.15e-5 | 1.9² × 25 T² × µB/T / (2 × 19.3 GPa × 266 Å³) | yes |
| C-06 | J·dlnJ/dlnV 0.24 meV (Co) against 0.48 (Cu) | 0.8-1.1 against 0.49 meV | J̃4 = 4J4 = 0.54 meV, × 1.5-2.1; 0.41 × 1.2 | no; corrected |
| F-08 | J1 curvature near the Bloch value | about 2-3 times the J4 value | 0.5/(0.45 × 0.47) ≈ 2.4 | no; corrected |
| F-08 | susceptibility term zero at H = 0 and saturation | not so for J1 | second difference of ground energy in J1 (`chiJ.py`): 0.031-0.035 at h = 0, 0.005 at h = 9 | no; corrected |

Figure values re-read at 300 dpi: Fig. 13 (Néel, UUD, spin-flop departures; agree), Figs. 3 and 6 (1.8 against 1.52 T; agrees), Fig. 7 c33 and c22 (agree), Figs. 4, 5, 10 (near-horizontal boundaries without features; agrees).

## 3. Quotations

All 43 claim texts were compared with the paper by `build_claims.py`: 31 exact, 6 matching as words only (C-05, C-06, E-02, F-01, F-06, F-11), 6 not found (A-01, C-02, C-04, D-02, E-03, F-04), each because of column or page breaks or symbols. E-02, F-01 and F-04 (Major) and the other not-found texts were checked by hand against the text and are verbatim, apart from the elided equation in F-01. One quotation inside the C-03 block was not verbatim ("can only be guessed") and was corrected.

## 4. Consistency

Scrutiny blocks, synthesis table and `claims.json` agree after the changes below; `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | Field scans cross every ordered phase, and the Néel boundary is mapped | partly | none; headline must be narrowed | — |
| B-03 | Departures are only about 6% of full scale and visible in Fig. 13 | yes | kept Major; confidence High to Medium, as this is a judgement | — |
| B-05 | The claim is that anomalies exist in both geometries, which is true; no conclusion uses the c-axis fields | no | severity Major to Minor | Figs. 2, 3; Sec. V, p.11: conclusions do not use the c-axis transition fields |
| C-03 | The text says two features are only weak | yes | none: the sentence claims the entire diagram | — |
| E-02 | "Assuming this effect to be dominant" (Sec. IV.B) | yes | none: introduction and conclusion go on to state a demonstration | — |
| E-06 | Only qualitative agreement is claimed overall; kinks live in SDW and UUD | no | severity Major to Minor | Sec. IV.B, p.8-9: the Néel state is a kink vacuum; the kink account stands on SDW and UUD |
| E-08 | "In any case, the experimental fact remains" proportionality (p.9) | yes | none: the magnetic-BEC reading in abstract and conclusion still lacks evidence | — |
| E-09 | Magnon picture hedged "at least approximately" | yes | none: abstract and conclusion drop the hedge | — |
| E-10 | "Their" means kinks, absent in the Néel phase | no | severity Major to Minor | Sec. IV.B, p.8: Néel is the kink vacuum; Fig. 13 agrees in SDW |
| F-01 | J4-only model is stated | yes | none: the quoted ±0.01 carries no model uncertainty | — |
| F-02 | Eq. (19) does combine velocity and elongation, and its limits are stated | partly | none: headline rule requires Major for a narrowed headline claim | — |
| F-03 | The a-axis assumption is stated (Sec. IV.C) | yes | none: the conclusion ignores it | — |
| F-04 | Below 10/3 even with J1 uncertainty | yes | none: the a-axis response remains unbounded | — |
| F-08 | Eq. (16) is for J4; c-axis strain acts on J1 and J5, whose susceptibilities need not vanish; the saturated slope is assigned to doublet admixture; the claim says "likely" | no | verdict Contradicted to Unsupported; severity Major to Minor | Sec. IV.E, p.11 (J4 decoupled from c strain; doublet admixture); Sec. V, p.12 states no mechanism, so the conclusions stand |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-08 applied the J4 scaling form, Eq. (16), to c-axis bonds | Block rewritten with a small-cluster J1 estimate; synthesis summary, I-5, question list and methods updated | group_F, 06, 05 | F-08 | Contradicted to Unsupported; Major to Minor |
| 2 | F-08 curvature argument omitted the J1 correlator ratio | 2-3 times the J4 value | group_F, 06 | F-08 | with 1 |
| 3 | C-06 used J4 in place of the pseudospin J̃4 = 4J4 for the energy comparison | Coupling about twice Cs2CuCl4 in energy units | group_C, 06, ref_38, citations | C-06 | Unsupported to Partially Supported |
| 4 | E-02 diagonalization figures misquoted | 0.41-0.46, 0.81-0.86, 0.21-0.25 r; 8% | group_E, 05 | E-02 | no |
| 5 | B-05, E-06, E-10 over-rated | Severity Minor; reasons in the blocks | group_B, group_E, 06 | B-05, E-06, E-10 | no |
| 6 | B-03 confidence | Medium | group_B, 06 | B-03 | no |
| 7 | Non-verbatim quotation in C-03; "Van-Ising" typo in E-03 | Fixed | group_C, group_E | C-03, E-03 | no |
| 8 | C-007 quotation did not show the value used | Replaced; C-008 note extended | citations | F-03, F-11 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 and C-009 (bulk modulus of the chlorides: F-03, synthesis I-5; the Cu value 15.0 GPa is also quoted in C-007); C-011 (Bloch's law: F-04).

Verdicts: 17 Supported, 20 Partially Supported, 6 Unsupported, 0 Contradicted, 0 Cannot Evaluate. Severity: 0 Critical, 10 Major, 16 Minor, 0 Cosmetic.
