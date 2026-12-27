# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Ishio et al. 1999 (ref. 36) | metadata | could not open | - | kept as unverified; E-05 rests on the secondary listing C-013 |
| C-015 | McGuire and Potter 1975 (ref. 34) | metadata | could not open (not opened) | - | kept as unverified; elemental values compared with C-011 |

Valid: C-001 to C-013 (13 sources). No source was found misattributed or nonexistent.

Record lookup (`scripts/verify_citations.py`): 11 match, 3 mismatch, 1 not found. The three mismatches (C-009, C-011, C-013) are year differences between arXiv preprint and journal publication. The one not found (C-008) is a lookup failure on the SICI DOI; Crossref with the encoded DOI and OpenAlex return the matching record. Titles the script could not compare (C-001, C-005, C-012, markup in the registry record) agree by hand.

Recorded quotations: found in the source text or abstract re-fetched or re-read in this phase for all 13 quoted entries (C-002 spans a column break and was checked by line).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1 | P squared ratio 0.78 | 0.784 | P = tanh(g muB B/2kT), g = 2.8 and 4.0, 10 T, 8 K: (0.826/0.933)^2 | yes |
| I-1 | measured MR ratio about -0.05 | -0.055 | (+1.5%)/(-27.5%) | yes |
| I-1 | 1.56 ohm cm at 10 T across chains | 1.56 to 1.57 | B//c read at 7 T in Fig. 3b | yes (plot reading) |
| I-2 | Eq. (2): -65% and -51% | -64.8%, -50.8% | f P^2, f = -0.745, 8 K, 10 T | yes |
| I-2 | 32% at 2 K, 2 T, zero at 10 T | -31.9%, -0.1% | Eq. (3) | yes |
| I-2 | coefficient four times smaller | 4.1 | 0.745/0.180 | yes |
| I-2 | rho0 varies about 75-fold | 74.8 | 9.82/0.1312 | yes |
| I-2, D-05 | S3 fit -21% at 8 K, largest at 4 K | -16.7, -16.7, -29.1, -26.0, -21.0, -16.7, -3.2% | Eq. (S3.1), alpha and listed beta, 10 T | yes |
| D-02, D-03 | minimum -33.4% at 8.47 K | -33.4%, 8.47 K | Eq. (3) scanned in T | yes |
| D-04 | -19.8% at 8 K, 5 T | -19.7% | Eq. (3) | corrected |
| I-3, B-04 | model 0.58 and -0.13e-3 "near 5 K" against data 0.83 and 0.08 | 0.62 and -0.12 at 4.8 K, where the data were read | (n g/2) tanh x 5585 / 10^4 Oe + chi0 | no: corrected |
| C-05 | -33.2%; -28.5% normalized to 90 deg | -33.2%, -28.5% | 2(1.48-2.07)/3.55; (1.48-2.07)/2.07 | yes |
| C-06 | seven r_AMR values | same | 2(c-ab)/(c+ab) from Fig. S3-1 end values | yes |

## 3. Quotations

All 33 claim texts were matched against the paper's text by `scripts/build_claims.py`: 25 exact, 8 not matched (B-01, B-04, B-05, B-07, B-08, C-02, C-08, E-06). The eight were compared by hand with the extracted text and are verbatim apart from line breaks, interleaved equation symbols and hyphenation; none was changed. Page numbers were matched per page of the PDF, and several locations were off by one (correction 1).

## 4. Consistency

No verdict, severity or confidence differed between blocks, the synthesis table and `claims.json` on entry. After the changes `claims.json` was rebuilt from the registry and the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Critical) | "can arise"; B//c follows P squared roughly; a positive orbital term for B across I hides the effect; extra contributions are acknowledged | partly | answered with evidence; verdict and severity kept | - |
| B-04 (Major) | S = 1/2 is stated to be effective; the ratio is independent of S; saturation values give about 1.46 | partly | answered; kept (abstract claim, narrowed form) | - |
| C-04 (Major) | the body claims only a weak angular dependence (p. 6), and Fig. 3c shows it | yes | kept: the abstract claims little magnetoresistance, which needs rho(B) | - |
| D-01 (Major) | a phenomenological fraction of the total resistivity is common practice; further contributions are acknowledged | yes | kept: the cited references are given for the form, and Fig. 3d's support for the origin rests on it | - |
| D-02 (Major) | "qualitatively", and end-temperature deviations are stated (pp. 6-7) | yes | kept: the stated deviations do not disclose that both resistivities are far off at 8 K | - |
| D-04 (Major) | "qualitatively"; deviations stated (pp. 6-7, p. 15) | no | answered with evidence; kept: the field trend at 2 K is not disclosed | - |
| D-05 (Major) | qualitative wording; the note states residuals and non-uniqueness | no | severity lowered Major to Minor | Note S3, p. 15: it states that the free orbital terms and systematic residuals preclude a unique quantitative assignment and that individual curves deviate. The conclusion survives because the claim asks only for sign, size and intermediate-temperature enhancement, which the fit has; the 4 K position of the maximum is a caveat. |
| E-07 (Major) | p. 9 words it as "may therefore offer promising candidates" | yes | kept: the abstract says "show" | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Page locations off by one for several claims and reference passages | set to the PDF page | 00, 01, 02, 03 (C, D, E), 04, claims.json | C-01, C-02, C-06, C-08, D-01, D-02, D-03, D-06, E-02, E-03 | no |
| 2 | Model susceptibility values quoted for 5 K against data read at 4.8 K | 0.62 and -0.12; gap "about 0.2e-3" | 03 group B, 05, 06 | B-04, B-06 | no |
| 3 | Review said Eq. (S3.1) has a direction-independent polarization-only field dependence | restricted to Eq. (2); S3.1 has a direction-dependent orbital term | 03 group E, 06 | E-01 | no |
| 4 | Constant-in-temperature magnetic resistivity attributed to C-001 and C-002; only C-002 states it in what was read | attribution split | 06 | D-01 | no |
| 5 | Ratio range 1.4 to 1.5 narrower than the susceptibility data allow | 1.3 to 1.5 | 03 group B, 06 | B-04 | no |
| 6 | D-05 rated Major | Minor | 03 group D, 06, claims.json | D-05 | severity only |
| 7 | -19.8%; "data grow to about -11%" | -19.7%; grow to about -13% near 6 T, about -11% at 10 T | 03 group D | D-04 | no |
| 8 | Ref. 10 also sits in the range cited for the (Ga,Mn)As comparison | noted | 03 group E, citations.json | E-04 | no |
| 9 | Ref. 4 record reported as not found; ref. 10 said not to discuss anisotropy at all | wording corrected | 01, 04 | E-03 | no |

Final sweep: no source is marked as an error, so none remains in use in that state.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (the ~68% value, E-05, Low confidence, judged on the secondary listing C-013); C-015 (the 0.2-2% elemental range, E-04, compared with C-011). Neither bears on a Critical or Major finding.
