# Phase 5: Methods deep-dive

## Topic 1: Spatial resolution of the tomography

**What the paper does.** Rocks sample and field over ±10° and tilts over ±5° (p.11); reports a 14.8 nm voxel and a 1.9 x 1.9 x 7.6 µm volume (p.13); gives no resolution.

**What standard practice requires.** Resolution follows the range of momentum transfer probed [C-002]; a limited tilt range degrades it direction-dependently [C-006].

**Assessment.** Gap. Calculation: with q0 = 0.0052 Å⁻¹, rocking by θ moves a skyrmion reflection to q_z = q0 sin θ. For θ = 10°, q_z = 9.0e-4 Å⁻¹ and 2π/q_z ≈ 700 nm; for 5°, q_z = 4.5e-4 Å⁻¹ and 2π/q_z ≈ 1.4 µm. Higher in-plane harmonics would shorten these in proportion (to about 170 nm at the detector edge, q = 0.021 Å⁻¹, ±10°) but are not shown to carry signal. The 72 nm height of Fig. 2a and voxel-scale defect pairs are far below these periods. The estimate assumes that measured intensity is confined to the stated angles and first-order |q|; it would fail if strong scattering at several times q0 were shown.

**Claims affected.** B-02, C-01, C-02.

**What would close it.** A point-spread or phantom-based resolution along each axis at the experimental angles.

## Topic 2: Uniqueness and validation of the reconstruction

**What the paper does.** Cites [21] and [51] for the method (p.11); shows no fit to data, seed study, weight study or phantom for these data.

**What standard practice requires.** The method's own paper states that solutions are highly degenerate, uses a free-energy regularizer and digital phantoms, and says no portion of the sample looks exactly like a reconstruction [C-001].

**Assessment.** Gap, and the one with the widest effect. Unknowns are about 1.7e7 against at most about 3.8e6 measured pixels (about 5e5 if the two angle scans were separate). The sample volume in the beam (4 mm aperture; about 3 mm thick if it is the cube of [21]; of order 40 mm³) is about 1e9 times the reconstructed 27 µm³. Sound part: the approach, a physics-regularized fit of bulk SANS with phantom testing in [C-001], is a reasonable way to obtain statistical structure from bulk data.

**Claims affected.** B-01, B-08, C-01, C-02, F-01, G-02.

**What would close it.** Ensembles of reconstructions, fit residuals, and phantom recovery rates for each claimed object.

## Topic 3: Priors built into the model

**What the paper does.** Uses a free energy and h tuned to ⟨mz⟩ (p.13); the cited method seeds the in-plane field from the DM curl [C-001].

**What standard practice requires.** Separate features the prior imposes from features the data require.

**Assessment.** Gap. Chirality, ring-like textures and the energy profile of Fig. 2c are all favoured or defined by the prior; the paper does not list the cost function, weight β or seed used here.

**Claims affected.** B-05, C-02, D-01.

**What would close it.** State the cost function and repeat with different β and seeds.

## Topic 4: Topological analysis

**What the paper does.** Integrates Q over hand-marked regions (Table I, Supp. Table I); colours emergent-charge blobs without threshold or integrated charge.

**What standard practice requires.** A topological charge is an integer invariant only over a closed or uniformly bounded domain (unverified judgement, standard topology).

**Assessment.** Partly sound: Q = 0.006 for the ring is a meaningful check of the object's geometry. Gap: region values of Q depend on the region; no uncertainties.

**Claims affected.** D-02, D-03, C-02, B-08.

**What would close it.** A fixed rule for regions, all cores counted, integrated charge per defect.

## Topic 5: Sampling and controls

**What the paper does.** Shows one or two examples of each object and one slice per state.

**What standard practice requires.** Occurrence counts, a selection rule and a condition in which the effect is absent.

**Assessment.** Gap. Five states were reconstructed, which could serve as comparisons, but no per-state statistics or saturation values are reported.

**Claims affected.** B-07, D-02, D-03, F-01.

**What would close it.** A table of counts, saturation and defect densities per state.

## Topic 6: Monte Carlo support

**What the paper does.** Fig. 4 and Supp. Fig. 1 parameters.

**What standard practice requires.** Parameters representing the sample (D about 0.53 mJ/m² [C-005]; 4πMs = 1900 G) or a stated reduced-unit mapping.

**Assessment.** Gap. Lattice size, temperature, annealing schedule, anisotropy value and disorder strength are not given; the parameters equal the phantom set of [C-001].

**Claims affected.** E-01, E-02, E-03.

**What would close it.** A full parameter list in reduced units and quantitative comparison.

## Topic 7: Reporting and availability

**What the paper does.** No data or code statement. Wavelength differs between main text and supplement. No scale bars in Figs. 3-5; no unit in Fig. 2c or for ρs in Fig. 5.

**Assessment.** Gap. Sound part: beamline geometry, angles, voxel size, temperature and field protocol are stated, and a supplement with additional states is included.

**Claims affected.** A-02, A-04, B-05.

**What would close it.** Deposit SANS images, reconstructions and code; correct the figures.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 7 |
| P-2 | Uncertainties on quantities | departs | Topic 4 |
| P-3 | Settings and inputs described | not enough detail to tell | claims A-02, A-05 |
| P-4 | Controls and nulls | departs | Topics 2, 5 |
| P-5 | Alternatives tested | departs | Topic 2 |
| P-6 | Processing steps described | departs | Topic 3 |
| P-7 | Raw data and fit shown | departs | Topic 2; claim A-04 |
| P-8 | Robustness to processing choices | departs | Topic 3 |
| P-9 | Evidence for tier-3 claims | departs | claims B-01, C-02, D-04 |
| P-10 | Independent lines of evidence | departs | claims B-01, D-04 |
| P-11 | Conclusions match results | departs | claims G-03, D-05 |
| P-12 | Consistent values everywhere | departs | claims A-02, E-03 |
| P-13 | Derived numbers recompute | complies | claim A-06 |
| P-14 | Figures show what text says | departs | Topic 7; claim B-06 |
| P-15 | Number and choice of examples | departs | Topic 5 |
| P-16 | Resolution versus feature size | departs | Topic 1 |
| P-17 | Data determine vector field | departs | Topic 2 |
| P-18 | Phantom recovery of features | departs | Topic 2 |
| P-19 | Charge over valid regions | departs | Topic 4 |
| P-20 | Imposed versus found features | departs | Topic 3; claim D-01 |
| P-21 | Simulation represents sample | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
