# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Waqar et al. 2018 (Ref. 30) | metadata | could not open | none | entry added; A-03 wording marks it unverified |
| C-016 | Rafiq et al. 2017 (Ref. 33) | metadata | could not open | none | entry added; A-03 wording marks it unverified |

Valid: C-001 to C-013, C-015 (14 sources). Quotations of C-001 to C-005 were matched in the downloaded full texts, those of C-006 to C-013 and C-015 in the OpenAlex abstracts. The record lookup reported matches for C-001 to C-013 and for the three added entries (see below for wording changes).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04 | Kerr -0.33 (11 ps), -0.23 (2 ps) at 35 mJ/cm2 | -0.33, -0.235 | read from dashed fits, p. 8 at 600 dpi | yes |
| D-04 | Mz/M0 0.82, 0.88 = square roots | 0.818, 0.877 | sqrt(0.67), sqrt(0.77) | yes |
| D-04, D-05 | Pz/P0 late at most 1.02 | 1.019 | sqrt(1.039) | yes |
| D-06 | 0.72 and 9.3 meV | dE_k = 1.44 meV; 9.33 meV | a²dE_k/2 | yes |
| D-06 | Ref. 37 well about 8 meV | 8.2-8.5 meV | F²/4G from Supplementary Table 2 (6.6 at -1%, 16.2 at -1.5%), interpolated to -1.1% | yes |
| D-07 | kT 25.9 meV | 25.85 | 8.617e-2 meV/K x 300 K | yes |
| B-08 | horizontal-channel expression | as stated | d-matrix times stated field at 45°, projected on p | yes |
| C-05 | ΔT about 4100 K x A | 4108 | 380 J/m2 / (3.7e6 x 25e-9) | yes |
| A-06 | 21% increase | 21% | 0.51/0.42 | yes |
| B-01 | 15.2 THz; about 68 mJ/cm2 | 15.18; 68 | c/1.42 - c/1.53 um; 1.064 x 0.4 ps x eps0 c E²/2 | yes |
| B-14 | about 6 km/s | 6.25 | 25 nm / 4 ps | yes |

## 3. Quotations

All 45 claim texts were matched by build_claims.py against the text of the paper: 42 exact, 3 as words only (A-03, B-13, B-14; reference numbers or symbols, none Critical), 0 not found. B-08 quoted a correct sentence about the tensor while judging the fit formula; its claim text now quotes the sentence that introduces the fit expressions.

## 4. Consistency

Before correction, verdict, severity and confidence agreed between blocks, synthesis table and claims.json as far as build_claims.py checks them. claims.json was rebuilt after the edits.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 | Canting is induced by Q (p. 9), so M⊥·Q has a non-zero average | no; the block said no mechanism was given | answered with evidence; block and synthesis corrected; verdict and severity kept | — |
| D-04 | Fig. 5b is ellipticity corrected (Methods eqs. 12-17, supplement) | partly | severity lowered Critical to Major; confidence High to Medium | Fig. 5a (p. 8) with Methods eq. 8 (p. 18): the Kerr fall and SHG rise with fluence are shown directly, so the model can be refitted; D-03 and D-07 fail on their own grounds |
| D-07 | The text calls this a simple interpretation; lifetime above 1 ns in supplement | yes | none; no order is measured and the Conclusions assert it | — |
| A-06 | Strain stabilizes static nanoregions that are dynamic in the bulk (p. 4) | yes (narrower statement given) | none | — |
| B-06 | Shown in the supplement | yes | none | — |
| B-08 | Typesetting error only | yes | none; the A2u ratio still needs confirmation | — |
| B-09 | SHG symmetry and frequency dependence support the soft mode | yes | none | — |
| C-04 | Loops are field-odd and hysteretic; delays are picoseconds, not sub-picosecond | partly | answered: C-006 wording corrected to sub-picosecond; kept | — |
| C-05 | Estimates are in the supplement; unstrained film is flat | yes | none | — |
| C-06 | Only "possible" coupling is claimed | no | answered with the Fig. 5 caption ("corroborating"); kept | — |
| D-05 | Model is said not to describe individual trajectories | yes | none | — |
| D-06 | Derivation is in the supplement | yes | none | — |
| E-01, E-02 | Two probes agree, with controls | yes | none | — |
| E-03 | Unstrained film and 21 THz controls | yes | none | — |
| E-04 | Theory is in the supplement | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-03 said the paper gives no mechanism for an oscillating M⊥; p. 9 gives one in words | Reply acknowledged and answered | group_D.md, 06_synthesis.md | D-03 | no |
| 2 | D-04 rated Critical | Major, Medium confidence; issue moved to Major and issues renumbered | group_D.md, 06_synthesis.md, claims.json | D-04 | no |
| 3 | B-08 claim text was not the statement judged | Quote replaced | 02_claims_registry.md, group_B.md, claims.json | B-08 | no |
| 4 | C-006 described as requiring ellipticity generally, or "particularly" at sub-picosecond times | Limited to what its abstract says | group_C.md, 06_synthesis.md | C-04 | no |
| 5 | Refs. 30, 32, 33 characterised without citation entries | Entries C-014 to C-016 added; verification set to partial | group_A.md, citations.json, 06_synthesis.md, run.json | A-03 | no |
| 6 | A-06 attributed a statement to Refs. 26-28 without saying they were not all opened | Attributed to the paper's p. 2 | group_A.md | A-06 | no |
| 7 | C-06 did not note the paper's hedge | Reply added | group_C.md | C-06 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 and C-016 (Refs. 30 and 33). A-03 (Partially Supported, Minor) partly rests on their titles. No Critical or Major finding depends on them.
