# Verification log

Done in a fresh context: yes
Web access: yes (restricted by the session network policy)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Kerr 2002, ALMA Memo 401 | none | could not open | — | kept unverified; no verdict rests on its content |
| C-005 | Tucker & Feldman 1985 | metadata | could not open | — | kept unverified; A-03 rests on the restatement in C-001 |
| C-006 | Tong et al. 2009 | metadata | could not open | — | kept unverified; method attribution only |
| C-007 | Kerr et al. 2003 | none | could not open | — | kept unverified; C-03 stays Cannot Evaluate |

Valid: C-001, C-002, C-003 (3 sources), their quotations and the statements attached to them checked in the downloaded preprints. The record lookup reports a year mismatch for C-001 (arXiv 2018, PASJ volume 2019); it is not an error and is noted in `citations.json`.

## 2. Numbers

Values of Figs. 7, 8 and 9 were re-extracted independently from the drawing coordinates in the PDF (vector figures), with axes set from the tick marks.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, I-2, Topic 2 (<150 / <170 / <200 K / all) | 0.85 / 1.4 / 1.8 / 2.1 % | 0.53 / 1.17 / 1.42 / 2.02 % | least-squares line below each limit; 1 − P(298)/line | no; corrected |
| C-01, C-04 | 1.8 % needs a fit up to 200 K | drawn line = all-grid fit, 1.94 % | dashed line: slope 0.010963, intercept 1.037; all 31 points: 0.010965, 1.040 | no; corrected |
| C-01 quadratic term | +(4.4 ± 3.6)×10⁻⁷ | +(3.8 ± 3.2)×10⁻⁷ µW/K² | second-order fit, 31 points | no; corrected |
| C-01 line value, rms | 4.32 µW, 0.005 µW | 4.31 µW, 0.0056 µW | 298 K point 4.220 µW | no; corrected |
| I-2 temperature equivalent | about 8 K | 7.9 K | (4.307 − 4.220)/0.01096 | yes |
| New statement in C-01, I-2 | smooth law cannot make the step | a 2 % miss needs about 46 % compression; grid curvature allows under 1 % (2σ) | P = x(1 − kx), x = T + 95 K; grid-only line misses P(298) by k × 17 K | added |
| Topic 2 | c × 78 K against c × 394 K | 77.8 K | (394−187)(394−246)/394 | yes |
| D-02, D-03 compression per linear gain | PCTJ 7.1–7.8, 4J 3.2–4.3 % | 7.1–7.7, 3.1–4.1 % | points: PCTJ (−7.80, 1.28), (−4.71, 2.48), (−3.90, 2.88); 4J (−8.48, 0.58), (−7.20, 0.78), (−4.97, 0.98) | small difference; corrected |
| D-03 curve ratios at equal gain | 3.8 and 3.1 | 3.8 and 3.0 (at −5 dB) | 3.61/0.95, 2.54/0.86 | corrected |
| D-03, I-3 | 2.5 ± 1.35 | 2.5 ± 1.35 | 2.5·√(0.2² + 0.5²) | yes |
| D-05 | ratio 3.5 and about 2.8–3.1 at 0 dB | 3.5 and 2.8 | 10/2.89, 7.33/2.64 | yes |
| B-01, B-04, B-05, B-06, I-5 | 72, 66, 85 K; 2–8 × hν/k | #02 72 K (192), 66 K (228); #05 85 K (180); 2.1–7.8 | Fig. 7 markers; T/(0.0480 K/GHz × f) | yes |
| B-02, B-03 | ≤ 92 K; 22–26 K | 92 K; 22–25 K | Fig. 7 markers | yes |
| A-05 | 4.4 and 5.9 µm per end | 4.39, 5.85 | (33.75−24.98)/2, (53.16−41.46)/2 | yes |
| A-07 | ωRnCj = 4.1 | 4.08 | 2π × 237.5 GHz × 20.73 Ω × 0.132 pF | yes |

## 3. Quotations

