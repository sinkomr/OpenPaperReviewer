# Phase 5: Methods deep-dive

## Topic 1: Tested configuration

**What the paper does.** Two arrays, 11 of 18 networks, reduced Lyot stop, double-thickness window (Sec. 3).

**What standard practice requires.** State the tested configuration wherever results are summarised (core checklist, internal consistency).

**Assessment.** Gap: the departures from the deployment optics are stated clearly, which is good practice; the two-array scope is absent from the abstract and conclusion.

**Claims affected.** F-03, F-04.

**What would close it.** One sentence in the abstract and conclusion, or a three-array test.

## Topic 2: Cryogenics and thermometry

**What the paper does.** Multiplexed Lakeshore LS372 logging, cooldown record, 8 h stability record (Fig. 9).

**What standard practice requires.** Converting temperature stability into detector signal, as the 280 GHz study did [C-002].

**Assessment.** Sound for slow stability, with a sampled-record limit of about one point per 5 minutes. No thermometer calibration or uncertainty is given; the 80 mK value is not shown.

**Claims affected.** E-03, E-04, E-06, E-08.

**What would close it.** Plot of the 80 mK period and a statement of thermometer calibration.

## Topic 3: Yield, collisions and editing

**What the paper does.** LED mapping, capacitor trimming, physical counts (Table 2), collision projection (Fig. 7), VNA peak finding (Fig. 10).

**What standard practice requires.** Measured loading or Qi beside a yield; a distribution of placement error.

**Assessment.** Sound: the physical-loss accounting is complete and recomputes, and the trimming gain is large and clear. Gap: projections use an expected Qi; no placement-error histogram, although Fig. 6 shows outliers; no Qi from the module cooldown. A found resonance is not a verified detector.

**Claims affected.** C-06, C-07, C-08, F-01, F-02, F-04.

**What would close it.** Histogram of post-trim deviation; Qi distribution from the VNA sweeps already taken.

## Topic 4: Noise

**What the paper does.** One dark witness-chip resonator (Fig. 5).

**What standard practice requires.** Several resonators, stated drive power, matched comparison.

**Assessment.** Gap for the comparative claim; adequate for showing one quiet resonator.

**Claims affected.** C-01, C-02.

**What would close it.** Noise of both capacitor designs at matched conditions.

## Topic 5: Beam mapping

**What the paper does.** 10 Hz source, 7 mm steps, symmetric 2D Gaussian (Sec. 3.1.2, Fig. 11).

**What standard practice requires.** Comparison with design geometry or an independent map [C-004].

**Assessment.** Gap: fits pile up on the scan boundary (the caption says edge positions are poorly constrained), the cut rule is not given, no residuals, no LED-map cross-check although LED maps of these arrays were made for trimming. The 20 cm and 21 cm scan sizes are both quoted. The short measurement time is stated.

**Claims affected.** F-05.

**What would close it.** Residuals against the LED map and the cut rule.

## Topic 6: Fourier transform spectroscopy

**What the paper does.** Two FTS set-ups (NIST, Array 1; Cornell, Arrays 1 and 2), 30 central high-signal detectors per array, d ≈ 4y.

**What standard practice requires.** Frequency uncertainty, spread across detectors, treatment of source spectrum, design band for comparison [C-001].

**Assessment.** Sound: detector selection and its reason are stated, and both arrays are measured through the deployment filters. Gap: no uncertainty; shaded bands undefined; source-spectrum correction unstated (a Rayleigh-Jeans ν² source tilts the response by (375/327)² = 1.3 across the band if uncorrected); ripples of about 20% with different phase in the two arrays undiscussed (the paper's window-fringe expectation would be common to both); Array 2's low edge much more gradual than Array 1's.

**Claims affected.** G-02, G-05, G-06, G-08.

**What would close it.** Uncertainty budget, repeat scans, design edges, a note on the ripple.

## Topic 7: Internal consistency and availability

**What the paper does.** Text, figures and captions throughout; no data or code statement.

**What standard practice requires.** Agreement between text and figures; a data availability statement.

**Assessment.** Gap. Attenuators differ between text and Fig. 3; "Fig. 8" is cited where Fig. 7 is meant (yield); "right panel of Fig. 9" is the bottom panel; "Tab. 2.4" is Table 2; Table 2's total loss 0.34% uses a different denominator from its rows (0.35%); the water line is called "around 320 GHz" in the conclusion while Fig. 12 and [C-001] put it at 325 GHz; no data statement.

**Claims affected.** A-02, F-02.

**What would close it.** Corrections and a data statement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 7 |
| P-2 | analysis reproducible | not enough detail to tell | Topics 3, 5, 6 |
| P-3 | consistent samples and values | departs | Topics 1, 7; A-02 |
| P-4 | numbers recompute | complies | A-04, C-07, F-01; E-07 is marginal |
| P-5 | figures show text | departs | A-02, C-06, E-03 |
| P-6 | separate panels separate data | complies | Figs. 8 and 12 differ |
| P-7 | control comparison | departs | C-02, F-05 |
| P-8 | alternatives tested | departs | C-02, C-04 |
| P-9 | processing described | not enough detail to tell | Topics 5, 6 |
| P-10 | unprocessed data shown | complies | Fig. 10 |
| P-11 | robust to processing | not enough detail to tell | F-01 |
| P-12 | evidence proportional | departs | F-04, F-05 |
| P-13 | conclusions match results | departs | F-03, F-05 |
| P-14 | established limits | complies | cutoffs, backshort consistent |
| P-15 | sample numbers | departs | C-01 (one resonator) |
| P-16 | selection rules | not enough detail to tell | F-05 cut rule; G-02 rule is stated |
| P-17 | scatter fits | complies | E-06 |
| P-18 | uncertainty | departs | Topics 3, 6 |
| P-19 | calibration | departs | Topics 2, 6 |
| P-20 | design edges and plating | departs | G-04, D-02 |
| P-21 | mapping against geometry | departs | Topic 5 |
| P-22 | stability to signal | complies (by citation) | E-08 |

## Effect on verdicts

No verdict changed.
