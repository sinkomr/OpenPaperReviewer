# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has result error or could not open. Records of all 11 entries were looked up by DOI and match (C-002 carries an erratum, not read). Quotations for C-001, C-002, C-004 to C-007 and C-009 were matched mechanically against the downloaded preprints. Abstract-only quotations (C-003, C-008, C-010, C-011) were not reopened; no Critical, Major or Contradicted finding rests on them (C-011 supports only that the WKB construction is standard). C-001 Fig. 5 was reread from a render: smallest point 2.0 ± 0.5° at 0.13 G. C-004 quotation supports the resolution statement of F-01.

Valid: C-001 to C-011 (11 sources). Works named but not relied on (the paper's refs 12, 29, 33, 35, 36) have no entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04 model Kittel frequencies | 722, 900, 1619, 3459 MHz | same | own WKB solution of Eq. (4), Table I, thickness-averaged Nzz | yes |
| D-04 f − γH0 of model | −4.577 to −4.588 GHz | same | same | yes |
| D-04 markers read off figures | 1002, 1645, 3353 MHz | 1000.6, 1645.7, 3353 | pixel reading of Figs. 2b, 2c, 3c | yes |
| D-04 fields needed | 0.2767, 0.2174, 0.1948 T | 0.2763, 0.2169, 0.1947 T | field solving for the marker frequency | corrected |
| A-04 Fig. 2c ridge at 0.185 T | 0.814 GHz, 43 MHz | 0.818 GHz, 39 MHz | ridge centroid | corrected |
| A-04 H0 from Fig. 1f | 0.187 T | 0.1866-0.1870 T | (2.502+2.87)/28.02 minus 4.7-5.1 mT | yes |
| B-05 dip and angles | 7 µT; 1.25°, 2.3°, 3.1° | 6.5-7 µT; 1.24°, 2.26°, 3.16° | pixel medians; 2.4 µT × 10^(−4/20); Eq. (1) | yes |
| B-06 ref. 23 smallest angle | about 2° | 2.0 ± 0.5° | Fig. 5k | yes |
| D-02 Kerr shift from Fig. 2b | about 8 MHz | 8.1-8.6 MHz (35-38 µT) | Eq. (1) coefficient 0.0648 at z = t, Eq. (3); axis in µT, negative upward | yes |
| F-01 stand-off | 4-10 µm | about 1-10 µm | z/t from 0.2 to 2 and above | corrected |
| C-01 | 14.4°, 15.0° | same | arithmetic | yes |
| C-03 ESR shift in Fig. 1e | 3.5 MHz | 3.5 (points) to 3.75 (arrow) | figure | corrected |
| E-03 radial profile (new) | visual only | measured/predicted 0.93/0.51 at 0.4R | colour-bar decoding of Fig. 3d,e | new |

## 3. Quotations

All claim texts were matched mechanically against the paper's text by build_claims.py. 28 of 29 matched exactly. E-02 did not match only because of a line-break hyphen ("spin-wave"); checked by eye on p. 4: verbatim.

## 4. Consistency

claims.json was rebuilt from the registry and blocks; the synthesis appendix was updated to match and checked by the validator.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | Stated fields are nominal magnet settings | yes, block | none | — |
| D-04 | Markers agree with the data in each figure | yes: agreement needs a different field per data set | none; added that Fig. 2c dots lie on the data | — |
| B-05 | Drive calibration gives 1.25°, close to 1° | yes | none; added the 0.74 MHz reading of K | — |
| B-06 | 1° is half of ref. 23's 2°, and a quarter in signal | no | verdict lowered Contradicted to Unsupported; severity kept Major | p. 3 drive calibration (2.4 µT at −3 dBm) gives 1.25° at −7 dBm, below 2°, so the data are not inconsistent with "below"; "far" is still not shown |
| C-04 | Fig. 3e shows the flattened profile | no | verdict lowered Unsupported to Partially Supported; severity Major to Minor | Fig. 3d,e, p. 4: mode 0 is flatter than J0 and closes part of the gap; the remaining disagreement is carried by C-05 |
| C-05 | Agreement to 30% is a fair calibration | yes | none | — |
| D-02 | Fig. 2b drive is below the −3 dBm onset | partly | answered with evidence: peak signal 1.5-2 times that at onset; asymmetry | — |
| E-03 | Sign pattern and 0.7R agree; flattening is explained | partly | evidence strengthened by radial comparison (contradicts the word "quantitative"); verdict kept Partially Supported because the qualitative form stands (rubric headline rule); severity Major, confidence High to Medium | — |
| F-01 | "Atomic-size" describes the probe | yes | none | — |
| F-03 | MHz resolution and mode resolution are shown | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-03 called the map comparison merely visual; the data differ from the prediction | radial comparison added | group_E, 05, 06 | E-03 | no (confidence High to Medium) |
| 2 | C-04 said nothing shown supports the explanation | Fig. 3e flattening credited | group_C, 06 | C-04, C-05 | Unsupported, Major to Partially Supported, Minor |
| 3 | B-06 Contradicted was too strong | margin over ref. 23 stated | group_B, ref_23, 06 | B-06 | Contradicted to Unsupported |
| 4 | E-04 said the reversal radius could not be read | azimuthal average crosses zero near 0.7R | group_E, 06 | E-04 | Partially Supported, Minor to Supported |
| 5 | Numbers in A-04, D-04, C-03, F-01 | see section 2 | group_A, C, D, F, 06 | A-04, D-04, C-03, F-01 | no |
| 6 | D-02 rested on two relations that do not close | added a check independent of them | group_D, 06 | D-02 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all. Every outside source the review relies on was opened, several only as preprints (C-001, C-002, C-004 to C-007, C-009) or abstracts (C-003, C-008, C-010, C-011).
Sources still unverified and the statements that rest on them: none. The paper's own statement citing ref. 32 for the linewidth could not be checked (abstract only).
