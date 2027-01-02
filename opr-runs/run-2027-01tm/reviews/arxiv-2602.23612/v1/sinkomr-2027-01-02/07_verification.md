# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error and none that a verdict rests on failed to open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Li et al., Adv. Mater. 22, 4002 (2010) | metadata | could not open | none | keep as unverified; C-02 and C-04 rest on C-005 |
| C-007 | Ruggiero et al., Phys. Rev. Lett. 45, 1299 (1980) | metadata | could not open | none | keep as unverified; E-03 rests on the paper and a calculation |

Valid: C-001, C-002, C-003, C-004, C-005, C-008, C-009 (7 sources). C-001 to C-005 and C-008 were checked against the copies read in this run: each recorded quotation was matched mechanically, and the statements attached to it (film thicknesses, Tc values, Dirac-point energy, U values, xi and Tc trends, 2 QL onset, photon-exposure shift, NbN result) were searched for in the text. C-009 (ref. 32, abstract) was added in this phase. The publisher page and supplementary material were not retried.

Record lookup (verify_citations.py): first run 7 matches, C-008 flagged on year only because the reference text gave none (year added); final run, with C-009, 9 matches. C-006's record title carries subscript markup; compared by hand, it agrees.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-03, I-6 tilt fit | 5.5 to 6°, rms 0.2 to 0.25 T | 5.45° and 5.85°; rms 0.21 and 0.25 T | Tinkham formula, d = 4 nm, linear perpendicular Hc2, one angle | yes |
| E-03 single square root | rms 0.5 to 0.6 T | 0.53 and 0.64 T | least squares, H = k sqrt(1 - t) | yes, to rounding |
| E-03 thickness from Eq. 2 | about 9 nm | 9.3 and 9.0 nm | sqrt3 Phi0/(pi xi Hc2) | yes |
| E-03 orbital field at 4 nm | 18 to 20 T | 18.2 and 19.8 T | Eq. 2, d = 4 nm | yes |
| E-04 Pauli values | 7.9 and 9.0 T | 7.92 and 9.00 T | 1.86 × 4.26, 1.86 × 4.84 | yes |
| E-06 slopes | 0.314 to 0.324 T/K | 0.315, 0.322, 0.324, 0.319 | Hc2(0)/Tc | yes |
| E-06 xi from Tc alone | 15.7, 15.6, 14.7, 14.9 nm | same | 15.7 × sqrt(4.26/Tc) | yes |
| C-06 correlation | r about 0.44 | 0.438 | Pearson, three points | yes |
| B-08 thickness average | 0.03 K | 0.034 K | 0.6 × 4/70 | yes |
| B-16 Tc loss | 1.1 to 1.9 K, 20 to 35 % | 1.10 to 1.89 K, 21 to 35 % | 5.36 − 4.26 and 5.36 − 3.47 | yes |
| D-06 mismatch | 12 % | 12 to 14 % (depends on reference length) | 15.0 against 13.1 Å | yes |

Figure values checked again by eye on Figs. 2, 4f and 5 (Dirac points, DOS levels, curve order): consistent with the review.

## 3. Quotations

All 47 claim texts were matched against the paper's text by build_claims.py: 44 exact, 3 as words only, 0 not found (final run). The three (B-05, D-02, D-06) are split by page breaks. Before correction D-05 was a fourth: it lacked a space before "bilayer", now restored.

## 4. Consistency

claims.json was rebuilt from the registry and the verdict blocks, and the synthesis table was updated to match. No other difference in verdict, severity or confidence was found by the checks run.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | Each figure uses one TiN batch, and "as-grown TiN films" were annealed (p. 15) | yes: the anneal of the bare reference is not stated, and there are no replicates | none | — |
| B-04 | The rise recurs in two batches on two substrates | yes, in the block | none | — |
| B-06 | The damaged interface lowers Tc | yes: it changes more than the bilayer | none | — |
| B-14 | Every sample without the bilayer shows no gain | yes, I-2 | none | — |
| B-15 | The sign is opposite to normal-metal proximity | yes: ordinary materials changes are not excluded | none | — |
| C-06 | Both quantities peak at 12 nm | yes, I-3 | none | — |
| C-07 | The InP control shifts less (about 60 meV) and has no downturn (p. 9) | yes in part: that shows a substrate dependence, not charge transfer; the control is unavailable | none | — |
| D-05 | Fig. 4 and p. 13-14 show the bilayer as the bridge | yes: no model without it is compared | none | — |
| E-03 | A free-exponent fit gives 0.78, between 1 and 0.5 (Fig. S17b) | yes: a tilted film also gives an intermediate shape | none | — |
| E-04 | Extrapolated fields agree with 1.86 Tc | yes, in the block | none | — |
| E-06 | Normal-metal proximity would raise xi | yes: xi follows from the higher Tc | none | — |
| F-01 | The 4 nm films survive air exposure before MBE | no | answered with evidence; severity kept (headline claim standing in a narrower form) | — |
| F-04 | The wording is hedged: "plausible", "likely contributor" | yes | none | — |
| F-05 | Overlayers change Tc in several batches | yes | none | — |
| B-16 | "No degradation" refers to the sharpness of the transition | no | severity lowered, Major to Minor | p. 14 conclusions ("maintains sharp superconducting transitions") and p. 4: the conclusion drawn is about sharpness, which holds |
| B-08 | The explanation is hedged, and the paper notes thick-film shunting | no | severity lowered, Major to Minor | p. 4 (shunting); p. 13 ties the effect to ultrathin TiN, which stands |
| B-10 | "Could" is hedged; the conclusions do not claim topology is needed | partly | severity lowered, Major to Minor | p. 7 wording; p. 14 conclusions name the interface and bilayer only |
| B-13 | Strain is excluded by HRXRD, RSM and STEM | partly (I-3 as drafted) | severity lowered, Major to Minor | p. 13: the strain conclusion has direct measurements apart from the controls (in supplementary figures not seen) |
| D-03 | The DOS is a supporting detail of the model | no | severity lowered, Major to Minor | abstract and p. 14: conclusions rest on the transfer pathway and bilayer, not on the size of N(E_F) |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Five severities rated above the rubric's Major test | Lowered to Minor, with a defence note in each block | 03_scrutiny/group_B.md, group_D.md, 06_synthesis.md, claims.json | B-08, B-10, B-13, B-16, D-03 | no |
| 2 | Synthesis listed those findings as Major | Old I-3 and I-4 moved to section 4; B-08, B-10, D-03 removed from Major findings; findings renumbered | 06_synthesis.md | same | no |
| 3 | F-01 left ref. 32, which may bear on thin films, unread, and did not answer the air-exposure reply | Abstract read and added as C-009; reply answered | 03_scrutiny/group_F.md, citations.json, 06_synthesis.md | F-01 | no |
| 4 | Claim text of D-05 lacked a space | Restored | 02_claims_registry.md, 03_scrutiny/group_D.md | D-05 | no |
| 5 | E-03 described ref. 48's content without saying it came from the paper | Attributed to the paper (p. 12) | 03_scrutiny/group_E.md | E-03 | no |
| 6 | C-008 reference lacked a year; "Refs 12" wording | Fixed | citations.json, 06_synthesis.md | — | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (published ref. 45), on which no verdict rests; the review says its text was not read, and C-02 and C-04 are judged on the related preprint C-005 at Medium confidence. C-007 (ref. 48), on which no verdict rests; what it reports is given only as the paper describes it.
