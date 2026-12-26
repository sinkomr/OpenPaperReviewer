# Methods deep-dive

## Topic 1: noise injection and thermal-occupation calibration

**What the paper does.** Amplified Johnson noise through the drive line; occupation from Ramsey, Hahn-echo and pi-pulse dephasing with numerical simulation at low power, extended with the measured noise-power map, and from the cavity characteristic function [C-001] (App. C, Fig. 7). Hahn-echo values are used throughout.

**What standard practice requires.** Independent methods compared quantitatively where they overlap, and their spread carried into the uncertainty.

**Assessment.** Four methods and a measured power map are a strong design. Gap: the only simulation-free method reads 25–40% low at 15–18 dB, the text reports general agreement (noting limited fidelity of that method at high occupation), and results use the highest family.

**Claims affected.** A-02, A-03, B-03, B-04, C-03, C-04, D-06.

**What would close it.** Publish the calibration values and uncertainties per attenuation, the beta-amplitude calibration, and an explanation or error budget for the offset.

## Topic 2: single-quadrature protocol

**What the paper does.** ECD cat interferometer with echo; fringe fitted against the displacement; Fisher information from the fit (Eq. H1; Figs. 2, 11).

**What standard practice requires.** Fit uncertainties propagated to the Fisher information and to ratios.

**Assessment.** Sound measurement: fringes are resolved at every occupation up to the highest, and the raw fringes are shown. Gap: no error bars on Fig. 2d or on the 130x and 10x factors. A cosmetic point: the definition of theta after Eq. (G20) does not match the derivation by factors of two.

**Claims affected.** B-02, B-03.

**What would close it.** Error bars from resampling the shots.

## Topic 3: ideal baselines and analytic theory

**What the paper does.** Compares with lossless homodyne, number-resolving detection, heterodyne and SU(1,1) (Apps. D–F).

**What standard practice requires.** Baselines stated with formulae and computed reproducibly.

**Assessment.** The estimation baselines are right: homodyne 2/(nth+1/2), counting 1/[nth(nth+1)], and Theorem 2 checked numerically; comparing with ideal detectors is demanding. Gap: the heterodyne classification curve cannot be reproduced from the paper's model, no formula or code for it is shown, and the class-B sampling distribution is only implied by Fig. 14a (D-03 table).

**Claims affected.** D-03, D-04, D-06, D-07, E-03.

**What would close it.** State the class distributions, give the Bayes expression, release the code, redraw Fig. 4c.

## Topic 4: circuit training, depth selection and statistics

**What the paper does.** Circuits trained in simulation and run at depths 1–5 and up to 10; best depth quoted at each occupation (Figs. 3, 4).

**What standard practice requires.** Shot numbers, the meaning of error bars, and depth chosen independently of the quoted data.

**Assessment.** Training in simulation keeps the experiment free of closed-loop tuning. Gaps: classification shot number and test-set size are not given; the meaning of the Fig. 4c error bars is not given; advantage factors take the best of several noisy points; the Fig. 14b caption says output probabilities are roughly independent of occupation below 10, but for N = 4 and 5 one class probability falls from about 0.65 to 0.40 between 0.1 and 10.

**Claims affected.** C-03, C-04, D-05.

**What would close it.** A statistics paragraph and held-out depth selection.

## Topic 5: resource accounting for comparisons

**What the paper does.** Compares at equal number of sensing rounds, and at equal cavity photon number against SU(1,1).

**What standard practice requires.** The resource stated for each comparison, with time per round where rate claims are made.

**Assessment.** Equal-rounds comparisons are clear. Gap: the classifier's probe photon number is not given; SU(1,1) is counted on the idler alone; no time-per-round accounting supports the dark-matter scan-rate remark.

**Claims affected.** E-03, E-05.

**What would close it.** A table of photon number, duration and reset time per protocol.

## Topic 6: availability

**What the paper does.** States that data are deposited at Zenodo; supplementary appendices are included in the arXiv PDF.

**What standard practice requires.** Data and analysis code sufficient to reproduce figures.

**Assessment.** The deposit could not be opened in this run (the host is blocked by the network policy), so its contents are unknown.

**Claims affected.** None.

**What would close it.** Not applicable to the paper; a reader should check the deposit for baseline code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | not enough detail to tell | Topic 6 |
| P-2 | Analysis reproducible from description | departs | claim D-03; Topic 3 |
| P-3 | Uncertainty on headline quantities | departs | claim B-03, C-03; Topic 2 |
| P-4 | Occupation uncertainty in advantage factors | departs | claim B-03; Topic 1 |
| P-5 | Calibrations described | complies | Topic 1 |
| P-6 | Reference and chance-level controls | complies | claim A-05, D-05 |
| P-7 | Protection against selection | departs | claim C-03; Topic 4 |
| P-8 | Alternative explanations of advantages | departs | claim A-02, D-06 |
| P-9 | Processing steps stated | not enough detail to tell | Topic 4 |
| P-10 | Unprocessed data for headlines | complies | claim B-02; Topic 2 |
| P-11 | Robustness to fit choices | not enough detail to tell | Topic 2 |
| P-12 | Evidence proportionate to claims | departs | claim E-01 |
| P-13 | Independent lines of evidence | departs | claim A-03; Topic 1 |
| P-14 | Abstract scope matches results | departs | claim E-01 |
| P-15 | Plotted values respect known limits | departs | claim D-03 |
| P-16 | Consistent values and names | departs | claim C-03; Topic 2 |
| P-17 | Quoted numbers recomputable | departs | claim D-04, D-07 |
| P-18 | Figures match the text | departs | claim C-01; Topic 4 |
| P-19 | Separate panels are separate data | complies | Topic 2 |
| P-20 | Shot numbers stated | departs | claim D-05; Topic 4 |
| P-21 | Conclusions use uncertainties | departs | claim D-05 |
| P-22 | Comparisons and choices disclosed | not enough detail to tell | Topic 4 |
| P-23 | Scatter matches shot noise | not enough detail to tell | Topic 4 |
| P-24 | Occupation methods agree | departs | claim A-02; Topic 1 |
| P-25 | Heterodyne baseline is optimal | departs | claim D-03; Topic 3 |
| P-26 | Intensity baselines at quantum limit | complies | claim C-03; Topic 3 |
| P-27 | ECD behaviour at large occupation | complies | claim A-04; Topic 2 |
| P-28 | Ideal circuit values consistent | departs | claim C-05 |

## Effect on verdicts

No verdict changed in Phase 5. Changes made in Phase 7 are logged in 07_verification.md.