All 32 claim texts were matched against the paper text: 30 exact, 1 as words only (A-04; numbers checked by hand, verbatim), 1 not found (D-03; checked by hand, verbatim, split by the Fig. 10 caption at a column break). The quotations from Secs. 4.1, 4.2 and 6 used in the Critical and Major findings and the three source quotations are verbatim.

## 4. Consistency

After the corrections, verdict, severity and confidence agree between the blocks, the synthesis appendix and `claims.json` (built from the blocks). Counts: 12 Supported, 11 Partially Supported, 5 Unsupported, 2 Contradicted, 2 Cannot Evaluate; 0 Critical, 12 Major, 8 Minor.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 | The offset has a stated physical cause; a shift cannot change the shape, and compression rises with gain as calculated, lower for 4J | partly | verdict lowered (Unsupported → Partially Supported); severity lowered (Critical → Major); confidence High → Medium | Sec. 4.2 (losses before the junction; adjustment along the gain axis only) and Fig. 9: the narrower statement that the gain dependence is compatible with the calculation survives, so the headline claim stands in narrowed form. The level remains untested |
| D-04 | Sec. 4.2 says "at around the maximum gain of −5 dB", which is the highest 4J point | no | verdict lowered (Unsupported → Partially Supported); severity kept Major; confidence High → Medium | Sec. 4.2 and Fig. 9: the two values are read near one adjusted position. The −3.9 dB point is no longer used against the claim |
| A-02 | Earlier papers by the same group give the PCTJ N = 2; the chip may differ from the usual parallel pair; the measured ratio does not depend on N | yes | none; C-003's "parallel-connected" wording added | — |
| B-01, B-04, B-05, B-06 | Sec. 4.1 says responses "varied slightly" and values were "generally" within 3–5 times | yes in part: abstract and conclusions drop the qualifier | none. A headline claim that stands only in narrower form is Major by the rubric; B-06 fails at a single point of one device | — |
| C-01 | Published method; the sweep between the two loads is continuous; Fig. 9 values scale with gain, unlike a fixed path error | partly | answered in the block and I-2 | — |
| C-04 | The drawn line in Fig. 8 does give about 1.8 % | no | block rewritten; verdict and severity kept, since the stated window gives 0.5 % | — |
| D-01 | Error bars are defined; C-003 also finds array compression of about 1 % or less; values differ between mixers, so no fixed offset dominates | partly | answered in the block; kept, since no raw 4J data, window or systematic term is given | — |
| D-03 | The 4J points lie below the PCTJ points; one common loss would preserve the ratio | yes | none; curve ratio added | — |
| D-07 | Losses in the measurement optics are common to both mixers | no | answered in the block (the RF circuit differs between designs; one shift is not stated) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 8 fit values and window needed for 1.8 % | recomputed from PDF coordinates | group_C, group_D, 05, 06 | C-01, C-04, D-01 | no |
| 2 | Residual figure merged overlapping points | redrawn with all 31 grid points; captions updated | figures, 05, 06 | C-01 | no |
| 3 | Agreement with theory rated Critical | re-rated (see defence pass); headline table, summary, I-1 rewritten; no Critical finding remains | group_D, 05, 06 | D-02 | yes |
| 4 | −5 dB finding relied partly on a −3.9 dB point | rewritten | group_D, 06 | D-04 | yes |
| 5 | Fig. 9 ratios slightly off; 4J bar size understated for one point | corrected | group_D | D-02, D-03 | no |
| 6 | Mixer 1.6#03 range given as 219–239 GHz | 219–243 GHz | 00, group_B | B-01 | no |
| 7 | C-005 access and C-006 identifier | DOI records added | citations.json, 06, ref_5 | A-03, C-01 | no |

Final sweep: no source is marked as an error, so none remains in use; a search of the phase files found no remaining use of the superseded Fig. 8 values.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: Kerr 2002 (the form of the calculated curves in Fig. 9; D-02, D-03, D-05, D-06 judge only what the figure plots); Tucker & Feldman 1985 (origin of the N² law, checked through C-001; A-03, D-05, A-02); Tong et al. 2009 (that the method follows that paper; C-01); Kerr et al. 2003 (the liquid-nitrogen reflection statement; C-03).
