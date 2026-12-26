# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

`verify_citations.py` on `citations.json`: 9 of 9 records match, no notice reported.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Jeong et al. 2025 | metadata | could not open | none | stays unverified; G-01 confidence Low |

Valid: C-001 to C-007 and C-009 (8 sources). Recorded quotations were matched against the fetched copies (C-001, C-002, C-006, C-007, C-009) or the fetched abstract records (C-003, C-004, C-005). Behind a Major finding, only C-001 is a basis (D-02): its Fig. 2a was viewed and shows filling at about 7.5 h (4.9 nm) and 16.5 h (3.4 nm). One wording error in the D-02 block (rate attributed to C-001) is corrected below.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-07 Silica40 porosity | 0.16 | 0.164 | 0.437 x (0.278 + 0.722 x 2.265) = 0.836 | yes |
| A-07 expansion needed | 16 % linear | 16 % | 0.836/0.53 = 1.58; cube root 1.16 | yes |
| A-07 Silica10 porosity | 0.74, 1.8 uncertainties | 0.744, 1.8 | 0.113 x 2.265 = 0.256; 0.069/0.039 | yes |
| A-08 volume | halves | halves | 0.41/0.825 = 0.50 | yes |
| A-10 area factor | 18- to 25-fold | 18-fold | 606/33 = 18.4; 25 mixed corrected and uncorrected densities | no, corrected |
| D-02 factor | 82; 41-56 | 82; 41, 56 | 305, 151, 208 over 3.7 m/s | yes |
| D-03 excess | 6.8; 2.6-3.9 | 6.8; 2.6, 3.9 | limits 72 x 0.625, 0.813, 0.744 = 45, 58.5, 53.6 m/s | yes |
| E-04 ceilings | 80, 41 W/cm2 | 80.5, 41.5 | 88 x 0.744/0.813; 119 x 0.164/0.47 | yes |
| E-04 film ratios and still air | (added) | 19-47; about 4300 | 41.5/2.2, 103/2.2; 41.5/0.0097 | added |
| C-02 geometry share | (added) | at least 2.8 | 5.6/2 | added |
| F-09 surface stress | -104 | -103.7 | -2 x 72 x 0.26/0.361 | yes |
| F-02 Vycor time | 6.1e3 s, 30 times | 6080 s, 29.5 | 11.3^2/0.021; /206 | yes |
| B-05 ratios | 24.8, 99.0 | 24.8, 99.0 | 0.52/0.021, 2.08/0.021 | yes |
| B-04 Jurin height | 700 m | 700 m | 0.144/(998 x 9.81 x 2.1e-8) | yes |
| A-06 area gain | 1.44 | 1.44 | 7.5/5.2 | yes |

The groove factor (g = 2.0, grooves dry in trunk feeding, deviation more than doubles without them) and the dilatometry set (no unmodified Silica10 rod found by text search) were checked against Supp. Note 4, Methods and Supp. Note 7.

One possible origin of the 0.825 g/cm3, not used as a finding: porosity 0.813 times the particle density of the mesoporous silica, 1/(1/2.2 + 0.53) = 1.016, gives 0.826.

## 3. Quotations

The script matched 32 of 48 claim texts (28 exact, 4 as words). Claim texts behind Major findings (A-07, A-08, A-10, D-02, D-03, E-04) and those of C-02 and F-08 were read in the layout text or page image and are verbatim. The other unmatched texts (A-06, A-09, A-11, B-01, F-02, F-03, F-04, F-06, F-07, F-09, F-10, F-11, G-03) were seen in the layout text during spot checks; two-column interleaving defeats the match.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` before or after the corrections (`claims.json` rebuilt from the blocks).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-07 | Oxidation swells the body; the balance fit with 0.81 agrees with thermography | partly | answered with evidence; kept (Silica40 is clear, Silica10 weak) | — |
| A-08, A-10 | The monolith shrank; "external form retained" means shape, not size | yes, I-1 | none | — |
| D-02, D-03 | Same as A-08; the limit is still exceeded | yes | blocked-by A-08 added; kept | — |
| E-04 | A calculated ceiling, not a device flux; order of magnitude stands | partly | kept: three main-text figures (p.7) change; blocked-by A-07 added | — |
| C-02 | Grooves act only where the bath feeds the strut, so they belong to the wiring geometry; material coefficients agree | no | verdict and severity lowered | Supp. Note 4, p.35: trunk and thin conduits imbibe alike to about 8 % with grooves resolved. The sixfold change (C-01) and the geometry-over-material conclusion stand; the sentence needs grooves added |
| F-08 | The strain law gives little strain for 120 nm surfaces | no | severity lowered | Supp. Note 7 (p.38), εB = −∆f/(MPL rs), with rs in Supp. Table 1 (p.41): the conclusion that the stroke stays small without fine pores is expected to hold unless the Silica10 skeleton is many times more compliant |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-02 rated Contradicted, Major | Partially Supported, Minor; bound added | group_C, synthesis, claims.json | C-02 | yes |
| 2 | F-08 rated Major | Minor; defence added | group_F, synthesis, claims.json | F-08 | no (severity) |
| 3 | A-10 "18- to 25-fold" with mass conserved | 18-fold | group_A, synthesis, claims.json | A-10 | no |
| 4 | D-02 block gave the Vycor rate as from C-001 | Rate is the paper's (Supp. Table 1) | group_D, citations.json, claims.json | D-02 | no |
| 5 | Blocked-by missing | Added | group_D, group_E, claims.json | D-02, D-03, E-04 | no |
| 6 | E-04 consequences incomplete | Corrected range, film ratios, still-air multiple | group_E, synthesis | E-04 | no |
| 7 | Silica10 counter-evidence and authors' reply not stated | Added | group_A, synthesis | A-07 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (ref. 34), the G-01 statement on earlier dealloying of laser-melted alloy.

Counts after verification: 26 Supported, 14 Partially Supported, 4 Unsupported, 3 Contradicted, 1 Cannot Evaluate; 0 Critical, 6 Major, 15 Minor, 1 Cosmetic.
