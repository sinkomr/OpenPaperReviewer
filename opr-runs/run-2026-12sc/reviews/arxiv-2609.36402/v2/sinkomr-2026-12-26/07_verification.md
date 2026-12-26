# Verification log

Done in a fresh context: yes
Web access: yes (some hosts blocked by network policy, including the data repository)

## 1. Sources

No source was found in error and none that a finding rests on failed to open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Presland et al. 1991 | metadata | could not open | — | stays unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-015 (14 sources).

How they were checked: record lookup on all 15 entries (13 matched at first; C-001 and C-015 differed on year only, the arXiv posting year against the reference text; 15 match after the fix). Abstracts of C-003, C-004, C-005, C-007, C-012 and C-013 were re-read from OpenAlex. The downloaded preprints of C-001, C-002, C-006 and C-015 were searched for the statements used. Quotations of C-002, C-006, C-009, C-010, C-011 and C-015 matched the downloaded text mechanically; C-001 and C-008 were checked by eye (two-column layout and symbols).

## 2. Numbers

Figure values were re-read from 300 dpi renders.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, I-1 | Jc ratios 2.4 and 10.4 at 40 K | 2.42, 10.4 | 0.0765/0.0316; 0.0188/0.0018 (Fig. 3c) | yes |
| B-02, I-1 | 1.59 and 1.86 at 1.8 K | 1.59, 1.87 | 0.51/0.32; 0.265/0.142 (Fig. 3b) | yes |
| B-02, I-1 | thickness^-1/2 factor 1.39; spread 2.9 | 1.39; 2.92 | sqrt(45.884/23.597); 45.884/15.724 (Table S1) | yes |
| B-01 | Bean check, 0 % at 1.8 K: 3.2e5 A/cm2 | 3.2e5 | 20×0.80/4.97e-5 (Fig. S6c, Table S1) | yes |
| 05_methods | formula also reproduces 2.5 % | 4.2e5 | 20×0.192/9.14e-6 (Fig. S6e) | yes |
| B-01 | dimension errors "several to about 12 %" | about 10-15 % | quadrature with Jc ∝ w^-1.6 l^-1.4 δ^-1 | no, corrected |
| B-02 | resistivity spread "about a factor of two" | about 2.6 | 2.65/1.03 mΩ cm at 100 K (Fig. S1) | no, corrected |
| D-01, I-3 | S at 15 K, 1 T and 3 T | same | Fig. 4b,d | yes |
| D-02 | 1.8 K, 1 T and 10 K, 3 T orderings; 15 K, 6 T | same | Figs. 4b,d, S9 (0.049 against 0.044) | yes |
| D-04 | 89-fold; 2.1-fold | 89.4; 2.12 | 20^1.5; (1.8/0.0175)/(1.8/0.037) | yes |
| F-01, I-4 | data down to 0.75-0.85 Tc | 0.75-0.87 | lowest H∥c points over Tc2(0 T) (Fig. S3) | no, corrected |
| F-02, I-4 | 1.06 × 1.75 = 1.85 | 1.056 × 1.748 = 1.85 | (157.0/152.8)^2; 4.30/2.46 | yes |
| F-02 | 45 % change in lambda^-2 for 5 K | 44 %, 5.2 K | C-001 Table I | no, corrected |
| A-03 | p = 0.126 to 0.160; 0.122 and 0.142 at Tc,max = 90 K | same | p = 0.16 - sqrt((1-Tc/Tc,max)/82.6) | yes |
| E-01 | volumes 0.296 and 0.096 mm3 | 0.296, 0.096 | l×w×δ | yes |
| E-01 | Tirr at 6 T about 37 K (0 %) | 37 K | Fig. S10f | yes |
| B-03 | Jc factors 1.09-1.64 | 1.08-1.64 | Fig. 3b at 0.03 T, within reading error | yes |

## 3. Quotations

