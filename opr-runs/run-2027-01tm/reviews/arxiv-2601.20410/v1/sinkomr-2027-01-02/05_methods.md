# Phase 5: Methods

## Topic 1: Out-of-plane field compensation

**What the paper does.** Nulls B⊥ at each in-plane field from the Al resistance minimum near Tc, with heating to release vortices, and cross-checks with a meander, a symmetric SQUID and a second resistive method (S V.A-B).

**What standard practice requires.** Microtesla B⊥ control for absolute φ0 (C-003).

**Assessment.** Sound in design and unusually thorough. Gaps: spread up to about 2 µT against a stated 1 µT; comparison only to 4.5 mT and only on sample B; no uncertainty carried into slope or θ; no check that nulling B⊥ at the Al film nulls in-plane flux through non-planar parts.

**Claims affected.** C-01, C-02, C-03, D-01.

**What would close it.** Error bars from the method spread; an estimate of in-plane flux through the three-dimensional loop.

## Topic 2: Separating spin-orbit from orbital phase

**What the paper does.** Nothing experimentally; the simulation sets orbital flux to zero (p. 5).

**What standard practice requires.** Devices or controls that change orbital coupling, such as lead length, or gate dependence (C-001).

**Assessment.** Gap, and the most important one.

**Claims affected.** C-03, D-02, E-01, E-02, F-01.

**What would close it.** Lead-length series, a control weak link without spin-orbit coupling, top and back gate sweeps.

## Topic 3: Angle calibration and fit

**What the paper does.** Geometric calibration with a conservative linear error sum, Fraunhofer cross-check (S VII); sine fit without offset (Fig. 3b).

**What standard practice requires.** A combined uncertainty for θ.

**Assessment.** Calibration sound; fit reproduces. Gap: combined uncertainty.

**Claims affected.** D-01.

**What would close it.** Quadrature or bounded sum of calibration, fit and compensation terms.

## Topic 4: CPR extraction and fitting

**What the paper does.** Switching current from hundreds of IV curves; moving-average and cubic background removal; inductance estimated from a calibrated reference device (S V.E-F, S VI).

**What standard practice requires.** Stated processing and inductance bounds.

**Assessment.** Sound for τ and β. Gaps: errors in the printed Eq. 1 prefactor and S VIII tanh argument; channel number not reported; Fig. 3 uses one bias direction, so the reference-arm offset (β_b about 0.3-0.8) enters φ0 if the reference critical current varies with B_ip, which is not checked.

**Claims affected.** B-01, B-06.

**What would close it.** Release of fit code; φ0 from both bias directions.

## Topic 5: Model

**What the paper does.** Kwant tight binding on an unfolded wire with a uniform Zeeman term (S I).

**What standard practice requires.** Spin in the local tangent frame on a closed surface, so a laboratory field projects differently on each face (C-002, C-009).

**Assessment.** Gap: the transverse field is not projected onto the faces; parameters (g, L, Δ*, μ) are not tied to the devices; the size misses by a factor 45.

**Claims affected.** E-01, E-03, E-04, E-05.

**What would close it.** Face-dependent Zeeman projection, measured L and μ, orbital terms.

## Topic 6: Replication, consistency and availability

**What the paper does.** Two devices; one angle sweep (sample A); no data or code statement.

**What standard practice requires.** Stated numbers of devices and cool-downs, and available data.

**Assessment.** Gap. Sample B's field direction is given two ways (caption against inset and text). Barrier composition appears as Cd0.35Hg0.65Te, Cd0.65Hg0.35Te and Cd0.7Hg0.3Te, and the lower barrier as 30 and 20 nm.

**Claims affected.** C-05, D-02.

**What would close it.** Data deposit; corrected captions; second angle sweep.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties stated | departs | C-05, D-01 |
| P-3 | Zero-field error propagated | departs | Topic 1 |
| P-4 | Null control | departs | Topic 2 |
| P-5 | Alternatives measured | departs | C-03, D-02 |
| P-6 | Processing described | complies | Topic 4 |
| P-7 | Evidence for tier-3 claims | departs | D-02, F-01 |
| P-8 | Conclusions match results | departs | E-05 |
| P-9 | Consistent values and axes | departs | Topic 6 |
| P-10 | Numbers recompute | departs | B-01, B-05, B-06 |
| P-11 | Replication and scatter | departs | C-04, Topic 6 |
| P-12 | Orbital contribution separated | departs | Topic 2 |
| P-13 | Wire-face geometry | departs | E-01, Topic 5 |
| P-14 | Microtesla zero control | complies | Topic 1 |
| P-15 | Model parameters tied to device | departs | E-02, E-04 |

## Effect on verdicts

No verdict changed.
