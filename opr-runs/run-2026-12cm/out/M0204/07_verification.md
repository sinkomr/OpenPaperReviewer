# Verification log

Done in a fresh context: yes
Web access: yes (bioRxiv blocked)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Schaible et al. 2026 | metadata | could not open | — | A-02 stays Cannot Evaluate |
| C-009 | Fenchel 1994 | metadata | could not open | — | A-03 rests on C-001 |
| C-010 | Metcalfe & Pedley 2001 | metadata | could not open | — | F-01 stays Low confidence |
| C-011 | Kuznetsov et al. 2004 | none | could not open | — | entry added in this phase |
| C-012 | Chertock et al. 2012 | metadata | could not open | — | entry added in this phase |
| C-013 | Correction to ref. [29] | metadata | could not open | — | entry added in this phase; no claim depends on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008 (7 sources). Records were looked up with verify_citations.py (C-008, a Zenodo DOI, is not in Crossref; its record page was reopened). C-001, C-002, C-005 and C-006 were fetched again through a fetch tool that returns quotations; C-003 and C-004 were checked against local copies of the arXiv versions.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, Topic 1: plotted curves reproduced | 4.4 mm; gap 2.2–15.7 mm | same | lsa.py, lsa2.py rerun; 76 mm × λ/Lz; panels A, B, D0 also match Fig. 2 | yes |
| I-1: Lz = 51 mm, Pe = 51/b, S(3 mm) = 1 | 19.1, 14.6, 16.9, 21.6 mm | same | rerun; N = 128 at b = 0.6 and 1.5 | yes |
| Topic 1 table, third column, b = 0.6 | 2.6 mm | 2.58 mm | N = 128 | yes |
| I-1: "nearly flat" for one geometry-based set | stated without condition | rises for S(3 mm) ≤ 0.3 | S(3 mm) = 0.0018 to 3; at 0.1: 2.2, 3.2, 4.5, 6.5; at 0.3: 4.6, 6.1, 8.0, 11.2 | no: statement narrowed |
| Panel C inputs at b = 3 mm | S = 1.8×10⁻³ | S = 1.8×10⁻³, Pe = 3.3, Lz = 10 mm | (0.127/3)²; 79×0.127/3; 79×0.127 | yes; Pe and Lz added |
| Chamber height | 51 mm (Methods) | about 6 mm for the 1/8 chamber | Fig. 2B pixels against the 2 cm bar; 51/8 = 6.4 | yes |
| I-2: minimum depth from Eq. (11) | ≥ 0.54 Lz | 0.537 | 24/√(1000×2); printed Eq. (11), (S15), (S16) checked on the page images | yes |
| I-2: 1D solution | 0.19 Lz, 84 %, −0.68 | 0.189, 0.84, −0.676 | front1d_b.py rerun; its terms checked against the archived simulation script | yes |
| C-08: slope | −0.29 | −0.290 | log-log fit to five means | yes |
| C-08: density ratio | 5 to 600 | 4.7 to 590 | 10⁶–10⁷ over 2.1×10⁵–1.7×10⁴ | yes |
| C-08: band thickness | 1 to 8 cm | 1.1 to 7.7 cm | J/(4πDRc* n_b) | yes (textbook estimate, no source) |
| C-10 | about 10⁵ | 8.6×10⁴ | (24/(0.2/76))²/2 against 500 | yes |
| E-06 (figure) | α_g = 0.1 ends near 0.09 | about 0.1 at t = 15 | Fig. 6B2 reread | yes |
| Headline count in Summary | four need narrowing | five | B-01, D-03, D-04, E-02, E-03 | no: corrected |

## 3. Quotations

All 42 claim texts were compared with the paper by build_claims.py (34 exact, 1 as words only) and, for the other 7 and A-03, against a second text extraction with symbols and line breaks ignored; all 8 were found. Locations of the claims behind Major findings were read in the paper.

## 4. Consistency

claims.json was built from the registry and blocks. The synthesis table was updated to match; the validator checks the agreement.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | Sec. V: trends, not values; S, Pe known to order one. With another S the geometry-based gap curve rises | partly | kept Partially Supported, Major; gap statement narrowed; confidence High → Medium. Panel C differs from A by about 560 in S and 15 in Pe, which order one does not cover | — |
| B-05 | "Direction" means the net change across each sweep, as in "from 0.127 to 6.0 mm lengthens" | no | verdict Contradicted → Partially Supported; severity Major → Minor | Sec. II.B, p. 5, the gap-width sentence, and Fig. 2C end points: the net direction agrees, so the trend claim stands with a caveat on monotonicity; the substantive gap problem is carried by B-01 |
| C-07 | Eq. (11) is a sharp-band estimate for experiments, not meant for the simulations | yes, now stated: SI 2.3 uses (S16) to place the simulated front | none | — |
| C-08 | "Bears this out" refers to the front sitting closer with more uptake; the departure from −1/2 is stated | no | verdict Unsupported → Partially Supported; severity Major → Minor; confidence High → Medium | Sec. III.C, p. 8: "though at intermediate densities it lies above ... We do not resolve that discrepancy here"; the qualitative fall (C-06) stands. The size of the n_b mismatch stays as a note |
| A-04 | [28] is cited for posterior globules; the mass offset follows from physics | yes | none: orientation of free cells is still not shown, and the funnel explanation needs it | — |
| D-03 | Sec. V states the funnel depends on the microaerophilic response and that experimental control is open | yes | none: the abstract states the requirement without "in the model" | — |
| D-04 | Hollow funnels are seen (Fig. 1B, 6A) and the model reproduces them | yes | none | — |
| D-05 | The sentence concludes a paragraph about the model ablation; the evaporation alternative is too slow | no | verdict Unsupported → Partially Supported (the model statement is established); severity Major kept; evaporation alternative weakened (C-003 plumes took tens of minutes) | — |
| E-02 | The dye and SI Sec. 4 show downward streaks; the model shows oxygen carried down | yes | none: resorufin does not give an oxygen level | — |
| E-03 | Sec. IV.B says this is taken from simulations | yes | none: the abstract states it unqualified | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Gap-width prediction called nearly flat under geometry-based inputs without saying this holds only at S(3 mm) = 1 | condition and alternative values added; Pe and implied height of panel C added | group_B, 05_methods, 06_synthesis | B-01 | confidence only |
| 2 | B-05 judged step by step | rejudged | group_B, 06_synthesis | B-05 | yes |
| 3 | C-08 read "this" as the formula | rejudged; I-2 rewritten around C-07 | group_C, 06_synthesis, 05_methods | C-08 | yes |
| 4 | D-05 verdict ignored the narrower established statement; evaporation alternative overstated | rejudged; alternative and proposed control revised | group_D, group_B, 05_methods, 06_synthesis | D-05, D-04, B-09 | D-05 yes |
| 5 | "four need narrowing" | five | 06_synthesis | — | no |
| 6 | Sources without entries; C-007 access understated | C-011 to C-013 added; C-007 set to metadata | citations.json, ref_30, ref_31, 06_synthesis | A-02, F-01 | no |

Final sweep: no source was found to be in error, so none needed removal from the phase files.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (A-02, Cannot Evaluate); C-009 (co-source of A-03, which rests on C-001); C-010 to C-012 (what earlier plume studies report, F-01, Low confidence); C-013 (the notice on ref. [29] in Phase 1). No Major finding or Contradicted verdict rests on an unverified source.
