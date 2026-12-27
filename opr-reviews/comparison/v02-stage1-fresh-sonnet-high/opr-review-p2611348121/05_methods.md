# Phase 5: Methods deep-dive

The paper is a computational inversion of data already published in [15]. The methods are therefore (1) the forward electrostatic model, (2) the experimental inputs and how they were derived, (3) the search space, (4) numerical accuracy, (5) the uncertainty budget and acceptance rule, (6) validation on synthetic data, (7) alternatives considered, and (8) availability.

## Topic 1: The forward model (self-consistent Schrödinger-Poisson device simulation)

**What the paper does.** Simulates the device of [15] with a Si/SiGe stack (oxide 15 nm, cap 2 nm, spacer 50 nm, well 8 nm), gate footprint as in Fig. 1 and Fig. 2(d), occupations 1, 0 and 18 electrons, an ε_r of 10 for the oxide, a semiclassical 1D density of states times 2D Thomas-Fermi density under the accumulation gates, and a point charge moved between two sites with the "excluded potential" (p. 2, p. 3, App. C).

**What standard practice requires.** A forward model used to invert data should be validated against a measured quantity of the same device and its convergence shown for the quantity used (C-010, unverified).

**Assessment.** Gap. The stack follows [15] in the cap and oxide thicknesses. The gate stack (overlapping layers and inter-gate oxide described in [15]) is not described; no simulated quantity (for example α_P = 0.053 eV/V, which is quoted) is compared with the measurement; the sensor-dot occupation is an estimate; the occupations of dots 3 and 4 appear swapped relative to [15]. The finite-difference lever arm and the excluded-potential treatment are sound in principle.

**Claims affected.** A-01, A-02, B-03, B-04, C-03.

**What would close it.** The simulated gate stack with heights and permittivities, and a comparison of at least α_P and one more measured device quantity with the simulation.

## Topic 2: Experimental inputs from [15]

**What the paper does.** Takes five detuning lever arms with 95% bounds, a gate-referred shift of 200 µV and α_P = 0.053 eV/V from [15] (p. 3, App. A).

**What standard practice requires.** Each input to a derived quantity carries an uncertainty and its basis, and its model dependence is carried through (P-3 to P-5, P-26).

**Assessment.** Mixed. The five lever arms match Table I of [15] exactly (A-04). Gaps: the sensor shift has no stated uncertainty or tolerance (A-05; [15] says "approximately 200 µV" and shows amplitude variation with peak slope, temperature and aliasing); α_P cannot be traced (A-03); the lever arms come from a joint fit with a fixed heating exponent (β = 3) whose uncertainty enters only through fitted κ values (A-06); their correlations are not given; three of the five intervals include zero (A-04). The 95% intervals come from a χ² (df = 12) threshold and the present paper does not say how their joint meaning is used.

**Claims affected.** A-03, A-04, A-05, A-06, B-07, B-08, C-03, C-04.

**What would close it.** The measured Δμ with its uncertainty, the covariance of the five lever arms, and a sensitivity run on the thermal model.

## Topic 3: Search space and sampling

**What the paper does.** A 1 nm grid for x from -200 to -10 nm, y from 160 to 300 nm and z from 0 to 79 nm, excluding the quantum well and the interfaces; three axis-aligned orientations; displacement from 1 to 10 Å in 1 Å steps (p. 2).

**What standard practice requires.** The hypothesis space should include the alternatives the conclusion rules out, and grid steps should be small against the reported extent (P-8, P-11).

**Assessment.** Gap. Interface sites, the gate-level materials above z = 0 and tilted orientations are not searchable, so "bulk of the ALD oxide" and "vertical orientation" are conditional statements; whether both signs of each axis and the sign convention of the experimental lever arms were handled is unstated; the reported x extent (1 nm) is one grid step.

**Claims affected.** C-03, C-04, C-05, C-06, F-06.

**What would close it.** A finer grid or continuous refinement around the surviving cluster, interface and gate-side sites in the search, and tilted orientations with both signs.

## Topic 4: Numerical accuracy

**What the paper does.** Local mesh refinement around the charge; spline interpolation of observables across the 3D grid; a mesh test giving 3% and 0.1% changes (App. B, C).

**What standard practice requires.** Convergence shown for the compared quantity and interpolation error quantified (C-010, unverified).

**Assessment.** Gap. A single mesh test at one plane is given; the quantity that matters is a small potential difference at two sites 1 to 10 Å apart; interpolation error is not reported, nor is behaviour near material boundaries.

**Claims affected.** B-05, C-03.

**What would close it.** Interpolation error against directly simulated points on the surviving cluster and near boundaries.

## Topic 5: Uncertainty budget and acceptance rule

**What the paper does.** Varies ε_r (8 against 10) and the sensor-dot electron number (16, 18, 20) along one vertical linecut, adds the mesh test, takes the maximum relative deviation per parameter and propagates it (App. B); accepts a configuration if the simulation interval overlaps each experimental interval (p. 3).

**What standard practice requires.** A budget that lists all sources including model discrepancy and a combination rule, with a stated meaning for the accepted region (C-011, abstract only; C-013 unverified).

**Assessment.** Gap. The budget covers three parameters and omits geometry and other model-form terms; its combination rule and the dipole used for Fig. 6 are not stated; the rule treats each interval alone and the final region has no stated coverage. The conservative or conditional nature of the [15] intervals is not discussed. The intersection rule is a legitimate screening step.

