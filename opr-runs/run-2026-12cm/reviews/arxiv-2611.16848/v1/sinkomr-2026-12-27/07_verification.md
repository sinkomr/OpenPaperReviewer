# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Jeżowski et al., J. Phys. D 20, 1500 (1987), ref. 71 | metadata | could not open (record only) | — | added to the table (it was mentioned without an entry); unverified; nothing but its title is relied on |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008 (7 sources). Records: the lookup gave "matches" for these seven before C-007 was added (C-001's title was compared by hand, the record's title carries MathML); C-007 was confirmed by a Crossref title search. C-001, C-005 and C-008 quotations were rechecked in the downloaded preprint text; C-002, C-003, C-004 and C-006 pages were fetched again. The fetch tool answers through a summarising model, and several pages had been read only in part, so statements about what a page does not contain are limited to the text read.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, I-1 | perylene 1.07 ± 0.85; others 1.26 ± 0.69, 1.60 ± 0.89, 2.54 ± 0.82 | same | Hmax − c3, quadrature of 10% of each | yes |
| B-05 | 58, 19.5, 30, 29, 7.4, 9.8% | same | (Hmax − c3)/c3 | yes |
| B-12 | Tmax ≈ 6.4 K on Fig. 4a | 6.40–6.43 K at nine points | T on Fig. 3b / x on Fig. 4a, 600 dpi | yes |
| D-05 | 1.3×10⁻³ and 4×10⁻⁴ W/K | 1.30×10⁻³, 3.9×10⁻⁴ | 4εσT³·πdL; κπd²/4L | yes |
| D-02 | maximum/minimum 1.41, 1.23, 1.13 | 1.41, 1.23, 1.12 | Eq. (3) | yes (coronene about 12–13%) |
| D-04 | 12, 18, 36, 41, 46% | 12.5, 17.7, 36.4, 41.2, 46.0 | Eq. (3) at 300 K | yes |
| D-07 | 0.008–0.011; 135 K, 0.007 | 0.0078–0.0115; 134.8 K, 0.0070 | κC(144 K); line of ln κ0 on E | yes |
| E-01 | −0.21, +0.31, −0.42, −0.61, −0.64 | same; −0.02 with 32.0 | Pearson | yes |

Figure readings behind Major findings were redone: Fig. 3a and Fig. 4b at 600 dpi, Fig. 2a at 600 dpi, Fig. 6 from the embedded raster (592 × 257 pixels).

## 3. Quotations

All 36 claim texts were matched against the non-layout text: 33 exact, 2 as words only (D-04, F-05: line breaks and reference numbers; checked by hand, verbatim), 1 not found by the script (B-02: a hyphenated line break; checked by hand, verbatim).

## 4. Consistency

No difference found between blocks and synthesis table before the corrections below. claims.json was rebuilt from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | The stated 2% is precision; the mismatch is confined to the bottom of the PPMS range | partly | answered with evidence: perylene and pyrene added, which enter the scaling | — |
| B-01 | The paper calls two maxima weakly resolved | yes | none: the Conclusion still says all six | — |
| B-02 | Coronene and corannulene follow closely; the caption says consistent within resolution | partly; the block had perylene following down to x = 0.4, which the figure does not show | block corrected; verdict and severity kept | — |
| B-08 | The claim says "fitted", and the next sentences call the peak weakly resolved | no | verdict Unsupported → Partially Supported; severity Major → Minor | p.3 Results ("peak positions should therefore be regarded as weakly resolved"), Discussion p.9, Conclusion (four compounds only for the scaling); the "all six" sentence is rated under B-01 |
| B-09 | The text under the table states the refit outcome; a wrong table was typeset | no | severity Major → Minor; verdict kept | Supp. 1.5, paragraph after Table 1, and Discussion p.9 ("instability of some parameters under independent refitting"); replacing the table changes no conclusion |
| B-10 | Methods say the errors were propagated; Table 1 gives ±10% | partly | answered with evidence (Supp. 1.5 on the ±10%); kept | — |
| D-05 | Shields suppress heat loss (p.12); corannulene in the same setup is flat; the term is called phenomenological and its assignment tentative (p.7) | partly | block reworded: the reply answers a common leak for the three large rises, not for the two small ones or the model dependence; Partially Supported and Major kept (a narrower headline claim is Major) | — |
| F-02 | The Discussion says pellet structure was not established; ordered crystals in the literature show such anomalies | yes | none: the Conclusion says "demonstrate" for these samples | — |
| F-03 | The abstract says packing is not isolated as sole cause | yes | none | — |

Contradicted verdicts: A-01, B-07, B-12 and C-03 rechecked and kept (Supp. 3.7 qualifies C-03's sentence but does not make the range bracket 86.4 cm⁻¹). E-01 and F-04 changed (section 6).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 4b reading: perylene said to follow the cosine from x = 0.4; its filled points there read ≈0.05 against ≈0.35 | narrowed the range; described the departure | group_B, synthesis, extraction | B-02 | no |
| 2 | Calorimeter mismatch listed for three compounds | five compounds | group_A, methods, extraction, synthesis | A-02, B-01, B-02 | no |
| 3 | B-08 severity and verdict (defence pass) | see section 5 | group_B, synthesis | B-08 | yes |
| 4 | B-09 severity (defence pass) | see section 5 | group_B, synthesis | B-09 | severity only |
| 5 | D-05 did not separate the large rises from the small ones; shields not mentioned in the synthesis | see section 5 | group_D, synthesis | D-05 | no |
| 6 | E-01 rested on 32.0 cm⁻¹ not being pentacene's strongest band; it is the highest peak in the raw spectra (Supp. Fig. 7), and the paper does not say which was used | Contradicted → Partially Supported | group_E, synthesis | E-01 | yes |
| 7 | F-04 used a source on disorder at room temperature and above against a statement about low-temperature samples | Contradicted → Unsupported | group_F, synthesis, ref_39, citations | F-04 | yes |
| 8 | Missed: corannulene κ has no points between about 130 and 290 K | noted | group_D, methods, extraction, synthesis | D-05, D-06 | no |
| 9 | Ref. 71 had no citations entry | added as C-007, unverified | citations, synthesis, methods | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (only the remark that the cryostat paper's title covers 80–300 K). C-008 was read in abstract only. The pyrene transition below 110 K is C-003's report of earlier work that was not opened (D-05, F-03, synthesis I-3).
