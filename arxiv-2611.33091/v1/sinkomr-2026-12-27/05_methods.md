# Phase 5: Methods

## Topic 1: contact detection and force conversion

**What the paper does.** Spheres at weighted midpoints, two Otsu thresholds, four dilations, voxel counts v_c, then F ∝ v_c^(2/3) by the Princen model (Sec. II D, II G).

**What standard practice requires.** Contact zones larger than the resolution, or a calibration; detection has a minimum load [C-003]. Areas checked against geometric overlap [C-002].

**Assessment.** Gap. No optical resolution, voxel size, null or calibration. Facet radii implied by piconewton forces are a few nanometres (claim D-02). The earlier work states the imaged volume exceeds the true contact area [C-001]; the paper does not carry this over.

**Claims affected.** D-01, D-02, D-04, D-07, E-02.

**What would close it.** Signal against controlled load down to the gel's force scale; a no-polymer control.

## Topic 2: density and index matching

**What the paper does.** Attenuation length against water fraction; sedimentation profiles against PFT fraction (Sec. II B, II C).

**What standard practice requires.** Both tests in the solvent and droplet composition later used, with uncertainties.

**Assessment.** Both techniques are suitable and the profile data (Fig. 2b) show the sign change clearly. Gap: the Δρ row does not follow from l_g; the solvent of the density test and the r_w, X_dense of the gels are not stated.

**Claims affected.** A-04 to A-07.

**What would close it.** One table of the composition of every sample, with corrected Δρ.

## Topic 3: tracking and structural analysis

**What the paper does.** Colloids-package tracking with sizes; g(r), Z, TCC.

**What standard practice requires.** An error estimate and overlays on raw images.

**Assessment.** The tools are established. Gap: none of these checks is given; g(r) of the weak gels is non-zero from 0.5d; sample numbers are absent.

**Claims affected.** B-04; uncertainty of B-05 to C-09.

**What would close it.** Position error, number of stacks and droplets per state point.

## Topic 4: mapping and simulation

**What the paper does.** Noro–Frenkel mapping to a polydisperse Morse system, Langevin dynamics (Sec. II E, F).

**What standard practice requires.** Matching depth and B2* [C-008, C-005]; matched age and observables.

**Assessment.** The mapping numbers reproduce in this review and the assumptions are stated. Eq. 7 is misprinted. Gap: experimental age not given; no simulated phase boundary.

**Claims affected.** C-01 to C-05.

**What would close it.** State the experimental waiting time and compare at equal τ_B.

## Topic 5: local stress and its comparison

**What the paper does.** The same box-averaged trace in both (Eqs. 10, 11).

**What standard practice requires.** Absolute as well as normalised comparison, with the unit conversion stated.

**Assessment.** Using one definition for both is sound. Gap: the experimental absolute scale is unexplained and the headline comparison is normalised.

**Claims affected.** D-04, D-06, D-07, E-02.

**What would close it.** The conversion, and a null with equal contact volumes.

## Topic 6: statistics and availability

**What the paper does.** Distributions without error bars or counts; simulation averaged over typically five runs; no data or code statement.

**What standard practice requires.** Counts, uncertainties and accessible data.

**Assessment.** Gap. It also prevents resolving the Fig. 6 label conflict.

**Claims affected.** B-05, B-06, C-04, C-09.

**What would close it.** Deposit coordinates, contact volumes and analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | uncertainties stated and propagated | departs | A-03, Topic 6 |
| P-3 | force calibration and null | departs | D-02, Topic 1 |
| P-4 | ordinary alternatives tested | departs | E-02 |
| P-5 | processing described and robust | departs | B-04, D-01, Topic 1 |
| P-6 | values within established limits | departs | A-02, D-02 |
| P-7 | conclusions match results | departs | A-04, D-09, D-10 |
| P-8 | same values everywhere, recomputable | departs | A-05, A-06, C-01 |
| P-9 | figures show what text says | departs | B-05, C-07 to C-09 |
| P-10 | sample numbers | departs | Topic 6 |
| P-11 | contacts larger than resolution | departs | D-02 |
| P-12 | area checked against overlap | departs | D-02 |
| P-13 | density from l_g, solvent stated | departs | A-06, A-07 |
| P-14 | matched state, age, observable | departs | C-05, D-06, Topic 4 |

## Effect on verdicts

No verdict changed.
