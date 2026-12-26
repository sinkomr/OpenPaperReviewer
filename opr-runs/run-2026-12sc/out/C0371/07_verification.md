# Verification log

Done in a fresh context: yes
Web access: yes

The check used the local copies of the source preprints downloaded for this run; no source was fetched again, and records were not looked up again (the earlier `verify_citations.py` output was read).

## 1. Sources

No source was found in error. Could not open:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Heinze et al. 2011 [37] | metadata | could not open | none | stays unverified; no verdict of Contradicted and no Major finding rests on it |

Valid: C-001 to C-004, C-006 to C-010 (9 sources; recorded quotation found in the downloaded preprint text by a normalised string match, and the passages behind A-04, D-06, D-07, D-09, E-02 and E-03 read). C-011 rests on an abstract quotation that was not re-fetched.

One source card (not a citation error) was wrong: `04_references/ref_45.md` gave millikelvin temperatures for [45]; the preprint states 4.5 K for those spectra.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04 | bulk Ir spacing 0.272 nm; 16.5 % compression | 0.2715 nm; 16.5 % | 0.384/sqrt2; (272-227)/272 | yes |
| A-06 | 0.758 | 0.758 | 1.16/1.53 | yes |
| B-02 | 0.79, 0.85 nm, about 105 deg | 0.79-0.86 nm, 105-107 deg | `fft.py` rerun | yes |
| B-04 | exp(-7.9) = 4e-4 | 3.9e-4 | exp(-2 pi 1/0.8) | yes |
| C-01 | A ratio 0.59 | 0.585 | `f3c.py`: 2 x 2.69/(4.63+4.56) | yes |
| C-02 | D dip about 9 %, "even"; C about 6 % | 9.5 %, 6.6 %; D strongly asymmetric | means of +V and -V; D: -2.5 mV 3.22, 0 mV 3.16, +2.5 mV 3.76 | values yes, description no |
| D-02/D-03 | 0.02, 0.06, 0.08, 0.29; 0.57 in Fig. 4e | same | `f4b.py`, `f4.py` | yes |
| D-03 | 0.92 with windows | 0.92 (0.49-1.00 over windows tried) | `f4b.py` | yes |
| D-05 | ranges "J 2 to 4.5 t", mu = -2 up to 0.95 | axis ends at 4 t: mu = -2 0.42-0.82 | tick positions in p16.svg (48.47 units per decade) | no |
| D-05 | alpha curves 0.82-1.10 for J >= 3 t | 0.64-1.10 (alpha = 0.1 is 0.64 at 3.1 t) | `f4.py` | no |
| D-06 | J 100-150 times Delta | 100-150 | (2 to 3)/0.02 | yes |

Figures 3 and 4 were also viewed as page images; Fig. 3d values and the plotted Fig. 4f curves agree with the readings after the corrections above.

## 3. Quotations

All 37 claim texts are matched against the paper's text by `build_claims.py --paper`: 37 exact, 0 not found. Short quotations added in this phase ("remains unclear", "the main spectral evolution", "2 t to 3 t", "not intended as a direct fit", "nearly fully filled") were checked by eye against pages 6 and 8.

## 4. Consistency

Before this phase the synthesis table, headline table and blocks agreed. After the changes below, `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | No gap is resolved on Fe next to a reference that reaches zero; the residual structure is background | partly | description of the dip corrected; verdict and Major kept, because no normal-state spectrum is shown and the probe is the Fe surface | - |
| C-04 | The map in Fig. 3e includes other Fe areas; the supplement exists | yes | none | - |
| C-06 | The paper says the origin "remains unclear"; no conclusion uses edge states | no | severity lowered Major to Minor | p. 6, end of the edge-signal paragraph; abstract and conclusions do not mention edge states, so they stand |
| C-11 | Data exist in Fig. S3, not posted | yes | none; Major kept because the tie between Ir suppression and the islands rests on it | - |
| D-03 | Only the "main spectral evolution" is claimed, not a fit; Fig. 4e near 3 t is close to experiment | no | severity lowered Major to Minor, confidence High to Medium | p. 8 ("not intended as a direct fit") and Fig. 4e (about 0.84-0.91 near 3 t, 0.98-0.99 at 3.5-3.9 t): the trend survives, J = 1.94 t wording needs correction |
| D-05 | Single-energy noise; off-axis points return towards 1 | no | numbers corrected, reply added; verdict and Major kept (mu = -5 never above 0.74 in the figure) | - |
| D-06 | Fixed induced pairing is customary; "quenched" means filled gap (Fig. 4 caption) | partly | none: abstract states it without the mu restriction that Fig. 4f requires | - |
| D-07 | Stray field excluded; Fe gives Shiba bands; a non-magnetic layer would keep a gap | partly | reply added; alternative "metallic overlayer" down-weighted in the synthesis; Partially Supported, Major kept | - |
| E-04 | The observed gap filling is itself a constraint | yes | none | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Spot-D dip described as even and not explainable by background slope | Described as mostly a positive-bias rise; remnant gap not shown either way | group_C, synthesis, 05_methods | C-02 | no |
| 2 | Fig. 4f ranges included points beyond the plotted axis; alpha range wrong | Restated for 2-4 t; off-axis points disclosed | group_D, synthesis, 00_extraction | D-05, D-03 | no |
| 3 | Edge-state finding rated Major | Minor; moved to section 4 | group_C, synthesis | C-06 | severity |
| 4 | Model-match finding rated Major | Minor, confidence Medium | group_D, synthesis | D-03 | severity, confidence |
| 5 | [45] temperature wrong in source card; "largely filled" looser than the source | Corrected | ref_45, group_D, synthesis | D-07, D-09 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none is marked).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 [37], the original report of the nanoskyrmion lattice, cited under B-03 and B-05; both verdicts rest also on [38] (C-004). Refs. [34], [35], [42] and [43] were not opened; no verdict rests on their content (A-04 is judged on [44] and the bulk value).
