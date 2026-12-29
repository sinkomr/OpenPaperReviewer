# Methods deep-dive

Values marked "vector" were computed from the plotted data inside the PDF. The scripts were working files and are not kept; the procedures are given here and in the scrutiny blocks.

## Topic 1: Droplet detection, sizing and length calibration

**What the paper does.** Spinning-disk confocal, 0.66 um pixels; three planes summed; radius from the 1.3 threshold in four directions, mean of the two shortest (SI S2).

**What standard practice requires.** A sizing method tested against a second method or a standard, and consistent units.

**Assessment.** Mostly sound: the steps are described, an intensity-profile fit is said to give similar results, and Fig. 2 radii, Fig. 5 radii and the legend phi_v agree with each other. Gaps: no calibration or threshold-variation figure; Fig. 3A is in pixels labelled um.

**Claims affected.** C-07; A-03, A-05.

**What would close it.** Threshold variation; corrected axis.

## Topic 2: Exponent extraction

**What the paper does.** Guide lines on log-log plots (Fig. 2); window fits of a three-parameter form (SI S3).

**What standard practice requires.** A local slope with its spread, and mass-consistency between size and number (Berry et al. report both [C-001]).

**Assessment.** Gap. The direct slopes are well behaved; the window fit returns exponents up to about twice the log-log slope (B-04). No per-run table. nu (mean 0.17) and mu (mean 0.56) satisfy mu = 3 nu only roughly, partly because phi_v drifts.

**Claims affected.** B-01, B-02, B-04, B-05.

**What would close it.** A table of per-run local exponents.

## Topic 3: Tracking and D(R)

**What the paper does.** Nearest-displacement pairing over 15 min windows, MSD = 4Dt', dilute samples at 10 s frames.

**What standard practice requires.** Correction or bound for localization and exposure errors and for drift [C-014].

**Assessment.** Partly sound. MSDs are linear and the dilute samples extend the range to 2 um. No static-error or drift correction is described; the densest run is drift dominated (gamma 0.1), which the text states. Removing non-pairing tracks could bias D low for fast small droplets.

**Claims affected.** E-01, E-02.

**What would close it.** Immobilized-droplet noise floor; subtraction of mean displacement.

## Topic 4: Theory and the kernel

**What the paper does.** 2D diffusion-to-capture with 3D volume (SI S5).

**What standard practice requires.** Stated validity range and formulas that match those used.

**Assessment.** The derivation is sound apart from the factor 1/2 in beta. Treating the logarithm as weak is only approximate in the measured range. Coverage up to 52% is outside a dilute mean-field picture. A parameter-free integration made for this review supports the model (D-01), which is a stronger test than the paper's Fig. 4.

**Claims affected.** D-01 to D-05, E-03.

**What would close it.** Corrected S11; local exponents; fit of N(t) with measured D(R).

## Topic 5: Size distributions

**What the paper does.** Dynamic scaling, comparison with simulation and Smoluchowski curves (Fig. 3).

**What standard practice requires.** Moments with uncertainty when shape is claimed.

**Assessment.** Collapse is convincing by eye; the data match the 2D-3D width. Skewness was not quantified and the symmetry contrast does not hold. The printed closed form is not the plotted curve.

**Claims affected.** C-01 to C-08.

**What would close it.** A table of CV and skewness; the plotted expression.

## Topic 6: Controls, replication and availability

**What the paper does.** Two gaps, two coatings, ten volume fractions, a second chemistry, dilute samples.

**What standard practice requires.** A control without the effect, replicates, open data.

**Assessment.** The range of conditions is a strength. No 3D (bulk or density-matched) measurement of the same droplets; one run per condition; coating confounded with particle type; no data or code statement; the Supplementary Movies were not available.

**Claims affected.** A-04, A-05, D-01, F-01.

**What would close it.** A density-matched control; data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties stated and carried | departs | A-05, C-06, E-02 |
| P-3 | Length calibration consistency | departs | C-07 |
| P-4 | Control without confinement | departs | D-01, Topic 6 |
| P-5 | Alternatives tested by measurement | not enough detail to tell | A-01, F-01 |
| P-6 | Fit forms robust | departs | B-04, D-03 |
| P-7 | Independent lines of evidence | complies | D-01, E-01 |
| P-8 | Conclusions match scope | departs | F-01, E-03 |
| P-9 | Values recompute | departs | D-04, B-05, A-02 |
| P-10 | Figures show what text says | departs | C-02, C-04, C-08 |
| P-11 | Replicates | departs | A-05 |
| P-12 | Scatter fits measurement; curves marked | complies | C-05, E-04 |
| P-13 | Exponents against volume conservation | departs | A-03, B-05 |
| P-14 | MSD error and drift correction | departs | Topic 3 |
| P-15 | Mean-field validity | departs | D-02 |
| P-16 | Simulation coverage and parameters | departs | D-06 |

## Effect on verdicts

No verdict changed.
