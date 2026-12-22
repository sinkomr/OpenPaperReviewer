# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Xu 2024 (ref 12) | metadata (no abstract in the index either) | could not open | - | kept as unverified; B-02 rests on the paper's own arithmetic |
| C-007 | Yasar 2025 | abstract | valid for the limited use | - | the plotted K value stays unchecked |
| C-009 | Webber 2017 (ref 3) | abstract | could not open (range not in abstract) | - | unverified; the ΔK range is marked so |
| C-010 | ASTM E1820 | metadata | could not open | - | unverified; its content is marked as recollection; script mismatch is the corporate author only |
| C-012 | Scott 2008 | metadata | could not open | - | unverified; DOI corrected (issue written 02) and record now matches |
| C-013 to C-018 | refs 23, 1, 40, 26, 18, 19 | metadata | could not open | - | added: the review mentions them; unverified, and no verdict rests on them |

Added in this phase: C-013 to C-018 (they were mentioned in the review without table entries). Phase 1's record checks of the paper's other background references are not in the table because no statement of the review rests on their content.

Valid: C-001, C-002, C-003 (quotations matched against the abstracts re-read through api.openalex.org), C-004 (quotation found in the downloaded full text), C-006 (quotation found in the downloaded full text), C-007, C-008, C-011 (recorded quotations; C-008 and C-011 not re-opened) (8 sources).

Record lookup (verify_citations.py): matches for all DOIs and the arXiv id except C-002 (rate-limited; title and year matched through OpenAlex), C-014 (rate-limited; unverified anyway), C-010 (above) and a title-wording notice on C-017.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05 peak loads | 9.3, 14.0, 14.6, 15.0, 21.2 N | same | re-read from Fig S3 at 200 dpi | yes |
| B-05 mid-range K | 0.89 mean | 0.89 | F·S/(B·W^1.5)·f, S 20 mm, B 3.5, W 4, f(0.5)=2.66 | arithmetic yes; choice of geometry unfair (row below) |
| B-05 corner K | 1.4-3.2, mean 2.27 | same | B=W=3, f(0.6)=3.77 | yes |
| B-05 photographed bar (new) | mean 1.6-1.8 | 1.76 (B=3.0), 1.60 (B=3.3) | Fig 2c inset: 254 px = 2 mm; W about 420 px = 3.3 mm, a about 242 px = 1.9 mm; f(0.57)=3.37; range 1.51-2.06 for W 3.2-3.4, a/W 0.54-0.60 | replaces "about 0.9" |
| B-02 | 270%, 303% ratios | 2.70, 3.03 | 80/29.66, 90/29.66 | yes |
| B-01 | SD 4.0 and 20 | 3.98, 19.9 | Fig S2 end points as listed in the block | yes |
| C-09 | about 17 minutes | 16.7 min | 10^6 / 1000 Hz | yes |
| C-06 | 42.5 pm/V | 42.5 | 3.4e-4 / 8e6 V/m | yes |
| C-02 | 119% higher | 2.19 | 30/13.7 | yes |
| B-09 | four times 0.5 | 4.0 | (4.2-2.2)/0.5 | yes |

## 3. Quotations

All 30 claim texts were matched against the paper text: 27 exact, 1 (C-06) as words only, 2 (B-01, B-09) not matched. B-01 and B-09 were checked by hand (p.6 and p.7) and are verbatim; the match fails on line-break hyphenation. Some claim texts (A-01, B-05, B-06, D-01) keep the PDF text layer's garbled symbols (for example "𝐾&'" for K_IC and "𝑓!!" for f(00l)). The quoted passages behind C-07, E-02 and B-05 were located at p.8, p.10 and p.6.

## 4. Consistency

claims.json was rebuilt from the registry and blocks with build_claims.py; the synthesis table was updated for B-05 (confidence), C-07 and E-02. No other differences.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-07 (was Critical) | The textured ceramic's low remanence is shown, and the Conclusion claims only that | no | verdict Unsupported → Partially Supported; severity Critical → Major | p.8 on Fig 3e ("no obvious remnant strain ... up to 160 °C") and Conclusion ("low remnant strain"): a narrower form stands and the Conclusion does not use the comparison. The missing random data are still reported |
| E-02 (Major) | The paper says in the next sentence that d33 is slightly lower than the conventional ceramic | partly | severity Major → Minor (rubric: a limitation the paper states) | p.10, sentences after the claim; the Conclusion claims only "good piezoelectric performances", which stands. Verdict stays Contradicted |
| B-05 | The bars were small and deeply notched, as the photographed one is | no | finding rewritten; confidence Medium → Low; verdict and severity kept (headline, dimensions still unreported, loads give less than 2.2) | Fig 2c inset weakens the objection but does not list the bars |
| B-06 | Values outside the ASTM limit are excluded, and an effective toughness is usual for deflecting cracks | partly (hollow points) | none; wording softened to "apparent" | - |
| B-01 | Three- versus four-point is a typing error | yes | none | neither p.6 nor p.15 says which is right |
| B-08 | Fracture surface, crack path and R-curve show deflection directly | yes (deflection accepted) | none | - |
| B-09 | "Up to ~2" is conservative against 0.5 | arithmetic now acknowledged | none | - |
| C-05 | TC is 661 °C and depolarization is reported openly | yes | none | - |
| C-09 | 10^6 cycles without a drop is a common test length | yes | none | - |
| C-10 | It is worded "can be attributed", a hypothesis | yes | none; the Introduction also asserts the toughness link | - |
| C-11 | Transverse d33 and references 7 and 11 support the explanation | yes | none | - |
| D-02 | Pure BiT gives comparable toughness and a d33 in line with textured BiT | yes | none | - |
| E-01 | Worded as "likely" and "to the best of our knowledge" | yes | none | - |
| E-03 | The Results state the two directions exactly (tl toughness, t response) | yes (narrower form stated) | none | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | SENB estimate used mid-range dimensions although Fig 2c shows the bar's size | recomputed with the photographed geometry | group_B, 05, 06 | B-05 | no (confidence lowered) |
| 2 | Headline rated Critical although a narrower form stands | Partially Supported, Major | group_C, 06 | C-07 | yes |
| 3 | Limitation stated by the paper rated Major | Minor | group_E, 06 | E-02 | no (severity) |
| 4 | Scott (2008) DOI did not resolve | 10.1088/0953-8984/20/02/021001 | citations.json | checklist | no |
| 5 | Sources mentioned without table entries; correction notices stated without saying they are registry records | added C-013 to C-018, reworded | citations.json, group_B, C, E, 06 | B-07, B-08, C-02, E-04 | no |
| 6 | "Established in nacre-like alumina" from an unopened source | attributed to the paper's citation | group_B | B-08 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (the 29.66 MPa and 0.6-1.6 baselines), C-009 (the 0.1-0.5 ferroelastic range, B-09), C-010 (what ASTM E1820 requires, B-05 and B-06), C-012 (leakage benchmark in the checklist), C-013 to C-018 (mentions only; the correction notices for references 1 and 23 rest on registry records). No Critical finding and no Contradicted verdict rests on an unverified source.
