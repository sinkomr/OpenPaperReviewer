# Group D: Inter-tetrahedron correlations and the Potts interpretation

### D-01: inter-tetrahedron distances change across the transition

**Claim (verbatim).** "A change in the distribution of inter-tetrahedron bond distances at r = 4.6Å and to the phonon modes … across the phase transition temperature further corroborate this structural model." (Sec. V; phonon half is E-07)

**Internal evidence.** Fig. 4 shows a real difference between 10 K and 140 K at 4.2–5.0 Å (for example a maximum near 4.28 Å only at 140 K). 70 K and 90 K data were measured but are not shown, there are no uncertainties, and the two temperatures are 130 K apart (P-4).

**Literature.** 4.646 Å is the longer Nb–Nb distance of the breathing lattice at 300 K [C-001].

**Alternatives.** Ordinary thermal evolution of the many overlapping pairs in this range; ripple changes. The paper's own simulations find this region nearly blind to the ordering (D-03).

**Standard practice.** A temperature series through Tc showing a step or kink.

**Strongest reading.** G(r) at 4.2–5.0 Å differs between 10 K and 140 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4, Sec. II
- **Would settle it:** the 70 and 90 K data and further points above Tc.
- **Summary:** A difference between 10 and 140 K is shown, not a change tied to 93 K.

### D-02: RMC states are randomly distributed

**Claim (verbatim).** "This method of manually counting the number of like-stated tetrahedra in RMC-refined structures suggested that this model is randomly distributed." (Sec. IV B)

**Internal evidence.** Fig. 8a follows the random line. But (P-2) the bars, measured at 600 dpi, sum to about 10,900 (±100) at both temperatures, whereas a 15×15×15 supercell with four small tetrahedra per cell has 13,500; 4×14³ = 10,976. About a fifth of the tetrahedra are unaccounted for. The stated 11 Å neighbour cutoff exceeds the lattice constant (10.78 Å [C-001]), so, applied between tetrahedron centres, it would give 12 + 6 = 18 neighbours, while the histogram has mean ≈ 3.0, as for 12. Every tetrahedron is forced into one of four states with no distortion threshold, so thermal noise is classified as a state. The text's two descriptions of the classification rule ("displaced furthest" and "smallest x, y, or z") are not obviously equivalent.

**The paper's own caveat.** Sec. IV B says the agreement with a random distribution "is not sensitive to the long-range (inter-tetrahedra) behavior of the structure", and no conclusion in Sec. V rests on it.

**Literature.** RMC models are not unique [C-003]; the paper itself notes that RMC maximises entropy.

**Alternatives.** Random states because RMC randomises unconstrained correlations; because the model does not fit below 5 Å (Fig. 7); or because the classifier is noise-dominated. None excluded.

**Standard practice.** A null test on synthetic data with known order, and runs from ordered starting boxes.

**Strongest reading.** In these RMC boxes the assigned states are uncorrelated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 7, 8a, Sec. II; C-001; C-003
- **Would settle it:** recovery of a known ordered arrangement from simulated data through the same RMC and classification code, with the tetrahedron count reconciled.
- **Summary:** The counting pipeline has unexplained inconsistencies and cannot show what the sample's correlations are.

### D-03: the PDF does not distinguish random from AF order

**Check.** Fig. 8b shows the two simulated curves overlapping apart from a small difference near 4.5–4.7 Å. This is the paper's own calculation, at one amplitude in the figure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The simulated curves are nearly identical.

### D-04: the order is antiferromagnetic-Potts

**Claim (verbatim).** "we have posited that these distortions correspond to an \"antiferromagnetic\" version of the model in which neighboring tetrahedra distort along different vertices to one another" (Sec. IV D)

**Internal evidence.** The paper's own Fig. 8a has only about 350 of about 10,900 tetrahedra with no like-state neighbour, and a mean of 3 of 12. Perfect AF order, as defined here, would put every tetrahedron at zero. Sec. IV B concludes the arrangement looks random and that the PDF cannot distinguish the two.

**Literature.** None.

**Alternatives.** Random or short-range correlated order; long-range orthorhombic order [C-001].

**Standard practice.** A measurement sensitive to the correlation (diffuse scattering).

