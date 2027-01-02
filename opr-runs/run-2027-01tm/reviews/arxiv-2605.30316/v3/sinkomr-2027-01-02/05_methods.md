# Phase 5: Methods deep-dive

## Topic 1: SQUID-on-tip magnetometry by gate modulation

**What the paper does.** ΔB between a point and a reference gate setting; δB by small modulation (pp. 2, 12-13).
**What standard practice requires.** A reference state of known moment and removal of electric pickup [C-018].
**Assessment.** Sound for the large ring-of-fire signals; images and point traces agree and pickup subtraction is shown (Figs. S2, S3). Phase diagrams are also zeroed on low-density data (Fig. S2). Gap: the zero-moment reference of images rests on an in-plane field, while the 6L-2 images are listed at B∥ = 0.
**Claims affected.** F-01, F-03.
**What would close it.** State the reference magnetization for every image, or show differential maps.

## Topic 2: Calibration and inversion to magnetization

**What the paper does.** Regularized least-squares fit of a free magnetization map; its result converts ΔB to M and m (p. 14, Fig. E2).
**What standard practice requires.** Uncertainty of the conversion and sensitivity to the regularization [C-018, unverified judgement for the inversion step].
**Assessment.** Gap: no uncertainty on the factor, the height, the regularization or m. Values of order 10 µB are robust to this, as is a near-zero step (a scale error multiplies it); the 1 versus 2 µB difference (Figs. 4f, E2d) is not obviously so.
**Claims affected.** C-01, E-02, E-03, B-04.
**What would close it.** An error budget and the fit at two regularization strengths.

## Topic 3: Separating spin and orbital moments

**What the paper does.** Uses out-of-plane anisotropy under large B∥ and spin-orbit coupling [31] (p. 13).
**Assessment.** Sound for showing valley polarization. Gap for stating a finite orbital moment where m equals the spin value.
**Claims affected.** C-01, C-02, C-05, E-04.
**What would close it.** m with uncertainty compared with 1 µB at several D.

## Topic 4: Thermal and dynamic effects of modulation

**What the paper does.** Fig. S4 tests static heating and one square-wave transport measurement; exchange gas removed for the 50 mK data.
**Assessment.** The static control is well done (Fig. S4a). The square-wave test does not state its amplitude.
**Claims affected.** A-03, E-02, E-06.
**What would close it.** The test at the 2 V and 5 V swings.

## Topic 5: Sampling and replication

**What the paper does.** Eight devices; one each for most layer numbers; the superconducting results from one 4L device.
**Assessment.** The quarter-metal phenomenology is replicated across devices. The superconducting-state numbers rest on one device, and the competition argument on a pair with unmatched dielectrics.
**Claims affected.** C-01, E-02, F-01, F-03.

## Topic 6: Consistency between techniques and model

**Assessment.** Resistance and magnetometry recorded together agree well (Fig. 3a,b). The Hartree model differs from the measured M by a factor of about five and has no peak; the paper does not discuss this.
**Claims affected.** B-03, B-06.

## Topic 7: Availability

Data and code "upon request". Gap; no repository. No claim verdict depends on it.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code deposited | departs | Topic 7 |
| P-2 | Uncertainties carried through | departs | Topic 2; E-02 |
| P-3 | Null controls | complies in part | C-03, F-05 |
| P-4 | Alternatives tested | not enough detail to tell | B-03, F-02 |
| P-5 | Processing described and robust | departs in part | Topic 2 |
| P-6 | Evidence for tier-3 claims | departs in part | C-01, E-02 |
| P-7 | Conclusions match results | departs in part | D-02, B-03 |
| P-8 | Internal consistency | departs | A-04, A-05, A-06, E-03 |
| P-9 | Independent devices | complies in part | Topic 5 |
| P-10 | Scatter versus noise | complies | E-02 |
| P-11 | Modulation leaves state intact | not enough detail to tell | A-03 |
| P-12 | Reference moment at the tip | departs in part | F-01 |
| P-13 | Inversion constrained | not enough detail to tell | Topic 2 |
| P-14 | Spin and orbital separated | departs in part | C-01 |
| P-15 | Same-sweep comparison | complies in metal; departs in superconductor | D-01, D-02 |

## Effect on verdicts

No verdict changed.
