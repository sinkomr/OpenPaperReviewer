# Phase 5: Methods deep-dive

## Topic 1: Sample series and replication

**What the paper does.** Five recipes, one per stress; 3-4 resonators plotted from chips carrying 8 (Fig. 3, Table S1). Stress, XRD and transport on separate companion wafers without HF dip (App. B, C).

**What standard practice requires.** Replicates that separate the studied variable from chip and process variation [C-001].

**Assessment.** Gap: stress co-varies with pressure, throw and (for one film) sputter system; no replicate chips; the rule for showing 3-4 of 8 resonators is not stated. Sound: a second stress probe (XRD) and wafer-scale stress spread are given.

**Claims affected.** B-02, C-05.

**What would close it.** Replicate chips, equal-stress different-recipe pairs, and a statement of which resonators were excluded and why.

## Topic 2: Controls

**What the paper does.** Field cooling on the -542 MPa chip; removal of Al stitch bonds on a -371 MPa chip.

**What standard practice requires.** A control where the effect is present.

**Assessment.** Field-cooling test sound and informative. Bond control gap: wrong film, data not shown.

**Claims affected.** D-01, D-03.

**What would close it.** An unstitched -542 MPa chip.

## Topic 3: Model, fitting and an independent refit

**What the paper does.** Sequential fit: loss first with one Tc2nd, then shifts with Tc2nd fixed (Sec. IV.C). Amplitudes per film.

**What standard practice requires.** Loss and shift of one surface-impedance term share a participation factor [C-001]; goodness of fit and residuals reported.

**Assessment.** Gap: the error bars on Qi and frequency shift are fixed fractions with no stated origin; no chi-square, residuals, per-film Tc, fitted TLS amplitudes or floor values; the A = B constraint is not used; Fig. 4b does not match the curves of Fig. 3.

**How the refit was done (this review).** Marker positions and error bars (165 loss and 165 frequency points) and the fit curves were read from the vector paths of Fig. 3; axes calibrated on the gridlines. Resonator frequencies were inferred from the viridis colour (assumed linear over 4.2-6.3 GHz); moving an assumed frequency changes curve-derived amplitudes by a few per cent for B and up to about 20% for the loss amplitude. Gap: Δ(T) = 1.764 Tc tanh[1.74 sqrt(Tc/T - 1)]. Weighted non-negative least squares on Eqs. (2) and (5), grid in Tc. The plotted error bars are used as 1-sigma. They are exactly 8% of Qi, and the larger of 0.1 ppm and 5% of the shift, on every point: assigned values the paper does not explain, so chi-square values and intervals are indicative only. Phase 7 repeated the extraction from the PDF and the fits with separate code and with a numerically solved BCS gap; per-film Tc and misfits agree, while curve-derived B rises by about 20-30% (the tanh form matches the curves better).

Results: common Tc 2.48 K (2.30-2.66), reproducing the paper's 2.4 ± 0.2 K; A = 5.7e-4, 2.2e-4, 4.4e-6, 4.8e-6, 6.7e-6 (-737 to +100 MPa), close to Fig. 4a for the two large values; per-film and shared-amplitude tests as in C-03 and C-05. The loss fit curves of the three weak films were reproduced only to 1-3%, needing amplitudes of about 4.5-7e-6, so the reviewer does not rely on any precise weak-film A.

![Refit summary](figures/refit.png)

*Left: delta chi-square of a loss fit to each film alone against Tc (grey band: the paper's 2.4 ± 0.2 K). Only the -542 MPa film constrains it tightly. Right: amplitudes of Fig. 4 of Paustian et al., arXiv:2609.26714v1, and the reactive amplitudes needed to reproduce the curves of Fig. 3. Redrawn by this review from values read from or extracted from those figures.*

**Claims affected.** C-01, C-03, C-04, C-05, C-06.

**What would close it.** Release of the data and fit code; a joint fit with A = B; per-film and per-resonator Tc.

## Topic 4: Power and TLS

**What the paper does.** Power sweeps at 100 mK, β fixed at 0.5, photon number from Eq. (E1).

**What standard practice requires.** TLS saturation measured and temperature dependence modelled [C-001].

**Assessment.** Sound. The saturation factor of about 0.34 for one film is absorbed in a fitted amplitude. The calibration of line attenuation that fixes the photon number is given only as nominal values.

**Claims affected.** B-05, C-07.

**What would close it.** A table of TLS amplitudes and n_c.

## Topic 5: XRD and stress

**What the paper does.** Poisson likelihood, one versus two Voigts, AIC; Stoney analysis with tile-wise spread.

**What standard practice requires.** Fit parameters and model comparison values reported; unverified judgement.

**Assessment.** Stress measurement sound and cross-checked. Two-peak inference has a gap: no ΔAIC values, one scan shown, no link to the anomaly.

**Claims affected.** A-02, E-02.

**What would close it.** Per-film fit table.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data and analysis code for the main results.

**Assessment.** Gap.

**Claims affected.** C-03, C-04, C-07.

**What would close it.** A repository with S21 fits, temperature sweeps and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Code or analysis repeatable | departs | Topics 3, 6 |
| P-3 | Uncertainties stated | departs | Topic 3; C-03, C-05, C-07 |
| P-4 | Uncertainties propagated | departs | C-05 |
| P-5 | Calibrations described | not enough detail to tell | Topic 4 |
| P-6 | Control where effect absent | departs | Topic 2; D-01 |
| P-7 | Alternatives tested | departs | B-02, E-01 |
| P-8 | Processing steps described | complies | Sec. II.C, App. D-F |
| P-9 | Unprocessed data shown | departs | Fig. 3 shows fitted Qi, no S21 traces |
| P-10 | Robust to fit choices | departs | C-03 |
| P-11 | Evidence matches tier | complies | no tier-3 claim |
| P-12 | Independent lines of evidence | departs | E-01 |
| P-13 | Conclusions match results | complies | E-06 |
| P-14 | Values beyond limits | complies | none seen |
| P-15 | Same samples and values everywhere | complies | B-05 notes a range mismatch |
| P-16 | Numbers recomputable | departs | C-04; A-02 and E-05 agree |
| P-17 | Figures show what text says | departs | B-04 |
| P-18 | Panels show separate data | complies | Figs. 2, 3, S7 |
| P-19 | Independent units stated | departs | Topic 1 |
| P-20 | Effect sizes with uncertainties | departs | C-05 |
| P-21 | Selection disclosed | departs | Topic 1 |
| P-22 | Scatter matches error bars | departs | C-03 |
| P-23 | Loss and shift share participation | departs | C-06 |
| P-24 | TLS saturation handled | complies | B-05 |
| P-25 | Chip variation separated | departs | B-02 |
| P-26 | Field above trapping threshold | complies | D-02 |
| P-27 | Second XRD peak quantified | departs | E-02 |

## Effect on verdicts

No verdict changed. In Phase 7 the severity of D-01 was lowered to Minor and the confidence of C-03 to Medium.
