# Scrutiny, group E: Mechanisms

### E-01: Barrier height in the rigid model

**Check.** Fig. 5 runs from −80 to +25 meV. Independently, at the midpoint r = 1.70 Å, 2 × 4ε[(σ/r)¹²−(σ/r)⁶] with ε = 40 meV, σ = 1.72 Å gives +25 meV, and the minima 2 × (−40) = −80 meV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 5 and the stated potential give 105 meV.

### E-02: Activation turns on at three molecules

**Claim (verbatim).** "In both cases, a significant probability switch on at a local load of three molecules." (§3.4, p.10)

**Assessment.** The plotted values are 0.11–0.19 at three and 0.49–0.60 at four. Temperature, σ, rigid or flexible case and statistics are not given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Would settle it:** State conditions and error bars.
- **Summary:** Fig. 7 rises from zero at three molecules, without temperature, sampling or uncertainties.

### E-03: Load-dependent barrier mechanism

**Claim (verbatim).** "as the load increases and the B regions become populated, the energy of a molecule located there also increases, surpassing the energy barrier, and eventually entering regions C." (§3.4, p.9)

**Assessment.** The rigid model shows loops without any structural motion, so molecule–molecule effects must be what opens the path there. The quantitative support compares a crowded molecule's energy with a barrier computed for an isolated one; neighbours near the saddle change the barrier too, and no crossing rates or free energies are computed. Cooperative loading effects on barriers are a known idea the paper cites [C-006]. Established: a plausible mechanism within the 2D model.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §3.4, Fig. 5, Fig. 7
- **Would settle it:** Measure transition rates or free-energy barriers against local load.
- **Summary:** Crowding raises particle energies in the model, but the barrier used is that for a lone molecule.

### E-04: Expansion not needed for hysteresis

**Claim (verbatim).** "the bundle expansion under the hydrogen adsorption is not essential for the hysteretic behavior." (§3.4, p.10)

**Assessment.** Rigid disks give loops at 50 and 77 K, so flexibility is unnecessary in the model at these temperatures. Nothing shows this carries to the material.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Would settle it:** As for C-03.
- **Summary:** True for the disk model; not tested for the material.

### E-05: 150 K contrast implicates deformation

**Claim (verbatim).** "the fact that at 150 K the hysteresis shows up only in the flexible case strongly suggests that the adsorption induced deformation of the nanostructure must have a significant effect" (§3.4, p.10)

**Assessment.** Rigid runs use σ = 1.72 Å and flexible ones 2.26 Å. Flexibility also adds thermal breathing of the windows, which the paper itself invokes to explain the larger σ. So the 150 K difference cannot be assigned to adsorption-induced deformation. At high pressure the flexible bundle is compressed, not expanded (p.9).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §3.4, Fig. 6
- **Would settle it:** Runs at equal effective barrier with and without flexibility, reporting the disk gap against load.
- **Summary:** The two cases also differ in molecular size, and no load-induced deformation is measured in the model.

### E-06: Expansion gates the channels

**Claim (verbatim).** "Larger gaps imply a lower energy barrier between interstitials and therefore Fig. 4 describe a H2 loading-dependent gate opening/closing mechanism." (§3.4, p.10)

**Assessment.** The first step is sound: with the paper's potential, widening the 3.4 Å disk gap by 0.3 Å removes nearly all of the 105 meV barrier at σ = 1.72 Å (my calculation). The second step is not: the measured gap is 3.07–3.45 Å with a molecule of realistic size, for which the slit is far narrower than in the tuned model, no real-material barrier is computed, the atomistic runs saw no entry, and the measured g itself has the bias of B-04. Established: a gate mechanism is possible in the model.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: §3.3, §3.4, Fig. 4
- **Would settle it:** Barrier versus g from an atomistic or first-principles calculation at the measured geometry.
- **Summary:** A wider gap lowers the model barrier; that the measured change gates H2 in the material is not shown.

### E-07: Supplementary video shows fluidised motion

**Claim (verbatim).** "Such an effect becomes manifest in the simulations at high enough loads as shown in the supplementary material video [50]." (§3.4, p.10)

**Assessment.** No ancillary file is on arXiv and no journal page exists for this paper that was found. The description also cannot separate a wider gap from crowding.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: ref [50]; arXiv listing
- **Would settle it:** Post the video and quantify transition rates and gap at both loads.
- **Summary:** The video was not supplied.

### E-08: Two mechanisms cause the measured hysteresis

**Claim (verbatim).** "Two microscopic mechanisms are identified as responsible for the metastable hydrogen adsorption" (abstract; §4)

**Assessment.** Estimate (mine): hop rate Γ = ν exp(−ΔE/kT) with ν ≈ 10¹²–10¹³ s⁻¹ and ΔE = 0.105 eV gives about 30–300 s⁻¹ at 50 K, 10⁵–10⁶ s⁻¹ at 77 K and 3×10⁸–3×10⁹ s⁻¹ at 150 K. The 0.105 eV is the rigid-disk value; the 150 K loop occurs only in the flexible case, for which the paper reports no barrier. Even for hundreds of successive hops, a loop from this barrier closes within a fraction of a second at 77 K and far faster at 150 K. For a time of 100 s the barrier would need to be near kT ln(ν·100 s): about 0.2 eV at 77 K and 0.4 eV at 150 K. The simulated loops exist because the window is ~10 ns. Long single-file paths, defects or collective blocking could lengthen times greatly, but none is shown. The equilibration times of the measured isotherms were not available here. Also: tuned σ (C-03), confounded comparison (E-05), unseen video (E-07). Established: two candidate ways a narrow-window lattice can show hysteresis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, §3.4; calculation
- **Would settle it:** Measured uptake relaxation against time and temperature, compared with barriers computed for the real geometry.
- **Summary:** Both are candidates shown in a 2D model on ~10 ns; the reported 0.1 eV barrier would not trap H2 for laboratory times at 77 K or 150 K.

### E-09: Branch asymmetry from initial conditions

**Claim (verbatim).** "The observed difference in branch metastability where the desorption branches are at best marginally metastable comes from the asymmetry in the initial conditions." (§3.4, p.10)

**Assessment.** Within the model, desorption starts from a filled equilibrated state and adsorption from an empty, hindered one, and the crosses agree. It is a statement about the simulation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with desorption starting from an equilibrated, open state in the model.

## Group E summary

- Verdicts: 2 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
