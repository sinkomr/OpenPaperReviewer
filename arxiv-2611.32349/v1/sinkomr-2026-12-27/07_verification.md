# Verification log

Done in a fresh context: yes
Web access: yes (some publisher and reference hosts refused or outside the network settings; left unopened)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Jeffries et al. 2015 | metadata | could not open | none | no verdict rests on it |
| C-005 | Golitsyn et al. 2019 | metadata | could not open | none | B-08 stays Cannot Evaluate |
| C-006 | Takahashi, Tadokoro 1973 | metadata | could not open | none | B-08 stays Cannot Evaluate |
| C-007 | He et al. 2024 | metadata | could not open | none | listed only |
| C-009 | XPCS preprint (doi:10.21203/rs.3.rs-4619225/v1) | metadata | error | misattributed | first author and year of the preprint record corrected; stays unverified |
| C-010 | NIST water table | none | could not open | none | no verdict rests on it |
| C-011 | Le Caër 2011 | none | could not open | none | yield stays marked as recollection; C-07 and C-08 do not rest on it |

Valid: C-001 (data-record description, abstract), C-002, C-003 (3 sources). Record lookup: C-001 to C-007 match. C-002 and C-003 were recorded as abstract, but their quotations are from the body; the text was read and access set to full_text.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 photon energy | 1.29e-15 J; 1.13e-15 J = 7.05 keV | 1.290e-15; 7.05 | 8050 × 1.602e-19 | yes |
| A-03 top dose rate | 1.52e3, 1.74e3, 4.3e2 Gy/s | 1524, 1739, 435 | Eq. 2, f = 2.40e10 s^-1, A = 1e-4 or 4e-4 cm² | yes |
| A-02 | 7.08e3 to 7.22e3 | 7080 to 7222 | rate / 0.7^N | yes |
| B-06 slopes (vector, Fig. 3B) | -0.22, 0.00, -2.36, -3.41, -3.39 | same | marker positions | yes |
| B-06 m/D | -9.0, 0, -5.8, -4.1, -2.0 e-8 | same | m × 1e-5 / D | yes |
| C-02 SAXS ratios (vector, Fig. 2) | 1.37/1.16/1.28; 1.45/1.27/2.03; 1.78/1.37/2.73 | same | last/first curve from log axis | yes |
| C-01 | 2.0, 2.7, 3.0 | 2.03, 2.73, 3.02 | as above | yes |
| B-02 peak fall | 0.22, 0.27 | 0.215, 0.26 | last minus first block | corrected |
| B-04 low-q band | 0.085, 0.008, 0.003 | 0.084, 0.008, 0.003; 409 maximum 0.016 | 1.22-1.55 band | yes, wording refined |
| A-05 shifts at 0.4 MGy | -0.022, -0.019, -0.009 | same readings | Fig. 3A at plotted times | yes; reference-block caveat added |
| D-02 cuts at 409 (Fig. 4) | 1.160/1.168/1.165 at 1-3 s | 1.170/1.184/1.184 | legend markers had been averaged in | no, corrected |
| D-04 C at 100 s | 1.136, 1.116, 1.117, 1.137 | same | vector | yes |
| D-05 cuts at 1704, 300 s | 1.138, 1.146, 1.143, 1.140 | same | vector | yes |
| E-03 delay window | 701 s to t_w 350; 350 s at 700 | 701 points for t_w 100-350, 351 for 700 | Fig. 5A markers | yes |
| E-03 fit argument | drop 0.028; β near 0.3, baseline 0.88 | 0.0282; β 0.29, baseline 0.87 | c = 0.0282/[1 - exp(-2 × 0.051)] = 0.29; B = 1.156 - c | corrected |
| C-07 H2 estimate | 0.02-0.08 mol/L | 0.019-0.080 | 4.7e-8 mol/J × 0.41-1.70 MGy (yield unverified) | yes |

Fig. 5A curves are offset vertically (about 0.002 per step); the drop within one curve is unaffected.

## 3. Quotations

Claim texts matched by `build_claims.py --paper`: 31 exact, 3 ignoring numbers and symbols (B-05, B-08, C-01), 2 not found (A-03, B-04), of 36. A-03 (hyphenated line break) and B-04 (sentence split by Fig. 2 across pp. 4-5) are verbatim on reading the text. The quotations behind the Critical and Major findings were compared with the text extraction by reading it. Source quotations for C-002 and C-003 were found verbatim.

## 4. Consistency

No differences after `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-06 | The body hedges ("might", "perhaps", "potential") and XPCS is consistent | partly | reply added; stays Critical | — (abstract still says "indicating") |
| C-07 | The fall is beam induced (98 Gy/s stable), so water has left the spot | no | verdict lowered, severity lowered to Major | Fig. 2 top row; sealed cell p6; "a decreasing amount of water" p5. A narrower statement stands: water is lost from the spot. Expulsion by the network does not |
| A-03 | Only ratios are used | yes | none | — |
| A-05 | Low-flux series isolate beam effects from ageing | no | Partially Supported, Minor | p3-4, Fig. 2 left, Fig. 4 left; dose-rate question stays under B-07 |
| B-04 | A falling water tail hides a rise at 409 | partly | none (no rise is visible in the data as shown) | — |
| B-06, B-07 | Saturation at high rate | yes | none | — |
| C-02, C-05 | The text stresses 1704 at large q | yes | none | — |
| C-08 | The abstract claims only ionizing radiation | no | Partially Supported, Minor | Abstract; p6 excludes heating and drying |
| D-02 | A fast decay is fitted at 1704 | no | severity Minor | Fig. 5A-B, p7; the abstract's fast process does not rest on 409 |
| D-04 | The faster loss at 300 s is the later "drastic change" | no | severity Minor | p6; D-05 carries the conclusion |
| D-05 | "Overall" refers to the late state at 835 | yes | none | — |
| D-06, E-05 | Heterodyne and stress are offered as possibilities | yes | none | — |
| D-08, E-03 | Interpretive or secondary | yes | none (Major kept: main dynamic interpretation and only quantitative XPCS trend) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-07 overstated; "large fall" of unknown size | narrowed, rewritten | group_C, synthesis, claims | C-07 | Unsupported/Critical to Partially Supported/Major |
| 2 | "Dose and dose rate never separated" was wrong | dose, rate and elapsed time not disentangled | group_A, synthesis | A-05 | Unsupported/Major to Partially Supported/Minor |
| 3 | Legend markers in Fig. 4 averages | values corrected | group_D, synthesis | D-02 | severity Major to Minor |
| 4 | D-04 counter-evidence does not test the first 100 s | restated | group_D, synthesis | D-04 | severity Major to Minor |
| 5 | C-08 verdict despite a standing narrower form | re-rated | group_C, synthesis | C-08 | Unsupported/Major to Partially Supported/Minor |
| 6 | Baseline, peak fall, low-q wording | 0.87, 0.26, "marginal" | group_B, group_E, synthesis, 00 | E-03, B-02, B-04 | no |
| 7 | Access levels of C-002, C-003; C-009 record | corrected | citations.json, ref_26, ref_28, synthesis | D-06, E-05 | no |

Final sweep: C-009 supports no statement; no other source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 (origin of Eq. 2; none depends), C-005 and C-006 (B-08 indices), C-007 and C-009 (reference list only), C-010 (water attenuation coefficient, a side remark in A-03), C-011 (radiolysis H2 yield, a stated hypothesis in C-07 and Methods topic 4).
