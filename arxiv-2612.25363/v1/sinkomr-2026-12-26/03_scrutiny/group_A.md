# Group A: background and collision theory

### A-01: width to coherence time

**Check.** T2 = 2ℏ/Γ for a Lorentzian of full width Γ is the standard relation; 2ℏ/0.35 meV = 3.76 ps reproduces the paper's number. Whether the fitted ΓL is the homogeneous width is judged in B-09.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (1)
- **Summary:** Standard relation between Lorentzian width and coherence time.

### A-02: width proportional to collider density

**Check.** Eqs. (3)-(5) follow from impact theory. Table I recomputes from its formula (Q4 = 5.75, Q5 = 4.44, Q6 = 3.81, Q7 = 3.43-3.44), and m = 6 reproduces the van der Waals coefficient 8.08. Proportionality to n holds within the impact and binary-collision limits (see E-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (2)-(5), Table I
- **Summary:** Standard impact theory; coefficients recompute.

### A-03: weak dependence on polarizability

**Claim (verbatim).** "The anisotropy of the L-valley electron mass makes this an estimate, but the quantities derived here depends only weakly on αv ." (Sec. II C)

**Internal evidence.** From Eqs. (4)-(7), ρc ∝ αv^(1/3), ΓL ∝ αv^(2/3), so an inferred density scales as αv^(-2/3). A factor 2 in αv moves the density by 1.6 and a factor 4 by 2.5.

**Alternatives.** None needed; this is algebra.

**Strongest reading.** The exponents in P are independent of αv, and the densities keep their order of magnitude. The densities themselves are not weakly dependent in any quantitative sense.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. (4), (6), (7)
- **Would settle it:** an uncertainty on αv carried into the densities.
- **Summary:** Inferred densities scale as αv^(-2/3); only the power exponents are independent of αv.

### A-04: carriers far more efficient than excitons

**Claim (verbatim).** "It was indeed observed that exciton–carrier collisions broaden emission far more efficiently than exciton–exciton collisions [11]." (Sec. II C)

**Internal evidence.** The paper's own theory does not give a large ratio in Ge. Using its m = 4 potential, and for the exciton pair the hydrogenic C6 ≈ 13 Ex ax^6 (the H-H value scaled; my assumption), with ax = 13 nm (from e²/(8πε0 εr Ex), εr = 16, Ex = 3.4 meV): ratio of rate coefficients XC/XX = 5.75 π ρc² v / [8.09 (C6/ℏ)^(2/5) v^(3/5)] = 1.3 to 1.7 for 7-20 K and reduced mass 0.1-0.3 m0, taking the same v for both.

**Literature.** The GaAs abstracts report ratios of 10 (bulk) [C-002] and 8 (quantum well) [C-003], so the citation is right for GaAs. Thomas et al. report an exciton-exciton collision radius of 220 ± 80 Å in Ge [C-001], comparable with the 16-23 nm that Eq. (7) gives for exciton-carrier collisions.

**Alternatives.** Screening, electron-hole exchange and mass differences make GaAs ratios a weak guide for Ge.

**Standard practice.** The transfer to another material should be checked against its own cross sections (P-14).

**Effect on conclusions.** The identification in Sec. V rests on the power exponent, which does not use this ratio; the headline claims stand or fall on C-03 and D-04.

**Strongest reading.** In GaAs carriers dephase excitons about ten times more efficiently than excitons do; in Ge the paper's model and the measured radius suggest a ratio of order one to a few.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. (4), (7); C-001; C-002; C-003
- **Would settle it:** a computed or measured exciton-exciton and exciton-carrier cross section for Ge.
- **Summary:** True for GaAs; the paper's own model gives only about 1.3-1.7 for Ge.

### A-05: millimetre diffusion length

**Claim (verbatim).** "The electron diffusion length in high-quality Ge can reach several millimeters at room temperature [17, 18]" (Sec. III)

**Internal evidence.** Citation only. Note that the experiment is at cryogenic temperature.

**Literature.** The abstract of [17] reports time-of-flight drift velocity and diffusivity at 8-240 K [C-004]; that of [18] reports transient-grating diffusion and recombination at 135 and 295 K [C-005]. Neither abstract states a diffusion length. Full texts were not reached.

**Alternatives.** Not applicable. A diffusion length of millimetres is plausible for long lifetimes (D about 100 cm²/s and τ about 100 µs give 1 mm).

**Standard practice.** Cite the number at the measurement temperature.

**Strongest reading.** Cannot be judged from the abstracts.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-004; C-005
- **Would settle it:** the passage of [17] or [18] that gives the length.
- **Summary:** The cited abstracts give no diffusion length; full texts not reached.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