**Claims affected.** B-06, B-07, C-03, C-04, C-05.

**What would close it.** A full budget evaluated at the surviving configurations, a joint likelihood or correlated-interval treatment and the sensitivity of the region to the tolerance.

## Topic 6: Validation on synthetic fluctuators

**What the paper does.** Five synthetic fluctuators generated by the same simulation and inverted with assumed uncertainties of 50 µV and 1 µeV/mV, or 20 µV and 0.1 µeV/mV (Fig. 3, 7, App. D).

**What standard practice requires.** Test sources recovered inside a stated region, with data generated differently from the inversion model, at the real noise level and at the real source's depth (C-012, abstract only).

**Assessment.** Gap with value. The tests show the direction of the effect (vertical sources narrow more) and the dependence on the assumed tolerance, and are a useful sanity check of the code. They share the data simulator, have one tolerance for all observables, include no model mismatch, use "a few representative" sources whose selection is not described, and do not state whether the true position lies in the allowed region of Fig. 3.

**Claims affected.** D-01 to D-04, C-07.

**What would close it.** A table of many synthetic sources with true position, dipole and region, generated with a perturbed model, including interface and near-gate sources.

## Topic 7: Alternatives considered

**What the paper does.** Rules out a charge-trap model (a full electron exchanged with a gate or reservoir at three depths) by comparing a simulated shift of 2.4 mV or more with 200 µV (App. A, Fig. 5).

**What standard practice requires.** Each ordinary alternative to "a TLF in the oxide" is tested by an analysis whose outcome differs (P-8).

**Assessment.** Sound for the charge-trap model within its stated scope (E-01, E-02). Other hosts (gate-side oxide, interfaces, grain boundaries) and a different orientation or sign are not tested; the dipole result sits at the upper end of the dipole distribution of [18].

**Claims affected.** E-01, E-02, E-03, C-05, C-06.

**What would close it.** The extended searches in Topic 3 and a discussion of the dipole magnitude against the literature.

## Topic 8: Availability and reporting

**What the paper does.** Provides no data or code statement; the experimental data are in [15] (processed data on Zenodo, raw data on request); the simulation inputs and the list of surviving configurations are not given.

**What standard practice requires.** Data and code, or a description precise enough to re-implement, with the simulation inputs (C-AVAILABILITY).

**Assessment.** Gap. The acceptance rule, the finite-difference formulas and the grid are described, but geometry, permittivities, the sensor tolerance and the combination of uncertainties are not, so an independent reimplementation could not reproduce the region.

**Claims affected.** C-03, C-04.

**What would close it.** Release of the simulation inputs, the grid of simulated observables and the surviving configurations.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 8; no statement; [15] data partly on Zenodo |
| P-2 | Analysis reproducible | departs | Topic 8; B-03, B-05 |
| P-3 | Uncertainty on headline quantities | departs | A-05; C-03; C-04; Topic 2 |
| P-4 | Uncertainty carried through | departs | B-06; B-07; Topic 5 |
| P-5 | Calibration described | departs | A-03; A-05; Topic 2 |
| P-6 | Control with a known answer | departs | C-07; D-01; Topic 6 |
| P-7 | Analysis fixed in advance | not enough detail to tell | Topic 3; grid and rule described but not said to be fixed in advance |
| P-8 | Alternatives tested | departs | C-05; C-06; E-01; Topic 7 |
| P-9 | Processing steps described | departs | A-06; B-05; Topic 2 |
| P-10 | Unprocessed data available | departs | Topic 8; raw data of [15] on request |
| P-11 | Robustness to choices | departs | B-02; C-03; Topic 3 |
| P-12 | Tier-3 evidence strength | departs | C-03; C-05 |
| P-13 | Independent lines of evidence | departs | B-08; C-02; C-07; one technique family from one TLF |
| P-14 | Conclusions matched to results | departs | D-03; D-04; F-06; abstract "within the bulk"; "determined" in Results |
| P-15 | Values beyond published ranges | departs | E-03; C-04 |
| P-16 | Same quantity, same value | departs | A-02 (dots 3 and 4); Q-11 label errors; extents agree between abstract, Intro, Results and Conclusion |
| P-17 | Numbers recomputable | complies | E-02 (12); extents (31, 4); see 07_verification |
| P-18 | Figures show what text says | departs | Figs. 2, 3, 7 are 3D views whose regions can only be read from the text; Fig. 6 does not state the dipole used |
| P-19 | Sample size | departs | one TLF in one device; five synthetic sources; D-02 |
| P-20 | Effect sizes, not thresholds | departs | B-07; D-03 |
| P-21 | Analysis choices disclosed | departs | D-01 (selection of synthetic sources); A-05 |
| P-22 | Forward model validated and converged | departs | A-01; B-05; Topics 1 and 4 |
| P-23 | Model-form discrepancy included | departs | B-06; Topic 5 |
| P-24 | Synthetic validation free of inverse crime | departs | C-07; D-01; Topic 6 |
| P-25 | Acceptance region with stated coverage | departs | B-07; Topic 5 |
| P-26 | Lever-arm intervals conditional on a thermal model | departs | A-06; B-08; Topic 2 |

## Effect on verdicts

No verdict changed. (Phase 3 verdicts already took account of the reading of [15] and the other references in Phase 4.)

| Topic | Claims affected | Verdict before | Verdict after | Changed in Phase 3 file |
|---|---|---|---|---|
