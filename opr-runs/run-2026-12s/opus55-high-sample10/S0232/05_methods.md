# Phase 5: Methods deep-dive

## Topic 1: SANS acquisition and sample

**What the paper does.** GP-SANS at HFIR, L1 = 19 m, L2 = 19.56 m, 4 mm aperture, Δλ/λ ≈ 0.13; sample and field co-rotated over ±10° (rotation) and ±5° (tilt) in 1° steps; transmission in paramagnetic or polarized state; empty-beam centring; 310 K; four field/order states (pp. 3, 11, 13). The sample is "a disordered Co8 Zn8 Mn4 bulk sample" of "cube shape".

**What standard practice requires.** One consistent wavelength and q calibration; sample dimensions, crystallinity and orientation; counting times; a reference projection repeated to check stability (C-CONTROLS 1).

**Assessment.** Sound in geometry: co-rotating field and sample keeps the field fixed in the sample frame, and the operating point lies in the skyrmion window of [55] [C-002]. Gap: the wavelength is 8 Å on p. 3 and 10 Å on p. 11 (A-02); the sample's size and crystallinity are not given, although [55] describes a polycrystal; no stability check over the scan (B-02).

**Claims affected.** A-02, B-02.

**What would close it.** State the wavelength used in reduction, the sample's dimensions and grain structure, and repeat a reference projection at the end of each scan.

## Topic 2: Reconstruction algorithm and its validation

**What the paper does.** Applies the algorithm of [21, 51]; gives inputs (4πMs = 1900 G, h tuned to ⟨mz⟩, N = 128, dq = 3.3 µm⁻¹, N′ = 512) (Supp. p. 13). Shows one reconstruction per state.

**What standard practice requires.** For a regularized inverse problem with many solutions, [21] [C-001] itself reports phantom tests, per-reconstruction h and ⟨mz⟩, and describes outputs as representative ("there is no portion of the sample which looks exactly like a MSFR"). For claims about specific objects one needs recurrence across independent seeds, goodness of fit, and phantoms containing and lacking those objects.

**Assessment.** Gap. No cost-function weights, seeds, iterations, χ², residual maps or measured-versus-fitted SANS patterns; no phantom test; no repeat reconstructions; per-state ⟨mz⟩ and h not given (A-05). The free energy shown in Fig. 2c is the regularizing functional itself.

**Claims affected.** B-01, C-01, C-02, C-07, C-09, F-01, F-02, G-01.

**What would close it.** Reconstruct phantoms with and without skyrmioniums at ±10°/±5°; run ≥ 10 reconstructions per state from different seeds and report the frequency of each structure type; show χ² and residuals.

## Topic 3: Spatial resolution

**What the paper does.** Voxel 14.8 nm set by detector span; no resolution statement.

**What standard practice requires.** A stated resolution in each direction, derived from the measured q-range and angular range, and shown to resolve the features claimed (P-23). [51] [C-009] states ≈ 300 nm for the related method.

**Assessment.** Gap. Calculation (B-01): Bragg data at q0 = 0.0052 Å⁻¹ over ±10° sample qz ≤ 9 µm⁻¹, i.e., depth structure on ≈ 0.35 µm half-periods (≈ 0.7 µm on the ±5° axis). Fig. 2a shows a skyrmionium over 72 nm in depth, ≈ 5 voxels. The voxel is not the resolution. Lateral detail below the lattice constant relies on weak higher-order scattering, which the paper does not discuss.

**Claims affected.** C-01, C-07, B-01.

**What would close it.** A resolution analysis (e.g., Fourier-shell or phantom-based), and depth coordinates on all slices.

## Topic 4: Topological analysis

**What the paper does.** Q from Eq. (1) over hand-selected regions (Table I, Supp. Table I) and a slice (Fig. 2); emergent charge density ρem for defects (Fig. 3).

**What standard practice requires.** A stated lattice formula for Q, regions defined by a fixed rule, uncertainties, all zeros of the in-plane field counted, and per-slice bookkeeping ΔQ = net emergent charge (P-27, P-28).

**Assessment.** Gap. Regions are selected and bounded without stated rule; no uncertainty; Q values depend on boundaries (D-04). The index theorem requires vortex–antivortex arrays in any skyrmion lattice (D-01 derivation), and the paper does not compare with that baseline. No per-slice Q in Fig. 3, so the transition bookkeeping is not shown (F-01). Supp. Fig. 2 merons are assigned charges without calculation (C-09).

**Claims affected.** D-02, D-03, D-04, C-09, F-01, F-02, F-04, G-04.

**What would close it.** Automated detection of all in-plane zeros with fixed-radius Q integration over many slices per state; an ideal-lattice reference; Q(z) for the Fig. 3 structure with defect charges.

