# 05 Methods deep-dive

## Topic 1: Microfluidic experiments and avalanche statistics

**What the paper does.** Particles made in situ, 10 mbar drive, clog if stable for more than 4 s, reverse flow to restart (p. 8-9). Avalanche sizes are converted to p = 1/(<s>+1).

**What standard practice requires.** A constant clogging probability without start-up transients [C-001], the number of clogs per condition, and a tabulated sample list.

**Assessment.** Sound: in situ fabrication gives control of shape; the restart rule is stated; videos are supplied. Gap: the plotted errors cannot be reproduced from the stated number of clogs (A-03), the listed sizes do not produce all plotted points (A-04), and no distribution of s is shown to test the exponential form.

**Claims affected.** A-01, A-03, A-04, B-03.

**What would close it.** A per-point table (d, w, clogs, particles) and the s distributions.

## Topic 2: Simulations

**What the paper does.** Frictionless event-driven dynamics for composite shapes; soft-sphere LAMMPS with sliding and rolling friction for discs (p. 9-10).

**What standard practice requires.** Parameters stated and avalanches long enough for a steady state [C-001].

**Assessment.** Sound: MD parameters are given in full, and the supplement identifies the transient regime itself. Gap: that regime is still used for the alpha plateau and the mu_r = 1 arch statistics.

**Claims affected.** B-02, B-04, C-02.

**What would close it.** A steady-state criterion applied before fitting.

## Topic 3: Exponent fitting

**What the paper does.** Log-log slope of ln(<s>+1) against w/d with jackknife errors (p. 3).

**What standard practice requires.** A fit of the law with its prefactor, over a stated range, with weights [C-001].

**Assessment.** Gap. The slope equals alpha only if ln(<s>+1) has no additive constant (a unit prefactor on <s>+1); jackknife errors do not cover that. Fit range, weighting and excluded points are not stated.

**Claims affected.** A-05, B-02, B-03, B-04.

**What would close it.** Fits of ln(<s>+1) = ln A + b (w/d)^alpha with the data tabulated.

## Topic 4: Rigidity analysis

**What the paper does.** (3,3) pebble game with walls as one ground vertex; greedy random removal; polydisperse packings (p. 10-11).

**What standard practice requires.** Generic networks and constraint counts matching the contact state [C-002, C-003].

**Assessment.** Sound: polydispersity is used to avoid symmetric networks, order dependence is tested (D-07), hopper angle varied, sampling bias discussed openly. Gap: the minimal cluster is irreducible, not proven smallest; only mu = 1 is analysed; unilateral contacts are not represented in the count.

**Claims affected.** D-04, D-05, D-06, E-02, E-03.

**What would close it.** Runs at low mu with mu_r = 1 and on non-circular contact networks.

## Topic 5: Clog and flow sampling

**What the paper does.** Fig. 4b uses clogs up to n = 8 and flow from n = 7 (Supplement S4), with all points shown in Fig. S4b.

**What standard practice requires.** A selection rule tested against alternatives.

**Assessment.** Gap. The rule changes which growth law is seen (D-05). Showing the full data in Fig. S4b is what makes this checkable.

**Claims affected.** D-05, D-06, E-01, E-02.

**What would close it.** Exponents per data set and for several cuts.

## Topic 6: Availability

**What the paper does.** Supplies five videos; no data or code statement.

**What standard practice requires.** Data and analysis code, or a reason for their absence.

**Assessment.** Gap. The modified pebble-game code is needed to reproduce Fig. 4.

**Claims affected.** D-04, D-05.

**What would close it.** A repository with data and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties on headline quantities | departs | B-03; cluster exponents not fitted |
| P-3 | Fit assumptions carried into errors | departs | Topic 3 |
| P-4 | Size and scale calibration | not enough detail to tell | A-04 |
| P-5 | Null or contrast comparison | complies | disks vs crosses, mu_r 0 vs 1 |
| P-6 | Alternatives tested | departs | E-01, C-05 |
| P-7 | Processing repeatable | not enough detail to tell | Topic 4; D-07 |
| P-8 | Robust to processing choices | departs | D-05, B-03 |
| P-9 | Evidence proportional to claims | departs | E-01, E-04 |
| P-10 | Independent lines of evidence | departs | rigidity evidence is one method |
| P-11 | Conclusions match results | departs | E-02, E-08 |
| P-12 | Samples consistent | departs | A-04 |
| P-13 | Numbers recomputable | departs | A-03, B-03 |
| P-14 | Figures match text | departs | Cosmetic points; C-04 |
| P-15 | Sample sizes stated | departs | A-03; bin counts not given |
| P-16 | Selection rules disclosed | departs | D-05, C-01 |
| P-17 | Scatter fits measurement | departs | A-03 |
| P-18 | No start-up transient | departs | B-02 |
| P-19 | Exponent fit free of prefactor assumption | departs | Topic 3 |
| P-20 | Rigidity algorithm in range of validity | complies | D-01, D-02; E-07 for the 3D remark |
| P-21 | Mobilisation states match contacts | not enough detail to tell | D-03, D-04 |

## Effect on verdicts

No verdict changed.
