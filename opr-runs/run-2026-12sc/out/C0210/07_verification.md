# Verification log

Done in a fresh context: yes
Web access: yes (record lookups; sources read from the arXiv copies downloaded for this review)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Uchida et al. 2024 (ref [13]) | none | could not open (search as logged in Phase 4; not repeated) | n/a | stays unverified; E-04 stays Cannot Evaluate |

Valid: C-001 to C-011 (11 sources). `verify_citations.py`: 11 records match; C-012 has no identifier. The quotations of C-003 and C-005 to C-011 match the text of the copies mechanically; those of C-001, C-002 and C-004 are split by line or column breaks and were checked by hand. For the sources under Major or formerly Major findings (C-001, C-002, C-003, C-010) the passages were reread in the copies.

## 2. Numbers

Fig. 4 was digitized again, independently, from the image embedded in the PDF (ring matching for the decay; bar tops for the histogram).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, one exponential, all delays | 25.0 µs, rms 0.070 | 24.6 ± 1.0 µs, rms 0.068 | least squares, 51 points, free offset | yes |
| C-01, from 3 µs | 30 µs | 29.1 ± 1.0 µs (29.6 from 5 µs), rms 0.042 | same | yes, now written 29–30 |
| C-01, up to 60 / 40 µs | 21 / 17 µs | 20.8 / 16.7 µs | same | yes |
| C-01, two exponentials | 2.0 and 31 µs, 19 %, rms 0.041 | 2.5 ± 0.6 and 31.2 ± 1.8 µs, 19 %, rms 0.041 | A₁e^(−t/T₁)+A₂e^(−t/T₂)+c | yes, fast time now 2–2.5 |
| C-01, first two residuals | 0.29, 0.11 | 0.27, 0.09 | data minus one-exponential fit | yes |
| C-06, counts and range | 188, 13.1–24.7 µs | 188, 13.09–24.75 µs | 30 non-empty bars read | yes |
| C-06, median, mean | 16.1, 16.6 µs | 16.14, 16.64 µs | from bar counts | yes |
| C-06, fitted count below 13.1 µs | 19–25 | 19.5 | area under the plotted curve / bin width; curve peaks at 15.5 µs | yes, now "about 20" |
| E-02, C-03, quality factors | 3.3e5, 6.8e5 | 3.26e5, 6.77e5 | 2π·3.2255 GHz·16.1 µs; 2π·6.61 GHz·16.3 µs | yes |
| D-02 | 3.8, 3.65 µs; 6.5 | 3.82, 3.65 µs; 6.54 | 1/(1/3.4 − 1/(2T1)); 3.4/0.52 | yes |
| C-05 | 0.86 µs, factor 18 | 0.856 µs, 18.7 | Qi/(2πf01) | yes |
| A-02 | 96 nA, 0.74 µm² | 96.0 nA, 0.74 µm² | Ic = 4πe·EJ/h; Ic/13 A cm⁻² | yes |
| B-07 | QL 4310 | 4310 | 1/(1/17350 + 1/5735) | yes |

The Hamiltonian diagonalization (methods, Topic 3) supports no Major finding and was not repeated.

## 3. Quotations

`build_claims.py --paper` found 26 of 27 claim texts exactly. B-02 was checked by hand in Sec. 3, p.6: verbatim, across a hyphenated line break ("anti-crossing"). Paper quotations added in this phase (p.7 "comparable to the highest values reported"; Sec. 4 on suitability) were checked against the text. The Sec. 4 wording is "suitable for SSFQs as well as merged-element transmons".

## 4. Consistency

No differences between blocks, synthesis table and `claims.json` before or after the changes. `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 (was Major) | Only the first points depart; without them one exponential gives a longer time. The conclusions use the 188-repeat range, not this trace. | partly | severity Major to Minor; headline flag removed | Abstract, Sec. 3 p.8 with Fig. 4b, and Sec. 4 state 13–25 µs (center 15.5 µs); 24.7 µs is in neither abstract nor conclusion. Conclusions stand with 25 or 30 µs; what is lacking is a fit window or uncertainty. The verdict stays Partially Supported. |
| C-04 (was Major) | The comparison is best against best: 24.7 µs against 32 µs and 12 µs. | no | verdict Partially Supported to Supported; severity removed; confidence High to Medium | Sec. 3 p.7: 24.7 µs "comparable to the highest values reported for the flux qubit without shunt capacitor [11, 12]". A ratio of 1.3 to the higher of the two, with junctions over ten times larger, fits "comparable"; the missing values are kept as a caveat. |
| E-02 (Major) | Dephasing limit is stated; [10] shows the junction family allows long echo times; "can be adopted" is forward-looking. | partly | answered with evidence; severity kept | The statement in Sec. 3 is not carried into the conclusion (Sec. 4), and no transmon was made. |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-01 rated Major and marked headline | Minor, not headline; added that the departure rests on the first points | 00, 02, group_C, 06 | C-01 | no |
| 2 | C-04 compared typical here with best elsewhere | Supported, with caveat | group_C, ref_11, ref_12, 06 | C-04 | yes |
| 3 | Fit values slightly over-precise | 29–30 µs; fast time 2–2.5 µs | group_C, 05, 06 | C-01 | no |
| 4 | Expected count below 13 µs given as 19–25 or 25 | about 20 from the plotted curve | group_C, 05, 06 | C-06 | no |
| 5 | Figure caption did not describe the figure | rewritten | 06 | C-01 | no |
| 6 | E-02 did not state the authors' best reply | added | group_E, 06 | E-02 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (ref [13]), on which only E-04 (Cannot Evaluate) rests. Published versions of the other sources were not opened; arXiv versions were read.