## Topic 5: Monte Carlo simulations

**What the paper does.** Random exchange field, bulk DMI, Zeeman (and, per the main text only, cubic anisotropy); A = 10 pJ/m, D = 3.93 mJ/m², H = 0.14 T, Ms = 10⁶ A/m (Supp. Fig. 1).

**What standard practice requires.** Parameters matched to the material in reduced units, full model specification (disorder distribution, anisotropy, size, temperature, steps), multiple runs and a disorder-free control (P-29).

**Assessment.** Gap. LD = 4πA/D = 32 nm against the sample's 121 nm period; μ0Ms = 1.26 T against 0.19 T; H/HD ≈ 0.18. These are the phantom parameters of [21] [C-001]. Anisotropy and disorder amplitude are not specified (E-03); the field-perturbation result is not shown (E-02). The simulation supports only the generic possibility of skyrmionium-like textures in a disordered chiral-magnet model.

**Claims affected.** E-01, E-02, E-03, C-02, F-03.

**What would close it.** Full parameter list, reduced-unit matching, disorder-free control and run statistics; show the perturbation simulations.

## Topic 6: Sample states and replication

**What the paper does.** One sample; four states; one reconstruction and one or two slices shown per state; the ordered states made with an established field-rotation protocol [54] [C-010].

**What standard practice requires.** Statements about trends with order or disorder need several slices and reconstructions per state, and a disorder variable that is actually varied (P-20).

**Assessment.** Partly sound: the ordering protocol is established and the states span the skyrmion window. Gap: "disorder" in the conclusions (G-04) most plausibly means skyrmion-lattice disorder, which was varied at two levels at one field (0.025 T), one reconstruction each; site disorder of the material was never varied. Field and field history also differ between the states. (Revised in Phase 7.)

**Claims affected.** D-02, D-03, G-04, F-03.

**What would close it.** Several slices and reconstructions per state; a sample or simulation series with controlled disorder.

## Topic 7: Data and code availability

**What the paper does.** No availability statement; references a proposal number for beamtime (IPTS-26872.1).

**What standard practice requires.** Data and reconstruction code in a repository (C-AVAILABILITY).

**Assessment.** Gap.

**Claims affected.** all reconstruction-based claims.

**What would close it.** Deposit the reduced SANS data, reconstructions and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Code or full description | departs | Topics 2, 7 |
| P-3 | Uncertainty on Q and ⟨mz⟩ | departs | D-02, A-05, C-04 |
| P-4 | Uncertainty propagated | departs | C-05, Topic 4 |
| P-5 | q calibration consistent | departs | A-02, Topic 1 |
| P-6 | Control without claimed structure | departs | C-01, B-02 |
| P-7 | Region selection rule | departs | D-02 |
| P-8 | Alternatives tested | departs | D-01, F-02, C-01 |
| P-9 | Processing steps described | not enough detail to tell | Topic 2 |
| P-10 | Measured vs fitted SANS shown | departs | Topic 2 |
| P-11 | Robustness to h, β, seed | departs | C-01, C-07 |
| P-12 | Tier-3 evidence strength | departs | C-01, F-02, G-01 |
| P-13 | Independent technique | departs | C-01 |
| P-14 | Conclusions match results | departs | G-01, G-03, G-04, F-02 |
| P-15 | Values beyond limits (resolution) | departs | Topic 3; C-01 |
| P-16 | Same values everywhere | departs | A-02; E-03 |
| P-17 | Derived numbers recomputable | complies | A-04, C-03, C-06 |
| P-18 | Scale bars, units, labels | departs | C-03, C-05, Fig. 4 caption |
| P-19 | Separate panels, separate data | complies | Fig. 5b and Supp. Fig. 3c are labelled as the same state and give identical values |
| P-20 | Number of independent units | departs | D-02, C-02, Topic 6 |
| P-21 | Effect sizes with uncertainty | departs | D-02, D-03 |
| P-22 | Scatter consistent with method | not enough detail to tell | D-02 |
| P-23 | Resolution stated and adequate | departs | Topic 3; B-01 |
| P-24 | Non-uniqueness addressed | departs | Topic 2; C-01 |
| P-25 | Phantom validation of claimed structure | departs | Topic 2 |
| P-26 | Goodness of fit | departs | Topic 2 |
| P-27 | Regional Q defined | departs | D-04, Topic 4 |
| P-28 | Topological bookkeeping closes | not enough detail to tell | F-01 |
| P-29 | Monte Carlo parameters matched and reported | departs | Topic 5; E-01 |

## Effect on verdicts

No verdict changed.
