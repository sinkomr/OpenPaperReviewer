# Verification log

Done in a fresh context: yes
Web access: yes

Checks were written anew from the PDF: J-V, Tauc and impedance figures, the light-intensity and TPV plots, and Tables S1-S7.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Zimmermann et al., Nat. Photonics 2014 | metadata | could not open | — | stays unverified; used only for checklist items, no verdict rests on it |
| C-015 | Makula et al., J. Phys. Chem. Lett. 2018 | metadata | could not open | — | stays unverified; C-03 and C-04 rest on the paper's own figures |

Valid: C-001 to C-013 (13 sources). Quotations matched against the Nature article (C-001), the correction notice (C-002), the OSTI copy (C-006), the pvlib 0.16.2 file (C-013) and, for the rest, the abstracts as served by OpenAlex. Record lookups: C-008 and C-015 were rate-limited (HTTP 429) on the first pass and found on a slow retry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, I-1 | 9 h: FF 0.26, PCE 1.12% | 0.261, 1.12% | pixel trace at 600 dpi: Jsc 8.55, Voc 0.502, max V·J = 0.258 x 4.35 | yes |
| D-02 | 1.5 h: FF 0.27, PCE 0.40% | 0.272, 0.40% | 0.138 x 2.91; Jsc 5.71, Voc 0.257 | yes |
| D-05 | 2.8-fold; 3.6 from table | 2.8; 3.6 | 1.12/0.40; 1.87/0.52 | yes |
| D-08 | 3 wt%: 4.33 mA cm-2, 0.22% | same, read off Fig. 3d | 4.33 x 0.200 x 0.25 | yes |
| C-04, I-2 | common windows 0.97/0.97, 1.00/1.00, 1.12/1.09 eV | 0.97/0.97, 1.00/1.01, 1.12/1.09 | linear fits to the vector curves; dashed lines extrapolate to 0.86, 0.98, 1.10 | yes |
| E-03, I-6 | 1.94 and 1.84 kT/q | end points 1.99 and 1.87 (curves concave, fits slightly lower) | ΔV / (ln 10 x 0.02569) | yes |
| E-02, I-6 | slopes 0.91-0.93 and 0.97 | 0.93 and 0.97 | log10 ratio of end points of Fig. S9a | yes |
| E-04, I-6 | S10a 80 nm arc equals S10b 1.5 h arc | same | visual overlay of the raster panels | yes |
| E-01 | single-exponential fits 6.0-6.2 and 4.6 µs | 5.9-6.5 and 4.4-4.5 µs | column medians of the plotted markers, with and without offset | yes, within reading error |
| B-02, B-04 | Te0 share 2.4/2.1/1.9%; 1.3/1.1/1.2% | same | raw areas, Tables S1 and S3 | yes |
| B-08, I-4 | Se ranges 15% of mean | 15%, 15% | 0.8/5.27; 0.7/4.63 | yes |

## 3. Quotations

All 43 claim texts were matched against the plain-text extraction: 39 exact, 1 as words only (C-02), 3 not found by the match (B-09, D-03, E-03). Those four were read by hand; they differ only by line-break hyphens, a page number or subscripts.

## 4. Consistency

No claim differed between block, synthesis table and `claims.json` after the rebuild.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-04 (Critical) | The table gives the maximum device; the curve may be another; 8.50 x 0.50 x 0.44 = 1.87 is self-consistent | yes, D-04 alternatives | none | — |
| C-04 (Critical) | The fits follow each curve's linear part; at equal curve height they differ | partly | answered with evidence (arbitrary normalisation; curve ratio nearly constant) | — |
| C-03 | The direct Tauc choice is stated | yes | none | — |
| C-07 | The fitted lines give the values; CBM is said to be unchanged within uncertainty | yes | none | — |
| C-08 | p.9 already allows for uncertainty in the CBM | yes | blocked-by C-04 added | — |
| B-04 | p.7 says "near-surface region" | yes; abstract and conclusion drop the limit | none | — |
| B-06 | A TeOx reference and Se series are shown | yes | none | — |
| B-07 | p.8 says the geometry gives no absolute depth profile | yes; the conclusion ignores it | none | — |
| B-08 | The absolute range is larger at 1.5 h (0.8 against 0.7) | no | verdict changed to Unsupported; severity stays Major | — |
| D-02, D-05, D-06 | Table values may come from other sweeps | yes | none | — |
| E-01 | Lifetime ordering is visible in the data | yes | none | — |
| E-02 | Direction and size of the slope change roughly hold, and EQE shows better collection | yes; equal Jsc at full intensity still undermines this line | none | — |
| E-03 | Sub-ranges give the printed values | yes, strengthened | answered with evidence | — |
| E-04 | The optimal cell has a distinct arc | yes | none | — |
| E-05, E-06, E-07 | Performance does improve and the cell does work | yes | none | — |

No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-08 was Contradicted, but the absolute range is nominally larger at 1.5 h | Unsupported; reason restated | group_B, synthesis I-4 and Appendix A, claims.json | B-08 | yes |
| 2 | B-04, C-04 and C-07 quoted text also covering other claims' clauses | quotes cut to the part judged | registry, group_B, group_C, claims.json | B-04, C-04, C-07 | no |
| 3 | C-04 did not answer the equal-height fit reply | added | group_C, synthesis I-2 | C-04 | no |
| 4 | E-03 did not give sub-range or dashed-line slopes | added | group_E | E-03 | no |
| 5 | C-08 rests on C-04 without saying so | blocked-by C-04 | group_C, claims.json | C-08 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (checklist items P-10 and P-12, Methods Topic 1); C-015 (checklist item P-14, Methods Topic 4, a recalled remark in C-03). No verdict or severity rests on either.