**Strongest reading.** AF order is a hypothesis the data neither establish nor, given D-02's problems, firmly refute for the real sample; the paper's own analysis does not show it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8, Sec. IV B
- **Would settle it:** single-crystal diffuse scattering compared with AF and random models.
- **Summary:** No result supports AF order and the paper's own histogram looks random.

### D-05: the AF phase has extensive degeneracy

**Claim (verbatim).** "the low-temperature phase would exhibit a macroscopic, extensive degeneracy through the arrangement of the distortions to each tetrahedron" (Sec. IV D)

**Internal evidence.** No count is given.

**Literature.** None cited for it.

**Calculation by the review.** Exhaustive enumeration of proper 4-colourings (all 12 neighbours different) on periodic fcc clusters. In units of the cubic half-spacing, Lx×Ly×Lz = 4×4×4 (32 sites) gives 240; 4×4×6, 528; 4×4×8, 1680; 4×4×10, 6288; 6×6×6 (108 sites), 1104. ln W/N falls from 0.171 to 0.065 as size grows. The growth along one axis is close to 6·2^L, as expected for stacked two-colour checkerboard planes with a free shift each: with all three dimensions growing, W grows as exp(c N^(1/3)), so the entropy per site vanishes (at fixed 4×4 cross-section, ln W/N would instead level off near ln 2/8). An extensive count would need ln W/N to tend to a constant.

**Alternatives.** With a distortion-state model other than nearest-neighbour AF (for example random states), the degeneracy is extensive, but that is not the AF model.

**Standard practice.** State the Hamiltonian and count its ground states (P-9).

**Strongest reading.** The nearest-neighbour AF model has many ground states, growing exponentially with linear size, not with volume.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV D (model definition in Sec. II); review calculation above
- **Would settle it:** a Hamiltonian with further terms, and its ground-state entropy.
- **Summary:** The nearest-neighbour AF q=4 fcc model has subextensive degeneracy.

### D-06: the transition changes the manifold of accessible distortions

**Claim (verbatim).** "The phase transition then corresponds to a change in the manifold of accessible distortions to the Nb4 clusters." (Sec. V)

**Internal evidence.** The same split feature appears at 10 and 140 K (C-01). Fig. 8a is the same at both temperatures. No set of accessible states is measured on either side, and no probe of dynamics (a "dynamic picture", Sec. IV D) is used.

**Literature.** Kojima et al. state that their diffraction does not distinguish static from dynamic local distortions and that dynamic probes are required [C-001].

**Alternatives.** Long-range ordering of already distorted tetrahedra (as solved in [C-001]); freezing of dynamic distortions; a change of amplitude.

**Standard practice.** A time-scale-sensitive probe and a temperature series (P-4, P-6).

**Strongest reading.** Local distortions exist on both sides; what changes at 93 K is not identified.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 4, 8a; C-001
- **Would settle it:** temperature-dependent local and dynamic probes (diffuse or inelastic scattering) through 93 K.
- **Summary:** No measurement shows which states become accessible or cease to be.

### D-07: four distortions give a basis for a q=4 model

**Check.** Four trigonal elongations per tetrahedron, with tetrahedron centres on an fcc lattice, give a four-state variable (Fig. 1). This is geometry, not evidence that a Potts interaction governs it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The mapping of states is geometrically sound.

### D-08: the transition is driven by a four-state Potts model

**Claim (verbatim).** "we propose that this phase transition … is driven by a four-state Potts model whose states correspond to Jahn-Teller distortions of its network of corner-sharing Nb tetrahedra" (Abstract)

**Internal evidence.** No order parameter, correlation length or Hamiltonian; no interaction energy is estimated; the state histogram is the same above and below (Fig. 8a). The entropy in Fig. 2d rises by about 0.8 J mol⁻¹ K⁻¹ through the anomaly (0.37 at 87 K, 1.14 at 100 K; 1.40 at 117 K). Ordering one four-state variable per formula unit would release up to R ln 4 = 8.314 × 1.386 = 11.5 J mol⁻¹ K⁻¹; the change from 87 to 100 K is 7 % of that, and even the whole 1.40 J is 12 % (P-18). The figure's guide lines are fractions of R ln 2, and the shortfall is not discussed. Strong short-range correlations above Tc could absorb entropy, but then the states would not be random at 140 K, contrary to Fig. 8a (if that histogram is meaningful, which D-02 doubts; otherwise it shows nothing either way).

