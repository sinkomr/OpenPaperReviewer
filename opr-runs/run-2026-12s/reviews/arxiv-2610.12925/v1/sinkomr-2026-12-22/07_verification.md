# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Yanase and Shiozaki, UPt3 | full_text | error | misattributed | year 2016 changed to 2017; journal reference added (DOI record looked up); argument unaffected |
| C-007 | NIST XPS database | none | could not open | — | stays unverified; no verdict rests on it |
| C-010 | Damascelli et al. 2003 | metadata | could not open | — | stays unverified; checklist benchmark only |

Valid: C-001, C-003, C-004, C-005, C-006, C-008, C-009, C-011 (8 sources). Their recorded quotations were matched against the saved source texts. For C-001 and C-003 the normalization formulas (Eq. D4; Eqs. 4, 5) were reread.

Record lookup: the first run reported year differences for C-001, C-002 and C-008 and a title difference for C-011. For C-001 and C-008 the reference gave the journal year and the identifier the arXiv year; both are now in the reference (journal years confirmed by DOI lookup). C-011: the preprint read has a different title from the Nature article; both titles are now given. The rerun shows 10 matches and 1 entry without an identifier.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-3 | Z4 = 3 (or 1) | 3 (or 1) | (28 + 3×16 + 0)/4 = 19; 19 mod 4 = 3; opposite sign gives 1 | yes |
| D-02 | parity product -1 | -1 | odd Kramers pairs: Γ 20, each M 23, A and each L 27 | yes |
| F-11, F-13, I-1 | ρxy(9 T) = +0.07 μΩ cm; MR ≈ 460 %; ρ(0) = 0.17 μΩ cm | 0.073; 460 %; 0.165 | tensor inversion; printed Eq. (2) gives the same ρxy | yes |
| F-12 | μ ≈ 400 cm2/Vs | 401 | sqrt(0.13)/9 T | yes |
| F-04, I-2 | 60 × R(0) | 60.2 | 11.5/0.191 | yes |
| D-04, E-02 | fourfold at A, L, A-L; twofold at H, A-H, general face point | same, with spin-orbit coupling | representation script rerun; its column without spin-orbit coupling keeps spin but not spin rotation symmetry and is not used | yes |
| Fig. 6c readings (F-08, F-09) | -1.3, +0.15, +0.9, -2.0, -3.0 μΩ cm | same | figure reread | yes |
| Fig. 3b arrow (C-03) | about -0.67 eV | about -0.68 eV | 600 dpi crop; arrow against axis ticks (Fig. 3c arrow: -0.53 eV) | yes |
| E-01 | branch minima ~15 meV lower at ±0.045 Å-1 | same | Fig. 4h | yes |
| B-03 | about 63 % or 73 % | 46 %, 77 % or 73 % | orthogonality 4 m_Ti u1 u2 (Ti) + 2 m_As u1 u2 (As) = 0, same definition of "contribution" for both modes | no, corrected |
| B-04 | 4.0 cm-1 | 4.0 | (1+3+6+6)/4 | yes |
| C-09 | 130 eV: kz ≈ 11.3 (2π/c) | 11.26 | 0.5123 sqrt(125.5+5)/0.5196 | yes |
| A-05 | V = 138.90 Å3 | 138.90 | (√3/2) a² c | yes |
| F-06 | about 55 % at 100 K | about 55 % | 6.3/11.6 from Fig. 5c | yes |

## 3. Quotations

All 55 claim texts were matched mechanically: 37 exact, 11 as words only, 7 not found. The unmatched and words-only texts of Critical and Major claims (C-05, C-07, C-10, D-01, D-02, D-04, E-01, F-08, F-14, F-09) were compared by hand. All are in the paper, with differences only from line breaks and symbols, except F-09, which joined two parts of a sentence with an ellipsis; it now quotes one contiguous phrase. B-07 (Minor) was also checked. Other words-only matches (A-01, B-01, B-03, B-04, C-01, C-08, C-12) were not compared character by character.

## 4. Consistency

