# Verification log

Done in a fresh context: yes
Web access: yes (sources checked against the copies opened in this run; record lookup with verify_citations.py)

## 1. Sources

No source has a result of error or could not open among those the findings rest on. Two are unverified and are listed because they could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Tanaka, PhD thesis | none | could not open | | keep as unverified; C-03 stays Cannot Evaluate |
| C-009 | Nakai et al., textbook (added in this phase: it was cited but had no entry) | none | could not open | | entry added as unverified |

Valid: C-001 to C-007 (7 sources). Supporting quotations were matched against the arXiv texts; Table 2 (150 GHz: 208 K, 80 K, 14 deg) and the Planck 143 GHz value were read directly. The C-003 quotation was a condensed table row and is now marked with an ellipsis. verify_citations.py reports a year mismatch for C-001, C-002, C-003 and C-005: the references give the journal year and the identifier is the arXiv record; authors and titles agree.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06 pairing | 14 points, ratio 0.94 to 0.85 | 0.942 to 0.848 | values re-read from both rasters, paired by error/value | yes |
| C-06 mechanism | transmission-like | within 0.01 of 1 − T_atm/283 | T_atm = 16.4 + 4.91 PWV from Fig. 6 Jupiter abscissae | yes; added |
| C-05 coupling | 0.49–0.55 | 0.488, 0.545 | 1 − exp(−ln2 (D/30.1)²), D = 29.6, 32.1 | yes |
| C-05 T_A and ratio | 61–138 K; 2.1–4.7 | 61.3, 137.9; 2.08, 4.68 | coupling 0.52 × T_B × 0.92, over 29.5 K | yes (largest disk and driest sky give about 149 K) |
| C-05 T_B needed | 340 K, 470 K | 342, 461–466 K | 163.8/(0.52×0.92); (242−16)/(0.52×0.93) | yes |
| C-03, I-1 phase | "2–6 rad at least", "2–20 rad" | at paper's source temperatures 3.4–18 rad; with coupling 0.55, 1.9–9.9 rad | R(Fig. 6) × (T_tot − T_atm) | no: wording corrected |
| B-06 eight-point fit | −1.95 ± 0.37, χ²ν 0.69 | −1.95 ± 0.37, 0.69; also −0.4 mrad/K² × 4.91 K/mm = −1.96 | weighted least squares | yes |
| B-06 F test | F(3,3) = 3.1, p = 0.19 | 3.07, 0.19 | chi2 1.02 (5 points), 4.13 (8 points) | yes |
| B-06 deviations | 1.2, 1.2, 1.8 σ | 1.15, 1.16, 1.75 | extrapolation with covariance | yes |
| C-02 refit | slope about −9 ± 3 | −9.22 ± 2.95; unweighted −10.15 | seven Fig. 5 points | yes |
| C-01 refit | 49.8, −1.6; 49.3, −1.9 | same | nine Fig. 5 points | yes |
| C-07 Moon refit | 0.21, χ²ν 8.6 | 0.214, 8.56; corrected ordinates 0.209, 8.1 | 15 Fig. 6 points | yes |
| A-02 | 0.30 of sphere | 0.301 | (sin 48.3 − sin 8.3)/2 | yes |
| C-04 | 10.3σ, 2.2σ | 10.27, 2.17 | intercept differences | yes |
| A-08 | 170.1 K | 170.14 | Rayleigh-Jeans equivalent of 173.6 K at 145 GHz | yes |

## 3. Quotations

All 39 claim texts were matched exactly against the paper's text by build_claims.py (39 exact, 0 not found).

## 4. Consistency

claims.json was rebuilt from the blocks after the changes below; the synthesis tables were updated to match. No other differences.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 | The values are computed in the thesis with its own lunar model; only the comparison is used | partly | answered with evidence: phase wording made precise; verdict and Major kept | — |
| C-05 | The footnote gives 163.8/29.5 = 5.6 | yes: a median T_B near 340 K would be needed | none | — |
| C-06 | The mismatch is at most 18% and the conclusions do not depend on it | no | severity lowered (Major to Minor) | Fig. 5 gives the corrected values, all above those of Fig. 6, so the Moon–Jupiter separation of Sects. 4.1–4.2 only widens; the Moon slope is unchanged (0.21) |
| C-07 | The claim is the opposite signs, which every fit variant gives | no | severity lowered (Major to Minor) | Sect. 4.2 and Sect. 5 draw on the signs ("opposite responsivity trends"), which survive the Fig. 5 correction (Fig. 5 values, refit 0.21) and removal of the unmatched point (0.36); the lunar-model doubt is carried by C-10 |
| C-08, C-10 | Fig. 6 shows Moon and Jupiter differ by far more than the errors | yes | none; note that the 37.4 point has no Fig. 5 counterpart and that scatter remains without it | — |
| C-09 | The model is standard KID physics (Ref. 14) | yes: the sign needs a particular tone placement | none | — |
| C-11 | Beam and thermal effects are excluded with data | yes | none | — |
| B-06 | The text calls 4.4 mm a conservative, not physical, limit; error bars are detector scatter, not errors of the median | yes; the F test does not depend on the error scale | none (the break itself is asserted and the fitted slope depends on the cut) | — |
| B-07 | The claim is precision, and Sect. 3.3 says "statistical uncertainty"; Fig. 3 shows the band | no: the finding was about accuracy, which is not claimed | verdict changed in the authors' favour: Partially Supported to Supported, severity none | Sect. 3.3, "predicts the responsivity with a statistical uncertainty better than 20%", and the Fig. 3 band; fit band 8%, about 15% with scatter |
| B-09 | Sect. 3.3 offers the trend-to-scatter ratio as validation and names further tests | yes: that shows detection, not correctness | none; Major follows from the headline rule | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Phase-amplitude range overstated at the low end of the argument (R = 94 at 60 K is 5.6 rad, not 20) | restated as 3–18 rad at paper's temperatures, 2–10 with geometric coupling, above 2π for brighter scans only | group_C, 05_methods, 06_synthesis | C-03 | no |
| 2 | C-06 rated Major | Minor; transmission match added | group_C, 06_synthesis | C-06 | severity |
| 3 | C-07 rated Major | Minor; corrected-ordinate refit added | group_C, 06_synthesis | C-07 | severity |
| 4 | B-07 judged against accuracy | Supported as statistical precision, caveat kept | group_B, 06_synthesis | B-07 | yes |
| 5 | C-05 summary "at most about 140 K" | typically about 100 K, at most about 150 K | group_C | C-05 | no |
| 6 | C-10 did not say that one of its two example points has no Fig. 5 counterpart | stated | group_C, 06_synthesis | C-10 | no |
| 7 | Ref. 29 missing from the citations table; C-003 quotation condensed | entry C-009 added; ellipsis added | citations.json, 06_synthesis | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (Tanaka thesis): origin and definition of the Moon responsivities (C-01, C-02, C-03) and the reach of the priority claims (B-01, B-02). C-009 (Nakai et al.): the content of the lunar model behind the Moon responsivities (C-10 alternative).
