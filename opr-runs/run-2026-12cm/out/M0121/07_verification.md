# Verification log

Done in a fresh context: yes
Web access: yes

Phase 7 was started by one fresh-context agent and completed by a second, which checked the first one's edits. In this phase the records were looked up again with `verify_citations.py` (5 match, 1 without identifier), and the source texts downloaded in Phase 4 (this run) were searched again; no source was re-downloaded. The quotations of C-001 and C-005 were matched on a single-column re-extraction of the same PDFs.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Patra et al., Phys. Rev. B 113, 144436 (2026) | none | could not open (searches logged in Phase 4) | none | keep, marked unverified; no Critical, Major or Contradicted finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). Records match by identifier; titles of C-002 to C-004 were compared by hand. All were read as arXiv versions. C-001 supports the no-sharp-peak statement (quotation interrupted by column layout in the text), the 2.2 K maximum, about 78 percent entropy, 71 percent magnetization and about 15 percent mixing. C-004 states no frustration ratio, so D-10 uses its theta and ordering temperature.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-06 static width | 56 mT | 56.4 mT | 48 / 851.6 T | yes |
| D-06 amplitudes | 3:1 "close to 2:1" | 0.75 vs 0.67; static fast fraction 0.44 | 3/4; 2/3; 2/3 x 0.66 | wording corrected |
| D-02 dipole field | 0.06 T | 0.059 T | 1e-7 x 9.27e-24 / (2.5e-10)^3 | yes |
| D-05 ratios | 17, 42, 60-95 below 1.5 K | 16.7, 41.9, 76 | 7/0.42; 18/0.43; 48/0.63 | yes after correction (44/0.70 = 63 at 1.5 K, 39/0.42 = 93 at 1.2 K, 50/0.85 = 59 at 0.7 K, 48/0.63 = 76 at 0.3 K) |
| D-10 f values | 8, 1.2, 5.3 | 8.3, 1.17, 5.3 | 125/15; 7.4/6.3; 15.9/3 | yes |
| A-05 share and distance | 37 percent, 4.12 A | 0.37, 4.12 A | 0.34/0.92; sqrt(3.359^2 + 2.387^2) | yes |
| A-03 composition | 0.92 and 1.10 Mn | 0.92, 1.10 | 0.58 + 2 x 0.17; (6.2^2/8)/4.375 | yes |
| C-02 d spacing | 7.44 A | 7.44 A | 1/d^2 = 4(1/3)/(3a^2) + 0.25/c^2 | yes |
| C-05 per-ion moments | 1.2, 4.2 muB | 1.23, 4.21 | 0.715/0.58; 0.715/0.17 | yes |

The Fig. 4 values and the Fig. 3(c) ticks and R factor were re-read from the images.

## 3. Quotations

All 37 claim texts were run through `build_claims.py --paper`: 25 exact, 8 matching as words only, 4 not found (C-01, C-03, D-08, D-10). Those four were checked by hand against the paper's text: they are split by figure text, page breaks, hyphenation or symbol spacing and are otherwise as quoted. In the eight word-only matches (A-01, B-01, B-02, B-03, B-05, B-07, D-05, E-06), numbers and symbols were compared by eye; no difference of substance was seen.

## 4. Consistency

No disagreement found before the changes below. `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-06 | Fast fraction is 3:1, not 2:1; 66 percent static volume cannot supply it all; no Kubo-Toyabe dip; the tail relaxes | partly | answered with evidence: width temperature unstated, a spread of widths removes the dip, no static fit; tail dynamics already granted | — |
| D-07 | 48 us^-1 is the largest in Table III | yes, I-1 (short list, mixed spins, possibly static width) | none | — |
| D-08 | The 0.8 T spectrum is shown and cannot be decoupled | yes: it is at 8 K | none | — |
| E-01 | The claim is hedged with "might" | yes: the oscillation part is granted | none; Blocked by D-06 added | — |
| E-02 | Plateaus are common in frustrated magnets and the slow tail shows dynamics | yes: a static width also saturates; cause not tested | none | — |
| C-03 | Model 4 has the best RF, symmetry analysis (Table II), Fig. S8 | yes: other RF values not shown, supplement unavailable | none | — |
| C-04 | RF is not the refined quantity, so model 5 may have a larger RF | yes, stated in I-2 | none | — |
| E-05 | With ref. [55] there are three samples showing a trend | no | answered: [55] unverified; added to E-05 and I-3 | — |
| E-06 | The claim says "suggests" | yes: narrower statement given | none; it still has to be narrowed | — |
| A-05 | Mixing and the interlayer path are stated; Mn1 is above percolation | partly | severity lowered Major to Minor; headline flag removed (see corrections 1 and 6) | Sec. IV, pp. 7-8 (the added Mn-O-Mn path "directly influences the magnetic interactions") and the abstract's mixing statement: the paper gives the caveat and no conclusion rests on two-dimensionality |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-05 rated Major although the paper states the caveat | Minor; issue I-4 removed, point moved to section 4 | group_A, 06_synthesis, claims.json | A-05 | no (severity only) |
| 2 | 3:1 amplitude ratio described as close to the static 2:1; counter-evidence not given | Reworded; replies and answers added | group_D, 06_synthesis | D-06 | no |
| 3 | Ratio said to be near 100 at the lowest temperatures | "about 60-95 below 1.5 K" | group_D, 06_synthesis | D-05 | no |
| 4 | Trend with ref. [55] not addressed | Added, marked unverified | group_E, 06_synthesis | E-05 | no |
| 5 | E-01 lacked Blocked by | D-06 added | group_E, claims.json | E-01 | no |
| 6 | A-05 Minor while flagged headline, which the rubric's headline rule forbids | Flag set to no: it is a background description of the system on which no result or conclusion rests; row removed from headline table | registry, group_A, 00_extraction, 06_synthesis, claims.json | A-05 | no |
| 7 | Table III said to list eleven compounds; it lists ten, BMTO included | "ten" (nine others) | 00_extraction, group_D, 06_synthesis, claims.json | D-07 | no |

Final sweep: no source was marked as an error, so none remains in use as one.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (ref. [55]): the 77 percent occupancy (A-04), its ordering temperature (E-05) and the exchange inputs of the Monte Carlo (E-03).
