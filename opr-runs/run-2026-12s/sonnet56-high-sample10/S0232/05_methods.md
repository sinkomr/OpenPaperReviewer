# Phase 5: Methods deep-dive

## Topic 1: what SANS tomography constrains

**What the paper does.** Records about 30 to 31 SANS patterns per state while rotating (±10°) and tilting (±5°) sample and field together (p. 11), and presents the reconstructed volumes as the sample's three-dimensional structure (Abstract, p. 4, captions).

**What standard practice requires.** State what a reconstructed volume represents and at what resolution in each direction. The method paper says no portion of the sample looks exactly like a reconstruction, that many reconstructions fit, and that there is no one-to-one mapping to any volume [C-001]. The tomographic precursor was shown on periodic samples [C-010].

**Assessment.** Gap. The beam illuminates about 10⁹ times the reconstructed volume (calculation, assuming the crystal size in [C-001]), so the patterns are averages over all local configurations. At the lattice peak the largest scanned angle gives q_z ≈ q0 sin 10° = 9×10⁻⁴ Å⁻¹, a period of about 0.7 µm along the beam; only the weaker scattering at larger in-plane q reaches further, to about 0.17 µm at the detector edge. Fig. 2a covers 72 nm and Fig. 3 gives no depth scale. Depth detail on the scale of tens of nanometres is therefore not shown to come from the data. Sound: a three-dimensional data set of this kind does constrain average in-plane structure and average longitudinal correlation lengths.

**Claims affected.** A-06, B-01, B-04, C-01, C-05, F-02.

**What would close it.** A statement of what the volumes represent, depth resolution from phantoms at this coverage, and features reported as frequencies over many reconstructions.

## Topic 2: regularizer, seeding, uniqueness and fit

**What the paper does.** The SM names the inputs (Ms, h tuned to ⟨mz⟩, q-space resolution, grid; p. 13) and refers to refs. 21 and 51 for the technique. It does not state the objective function, its free-energy terms or weights, the initial state, convergence, residuals, or the number of reconstructions per state. No phantom test is reported.

**What standard practice requires.** An under-determined inversion is reported with its regularizer, seed, residuals and tests of which features survive changes of these [C-001].

**Assessment.** Gap, and the largest one. With about 1.7×10⁷ unknowns against about 5×10⁵ measured pixels (calculation), features can come from the free energy and the seed. The free energy used in [C-001] contains exchange, DMI and Zeeman terms, which by themselves favour skyrmion-like tubes, vortex textures and monopole-mediated junctions. Finding these in the output is therefore not an independent observation of them.

**Claims affected.** B-01, B-02, B-04, B-06, C-01, C-03, C-05, D-05, D-06.

**What would close it.** Full objective and settings; residuals per state; at least several independent seeds; a regularization-weight scan; phantoms with and without skyrmioniums and meron bundles.

## Topic 3: calibration and stated values

**What the paper does.** Wavelength 8 Å (p. 3) and 10 Å (p. 11); voxel 14.8 nm (p. 13), while the Fig. 2c curves are sampled every 14.3 nm; h chosen per state to match susceptibility ⟨mz⟩ (p. 13); 4πMs = 1900 G.

**What standard practice requires.** One value for each setting, and the fitted values listed [C-001].

**Assessment.** Gap, limited in effect. The inconsistencies do not by themselves change a topological conclusion, but the wavelength fixes the length scale. Sound: tying ⟨mz⟩ to an independent magnetometry measurement is a useful constraint, and temperature and field agree with the earlier sample characterization [C-004].

**Claims affected.** A-03, A-04, A-05.

**What would close it.** A table of λ, dq, dx, h and ⟨mz⟩ per state.

## Topic 4: topological and emergent charge

**What the paper does.** Integrates the charge density over hand-drawn regions of one slice per state (Table I, Supp. Table I) and draws ρ_em isosurfaces (Figs. 3, Supp. 2).

**What standard practice requires.** A domain on which the integral is an invariant, or a statement that it is not one [C-002; C-017 for when fractional values are meaningful]; for merons, half-integer charge [C-003]; for monopoles, an integrated charge with stated threshold and smoothing [C-001].

**Assessment.** Gap. The regions are about 2 to 3.5 voxels wide, no boundary rule or uncertainty is given, no monopole charge or isovalue is stated, and objects called merons or bimerons have no reported charge. Sound: the skyrmionium slice has a boundary with uniform spin direction, so its Q ≈ 0 follows.

**Claims affected.** B-03, B-06, C-03, C-04, D-02, D-03, D-04, D-05, D-08.

