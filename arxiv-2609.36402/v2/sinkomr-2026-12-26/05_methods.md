# Methods deep-dive

## Topic 1: Sample series and preparation

**What the paper does.** Five flux-grown films on NdGaO3, one per nominal Ca content (p. 10; Table S1).

**What standard practice requires.** A single-variable series, or a bound on the effect of other variables; Jc and creep can depend on thickness [C-007], not always strongly [C-015].

**Assessment.** Gap. Thickness runs from 15.7 to 45.9 um with the undoped film thickest; normal-state resistivity differs between films (Fig. S1); Ca content is not measured; no XRD is shown.

**Claims affected.** B-01, B-02, D-01, F-03, F-04.

**What would close it.** Two or more films per composition at matched thickness, EDS or ICP composition, XRD.

## Topic 2: Magnetometry and Jc

**What the paper does.** Loops at 100 Oe/s, reversible background taken as the branch average, Bean formula for a rectangular plate with measured dimensions (pp. 5, 10; Figs. S6, S7; Table S1).

**What standard practice requires.** The same, with dimensional uncertainty carried through.

**Assessment.** Sound: the formula and Table S1 reproduce the plotted values (checked for 0 % and 2.5 % at 1.8 K), raw loops are shown, and the background treatment removes the paramagnetic substrate signal. Gap: the dimension uncertainties (thickness up to about 11 %) are not carried into Jc ratios.

**Claims affected.** B-01, B-03.

**What would close it.** Error bars on ratios.

## Topic 3: Creep measurement and analysis

**What the paper does.** One-hour relaxation after a 1-2 T sweep; a time offset chosen to maximize the linear correlation; S from ln m versus ln t; mu from ln(T/S) versus ln(1/J) (pp. 10-11, 15; Fig. S8).

**What standard practice requires.** The same conventional protocol; uncertainties on S and mu, and a statement of how much the fitted offset moves S.

**Assessment.** Largely sound: the critical state is verified against the loop and raw data are shown. Gap: no uncertainties; U0 is never separated from the glassy term, so no field exponent nu is measured.

**Claims affected.** D-01, D-04, D-05.

**What would close it.** Uncertainties on S; a fit of U0(B).

## Topic 4: Transport, Hc2 and derived quantities

**What the paper does.** rho(T) up to 9 T, Tc2 at 0.8 rho_n, WHH with alpha = 0 to T = 0; lambda from literature powders, interpolated and extrapolated; Jd from Eq. 1 and Gi (Table I; Figs. S1-S4).

**What standard practice requires.** Sensitivity to the criterion, uncertainties, and inputs measured on the samples where possible.

**Assessment.** Gap. The extrapolation spans most of the temperature axis; the x = 0 lambda matches a paper other than the one cited [C-001]; no uncertainty is propagated.

**Claims affected.** F-01, F-02, F-03.

**What would close it.** Higher-field data, several criteria, measured lambda or a stated uncertainty band.

## Topic 5: Microscopy and mechanism

**What the paper does.** STEM, TEM and SAED of the 7.5 % film (Fig. 2, Fig. S5).

**What standard practice requires.** For a mechanism claim, defect densities across the series and a pinning estimate or angular Jc.

**Assessment.** Sound for identifying the faults in that film; gap for any trend with x or any link to the Jc(B) exponent, which other strong-pinning models also produce [C-006].

**Claims affected.** B-05, B-06, B-07, C-02, C-03.

**What would close it.** Plan-view and cross-section counts at x = 0 and 0.10; Jc(theta).

## Topic 6: Data availability

**What the paper does.** Origin project files on Mendeley Data (DOI 10.17632/5tvtjh8nmz.1).

**What standard practice requires.** A repository with an identifier.

**Assessment.** Sound as stated; contents not opened in this review (host blocked), so completeness is not checked.

**Claims affected.** None.

**What would close it.** Nothing further.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and analysis available | complies | Topic 6 |
| P-2 | uncertainties stated and propagated | departs | Topics 2-4 |
| P-3 | instrument and dimension calibration | not enough detail to tell | Topic 2; thickness method not described |
| P-4 | only Ca varies | departs | Topic 1; claim B-02 |
| P-5 | alternatives tested by measurement | departs | Topic 5; B-06, D-04 |
| P-6 | background and fit choices robust | not enough detail to tell | Topics 2-4 |
| P-7 | evidence proportional to claims | departs | B-02, F-04 |
| P-8 | internal consistency and recomputation | departs | A-03, D-02, G-02 |
| P-9 | replicate films | departs | Topic 1 |
| P-10 | matched thickness | departs | B-02 |
| P-11 | mechanism beyond the exponent | departs | B-05, B-06 |
| P-12 | cited geometry matches experiment | departs | B-06 |
| P-13 | S versus Gi inputs and extrapolation | departs | F-03 |
| P-14 | Hc2(0) constrained by data | departs | F-01 |
| P-15 | defect statistics across compositions | departs | C-02 |

## Effect on verdicts

No verdict changed.