No claim differed between block, synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the registry and blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | The parity counts give ν0 = 1, so the topology is nontrivial whatever the formula | yes, D-02 | none; the headline value Z4 = 2 itself has no narrower form, so Critical stands. Synthesis now says the odd value agrees with ν0 = 1 | — |
| C-03 | Caption and arrow place the extremum at about -0.5 eV; the calculation has a saddle there | yes | none; no dispersion is traceable and the arrow is near -0.68 eV | — |
| C-07 | The central contour is similar at kz = 0 and π/c (Fig. 4c,d); Fig. 3f shows little modulation at EF | partly | answered in the block; verdict and Critical kept: no sheet is traced along kz, bands cross EF along Γ–A (Fig. 4b,g) and the 0 eV map shows no cylinders | — |
| E-05 | A Van Hove saddle is by definition a change of contour connectivity, and Fig. 4h,i show one with a DOS maximum | no | verdict Unsupported → Partially Supported; severity Critical → Major | Fig. 4h,i (Sec. 3): the narrower statement, a calculated contour reconnection with a DOS maximum near -0.5 eV, survives; the neck disruption and its observation do not |
| F-05 | The abstract only says "consistent with" open orbits | yes, F-05 block | none; the text and conclusion state open orbits as the cause | — |
| F-11 | The sign could be a lead convention | yes | none; size and MR still fail | — |
| F-13 | No extreme MR is observed | yes (F-07) | none; the claim judged is the explanation | — |
| A-02 | The text states a slight As excess | yes | none; abstract and conclusion still say stoichiometric | — |
| C-04, C-05, C-06, C-10 | The trends are visible by eye in Fig. 3 | yes | none; nothing is extracted | — |
| C-11 | Figs. 4c,d and 3a both show a hexagon-to-star change | yes | verdict Contradicted → Unsupported: the comparison does not test the claim, but nothing shown is inconsistent with it. Severity stays Major | Figs. 3a, 4c,d captions |
| D-02, D-03 | The parities are given; irreps were computed with irvsp (Sec. 5E) | yes | none; no irreps are shown | — |
| D-04 | The abstract only says degeneracies at the zone boundary | yes | none; Sec. 1, Sec. 3 and the conclusion say the whole plane | — |
| E-01 | The branch minima are only 15 meV away, so a saddle near -0.5 eV exists | partly | block and I-6 now say so; Major kept because the point as described is not shown to be critical | — |
| E-02 | Fig. 4h shows a fourfold crossing, so the point may be on A-L | partly | added to the block; verdict kept, since abstract and conclusion put it along Γ–K | — |
| E-04 | The DOS maximum matches the ARPES energy | yes | none; different kz and no resolved feature | — |
| F-03, F-04 | "AMR" may be a differently defined quantity | yes | none; no definition is given and the axis is in Ω | — |
| F-08, F-14 | Some intermediate angles are positive | yes | none; the claim names 0° and 90° | — |
| F-09 | Fig. 6c does depend on angle | yes | none | — |
| F-12 | Mobilities come from a simultaneous fit | yes | none; they imply MR far above the data | — |
| G-01 | Crystals and bands are a platform regardless | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-05 did not address that the calculated saddle implies a contour reconnection | Partially Supported, Major; I-4 title and text, headline table, appendix updated | group_E, synthesis, claims.json | E-05 | yes, and severity |
| 2 | C-11 called Contradicted for an untested comparison | Unsupported | group_C, synthesis, claims.json | C-11 | yes |
| 3 | B-03 conversion values ignored the site multiplicities in one case | 46 %, 77 %, 73 % | group_B | B-03 | no |
| 4 | F-09 claim text used an ellipsis | contiguous phrase | registry, group_F, claims.json | F-09 | no |
| 5 | C-07, E-01, E-02 did not state the counter-evidence | added to the blocks; I-3, I-6 and section 2 of the synthesis adjusted | group_C, group_E, synthesis | C-07, D-01, E-01, E-02 | no |
| 6 | C-002 year wrong; C-001, C-008, C-011 references gave a year or title differing from the record read | references completed; C-002 marked corrected; C-010 access set to metadata | citations.json, synthesis | D-01, D-04, E-02 | no |
| 7 | Ref. [21] missing from the unopened list in synthesis section 6 | added | synthesis | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. C-002 is still used, with its reference corrected.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (the remark in A-07 and synthesis section 4 that the As 3d position appears several eV high; not the basis of the verdict), C-010 (an ad hoc checklist item).
