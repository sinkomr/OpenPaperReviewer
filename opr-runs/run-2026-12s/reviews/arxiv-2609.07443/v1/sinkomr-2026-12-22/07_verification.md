# Verification log

Done in a fresh context: yes (a separate agent that read the phase files, the paper and the saved sources, not the reasoning behind them)
Web access: yes (some publisher hosts not allowed)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Romanin et al., J. Phys. Chem. Lett. 12, 10339 (2021) | metadata | could not open | — | kept as unverified; D-06 stays Cannot Evaluate |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008 (7 sources). Record lookup: 8 of 8 records match. Quotations were compared with the saved text (C-004 and C-007 by hand, because of column layout and symbols).

C-002 carries a 2023 correction notice (doi:10.1039/d3cp90191b). The notice could not be opened (publisher host not allowed). The RPA values the review uses were read in the arXiv version; no Critical finding or Contradicted verdict rests on them.

C-008 (the paper's ref. 61) was added in this phase as a check on the gap argument behind D-01 and D-02.

## 2. Numbers

The Fig. 4a bars are vector graphics, so they were read exactly from the PDF rather than from a crop. BNNT counts sum to 245, which checks the reading.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-06 | centre 1875.2, FWHM 10.3 cm−1 | 1875.0, 10.31 | least-squares Gaussian on 3 cm−1 bins | yes |
| B-06 (before) | counts sum about 236; tail to about 1917 | 245; last bin 1915.3 | sum of bar heights | corrected |
| B-08 | SD 21 / 6 (about 4) | 21.6 / 6.7 = 3.2 | 532 nm CNT bars (314) and BNNT bars | corrected |
| B-08 | central 95% 81 / 27 (about 3) | 80.9 / 26.7 = 3.0 | 2.5 to 97.5 percentile | yes |
| B-08 | full range 100 / 60 (about 1.7) | 102 / 60 = 1.7 | bin edges | yes |
| B-08 (added) | interquartile range | 24 / 6 = 4.0 | 25 to 75 percentile | — |
| B-08, D-04 | ten | 110 / 10.31 = 10.7; 33.1 / 3.1 = 10.7 | range over FWHM | yes |
| B-11 | about 28% within CNT range | 68 / 245 = 27.8% | bins up to 1870 | yes |
| B-07, I-2 | resonant at 1872 cm−1 | (2.3305 + 9.22) / 6.17e-3 = 1872.0 | gap relation | yes |
| B-07 | 77–190 meV is 12–31 cm−1 | 0.077 and 0.190 / 6.17e-3 = 12.5, 30.8 | [C-003] Table 1 | yes |
| D-01 | Eg 2.350 eV, Δr 0.1288 Å | 2.350, 0.1288 | Eqs. S.1–S.3 integrated numerically | yes |
| D-01, I-4 | 3.30 eV gives 0.153 Å | 0.1288 × √(3.30/2.35) = 0.1526 | Δr ∝ √Eg | yes |
| D-01 (added) | 2.18–2.56 eV gives 0.124–0.134 Å | 0.1240, 0.1344 | same | — |
| C-04 | mean redshifts 22.3 and 75.5, spread 2.9 and 6.1 | same | Table S.2 | yes |
| A-01 | about 34% above 1.5 nm | 33.5% | lognormal µ 0.21, σ 0.46 | yes |

## 3. Quotations

All 41 claim texts were matched by program against the paper text: 35 exact, 5 as words only (A-04, A-05, A-09, B-04, F-06; none is Major, numbers not rechecked by hand), 1 not found (B-07). B-07 was checked by hand: the sentence is split by Fig. 3 between pp. 4 and 5, and the quoted words with the marked ellipsis are verbatim.

## 4. Consistency

No disagreement found between scrutiny blocks and the synthesis table before the changes below. `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-06 | The 2082 cm−1 line is shifted less than in any CNT, and the main C mode lies above the CNT range, so the host is not carbon | partly | none; location is still inferred, with no image or control | — |
| B-06 | The claim describes 245 frequencies measured at 532 nm, and the histogram shows them all, tails included | no | verdict changed to Supported, severity removed | p. 9 (Methods: 532 nm maps and retention rule) and Fig. 4a (full histogram): the claim is about what was measured there; excitation selection bears on convergence (B-07), and ±0.1 is a fit error, which leaves the statement standing |
| B-07 | CNT chains far from resonance are detected at 532 nm, so the narrowness is not forced by the laser | yes | finding kept; alternatives now name higher resonances [C-003] and the 532/638 nm difference in Fig. 4a | — |
| B-08 | The sentence quotes the CNT span, which is as stated | yes | numbers corrected; kept Major | — |
| C-06 | The trend tests for host anharmonic coupling (p. 6), and narrowness is a further line of evidence | yes | none; CNT chains pass the same trend, and uniformity does not measure a common shift | — |
| D-01 | The paper calls the BLA a re-parametrization and a lower bound (p. 6, SI S.5), and published experimental gap extrapolations bracket 2.35 eV | partly | answered with evidence [C-008]; confidence lowered to Medium; Major kept because the conclusions use the number as evidence | — |
| D-02 | Same as D-01; the text says "lower edge", not exact agreement | partly | [C-008] added; kept Major, since the abstract says "matching" | — |
| D-04 | The same model is applied to both, so the ratio is robust | yes | none; the two widths are still different statistics | — |
| F-04 | The frequency falls in the 1870–1881 window and the distribution is narrow | yes, C-03 | none | — |
| F-05 | No other realization is shown to be closer | yes | none; no reference value exists to rank against | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-06 lowered for points its wording does not claim | Supported, no severity | group_B, synthesis, methods, claims.json | B-06 | Partially Supported (Major) to Supported |
| 2 | C-01 rated Contradicted although the range holds for the Pt wires, the longest plotted | Partially Supported | group_C, synthesis, claims.json | C-01 | Contradicted to Partially Supported (Minor) |
| 3 | Histogram numbers came from a raster reading (about 236 counts, SD ratio about 4) | exact vector values | group_B, extraction, synthesis | B-06, B-08 | no |
| 4 | Gap argument omitted experimental extrapolations that favour the authors | added [C-008] | group_D, methods, synthesis, citations | D-01, D-02 | no (D-01 confidence High to Medium) |
| 5 | Excitation argument omitted higher resonances | added | group_B, methods, synthesis | B-07 | no |
| 6 | "No notice was reported" for the reference list | ref. 14 correction noted | checklist, synthesis, citations | — | no |

Severity changes: B-06, Major to none (see B-06 in section 5). No other severity changed.

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (ref. 15), on which the unverified parts of D-03 (the 0.098 Å value being a nanotube calculation) and D-06 rest. No Critical or Major finding depends on it.