**What would close it.** Regions bounded at mz = 0, Q against region size, lattice-based charge with a stated rule, slice-by-slice balance of Q and enclosed monopole charge.

## Topic 5: Monte Carlo simulation

**What the paper does.** One simulation with random exchange, bulk DMI and Zeeman term (A = 10 pJ/m, D = 3.93 mJ/m², Ms = 1×10⁶ A/m, H = 0.14 T; Supp. Fig. 1); the main text also lists cubic anisotropy.

**What standard practice requires.** Full Hamiltonian, disorder distribution, lattice, temperature, update count, initial state, and the relation of the parameters to the sample.

**Assessment.** Gap. The constants equal those of the method paper's phantoms [C-001] and give a 32 nm helix period against about 121 nm in the sample. Lattice size, temperature, steps and disorder amplitude are absent. Fig. 4 shows stripe domains without charges. Sound: including random exchange is a reasonable way to represent site disorder [C-015].

**Claims affected.** E-01, E-02, E-03.

**What would close it.** The settings above, reduced parameters matched to the sample, Q and ρ_em of the simulated objects, and several disorder realizations.

## Topic 6: selection, replication and uncertainty

**What the paper does.** Shows one skyrmionium, one meron bundle, one slice per state for vortex charges, 4 to 8 regions each.

**What standard practice requires.** A stated selection rule, counts, and spread.

**Assessment.** Gap. No object counts, no selection rule, no uncertainty on any charge or length. Trends over field and order rest on a handful of values and the two 0.035 T ordered slices disagree (Supp. Table I, column d; p. 16).

**Claims affected.** B-01, B-02, D-02, D-03.

**What would close it.** Whole-volume statistics of objects and vortex charges for each state.

## Topic 7: availability and presentation

**What the paper does.** No data or code availability statement. Figures lack depth labels and scale bars for the slice series (Fig. 3), energy units (Fig. 2c); the Fig. 4 caption names panels f and g that do not exist.

**What standard practice requires.** Raw patterns, reconstructions and code with a stated location; labelled depths, scales and units.

**Assessment.** Gap. Without the reconstructed volumes and patterns none of the object-level claims can be checked by a reader.

**Claims affected.** all object-level claims.

**What would close it.** Deposit of SANS images, inputs, reconstructions and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Reconstruction code and description | departs | Topics 2, 7 |
| P-3 | Uncertainties on reported quantities | departs | Topic 6; D-05 |
| P-4 | Uncertainty carried into derived objects | departs | Topics 2, 4 |
| P-5 | Calibration of inputs | departs | Topic 3; A-04, A-05 |
| P-6 | Comparison where objects should be absent | departs | Topic 2; B-01 |
| P-7 | How shown regions were selected | departs | Topic 6; D-02 |
| P-8 | Ordinary alternatives tested | departs | Topic 2; B-01, D-06 |
| P-9 | Processing steps described | departs | Topic 2 |
| P-10 | Raw data and residuals shown | departs | Topic 2; A-02 |
| P-11 | Robustness to settings | departs | Topic 2 |
| P-12 | Evidence excludes ordinary explanations | departs | B-01, C-01, D-06 |
| P-13 | Independent line of evidence | departs | B-01; only one simulation, E-01 |
| P-14 | Abstract statements match results | departs | F-02, F-08, D-06 |
| P-15 | Values consistent | departs | Topic 3; A-05, E-02 |
| P-16 | Derived numbers recomputable | complies | group A note; A-04 |
| P-17 | Figures labelled and match text | departs | Topic 7; C-02, C-04 |
| P-18 | Different panels show different data | complies | D-01 |
| P-19 | Number of objects behind statements | departs | Topic 6 |
| P-20 | Trends with size and spread | departs | D-02, D-03, D-04 |
| P-21 | Depth information of angular coverage | departs | Topic 1; C-05 |
| P-22 | What a reconstruction represents | departs | Topic 1; A-06 |
| P-23 | Phantom validation for claimed features | departs | Topic 2 |
| P-24 | Uniqueness examined | departs | Topic 2 |
| P-25 | Residuals per state | departs | Topic 2 |
| P-26 | Charge computed on suitable domain | departs | Topic 4; D-05 |
| P-27 | Monopole identification criteria | departs | Topic 4; C-01 |
| P-28 | Meron criterion applied | departs | Topic 4; B-06, C-03 |
| P-29 | Simulation parameters match sample | departs | Topic 5; E-02 |
| P-30 | Simulation settings stated | departs | Topic 5 |
| P-31 | Simulation shows claimed mechanism | departs | Topic 5; E-01 |

## Effect on verdicts

No verdict changed.