**Literature.** Kojima et al. report a smaller entropy still (about 0.1 J K⁻¹ mol⁻¹, on their per-mole basis) and take it to mean the orbital degeneracy is already lifted above Ts [C-001].

**Alternatives.** Cooperative ordering of molecular orbitals into the P212121 structure [C-001]; a glass-like freezing; another structural order with weak superlattice intensity. Fig. 10 argues against P212121 in this powder near 90 K only.

**Standard practice.** An order parameter or correlation function that changes at Tc; entropy accounting (P-5, P-6).

**Strongest reading.** The tetrahedra carry a local distortion for which a four-state description is a natural hypothesis; the transition has not been shown to be a Potts transition. The abstract says "propose", but also "Here we provide evidence of the relevant displacive modes through which the model is realized", and Sec. V states it as due to the model.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 2d, 8a; C-001
- **Would settle it:** measured inter-tetrahedron correlations changing at 93 K, with entropy consistent with them.
- **Summary:** Nothing measured shows four-state ordering at 93 K, and the entropy is only about a tenth of R ln 4.

### D-09: it is the known q=4 fcc Potts transition

**Claim (verbatim).** "the phase transition at T = 93K is due to the theoretically known phase transition of a q = 4 Potts model on an fcc lattice [41]" (Sec. V)

**Internal evidence.** The paper states no property of that transition and compares none with data. Fig. 2a shows no hysteresis and Fig. 2c a broad anomaly about 10 K wide; neither identifies a transition order (no latent-heat measurement).

**Literature.** Kim and Joseph's abstract reports from high-temperature series that in three dimensions the transition is first order for q ≥ 3 [C-002]; the five lattices are not named in the abstract, and the abstract does not say that its result covers an antiferromagnetic coupling such as the paper posits (D-04); a ferromagnetic result would not carry over.

**Alternatives.** As D-08.

**Standard practice.** State the predicted order, degeneracy and entropy and test them (P-6).

**Strongest reading.** A q=4 Potts literature exists; nothing shows this transition is that one.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-08
- **Basis:** paper: Figs. 2a, 2c, Sec. V; C-002
- **Would settle it:** a test of a specific prediction (first-order signature, latent heat, entropy).
- **Summary:** No predicted property of the cited transition is compared with the data.

### D-10: both studies find similar distortions consistent with the model

**Claim (verbatim).** "both reports find similar behavior within individual tetrahedra, in that the Nb4 tetrahedra undergo very similar distortions consistent with the q = 4 Potts model" (Sec. IV D)

**Internal evidence.** Citation.

**Literature.** Kojima et al. find roughly 3-in-1-out tetrahedra in the ordered phase with further orthorhombic splitting, and state that the distortion above Ts is not identified [C-001].

**Alternatives.** The agreement may hold only for the ordered phase.

**Standard practice.** Compare amplitudes and symmetry.

**Strongest reading.** Both report distorted Nb4 units; the ordered-phase solution is roughly trigonal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** refined amplitudes from the present data compared with [19].
- **Summary:** Agreement is rough and does not extend to the distortion type above the transition.

### D-11: order-by-disorder explains the difference from Kojima et al.

**Claim (verbatim).** "The difference in lengthscale of order between Kojima et al. and that reported here may be dominated by an \"order-by-disorder\" effect" (Sec. V)

**Internal evidence.** No composition, defect or stoichiometry comparison. Synthesis differs, and the paper uses two routes itself without comparing them.

**Literature.** Kojima et al. report single crystals with full site occupancy [C-001]. [37] reports, in its abstract, that dilution can restore long-range order in one frustrated Ising model [C-004]; it does not concern this lattice or model.

**Alternatives.** Stoichiometry or impurity differences shifting a conventional transition (93 vs 106 K); 90 K data too close to Tc; powder averaging hiding weak superlattice peaks. Which way disorder would act here is not argued.

**Standard practice.** Measure the same probes on both kinds of sample.

**Strongest reading.** A possible hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Secs. IV D, V; C-001; C-004
- **Would settle it:** characterised samples with both Tc values measured by the same diffraction.
- **Summary:** A hedged explanation with no measurement behind it.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 6 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-08
- Registry changes made in this phase: none
