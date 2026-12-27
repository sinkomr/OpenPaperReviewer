# Verification log

Done in a fresh context: yes
Web access: yes (copies of sources fetched earlier in this run were read; records were looked up again)

## 1. Sources

No source had a citation error. Sources not opened beyond the record:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Das et al. 2023 (ref 15) | metadata | could not open | none | no verdict rests on it |
| C-007 | Booth et al. 2009 (ref 40) | metadata | could not open | none | D-04 stays Cannot Evaluate |
| C-011 | Cedervall et al. 2021 (ref 13) | metadata | could not open | none | E-02 now rests on C-004 |
| C-012 | Rodríguez-Martínez and Attfield 1999 (ref 23) | metadata | could not open | none | E-03 changed to Cannot Evaluate |
| C-013 | Maignan et al. 1999 (ref 24) | metadata | could not open | none | as C-012 |
| C-014 | Kimura et al. 2003 (ref 41) | metadata | could not open | none | D-04 stays Cannot Evaluate |

Valid: C-001, C-002, C-003, C-004, C-005, C-008, C-009, C-010 (8 sources; C-010 from the abstract in its Crossref record).

Record lookup: 13 of 14 matched; C-013 failed with HTTP 429 and was compared with the Crossref record fetched earlier in this run (title and first author agree).

Three statements were narrowed to what C-008 says (B-04, C-03 literature lines); this is a wording change, not a citation error.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03 expected moments | 8.52, 6.41, 6.90 µB | 8.52, 6.41, 6.90 | sqrt(7.94²+3.1²), sqrt(5.61²+3.1²), sqrt(6.16²+3.1²) | yes |
| C-03 differences and implied B moment | +0.38, −0.21, −0.70; 4.0, 2.6, 0.7 µB | same | 8.9−8.52, 6.2−6.41, 6.2−6.90; sqrt(µeff²−µA²) | yes |
| D-02 six-point fit | r = 0.75, Sm 11 K above | 0.75, +10.9 K | least squares on the Fig. 5 points | yes |
| D-01 four-point fit | r = 0.96 | 0.96 | least squares on Table 3 | yes |
| D-05 offsets from Gd–La line | 6-7 K; La/Nd about 7 K; Sm 11 K | −5.9, −6.1, −8.1, +10.8 K | TN − [89 + 26(r−1.21)/0.15] | La/Nd is 8 K; corrected |
| B-05 4f count of A5 | 4.8 | 4.8 | (0+5+7+3+9)/5 | yes |
| B-08 moments at 50 kOe | 0.16, 2.5, 3.1, 5.3 µB | 0.16, 2.46, 3.12, 5.34 | M × molar mass / 5585; masses 242.9, 252.1, 254.6, 261.2 | yes |
| A-05 Cu shortfall | 15-30 %, 4.6 deviations | 16-29 %, 4.6 | (0.143−0.12)/0.143, (0.143−0.101)/0.143, 0.042/0.009 | yes |

A-06 was checked against Table 2 (Cr 0.18(3), Mn 0.17(4)). The La1/2Gd1/2 step near 100 K (B-02) was rechecked on Fig. 3b.

## 3. Quotations

All 36 claim texts were matched mechanically: 27 exact, 3 as words only, 6 not found. The nine inexact ones (A-09, B-05, B-08, C-03, D-03, E-02, E-03, E-04, E-05) were checked by hand against the reading-order text; they differ only by line breaks, column breaks or citation markers. Source quotations in the citations table were matched against the source copies.

## 4. Consistency

`claims.json` was built from the registry and blocks after the corrections. The synthesis table was updated to match; no other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-08 (Major) | Table 2 gives 10-spot means and spreads for all four, and the text says the results "suggest" homogeneity | no | verdict lowered to Supported; severity Major to none | §2.3 and Table 2 (spot analyses of all four), §3.1 and Conclusions (hedged wording): small spot-to-spot spreads support micrometre-scale uniformity; missing maps are a note |
| C-01 (Major) | The Sm analogue orders long range by ac susceptibility (ref 26) | partly | answered with evidence: analogue is a different A cation and antiferromagnetic; the LaM7O3 composition showed glassy dynamics (C-004) | — |
| C-02 (Major) | Irreversibility and unsaturated M(H) show a net moment, as in ferrimagnets | yes | none | — |
| B-02 (Major) | All four show clear steps in the stated window (Fig. 3) | yes: the window stands; the criterion and nature of the transition do not | none | — |
| C-03 (Major) | Agreement is rough; Gd and La1/2Gd1/2 are close, and no conclusion uses it | no | severity lowered to Minor | Conclusions and Abstract (p. 1, pp. 5-6) rest on Fig. 3 and Table 3 temperatures, not on the moment sum, so every conclusion stands with a correction |
| D-02 (Major) | The paper states that SmM7O3 lies above a larger-radius compound and explains it by σ² | no | severity lowered to Minor | Discussion, last paragraph (p. 5): TN of La1/2Nd1/2 "is lower than SmM7O3 which has a smaller rA"; the Conclusions cite radius and σ² together, not radius alone |
| D-05 (Major) | σ² = 0 compounds are monotonic in radius and every mixed compound lies below them | partly | answered: added to I-2; the comparison crosses studies, 4f content changes, offsets do not scale | — |
| E-07 (Major) | Mixing gives intermediate TN and moments, which is tailoring | yes | none (headline claim holding only in narrower form is Major) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review missed that ref 20 (C-004) studied the LaM7O3 composition and saw memory dips | Added to the literature checks, issue I-1, ref_20 and methods | 03 groups B and C, 04 ref_20, 05, 06 | B-03, B-06, C-01, C-02 | no |
| 2 | E-02 was Cannot Evaluate although an opened source shows the statement is wrong | Contradicted, Minor, High | 03 group E, 04 ref_13 and ref_20, 06 | E-02 | yes |
| 3 | E-03 was Partially Supported on unopened sources | Cannot Evaluate | 03 group E, 04 ref_23, 06 | E-03 | yes |
| 4 | A-08 defence pass | Supported | 03 group A, 05, 06 | A-08 | yes |
| 5 | C-03 and D-02 rated Major | Minor; moved to section 4 | 03 groups C and D, 06 | C-03, D-02 | severity only |
| 6 | D-05 analysis left out the authors' best reading; one offset misstated | Rewritten; 8 K | 03 group D, 06 | D-05 | no |
| 7 | Attributions to C-008 slightly broader than the source | Narrowed | 03 groups B and C | B-04, C-03 | no |

Final sweep: no source was marked as an error, so none remains in use; no reference to the removed issue numbers remains.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (the paper's σ²-versus-radius argument, unchecked); C-007 and C-014 (D-04, Cannot Evaluate); C-011 (La1/2Nd1/2 data used in Fig. 5); C-012 and C-013 (E-03, Cannot Evaluate; the σ² background to D-05, whose verdict rests on the paper's own data).
