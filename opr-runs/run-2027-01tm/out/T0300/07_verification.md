# Verification log

Done in a fresh context: yes
Web access: yes

Sources read in the earlier phases were checked against the copies downloaded in this run. Published-year and DOI records were looked up with `verify_citations.py`.

## 1. Sources

No source has the result error.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 to C-027 | Background references of the paper listed in Phase 1 (refs. [1]–[7], [9], [12]–[14], [22], [49]) and the erratum to [7] | metadata | could not open (not opened: record check only) | none | kept as unverified; no finding rests on them |

Valid: C-001, …, C-013 (13 sources). Each recorded quotation was found in the downloaded text. Statements behind Critical, Major or Contradicted findings were also checked in the source: C-001 (ferromagnetism at ν ≈ −0.45, Figs. 1e and 2b), C-005 (CDW diagnostic and clusters), C-006 (v1: ferromagnetic CDW, band mixing), C-008 (non-uniform momentum-space density). Record mismatches for C-007, C-008, C-011, C-012, C-013 and the [7] erratum were year differences between preprint and publication; the published records match.

Background references that Phase 1 names only as number ranges and says were not checked are not in `citations.json`: the review attributes nothing to them. The benchmark sources of the core checklist cards are not cited by the review.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-03, I-1 | guides move 13.2 and 13.3 px over 4 T | 13.1 and 13.3 px | fitted slopes 0.02160, 0.02189 px/px × 606 px (four panel pitches) | yes; 13.2 corrected to 13.1 |
| E-03, I-1 | 2.5×10^10 cm^-2/T | 2.46 and 2.49×10^10 | 13.1/133.25 and 13.3/133.25 ×10^12 ÷ 4 T | yes |
| E-03 | eB/h = 2.42×10^10 cm^-2/T | 2.42×10^10 | 1.602e-19/6.626e-34 | yes |
| E-01, I-1 | C = 1/3 moves 3.2×10^10 cm^-2 at 4 T, about 4 px | 3.22×10^10; 4.3 px | 9.67×10^10/3 | yes |
| E-01, I-1 | guide starts at n ≈ −1.70 | −1.70 (−1 guide −3.76) | pixel fit against axis ticks | yes; interpretation corrected (neutrality at −0.7) |
| A-03 | markers in Figs. 1(c), 1(d), 2, 4(a) | 1.38/3.32, 1.61/4.22, 1.18/3.70, 1.70/3.76 | pixel positions against axis ticks | yes, within ±0.05 |
| A-03 | moiré density 3.4–3.9, θ 3.4–3.7° | 3.1–3.9, 3.3–3.7° | distances from neutrality | no; corrected |
| E-02 | estimates of the −1 position scatter by 0.1–0.4×10^12 | 0.1 to 0.4 | reconstructed line cuts | yes |
| B-02 | Fig. 1(c): step at −1, nothing at −2/3, change of slope at −1/3 | same | reconstructed intensity and peak-energy cuts | yes |
| E-01 | no minimum or energy jump on the −1/3 guide at 1–3 T | same | line cuts with guide dashes removed | yes |

The overlay `figures/fig4a_slope.png` was measured: the green line starts on the "−1/3" guide and has 0.32–0.34 of its slope. The caption now says who drew which line.

## 3. Quotations

All 36 claim texts were matched against the paper's text. 33 matched exactly; C-02 and D-05 matched as words and E-01 did not match. All three were checked by hand and are verbatim: a page break, a line break and a hyphenation ("out-ofplane") caused the misses.

## 4. Consistency

`claims.json` was built from the registry and the blocks after the corrections. The synthesis table was updated to the same values.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | The n axes are offset between data sets; from neutrality the Fig. 4(a) guides are at 1:3, and Fig. 2 agrees with 3.59 | no | severity lowered (Major to Minor) | Fig. 2(a), (b): labels at 1.20, 2.47, 3.72 fit 3.59. Fig. 4(a): neutrality gap at n ≈ −0.7. The filling assignments behind the conclusions stand; the quoted density needs a correction or uncertainty |
| B-02 | The −1 feature is clear and there is a weak change at −1/3 | in part | verdict lowered (Unsupported to Partially Supported) | Fig. 1(c): step and blueshift at −1. That narrower statement holds; −2/3 and −1/3 do not, so Major stays |
| D-08 | The main device shows the result; Fig. S4 exists and was not supplied to the reviewer | no | severity lowered (Major to Minor) | Figs. 2(b), 2(c), 3(e), 3(f) carry the claim; p. 10 cites Fig. S4. A source the review could not see narrows no conclusion |
| E-03 | The guides are eye guides; fitted slopes are in Fig. S5 | in part | verdict lowered (Contradicted to Unsupported), confidence High to Medium | Fig. 4 caption ("eye guides"); pp. 11–12 (Fig. S5). The drawing cannot refute a fitted slope, but nothing available shows the difference; Major stays |
| G-05 | −1 has a PL feature, a loop and a guide with the C = 1 slope; −2/3 is established elsewhere | in part | verdict lowered (Unsupported to Partially Supported) | Figs. 1(c), 2(f), 4(a). The −1/3 part is still not identified, so Major stays |
| E-01 | Fig. S5 holds the positions and fit; the guide is correctly placed | in part | verdict and severity kept; wrong placement statement removed | — |
| E-02 | As E-01 | yes, supplement noted | none | — |
| E-05 | "Qualitatively consistent"; the introduction mentions linear evolution | yes | none | — |
| G-01 | The title says "optical signatures"; transport is named as the next step | yes | none | — |
| G-07 | The sentence says "support an interpretation" | yes | none | — |
| F-03 | Uniform occupation is common supporting evidence | yes | none | — |
| F-05 | A single-band ED is standard as support | yes; the narrower form is stated | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review said the "−1/3" guide is not at −1/3 and compared 1.70 with 1.20, without noticing that the Fig. 4(a) n axis is offset | Statement removed; offset and 1:3 placement stated | 00, 03 (A-03, E-01), 05, 06 | A-03, E-01 | no |
| 2 | A-03 rated Major | Minor; density range and summary rewritten | 03, 06 | A-03 | severity |
| 3 | D-08 rated Major on an unavailable supplement | Minor; issue I-5 removed | 03, 06 | D-08 | severity |
| 4 | E-03 rated Contradicted from eye guides | Unsupported, Medium confidence | 03, 06 | E-03 | yes |
| 5 | B-02 and G-05 rated Unsupported though part holds | Partially Supported, narrower statement given | 03, 06 | B-02, G-05 | yes |
| 6 | F-04 did not say which density [C-008] calls non-uniform | Momentum-space occupation stated | 03 | F-04 | no |
| 7 | Figure caption did not say the reviewer drew the green line from the guide's start | Caption rewritten | 06 | E-03 | no |
| 8 | C-02 named only Extended Data Fig. 2 for Cai et al. | Figs. 1e and 2b added | 03 | C-02 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 to C-027, on which only the statement that their bibliographic records match (and that [7] has an erratum) rests. Figs. S1–S5 were not available.
