# Verification log

Done in a fresh context: yes (a separate agent with the phase files, not the reasoning that produced them)
Web access: yes (some hosts blocked by the network policy)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Jeong et al. (2016) | abstract | could not open (quoted value not seen) | none | kept, marked unverified; no finding rests on it |
| C-012 | Stoner and Maris (1993) | abstract | could not open (quoted value not seen) | none | kept, marked unverified; no finding rests on it |
| C-014 | Xue et al. (2024) | abstract | error | misattributed | first author corrected from "Li" to "Xue" |

Valid: C-001 to C-010, C-013, C-015 (12 sources). The record lookup matched 14 of 15 records; C-014 was the mismatch. Quotations of C-001, C-003, C-005, C-006 and C-009 were matched mechanically in the saved full texts; C-002 and C-014 were checked against the OpenAlex abstracts in this phase; the other abstract-only quotations are as recorded in Phase 4 and were not reopened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04, Raman scaling from MoS2 | WS2 1.2, WSe2 8.9, MoSe2 8.0 | 1.2, 9.0, 8.5 | 3.7 x (omega_T/omega_P) / (0.022/6.8) | no for MoSe2; corrected |
| B-04, reported over scaled | 1.7 | 1.7 (WSe2), 1.6 (MoSe2) | 15.2/9.0; 13.5/8.5 | partly; corrected, and the WSe2 omega_P error bar (about 1/3) makes the difference not significant |
| B-04, spot radius that reconciles | about 4 um | about 3.5 um | sheet-on-half-space model, radius 0.3 to 3.5 um, in-plane k 0 to 60 | roughly; corrected |
| B-09 mismatches | 0.6-1.4, 1.2-2.0, 1.4-2.2 | same | 7.3 and 8.1 minus 6.7, 6.1, 9.5 | yes; caveat added that 7.3-8.1 are 20-800 C means |
| C-03 contact and interface drops | 6.2 K, 8.8 K | 6.2, 8.7 K | 16.9 uW / (pi x 366 nm^2) / G | yes |
| D-02 sensitivities | +13, -17, -24 deg | 13.4, -17.3, -24.0 | rerun of the reviewer's script at 10 MHz | yes |
| D-05 Fig. 5 readings | 15.0, 12.9, 11.9, 10.25 | 14.95, 12.9, 11.9, 10.25 | log-axis pixels on the figure | yes |
| D-05 inversion ranges | WS2 12-15 to 7-10; selenides 9-15 to 2-5 | 12-15 to 7-10; 11-15 to 2-5 | rerun of inv.py | no for the selenides (9 should be 11); corrected |
| D-03 ratio | 40 to 3000 | 25 to 3300 | 2e-8/8e-10; 1e-6/3e-10 | no; corrected |
| E-01 ratio | 11.5 | 11.5 | 12.7/1.1 | yes |
| 05 methods, sulphide discrepancy | about 10 times | WS2 about 10; MoS2 3 to 4 | 14.5/3.7, 14.5/4.6 | no for MoS2; corrected |

## 3. Quotations

All 47 claim texts were matched mechanically: 45 exact, B-03 as words only, A-04 not found. A-04 differs only by a line-break hyphen ("sample-related") and is verbatim; B-03 is a non-Major claim and its text has no numbers.

## 4. Consistency

No differences between blocks, synthesis table and `claims.json` were found before the edits. After the edits `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | The paper states the added Au/TMD boundary | partly | answered; kept Major (headline, abstract and Fig. 5 caption unqualified); confidence High to Medium | — |
| B-04 | Absorbed power and spot size are measured; details in S7 | partly | answered; scaling argument weakened to what it shows | — |
| B-09 | Hedged explanation; no conclusion rests on it | no | severity lowered Major to Minor | Sec. 3.1, p. 14 ("could stem"); Sec. 4, p. 18 does not use it, and every reported value stands without it |
| C-01 | The monolayers lie near two calibration points | partly | answered: several points lie below the lowest standard (Fig. 3b) | — |
| C-03 | Large errors are stated | yes | none | — |
| C-04 | "Small" is relative to Raman and to the large errors | yes | none | — |
| D-02 | All fixed inputs are in Table S14 | no | answered: listing is not propagation; the remark on fit ranges corrected | — |
| D-05 | Repeated measurements; ranking to be read with caution | partly | answered; limits of the reviewer's model test stated | — |
| E-01 | The paper says the contact can modify transport | no | answered; third explanation added; confidence High to Medium | — |
| E-03 | Mode, focus, FWHM and TEM checks are reported | no | answered; "no experiment" wording corrected; confidence High to Medium | — |
| E-04 | The side-by-side record and pitfalls are useful | yes | none | — |
| F-02 | The text reports the density-of-states overlap, citing S20 | no | verdict Unsupported to Cannot Evaluate; severity Major to Minor | Sec. 3.5, pp. 17-18 reports the overlap result; the evidence is in S20, not supplied; Sec. 4 does not use the simulations |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Raman cross-check: wrong MoSe2 value, overstated discrepancy and required spot radius | Recomputed; stated as within errors | group_B, synthesis | B-04 | no |
| 2 | F-02 said no overlap information is in the main text | Corrected; rejudged | group_F, synthesis | F-02 | yes |
| 3 | F-03 judged Contradicted on a difference within error bars | Holds in a narrower form | group_F, synthesis | F-03 | yes, to Partially Supported |
| 4 | B-09 severity above what the conclusions rest on; temperature range of sapphire values not stated | Lowered; caveat added | group_B, synthesis | B-09 | severity only |
| 5 | E-03 and synthesis said no cause was tested | Reported checks acknowledged | group_E, synthesis | E-03 | no |
| 6 | Summary and I-1 omitted the paper's own explanation (Au modifies the contact) and the internal-resistance alternative | Added | synthesis, group_E | E-01 | no |
| 7 | C-01 did not say that monolayer points are extrapolated | Added | group_C, synthesis, methods | C-01 | no |
| 8 | D-03 ratio and methods-topic ratio arithmetic | Corrected | group_D, synthesis, methods | D-03, A-05 | no |
| 9 | C-014 first author | Xue | citations.json, synthesis | B-09 | no |
| 10 | D-02 and D-05 lacked the authors' reply; model-test weakness not stated | Added | group_D, synthesis | D-02, D-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the wrong attribution of C-014.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 and C-012, the Au/sapphire literature values (65 and 45 MW/m2/K) quoted by the paper; no finding rests on them. The numbers the paper takes from C-007, C-008 and C-014 were not seen, as the synthesis says.
