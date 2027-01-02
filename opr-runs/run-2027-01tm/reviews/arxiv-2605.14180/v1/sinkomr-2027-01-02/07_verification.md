# Verification log

Done in a fresh context: yes
Web access: yes (record lookups by verify_citations.py; sources checked against the copies saved in this run)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Fujioka et al. 2021 [25] | abstract | could not open (full text) | none | stays unverified; no finding rests on it |
| C-011 | Abrikosov 1998 [32] | metadata | could not open | none | stays unverified; E-06 rests on C-002 and C-001 |

Valid: C-001 to C-009 (9 sources). All 11 records match on lookup. The recorded quotations of C-001 to C-009 were matched against the saved copies. Read again here for the statements that Critical or Major findings rest on: C-001 (regimes, screening, Eqs. 85-86 and 103-104), C-002 (screened Coulomb impurities), and in part C-003, C-004, C-005, C-006.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-2 table | exponents for four crystals | same | scripts/dig.py rerun on the 600-dpi Fig. 2 render; values compared with the page image | yes |
| B-02 | slope 21 to 55 %/T, 6 to 13 T | 21, 55 | same run | yes |
| E-01 | published S9 value not reproduced | 1.30 over 10.25-14 T, close to 1.29 | same run | no: corrected |
| D-02 | Fig. 8(a) abscissae 0.22, 0.26, 0.40, 0.47, 0.81, 0.85, 1.06 x 10^17 | same | axis ticks on the page render | yes |
| E-04 | 13 to 18 nm | 12.8 to 18 nm | D = 4 kF^2/(2 pi^2 hbar vF); lambda = sqrt(100 eps0/(e^2 D)) | yes (verdict re-judged) |
| E-08 | 0.9 and 2 x 10^44 J^-1 m^-3 | 0.91, 2.2 | g (eB/h)/(pi hbar v), g = 2, v = 8 x 10^4 m/s | yes |
| E-07 | threshold v Nimp^(1/3) | same | C-001 Eq. 86; page image of p. 10 shows Nimp^(-1/3) v | yes |
| C-09 | 4.8 times n3D, four times nH | 4.84; 3.9 | 9.2/1.9; x 2.9/3.6 | yes |
| B-06 | B^1.6 falling to B^0.9 | 0.75 to 0.95 in log(MR) against log(B^2/rho^2) for the lowest points | pixel positions on Fig. 3 | partly: corrected to B^1.5-1.9 at the lowest fields |
| D-05 | 3.8 to 6.5 meV | 3.8, 6.5 | hbar vF kF | yes |

## 3. Quotations

All 42 claim texts were matched by build_claims.py against the paper's plain text: 38 exact, 4 as words only (B-06, E-02, E-07, E-09; checked by hand against the abstract and pp. 6 and 10-11, verbatim), 0 not found.

## 4. Consistency

claims.json was built from the registry and the blocks. The synthesis Appendix A was updated for the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-03 | The claim is hedged ('likely'), and p. 10 says a detailed comparison needs the impurity strength | no | answered in the block: a hedge is not evidence and no narrower form is shown; Critical kept | — |
| B-02 | Above about 8 T the S9 curve looks nearly linear | yes: the claim says 'above 4 T', where there is a minimum and the slope rises 2.6 times | none | — |
| E-01 | 'Nearly' linear; alpha close to 1 at large nH (p. 10) | partly | answered in the block (1.71 at 4.7 x 10^16) | — |
| E-02 | Fig. 8(d) gives 2.28 and 2.63 | yes | none | — |
| E-05 | p. 10 says the precise value is hard to estimate | yes: the comparison across fillings is still missing | none | — |
| E-06 | 'due to the screening' means screened impurities | partly | answered with evidence from C-001 | — |
| E-07 | The sentence is limited to fields below the threshold | partly | severity lowered, Major to Minor | p. 10: the exponent 2 is stated only 'for magnetic fields smaller than the threshold', and comparison with theory is said to need the impurity strength; the rest is counted under E-03 |
| E-08 | Small density of states compared with SrNbO3 (p. 11) | yes: the claim is suppression in the quantum limit | none | — |
| D-02 | Low-density crystals have higher mobility on average | partly | added to the block and synthesis; Major kept | — |
| D-06 | LK7 stands well above the rest in Fig. 8(b) | yes | none | — |
| C-09 | p. 8 says 'roughly', supported by n3D about 0.7 nH and a heavy Gamma hole mass | no | severity lowered, Major to Minor | p. 8: the alternatives raised put more carriers at U, so the conclusion survives with a caveat on the sphere model |
| C-10 | Based on low-field probes; rho_yx stays electron-like in three of four crystals | no | severity lowered, Major to Minor | p. 6 and Fig. 2(e-g), p. 8: the conclusion survives with a high-field caveat for LK7 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | 'lambda_TF on the order of 1 to 10 nm' was called Contradicted, though 13-18 nm is of order 10 nm | Partially Supported | group_E, 06 | E-04 | yes: Contradicted to Partially Supported |
| 2 | B^2 scaling called Contradicted; the lowest points give up to B^1.9 | Partially Supported, Medium confidence | group_B, 06 | B-06 | yes: Contradicted to Partially Supported |
| 3 | Severity above what the defence pass supports | Major to Minor; issue I-5 removed, points moved to section 4 | group_C, group_E, 06 | C-09, C-10, E-07 | no (severity) |
| 4 | Published 8.5 x 10^16 exponent said not reproducible | 1.29 is matched by fits from about 10 T | group_E, 05, 06 | E-01 | no |
| 5 | Methods summary said the fit had no window; p. 9 states a lower limit of 5 T | reworded | 06 | E-01, E-02 | no |
| 6 | E-06 did not use the cited theory's pointlike result | added | group_E, 06 | E-06 | no |
| 7 | E-09 rests on the preprint's numbers | Confidence High to Medium; preprint noted | group_E, 06 | E-09 | no |
| 8 | 'the same group' wording; [26] ordering measured with B parallel to I not stated | reworded | group_E, 06 | E-03 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [25] (abstract only; the dielectric constant behind E-04 is taken from the paper, not checked); [32] (not opened; what is said of Abrikosov's model comes from [31] and [34]).
