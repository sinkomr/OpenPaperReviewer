# Phase 3: Group C: Calculated stability, mechanics and orientation

### C-01: Ni3InN is dynamically stable

**Claim (verbatim).** "First-principles phonon calculations confirm the dynamical stability of cubic phase Ni3InN" (Abstract; Fig. 1D, fig. S1)

**Internal evidence.** No imaginary modes in Fig. 1D or fig. S1. The two plots agree when the Ni3InN panel of Fig. 1D is read on its own scale; on the shared axis its frequencies read about 12 % high.

**Literature.** Bulk cubic InNNi3 has been synthesized [C-002].

**Alternatives.** Harmonic 0 K calculation for the stoichiometric cell.

**Standard practice.** Adequate for the statement made.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1D, fig. S1; C-002
- **Summary:** No imaginary modes; bulk compound has been made.

### C-02: Stability across the X3InN series

**Claim (verbatim).** "The results show that the spectra of Ti₃InN, Cr₃InN, Mn₃InN, Fe₃InN, and Ni3InN show a complete absence of imaginary modes throughout the Brillouin zone, confirming their dynamical stability, whereas V₃InN and Co₃InN exhibit dynamical instabilities" (Results p. 3, Fig. 1D)

**Internal evidence.** Fig. 1D shows the stated pattern. Fig. 2G gives Ti3InN C11 ≈ 148 GPa < C12 ≈ 158 GPa, violating C11 − C12 > 0 [C-001], which corresponds to an unstable long-wavelength shear mode. The two calculations disagree for Ti3InN.

**Literature.** Cubic stability conditions [C-001].

**Alternatives.** Magnetism (not treated) or different relaxed volumes in the two calculations.

**Standard practice.** Phonon slopes and elastic constants are cross-checked (P-12).

**Strongest reading.** The result holds for the Ni compound; Ti3InN is not settled.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1D, Fig. 2G; C-001
- **Would settle it:** Recomputing Ti3InN elastic constants and the long-wavelength acoustic branches with the same settings.
- **Summary:** Plots match, but Ti3InN has C11 < C12 in Fig. 2G, which is mechanically unstable.

### C-03: C11 high and C44 low in all X3InN

**Claim (verbatim).** "All X₃InN compounds exhibit enhanced C₁₁, reflecting strong resistance to uniaxial compression, while their C₄₄ values are significantly reduced" (Results p. 4, Fig. 2G)

**Internal evidence.** Ti3InN: C11 ≈ 148 GPa, not enhanced relative to C12 ≈ 158 GPa; C11 spans a factor of three across the series.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** P-12.

**Strongest reading.** For Cr to Ni, C11 ≈ 300–430 GPa and C44 ≈ 60–130 GPa.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2G
- **Would settle it:** Corrected Ti3InN values or restriction of the statement.
- **Summary:** Ti3InN has C11 below C12 in the plotted data.

### C-04: Young's modulus value

**Claim (verbatim).** "Notably, Ni₃InN exhibits a remarkably high Young’s modulus (~201.5 GPa)" (Results p. 4, Table 1)

**Internal evidence.** From Fig. 2G (C11 = 300, C12 = 132, C44 = 58 GPa) the Voigt–Reuss–Hill polycrystal modulus is 180 ± 8 GPa and the [100] modulus is 219 ± 8 GPa. Neither is 201.5. The measured Poisson ratio is not a measurement; all values are calculated.

**Literature.** Ref. 33, cited by the paper, gives E = 172 GPa (GGA-PBE) and 213 GPa (LDA) [C-001].

**Alternatives.** Another definition (for example a biaxial or directional modulus) may have been used.

**Standard practice.** State the definition (P-12).

**Strongest reading.** A calculated modulus of roughly 170–220 GPa depending on definition and functional.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2G; C-001
- **Would settle it:** The formula, averaging scheme and elastic constants used.
- **Summary:** The value has no stated definition; the paper's own constants give about 180 GPa (isotropic average).

### C-05: Stiffness matches or surpasses perovskite oxides

**Claim (verbatim).** "underscoring its capability to not only match but potentially surpass conventional perovskite oxides in mechanical properties." (Results p. 4, Fig. 2H)

**Internal evidence.** Table 1 mixes values from experiment and DFT and omits SrTiO3 and LaAlO3; SrNiO3 appears in Fig. 2H only.

**Literature.** Room-temperature SrTiO3 constants 317.2, 102.5, 123.5 GPa (Bell and Rupprecht, as tabulated in [C-007]) give E[100] = 267 GPa and a polycrystal average of 286 GPa. Ref. 41 [C-014] is a calculation about BiFeO3 phases.

**Alternatives.** None changes the ordering: even 219 GPa is below SrTiO3.

**Standard practice.** Compare like with like (P-6).

