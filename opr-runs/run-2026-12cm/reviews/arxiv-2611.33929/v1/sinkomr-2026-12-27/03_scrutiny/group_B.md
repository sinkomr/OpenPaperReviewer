# Scrutiny, group B: Interface dipole and binding

### B-01: Dipole raises low and lowers high work functions

**Claim (verbatim).** "interface dipoles increase the eWF of low WF metals and decrease the eWF of high WF metals, a phenomenon intrinsic to FLP." (Physics of the interface dipole, p. 6)

**Internal evidence.** Sn/MoS2: 4.37 to 4.68 eV; Pd/MoS2: 5.29 to 5.02 eV (Fig. 2c,d). Across Fig. 1, low-WF metals move up and high-WF metals down, with some exceptions (Cu moves down).

**Literature.** Consistent with [C-001, C-003].

**Alternatives.** Pauli push-back also lowers work functions independent of charge transfer [C-001].

**Standard practice.** Adequate as a general statement ('In general'). Items: P-9.

**Strongest reading.** The compression of work functions toward the middle holds as a trend.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c,d; paper: Fig. 1; C-001
- **Summary:** Shown by the calculated potential profiles and consistent with earlier DFT.

### B-02: Size of the dipole step

**Claim (verbatim).** "estimates (εS~ε0) indicate a significant ΔVS of ~0.5 eV for practical interface charge densities of 10¹³ cm⁻² across atomic-scale interlayer distances (~2.5 Å)." (Physics of the interface dipole, p. 7)

**Internal evidence.** e n d / eps0 = (1.602e-19 C)(1e17 m^-2)(2.5e-10 m)/(8.854e-12 F/m) = 0.45 V.

**Literature.** Elementary electrostatics.

**Alternatives.** The effective distance and permittivity are not measurable separately, as the paper says.

**Standard practice.** Order of magnitude only. Items: P-10.

**Strongest reading.** A step of about 0.45 eV for those inputs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 7
- **Summary:** The estimate recomputes to 0.45 eV.

### B-03: Binding follows a 6-3 Lennard-Jones form

**Claim (verbatim).** "the attractive interaction's power law varies approximately as 1/d³, i.e. n≃3, which is consistent with the Hamaker approach, and insensitive to exchange functionals" (Interlayer interaction and binding, p. 8; Table 2, Fig. 3a, Fig. S3)

**Internal evidence.** Table 2 gives n = 2.7 to 3.8 (hBN 3.6, Hf 3.8, Sb 2.7). Fig. S3 shows vdW-DF2 fits with n = 2.6-2.8 for Sb, Au, Pd, Pt, lower than the optB86b values for the same metals (3.0-3.1). The half-space integral -C rho pi/(6 d^3) recomputes correctly. The SI states that Ti and Hf deviate from the fit by 2-4 meV/A^2.

**Literature.** Ref. [27] is a modelling paper on bacterial adhesion; the 1/d^3 half-space result is textbook.

**Alternatives.** An exponent fitted with the repulsive power tied to twice the attractive one over a limited range near the minimum is not the asymptotic dispersion exponent.

**Standard practice.** No fit range or uncertainty on n. Items: P-9.

**Strongest reading.** Calculated binding curves are reasonably described by an n-2n form with n roughly 3 (2.6-3.8).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 2; paper: Fig. S3
- **Would settle it:** Fit the long-range tail separately and report n with uncertainties.
- **Summary:** n ranges from 2.6 to 3.8 across metals and functionals; it is approximate, not insensitive.

### B-04: Binding energies agree with experiment

**Claim (verbatim).** "the calculated binding energy, or interface adhesion energy (IAE), for bilayer MoS2, hBN/MoS2, and graphene/MoS2 exhibits good agreement with experimental data." (Interlayer interaction and binding, p. 8; Fig. 3b)

**Internal evidence.** Bilayer MoS2: 25.5 meV/A^2 = 0.41 J/m^2 (calculated) against 0.48 J/m^2 (triangle). Table 2 has no graphene row, although Fig. 3b plots it.

**Literature.** Rokni and Lu report 0.482 ± 0.032 J/m^2 for MoS2 cohesion and measured the graphene/MoS2 and MoS2/hBN interfaces [C-004]; the values for the heterointerfaces are in their supplementary tables, which were not read.

**Alternatives.** Not applicable.

**Standard practice.** Calculated MoS2/MoS2 is about 15% below the measured value; no tolerance for 'good' is stated. Items: P-9.

**Strongest reading.** Within about 15% for bilayer MoS2.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; paper: Fig. 3b
- **Would settle it:** Compare with the values in the supplementary tables of the cited work, with uncertainties.
- **Summary:** MoS2 value agrees to 15%; the two heterointerface benchmarks were not available to check.

### B-05: FLP governed by dipoles and Lennard-Jones forces

**Claim (verbatim).** "Our findings indicate that FLP is intrinsically governed by both long-range dipole interactions and extended short-range Lennard-Jones potentials." (Abstract)

**Internal evidence.** The dipole step is shown (Fig. 2). The Lennard-Jones form is fitted to binding energy against distance (Fig. 3); no calculation connects the LJ parameters (Eb, d0, n) to the barrier, the dipole or the slope. The link offered is that binding sets the separation and the separation changes the dipole (Fig. 6). Metal-induced gap states and hybridization are invoked in the text at short range and are not separated from the dipole.

**Literature.** Gong et al. attribute partial pinning at metal-MoS2 contacts to the interface dipole and to gap states from weakened S-Mo bonding [C-003].

**Alternatives.** Gap states, orbital hybridization and Pauli push-back set the size of the dipole; the calculation does not apportion them.

**Standard practice.** A mechanism claim needs a decomposition (e.g. projected DOS and charge transfer against slope), or a model predicting the dipole from the interaction parameters. Items: P-9, P-11.

**Strongest reading.** An interface dipole, whose size depends on the equilibrium separation set by the metal-TMD interaction, accounts for the difference between clean-metal WF and TMD-side WF.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; paper: Fig. 6; C-003
- **Would settle it:** A quantitative model that gets the dipole step from the fitted interaction parameters, tested across metals.
- **Summary:** The dipole role is shown; no quantitative link from the Lennard-Jones potential to pinning is given.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
