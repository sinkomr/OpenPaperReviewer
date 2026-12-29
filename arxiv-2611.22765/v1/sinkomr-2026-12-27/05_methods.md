# Methods deep-dive

## Topic 1: Thermal field

**What the paper does.** Computes Gi = 0.63 G0 from the conductivities of ice and water only (Eq. 2); takes the front at 273.15 K and T0−T = −Gi x.

**What standard practice requires.** Include conduction through the cell walls or measure the profile [C-002, C-003].

**Assessment.** Gap. Wall conduction is omitted; no temperature measurement in the cell is reported.

**Claims affected.** A-03, D-01, D-02, B-05.

**What would close it.** In-cell thermometry, front position and slide thickness.

## Topic 2: Tracking and averaging

**What the paper does.** Trackpy, frame-to-frame velocities, 0.5 K bins, mean per trajectory then across trajectories, standard error (Methods 3, Fig. 5).

**What standard practice requires.** Stated tracking parameters, exclusions and numbers.

**Assessment.** Sound in design: the two-stage average stops long tracks from dominating. Gap: tracking parameters, exclusion of merged or pinned inclusions and numbers of trajectories are not given.

**Claims affected.** A-01.

**What would close it.** A table of parameters and counts.

## Topic 3: Salt-balance model

**What the paper does.** Methods 4–6: local equilibrium, fast transverse diffusion, one-dimensional balance.

**What standard practice requires.** An interface salt balance consistent with volume conservation [C-008].

**Assessment.** The equilibrium and time-scale estimates are reasonable. The balance contains an internal flow of 0.36 v_b (cylinder) that volume conservation does not allow, giving A_λ² for A_λ.

**Claims affected.** C-04, D-01, D-02, D-04.

**What would close it.** Corrected derivation with the density ratio.

## Topic 4: Fitting and derived constants

**What the paper does.** Fixed slope −1 above 1.5 K per experiment; geometry assigned per salt; D averaged over experiments; Arrhenius extrapolation for comparison.

**What standard practice requires.** Test the exponent and cut-off; propagate model uncertainty.

**Assessment.** The arithmetic reproduces (refits give 314, 239, 192, 82 against 316, 241, 196, 86). Gap: exponent differs from −1 over the lower range (with little effect on chloride D) and for MgSO4; uncertainties are scatter only; number of experiments unstated.

**Claims affected.** B-05, C-05, D-01, D-02, D-03.

**What would close it.** Free-exponent fits and a threshold scan.

## Topic 5: Phase stability and controls

**What the paper does.** Assumes a linear liquidus c* = α(T0−T) at all temperatures.

**What standard practice requires.** Check the data lie where the liquid exists [C-001].

**Assessment.** Gap: MgSO4 and KCl data extend below their eutectics; no precipitation or supercooling is discussed. No zero-gradient or no-salt control is reported (a note; it lowers no verdict).

**Claims affected.** C-05, D-02, E-02.

**What would close it.** Restrict fits, or show the brine stays liquid.

## Topic 6: Data consistency and availability

**What the paper does.** Fig. 3 combines all data; data and code promised on publication.

**What standard practice requires.** One set of constants across figures and tables; deposited data.

**Assessment.** Gap: the Fig. 3 ordinate disagrees with Table I by 1.8–2.0×. The figures are vector drawings, so plotted points could be recovered, which allowed these checks. Sample list: 1e-1 M appears in Methods only.

**Claims affected.** E-01, E-03, A-02.

**What would close it.** Deposited binned data and plotting scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs (promised) | Topic 6 |
| P-2 | Code or reproducible analysis | not enough detail to tell | Topic 2 |
| P-3 | Uncertainty origin stated | complies | D-01 |
| P-4 | Model uncertainty carried through | departs | D-01 |
| P-5 | Temperature calibrated | departs | A-03 |
| P-6 | Null comparison | departs | Topic 5 |
| P-7 | Alternatives measured | departs | C-05, C-06 |
| P-8 | Processing described | not enough detail to tell | Topic 2 |
| P-9 | Robustness to fit choices | departs | B-05 |
| P-10 | Evidence matches generality | departs | E-01, E-02 |
| P-11 | Independent support | departs | D-04 |
| P-12 | Conclusions match results | departs | E-05, E-06 |
| P-13 | Within established limits | departs | D-03, E-02 |
| P-14 | Consistent sample lists | departs | A-02 |
| P-15 | Numbers recompute | departs | A-04, C-01, E-03 |
| P-16 | Figures match text | departs | E-03 |
| P-17 | Panels show different data | complies | Figs. 1, 6 |
| P-18 | Number of experiments | departs | Topic 4 |
| P-19 | Effect sizes with uncertainty | departs | B-03 |
| P-20 | Analysis choices disclosed | departs | D-02 |
| P-21 | Scatter matches error bars | departs (run-to-run spread exceeds bars) | B-03, B-04 |
| P-22 | Cell walls or measured gradient | departs | A-03 |
| P-23 | Standard salt balance | departs | C-04 |
| P-24 | Within liquid stability | departs | C-05, E-02 |

## Effect on verdicts

No verdict changed.
