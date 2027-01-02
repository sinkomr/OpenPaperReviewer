# Phase 5: Methods deep-dive

## Topic 1: Spherical neutron polarimetry and refinement

**What the paper does.** D3/CryoPad matrices for (HK0) peaks at 30 and 7.5 K, refined with Mag2Pol; filter decay corrected (p. 3, Figs. 3, 5).

**What standard practice requires.** Fit statistics, refined domain and twin fractions, moments with uncertainties and comparison with rival models; Wilde et al. report GOF and twin populations for this compound [C-001].

**Assessment.** Sound choice of technique; gap in reporting. The ratio measurement avoids Eu absorption, and the pure Mn (010) diagonal terms agree with calculation. No χ², Eu moment, twin or domain fraction is given. Residual terms of order 0.1 appear where symmetry requires zero ((020) xy, (010) yz and zy), and (200), (220) miss by 0.3-0.4. The 2 K matrices, on which Fig. 6 is based, are not shown.

**Claims affected.** C-03, C-04, C-05, C-09.

**What would close it.** A refinement table with correlations, and the same data fitted with the Wilde, Gong and Soh models.

## Topic 2: Sample, twinning and single-crystal logic

**What the paper does.** One partially twinned crystal for all measurements, twin ratio about 2:1; susceptibility detwinned (pp. 2, 4).

**What standard practice requires.** Apply the twin correction to every b/c-resolved result, or say it was not applied.

**Assessment.** Using one crystal removes sample-to-sample ambiguity. Gap: pulsed M(H), XMCD and the phase diagrams are labelled b or c with no twin correction; about a third of each comes from the other axis. Replication on a second crystal is not reported.

**Claims affected.** A-01, E-04, E-06, C-05.

**What would close it.** Detwinned-crystal or twin-decomposed pulsed data.

## Topic 3: Pulsed-field magnetometry calibration and temperature

**What the paper does.** Compensated coil, empty-coil subtraction, scaled to MPMS (p. 2).

**What standard practice requires.** Calibration uncertainty, up/down-sweep comparison, thermometry or a statement on adiabatic heating (unverified judgement).

**Assessment.** Background subtraction and an independent calibration are described, which is sound. Gaps: saturation reads 7.4-7.6 µB/f.u. where Eu2+ gives gJ = 7 µB; the excess (6-9%) is not discussed (calibration, mass, demagnetization-independent background or an extra moment could each give it). No check of isothermality; no definition of Hc1, Hc2, Hsat.

**Claims affected.** E-05, E-08, E-09.

**What would close it.** Mass and calibration uncertainty, sweep comparison, stated extraction criteria.

## Topic 4: Pulsed-field XMCD as a Mn probe

**What the paper does.** Total-electron-yield XMCD at Eu M5 and Mn L3, b and c, 10 K, 30 T, with off-resonance references (pp. 3, 5).

**What standard practice requires.** A sensitivity limit and conditions matching the claim (unverified judgement).

**Assessment.** The off-resonance control and the Eu signal on the same shots make this a good qualitative test. Gap: no H ∥ a, one temperature above TEu2, arbitrary units, surface probe, no Mn absorption spectrum. XMCD sees net moment, not a rotation of an antiferromagnet.

**Claims affected.** D-02, D-03, D-04.

**What would close it.** Normalized XMCD with a limit per Mn, H ∥ a, below 9 K; or in-field diffraction.

## Topic 5: Mean-field model

**What the paper does.** Classical Eu Heisenberg model with two staggered fields; four parameters (Table I); simulations at T = 0 (pp. 6-8).

**What standard practice requires.** Stated S, g, neighbour counts, solver, fit criterion, ground-state degeneracy.

**Assessment.** The model is compact and its limits for H ∥ b and Hc2 are stated. Independent minimization (this review; assumed S = 7/2, g = 2, z1 = z2 = 2) reproduces Fig. 11 for H ∥ a and b and the Hsat scale, but finds a continuous ground-state degeneracy about the net staggered-field direction and therefore no H ∥ c spin flop. The H ∥ c curve of Fig. 11 starts at the value of a higher-energy branch (0.73 of the plateau), which points to the solver's starting state. This is a calculation, not a run of the authors' code.

**Claims affected.** F-01, F-02, F-03, F-06, F-09.

**What would close it.** Publish the code; add and justify the anisotropy that fixes the canting plane.

## Topic 6: Availability

**What the paper does.** Cites ILL proposal DOIs; no data or code statement.

**What standard practice requires.** Deposited data and code or a statement.

**Assessment.** Partial: D3 and D9 raw data have DOIs (access not checked); magnetization, XMCD, ZEBRA data and model code have none.

**Claims affected.** F-02, F-06, E-04.

**What would close it.** A repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | C-02, C-05, F-03; Topic 3 |
| P-3 | Null and reference measurements | complies | D-01, D-02; Topic 4 (nuclear reference shows 0.14, Topic 1) |
| P-4 | Alternatives tested | departs | C-04, E-04 |
| P-5 | Processing and twin correction described | departs | E-04; Topic 2 |
| P-6 | Conclusions match results | departs | D-03, C-08, G-01 |
| P-7 | Independent lines of evidence | not enough detail to tell | C-09 |
| P-8 | Internal consistency | departs | B-02, E-04, F-09, E-08 |
| P-9 | Fit quality and sample count | departs | Topics 1, 2 |
| P-10 | SNP domain/twin fractions and GOF | departs | Topic 1 |
| P-11 | XMCD null sensitivity and coverage | departs | D-03; Topic 4 |
| P-12 | Sample temperature in pulse | not enough detail to tell | E-09 |
| P-13 | Model ground state and inputs | departs | F-02, F-06 |

## Effect on verdicts

No verdict changed.