**Strongest reading.** Calculated Ni3InN exceeds the oxides listed in Table 1, and is softer than SrTiO3, which is not listed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1; C-007; C-001
- **Would settle it:** A like-for-like table (same method and averaging) that includes the substrates.
- **Summary:** Exceeds the oxides listed, but SrTiO3, one of the paper's own substrates, is stiffer (about 267–286 GPa) and is left out.

### C-06: Poisson ratio implies mechanical stability

**Claim (verbatim).** "This correspondence indicates that Ni₃InN can maintain mechanical stability under both in-plane and hydrostatic stress conditions." (Results p. 5)

**Internal evidence.** Stability of a cubic crystal follows from C11−C12 > 0, C44 > 0, C11+2C12 > 0, which the Ni values satisfy.

**Literature.** These conditions and their satisfaction for InNNi3 are in [C-001].

**Alternatives.** Not applicable.

**Standard practice.** P-12.

**Strongest reading.** The compound is mechanically stable by the Born conditions; the comparison with steel adds nothing to that.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Results pp. 4-5; C-001
- **Would settle it:** Stating the Born conditions with the computed constants.
- **Summary:** A Poisson ratio similar to steel is not a stability criterion.

### C-07: (011) preference agrees with surface energies

**Claim (verbatim).** "while an unexpected (011)-orientation forms on DyScO₃, aligning with surface-energy predictions." (Abstract; Fig. 2F)

**Internal evidence.** Fig. 2F orders (011) below (001) only at 2.81 %. At 1.69 % the difference is 0.0007 eV/Å², about 1 %. No slab, termination, chemical potential or convergence is given. The films are relaxed (c/a ≈ 1, fig. S5), so the surface of a growing 30 nm film is not under the substrate strain assumed. The strain axis assumes 3.84 Å (A-05): at the measured 3.785 Å, SrTiO3 sits near 3.2 %, past the plotted crossing, yet grows (001) (if the slabs are referred to the bulk constant, which is not stated).

**Literature.** None cited for the method.

**Alternatives.** DyScO3 surface termination and interface chemistry, or nucleation on a disordered interlayer (1.05 nm dark layer), can select the orientation; none is tested.

**Standard practice.** Orientation selection is argued from interface plus surface energy with stated terminations (P-3).

**Strongest reading.** For an unspecified strained slab model, the computed (001) and (011) energies cross near 1.7 %. This does not show why the film on DyScO3 is (011).

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2F, Fig. 3G, fig. S5; Methods p. 7
- **Would settle it:** Surface and interface energies with stated slabs, terminations and chemical potentials at the measured film constants, and growth on substrates that vary strain at fixed chemistry.
- **Summary:** The calculation is undocumented and uses strain states the films do not have.

### C-08: Stiffness governs the unusual strain relaxation

**Claim (verbatim).** "demonstrated the unique strain relaxation mechanisms governed by the material's exceptional stiffness and intrinsic orientation preferences" (Conclusions p. 7; title)

**Internal evidence.** Three substrates, one thickness. Calculated Ni3InN constants are among the lower of the X3InN series (Fig. 2G) and below SrTiO3 [C-007]; no comparison film with lower stiffness is grown. Relaxation at 30 nm with a few per cent misfit is ordinary.

**Literature.** E = 172 GPa for this compound (GGA) [C-001].

**Alternatives.** Misfit relaxation above a critical thickness set by misfit (3–4 % from the measured spacing), weak or reactive interface bonding, and substrate-specific nucleation each explain the observations without unusual stiffness. Nothing excludes them.

**Standard practice.** A mechanism claim needs the proposed variable varied or a quantitative model (P-3).

**Strongest reading.** The films relax close to the interface and take (011) orientation on DyScO3; the cause is open.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-05, C-07
- **Basis:** paper: Figs. 2G-H, 3; C-007; C-001
- **Would settle it:** A thickness series at fixed substrate measuring critical thickness, compared with misfit-dislocation theory, and substrates of equal chemistry with different spacing.
- **Summary:** Ni3InN is not exceptionally stiff, and no experiment links stiffness to the relaxation.

### C-09: Abrupt relaxation beyond a critical strain

**Claim (verbatim).** "once a critical strain threshold is exceeded, the system undergoes abrupt relaxation processes, such as an orientation transition from (001) to (011)" (Results p. 5)

**Internal evidence.** One orientation change between the second and third substrate.

**Literature.** None.

**Alternatives.** Substrate chemistry or surface preparation.

**Standard practice.** Thresholds are bracketed by a series (P-7).

**Strongest reading.** The orientation differs on DyScO3.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2A, 3
- **Would settle it:** A finer series of substrate spacings, ideally of one chemistry.
- **Summary:** Three chemically different substrates cannot define a threshold or abruptness.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 5 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05, C-07
- Registry changes made in this phase: none