All 28 claim texts were matched mechanically against the paper's text: 28 exact. F-01's text was a sentence that only points to Figs. S1–S4 and asserts no value, so it was replaced by the Table I caption wording (see section 6). Short paper quotations in the Major blocks were compared by eye; one paraphrase in quotation marks (D-02 bullet in the synthesis) was unquoted.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks; the check reports 0 problems. The synthesis table was updated for D-04 and F-02.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | At 40 K Jc rises at every step in x while thickness does not fall in step, so thickness cannot be the cause | no | answered with evidence; Major kept, since the size of the effect rests on one film per composition and thickness is not discussed | — |
| B-05 | More planar defects is the same family of pins, so the dominant mechanism is unchanged | partly (B-05, I-2) | none; similar exponents do not show which defects dominate | — |
| B-06 | Dislocations along c, or another dislocation geometry, would give this exponent with H∥c | partly | answered: such dislocations are not reported; block now says the reading is not excluded. Major kept, since the Conclusions rely on the imaged in-plane defects | — |
| B-07 | The claim says only "consistent with" | yes (B-07, I-2) | none; consistency is not shown for faults lying across the field, and the Conclusions lean on it | — |
| D-01 | The statement is about 10 % Ca, and the text itself says 2.5 % is fastest | yes (I-3) | none; abstract and Conclusions state it for Ca substitution generally | — |
| D-04 | The explanation is a side hypothesis that no conclusion uses | no | severity lowered, Major to Minor | Abstract reports the "unusual decrease" without the explanation; Conclusions (pp. 9-10) omit it, so all conclusions stand |
| F-01 | WHH extrapolation is common, and the values are labelled extrapolated (Fig. S4b caption) and approximate (p. 5) | no | answered; Major kept because the S-Gi correlation in the abstract depends on the values without that caveat | — |
| F-02 | The Jd rise follows from the measured slope near Tc, and the conclusions call Jd estimated | no | severity lowered, Major to Minor | Conclusions (p. 9): "alongside the estimated depairing current density Jd", quoting only measured Jc; the direction of the rise is robust, so the conclusion stands with an uncertainty added |
| F-03 | Only the sign of the correlation is claimed | yes (F-03, I-4) | none; S-Gi ordering depends on gamma at one temperature, extrapolated Hc2 and one apparently extrapolated point | — |
| F-04 | The 10 % film beats the undoped one in Jc and creep | yes (F-04) | none; follows B-02 and D-01 | — |

No Critical finding. No verdict was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 rated Major although no conclusion uses the explanation | Minor; main problem I-5 moved to section 4 | group_D, synthesis, claims.json | D-04 | no (severity only) |
| 2 | F-02 rated Major although the conclusions stand with an uncertainty added | Minor | group_F, synthesis, claims.json | F-02 | no (severity only) |
| 3 | F-01 claim text asserted no value | replaced with the Table I caption wording | registry, group_F, claims.json | F-01 | no |
| 4 | Díaz result described as for "a field in the plane" of a boundary, which reads as unlike H∥c | field rotated in the boundary plane, maximum with H close to c, along the line pins | group_B, synthesis, ref_57 | B-06, B-07 | no |
| 5 | Lowest temperature of Hc2 data | 0.75-0.87 Tc | group_F, synthesis | F-01 | no |
| 6 | Dimension-error range and resistivity spread | 10-15 %; factor of about 2.6 | group_B | B-01, B-02 | no |
| 7 | 45 % pressure figure; direction of a lambda change not stated | 44 %; a steeper fall would enlarge the Jd rise | group_F | F-02 | no |
| 8 | Omitted that Mali et al. suggest effects besides carriers in the Tc rise | added | group_A, citations.json | A-01, A-03 | no |
| 9 | Defence of B-02 (40 K trend) not addressed | added | group_B, synthesis | B-02 | no |
| 10 | C-001 identified by arXiv id although cited as the journal paper; C-015 reference lacked year and identifier | DOI and arXiv year added | citations.json, synthesis | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked).

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-014 (Presland et al.), only the attribution of the Tc(p) parabola in A-03; the A-03 verdict rests on the paper's own Table I. References of the paper that the review names but did not open ([34], [60], [69], [84]) carry no verdict.
