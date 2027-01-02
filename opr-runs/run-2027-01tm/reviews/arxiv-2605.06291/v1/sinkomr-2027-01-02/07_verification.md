# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

Valid: C-001 to C-012 (12 sources). Quotations were matched against the copies the review read; 11 match mechanically, C-008 was read by eye (a figure label interrupts the extracted line). C-001, C-002, C-005 and C-009 were re-read at the passages that the Major findings and A-01/A-02 rest on, and C-003 for the Contradicted verdict on A-01. The record lookup first reported a year mismatch for C-008 because the reference gave no year; the reference was completed and all 12 records then matched.

Ref. 4's publisher correction (synthesis, Sec. 6) is a record notice, not a source for any claim; the Crossref record for doi:10.1103/2pff-xy6n was checked and lists a correction dated 14 September 2026.

## 2. Numbers

Figure values were re-derived from the embedded Fig. 2 raster and the review's images.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, I-3: splittings at +/-0.02, 0.04, 0.06 | 2.65, 2.90, 3.6 meV | 2.6-2.7, 2.8-3.0, 3.2-3.7 meV | two Gaussians or Lorentzians, equal or free widths, linear or quadratic background, windows 7-16 and 8-15.5 meV | yes; highest points in the narrowest cut are about 2 meV apart, now stated |
| D-05, I-2: 8 meV refit | alpha 2.3; rms 0.036; fixed 1.5-3: 0.066, 0.041, 0.038, 0.053; magnetization form 0.050 | same | review's fit script rerun | yes |
| D-05: local exponent | 2.4 at 10 K, 2.1 at 50 K | 2.43, 2.09 | 2 + 4.3/T | yes |
| D-05: range | 0.8 Tc | 0.81 | 50/61.6 | yes |
| D-04: distance from 2 in stated errors | 0.4-1.3 | 0.25, 1.33, 0 | (2.1-2)/0.4, (2.4-2)/0.3, (2.0-2)/0.5 | no; now 0 to 1.3 |
| A-03: widths | 0.083, 0.060, 0.063 per angstrom | same | 0.26 x 0.317; 0.033 x 1.83; 0.060 x 1.06 | yes |
| C-10: modulation kept at 8 deg | 0.94 | 0.937 | exp(-(0.085/2.355/0.10)^2/2) | yes |
| D-08: fractional shifts | 14, 8, 9 % | 13.8, 8.1, 9.0 % | 1.15/8.35, 1.25/15.4, 1.8/19.9 | yes |
| C-06: correlation with drawn angle | 0.55; about 0.9 otherwise | 0.55; 0.86-0.92 | review's ring scripts rerun | yes |
| C-03: panels (f, g) repeat (c, e) | "pixel for pixel" | r = 0.97 for f-c and g-e; 0.25 for f-e, 0.63 for g-c | colour-scale values around the corner, rescaled | yes; wording now "to within resampling" |

## 3. Quotations

All 33 claim texts were matched against the paper's text. Thirty matched exactly. B-01 matches apart from symbols: the fractions in "(H = ±1/3 and ±2/3)" are garbled in the extraction; the registry had carried the garbled "± 31 and ± 23" and was corrected. A-03 and C-02 are split by a superscript and a page break; both were checked by eye and are verbatim.

## 4. Consistency

No claim differed in verdict, severity or confidence between its block, the synthesis table and `claims.json`, which was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 (I-3) | The brightest points of the narrowest cut are near 11 and 13 meV, so "∼2 meV" is fair, and a dip persists at every width. | partly (persistence in B-03; the by-eye reading was not) | answered with evidence: the +/-0.06 cut gives 3.2-3.7 meV under every fit tried, so the value is not independent of width. Stays Contradicted, Major: a stated quantitative result and its robustness must be narrowed; no headline claim is affected. | — |
| C-09 (I-1) | Elliot et al. call the winding a measure of wavefunction topology; inversion symmetry excludes a staggered mass and refs. 15, 17 model a topological gap, so the new data "further consolidate". | yes, in Topic 3 and I-1 | answered with evidence: the winding is the same for either sign structure of the mass, so the added support for a topological gap comes from elsewhere. Stays Partially Supported, Major. | — |
| D-05 (I-2) | The exponents carry errors and include 2; Secs. I, IV and V say "approximately". | partly | answered with evidence: the abstract says "follows", two of three energy series are not shown, and exponents 1.5-3 fit the third nearly as well. The headline claim needs weakening and evidence it lacks. Stays Partially Supported, Major. | — |

No Critical finding. No verdict or severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The trivial gap was described as a mass of opposite sign at K and K'. With the opposite chirality at K', opposite signs are the topological (Dzyaloshinskii-Moriya) case and equal signs the trivial staggered one. | Signs corrected; valley convention added to the derivation. The conclusion (intensity does not depend on the sign) is unchanged. | 03_scrutiny/group_C.md, 05_methods.md, 06_synthesis.md | C-09 | no |
| 2 | B-02 did not state that the narrowest cut can be read as about 2 meV. | Added, with the range of fit results. | 03_scrutiny/group_B.md, 06_synthesis.md | B-02 | no |
| 3 | D-05 did not answer the paper's "approximately" and stated errors; C-010 was used but missing from its basis. | Added. | 03_scrutiny/group_D.md | D-05 | no |
| 4 | D-04: "0.4-1.3 stated standard errors". | "0 to 1.3". | 03_scrutiny/group_D.md | D-04 | no |
| 5 | C-03: "pixel for pixel" and an unchecked "isolated bright pixel". | Replaced by measured correlations; noted that the curve labels in (h) agree with (c, e). | 03_scrutiny/group_C.md, 06_synthesis.md | C-03 | no |
| 6 | E-01 did not mention the temperature dependence reported in ref. 15. | Added. | 03_scrutiny/group_E.md | E-01 | no |
| 7 | B-01 claim text carried extraction garbling. | Fractions restored. | 02_claims_registry.md, claims.json | B-01 | no |
| 8 | C-008 reference lacked a year. | Added, with a note on the quotation match. | citations.json | D-05 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Most published versions were not opened; the versions read are named in `citations.json`.
