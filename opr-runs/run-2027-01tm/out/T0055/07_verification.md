# Verification log

Done in a fresh context: yes
Web access: yes

Sources were re-checked against the arXiv copies saved in the work folder; record lookup run on the citations table (10 of 10 entries with identifiers match).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Dolan 1998 | full_text | error | unsupported | statement corrected: the semicircle needs an assumption beyond the scaling-flow symmetry; B-09, synthesis I-1 reworded |
| C-011 to C-021 | Refs. 12, 13, 39-47 of the paper | none | could not open (not attempted) | none | entered as unverified; only background (E-04) and the GaAs side of D-08 touch them |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-010 (9 sources). All recorded quotations were found in the saved texts. Fig. 17 of C-007 and Fig. 2c of C-008 were looked at again. References named only in the Phase 1 triage table were not relied on and have no entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 | 11% above | 11% | 1.39/1.25 = 1.112 (Fig. 1f re-read) | yes |
| B-01 | 20% above | 20% | 1.32/1.10 = 1.20 | yes |
| C-01 | ρxy = 2.62 h/e², 12% above | 2.62, 12% | 0.21/(0.21² + 0.19²); 2.62/2.333 | yes |
| C-03 | ρxy 2.9 h/e², +24% | +24% | 2.9/2.333 = 1.243 | yes |
| C-03 | curves stop where ρxx is a few h/e² | ρxx above 12 h/e² | Fig. 3d re-read: coldest ρxx leaves the axis near D = 0.9028, the ρxy curve ends near 0.9025; ρxx about 8 at the 2.9 peak | no, corrected |
| C-07 | 2.67, 5.16, 3.9 kΩ; ratios 1.9, 1.5 | same | 2.94/1.10; 0.20 × 25.81; 5.16/1.32 | yes |
| D-06 | 2/5: 161-441 µeV | 164-359 (ED Fig. 6); 161-441 (Fig. 4c) | refits of digitized points | partly, restated |
| D-06, D-07 | 2/3: 171-217 µeV | 181-395 µeV | the earlier digitization of ED Fig. 6 put the last markers of the 2/5 and 2/3 panels in the wrong temperature bin; with a corrected offset the refit returns 269 and 217 µeV against 272 and 217 quoted | no, corrected |
| D-06 | activation term allows about one decade | Rxx rises about fourfold from 0.25 to 0.55 K; the exponential factor itself changes about thirtyfold | 5.65/1.36; exp(1.58/0.25 − 1.58/0.55) | no, reworded |
| D-09 | pentalayer about 6-8 | 7.9 to 6.1, 6.35 at 0.09 V/Å | Fig. 17 | yes |
| A-08 | offset 0.078 × 10¹² cm⁻² | 0.078 | 0.4307 − 0.4 × 0.882 | yes |

## 3. Quotations

All 42 claim texts were matched against the plain text of the paper: 29 exact, 11 as words only, 2 not found. The 13 not exact (A-04, A-05, A-08, B-05, C-01, C-03, C-05, D-04, D-05, D-07, D-08, E-02, E-04) were compared by hand; the differences come from symbols, reference numbers, a line-break hyphen, a formula and the marked ellipsis in C-03. None is misquoted. D-06 joins a sentence of the abstract to one on p. 9 with a marked ellipsis and gives both locations.

## 4. Consistency

`build_claims.py` rebuilt `claims.json` from the registry and blocks; the synthesis table was updated for C-01, C-03, D-04, D-06, D-08 and D-09.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-06 | The per-filling factor is disclosed and stays within 30% of the simulated 1.32 | yes: the disclosure is quoted; the values are missing and the conclusions do not carry the caveat | none | — |
| B-01 | Shape agreement over many points and temperatures is still a test | yes, in the strongest reading | none | — |
| B-09 | "Agrees with" claims only compatibility | partly: compatibility is granted for some fillings; 2/5 departs and ν ≥ 1/2 is only qualitative | none (headline claim that holds in a narrower form) | — |
| B-10 | Semicircles are the accepted signature of two-phase transport in quantum Hall work | yes, Topic 1 and C-009 as corrected | none | — |
| C-01 | 4/9 follows closely and 3/7 is within 10% | yes | confidence High to Medium | — |
| C-03 | "Almost quantized" is hedged, warm curves stay at 2.33 to ρxx ≈ 12 h/e², and the coldest curve comes back towards it | not fully: the warm-curve support was understated | evidence added, factual error fixed, confidence High to Medium; Major kept because base-temperature quantization and uncertainties are what C-04 needs | — |
| C-04 | The wording is "suggest" and the analogy is to an accepted Hall-insulator phenomenology | yes; the abstract and conclusion state it more firmly than p. 6 | none | — |
| D-04 | The states are chosen by the neighbouring-peak criterion; the R² sentence is a side argument | yes, but rated too high | severity lowered, Major to Minor | Methods p. 18 ("these are the only fractions for which the neighboring peaks in resistances do not change significantly"), main text p. 8 and Fig. 4 caption: the three states and their gaps stay as chosen after the sentence is corrected |
| D-06 | These are estimates ("~0.25 meV") and the Mott form gives similar values | yes: the other backgrounds move the values far more than Mott does | numbers corrected, confidence High to Medium | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 rated Major although another stated criterion supports the same choice | severity Minor; moved from main problems to minor points; old I-4 is now I-3 | group_D.md, 06_synthesis.md | D-04 | no (severity only) |
| 2 | Refit ranges for 2/5 and 2/3 came from wrongly binned points | re-fitted and restated; factor range in Methods now 0.6-1.8 | group_D.md, 05_methods.md, 06_synthesis.md | D-06, D-07 | no |
| 3 | "About one decade" of change | replaced by the measured fourfold rise | group_D.md | D-06 | no |
| 4 | Fig. 3d: ρxy said to stop where ρxx is a few h/e², and quantization "not followed" deep in the insulator | corrected; warm-curve quantization added | group_C.md, 05_methods.md, 06_synthesis.md | C-01, C-03 | no (confidence Medium) |
| 5 | Dolan cited as if semicircles followed from symmetry alone | extra assumption stated; C-009 marked corrected | group_B.md, 06_synthesis.md, citations.json | B-09, B-10 | no |
| 6 | D-08 rated Medium although the GaAs side is recollection | confidence Low, said in the synthesis | group_D.md, 06_synthesis.md | D-08 | no |
| 7 | D-09 rated High; a value above 8 at fields below the computed range is not excluded | confidence Medium | group_D.md, 06_synthesis.md | D-09 | no |
| 8 | Refs. 12, 13 and 39-47 had no entries | added as unverified | citations.json, 06_synthesis.md | E-04, D-08 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its uncorrected sense. The Phase 1 sentence on Dolan was reworded to match.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: refs. 12 and 13 (the twisted MoTe2 half of E-04); refs. 39-47 (GaAs gap sizes in D-08, which also rests on the reviewer's recollection). No Major finding or Contradicted verdict rests on them. Published versions of the confirmed sources were not opened; the accepted manuscript of ref. 16 was blocked by network settings.
