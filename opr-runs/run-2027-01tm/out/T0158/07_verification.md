# Verification log

Done in a fresh context: yes
Web access: yes (journals.plos.org refused by the network settings)

## 1. Sources

Record lookup on all 12 entries: 11 matches; C-005 flagged only because the reference text lacked the year, which was added. Quotations of C-004, C-005, C-006, C-008 and C-009 were matched against the copies in the work folder, and those of C-001, C-002, C-003 and C-007 against the OpenAlex abstracts. C-010 and C-012, recorded as metadata only, were opened. No new search for open copies was needed: Phase 4 logged them for C-001, C-002, C-003 and C-007.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | ARRIVE guidelines 2.0 | abstract | error | other: animal-research guideline; abstract states no control requirement | dropped; the statement in methods Topic 4 stands as ordinary practice |

Valid: C-001 to C-010, C-012 (11 sources). C-001 is valid only for containing calculations; E-04 and E-05 remain Cannot Evaluate.

Paper references named by number but not opened ([6], [7], [10], [16], [19], [21], [34]-[40], [49]-[51]) carry no finding of the review and have no table entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-3 | Δμ 0.1-0.8 meV (50 K), 1-5 meV (130 K) | 0.15-0.76; 1.0-5.2 | π²(kT)²/(12 E_F), kT = 4.31 and 11.2 meV, E_F = 100 to 20 meV | yes |
| D-02, I-3 | observed 15 and 49 meV | 15, 49 | Fig. 4(e) abscissae at high resolution | yes |
| C-03, I-4 | 2.78 eV | 2.775 | −0.235 + 3.01 | yes |
| D-05, I-2 | −0.011 at 0.11 eV; −0.003 at 0.16 eV | same within ±0.001 | Fig. 4(d) inset at 400-600 dpi | yes |
| D-05 | inset left edge 0.1 eV | 0.09 eV | axis ticks | no, corrected |
| D-06 | χ² = 18, 4 dof; last bar ±16 | χ² = 19 (vertical bars), 12-13 (with Δμ bars of ±0.002); last bar ±11 | weighted straight-line fit, values 100, 71.7, 88.7, 84, 49.5, 23 | no, corrected |
| D-04 | 86, 83, 77, 55, 32 % | 86, 83, 77, 55, 32 % | Gaussian CDF below the edge at 0.240 − Δμ | yes |
| B-03 | −0.124, −0.17 eV | −0.124, −0.169 | −0.07 − 0.9 × 0.06 and 0.11 | yes |
| C-01 | 1.14 | 1.136 | (1.45 − 1.325)/0.11 | yes |
| A-01 | 4.63 eV | 4.625 | 2 × 3.01 − 1.395 | yes |
| B-02 | ratio 0.6 | 0.59 | 0.0077/0.013 | yes |

## 3. Quotations

All 33 claim texts were matched mechanically: 30 exact. A-01, B-01 and C-04 were not matched; by eye each differs only by a hyphenated line break. None is Critical or Major.

## 4. Consistency

Verdict, severity and confidence agreed between blocks, synthesis table and claims.json before the repairs; claims.json was rebuilt from the registry and blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 | Shared initial and final states imply coherent addition; "competition" means dominance below and above the minimum (p. 4) | partly | answered with evidence; Critical kept, since p. 2 defines competition by interaction and coherent coupling | — |
| C-03 | Low-energy agreement with the occupied band is the off-resonant signature; Bi2Se3 behaves so in a gap | partly | answered with evidence; Major kept | — |
| D-02 | Asymmetric density of states near the band edge; μ(T) in [48] (Note IV) | yes | none; Major kept | — |
| D-05 | The difference is negative at the node and the 20 K curve is below the 150 K curve there | partly | finding softened: Unsupported to Partially Supported, as a narrower statement holds; Major kept | Fig. 4(d): positive part and negative sign at the node stand; the correspondence of the lobe to the node does not |
| D-06 | Both fall together, and the node and peak vanish together | no | severity lowered, Major to Minor | p. 4 and Fig. 4(d): joint disappearance is shown without linearity, so no conclusion needs the straight line |
| D-07 | Note IV gives the mechanism; both branches agree (Fig. S7) | yes | none; Major kept | — |
| D-08 | The shift empties initial states in the resonant window only; off-resonant excitation continues from lower states | no | objection withdrawn: Partially Supported/Major to Supported | Supplementary Note IV and Fig. S1(b): the resonant term dominates where the edge acts |
| F-02 | Temperature does change a spectral feature | yes | none; Major kept | — |
| F-03 | The sentence is a hedged outlook naming neither competition nor coherence | no | Partially Supported/Major to Supported; blocked-by removed | Abstract wording; Fig. 3 inset and Fig. 4(d), p. 4: insight and potential follow from these alone |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Unsupported although the positive half of the claim is shown | Partially Supported; issue I-2 retitled and rewritten | group_D, synthesis | D-05 | yes |
| 2 | Major for a point no conclusion needs | Minor; moved to section 4 | group_D, synthesis | D-06 | severity |
| 3 | Objection answered by Note IV | Supported | group_D, synthesis | D-08 | yes |
| 4 | Finding attached F-01's failure to wording that does not rest on it | Supported; removed from I-1 | group_F, synthesis | F-03 | yes |
| 5 | χ² and last error bar misread; inset edge | corrected | group_D, extraction, synthesis | D-05, D-06 | no |
| 6 | 1PPE energy called inconsistent; 6.41 eV is used for Bi2Se3 only | reworded as an omission in the methods | group_E, methods, synthesis | E-03 | no |
| 7 | C-011 not apt | removed | methods, citations, synthesis | none | no |
| 8 | C-010 and C-012 unverified; C-010 also cited for a "stated reference" | opened and confirmed; wording narrowed | citations, methods, synthesis | none | no |
| 9 | Authors' replies missing | added | group_C, group_D, group_F, synthesis | C-03, D-05, D-06, D-08, F-01, F-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (C-011 appears only in the source table, the limits note and this log).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-001, C-002, C-003 and C-007 were read as abstracts only.
