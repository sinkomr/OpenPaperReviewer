# Group E: Band-structure calculations

### E-01: MBJ non-magnetic gap of 27 meV

**Claim (verbatim).** "suggests that this compound is a semiconductor with a very narrow band-gap of 27 meV" (Sec. IV, p. 8; Fig. 6(a))

**Internal evidence.** Fig. 6(a) shows the MBJ bands for the non-magnetic phase on a 2 eV window, where a 27 meV gap cannot be read off; the number is stated in the text. The equilibrium lattice parameter (from GGA geometry optimization) is not given, nor is the treatment of the Dy 4f electrons in the non-magnetic calculation (the 4f9 shell is partly filled, so it must be in the core or frozen to obtain these bands). A gap this small is sensitive to the lattice parameter: a 1% compression changes it to 0.25 eV in the authors' own result (Fig. 6b).

**Literature.** Not needed for a model statement.

**Alternatives.** Not applicable to a computed number; its relevance to the real material is the issue (E-02).

**Standard practice.** Calculation papers give the lattice parameter, the f-electron treatment and convergence; the gap of a small-gap system is quoted with its sensitivity to functional and lattice (P-2, P-27).

**Strongest reading.** With the stated MBJ setup and the optimized lattice, the non-magnetic bands have a 27 meV gap with trivial order; the setup is incompletely specified.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Fig. 6(a); Sec. II.B

### E-02: The compound is a narrow-gap semiconductor

**Claim (verbatim).** "The results of ab-initio electronic band structure calculations revealed that the compound is a narrow-gap semiconductor" (Abstract; Sec. IV; Figs. 6, S7)

**Internal evidence.** The abstract states the result without qualification. In the paper the MBJ non-magnetic calculation gives 27 meV, and the GGA calculation gives a zero-gap inverted system (Fig. S7a); the FM MBJ phase has a 15 meV gap with partial inversion (Fig. 6c). With a 1% smaller lattice the MBJ gap is 0.25 eV. No measured gap is available to choose between functionals: the optics have a Drude term and no gap edge, and no activation analysis is given. The real state is antiferromagnetic at 2 K and paramagnetic above, and no AFM calculation is shown. The paper itself says the structure 'is strongly dependent on the exchange-correlation functional' (E-03) and that GGA places the compound 'close to a band-inversion instability' (Sec. V).

**Literature.** Refs. [16, 62] (abstracts only, C-009, C-010) discuss the functional dependence for half-Heuslers.

**Alternatives.** Zero-gap inverted band order (GGA), a tiny gap (MBJ), or an extrinsic degenerate semimetal as the sample behaves (n of order 1e18 cm^-3).

**Standard practice.** A gap claim is backed by a functional benchmark, a measured gap, or at least by treating the spread across functionals as the uncertainty.

**Strongest reading.** MBJ calculations in the non-magnetic phase give a narrow gap; the calculation does not establish the real material as a narrow-gap semiconductor, because functional, lattice and magnetic-state choices change the answer qualitatively.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a,b); Fig. S7(a); Sec. V
- **Would settle it:** A measured gap (activation energy, optical edge below 100 cm^-1) and calculations in the AFM state with the lattice parameter from XRD.

### E-03: Strong functional dependence of half-Heusler band structures

**Check.** The abstract of [62] (C-010) states that MBJLDA is used 'to obtain accurate band inversion strength and band order' and that 'the difference between band structures obtained using the LDA and MBJLDA potential is also discussed'; [16] (C-009, abstract only) relates the band inversion strength to atomic charge and lattice parameter. The paper's own GGA versus MBJ results (Fig. S7a versus Fig. 6a) show the same dependence.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-04: GGA gives zero gap and band inversion

**Check.** Fig. S7(a) shows the non-magnetic GGA bands with the Gamma6 band below Gamma8 (inverted) and the Gamma8 bands touching at EF on the Gamma point. As stated; the lattice and 4f treatment are as in E-01.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-05: Calculated bands are sensitive to magnetization direction

**Claim (verbatim).** "As presented in Fig. 7(a), different directions of magnetization lead to a pronounced evolution of the valence-band maximum as well as shifts in the position of EF." (Abstract ('strong sensitivity to magnetic polarization'); Sec. IV, p. 9; Fig. 7)

**Internal evidence.** Fig. 7(a) overlays valence bands for M along [001], [011] and [111]; the bands near Gamma differ by tens of meV in a 0.15 eV window. The sensitivity is to the magnetization direction and to ferromagnetic versus non-magnetic states (Fig. 6a versus 6c), as calculated for an ordered ferromagnet with MBJ+U. The calculations are for a state (FM, Dy 4f moments with Ueff = 8 eV) that is not the measured ground state.

**Literature.** Not needed.

**Alternatives.** Not applicable to a computed trend; the question is relevance (E-06).

**Standard practice.** Calculations of this kind show the sensitivity for the relevant magnetic state and field; here FM is a model of 'polarized'.

**Strongest reading.** In a ferromagnetic MBJ+U model the valence bands near Gamma and EF change by tens of meV with magnetization direction; this shows sensitivity in the model, not in the material's actual field-induced state.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(a); Fig. 6(a,c)

### E-06: Band anisotropy accounts for the transport anisotropy

**Claim (verbatim).** "A comparison of the valence-band structure for the [001], [011], and [111] directions [Figs. 7(b)-(d)] reveals a strong anisotropy of the electronic bands, which can account for the observed transport anisotropy." (Sec. IV, p. 9; Fig. 7(b)-(d); Figs. 3, S4)

**Internal evidence.** The compared quantity is the band structure of a ferromagnet with magnetization along three directions; the observed anisotropy is the dependence of resistivity on the direction of applied field B in a sample that is paramagnetic or antiferromagnetic at 2-4 K, with moments that follow B only partly (M of about 5.7 muB at 7 T). No Fermi surface, velocity or transport calculation is made, nothing connects a band shift of tens of meV to a 3-4% change of rho, and the calculations give no field-dependence or a sign change at 4 T. The paper states 'a detailed description of the Fermi surface evolution under magnetic field is beyond the scope'.

**Literature.** Not needed.

**Alternatives.** Orbital MR anisotropy of the (cubic) Fermi surface (also dependent on B direction), magnetization reorientation by CEF, misalignment (C-01).

**Standard practice.** Linking band anisotropy to AMR requires at least a calculated Fermi surface and a transport calculation in the relevant state.

**Strongest reading.** The calculated bands depend on magnetization direction in the FM model; that this accounts for the measured AMR is a possibility, not a demonstration.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(b)-(d); Sec. IV
- **Would settle it:** A calculated Fermi surface and a Boltzmann transport calculation of rho(theta, B) in the AFM or polarized state, compared with Fig. S4.

### E-07: DOS consistent with the optical conductivity

**Claim (verbatim).** "The overall DOS obtained from the calculations is consistent with the optical conductivity measurements." (Sec. IV, p. 9; Fig. 8)

**Internal evidence.** Fig. 8 is the MBJ+U DOS of the FM phase, while the optical data are taken in the paramagnetic state down to 5 K (above TN). No sigma1 is computed from the bands. The argument given ('absence of a broad linear frequency dependence' and 'low DOS near EF') is that a low DOS near EF fits a flat sigma1; but a low DOS at EF in a calculation that puts EF in the gap, against Drude parameters (omega_p of 180 meV) that need a Fermi-level carrier density of about 1e18 cm^-3, is not a comparison of numbers. S6's optical-gap statement is also inconsistent with the DOS (D-12).

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** A comparison of sigma1 with calculation means plotting both on the same axes.

**Strongest reading.** Both the calculated DOS and the measured sigma1 are low near EF; no quantitative comparison is made.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; Fig. 4(b); Sec. IV
- **Would settle it:** Calculated sigma1(omega) plotted against Fig. 4(b).

### E-08: Smaller Ueff does not move the 4f states

**Check.** Only the Ueff = 8 eV DOS is shown (Fig. 8). No calculation at smaller Ueff is presented or tabulated, so the statement is an unreported result. It matters because the 4f position sets the FM conduction-band structure above EF.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; Sec. IV
- **Would settle it:** DOS at several Ueff values.

### E-09: Trivial band order similar to LuPtSb [16]

**Check.** The band order in Fig. 6(a) is as described. Ref. [16] is Al-Sawai et al., 2010, which is not 'recent'. Its abstract (C-009) says 28 compounds MM'X (M = Lu, La, Sc, Y; M'X includes PtSb) were studied and finds nontrivial semimetals, nontrivial metals and trivial insulators; it does not state the result for LuPtSb, and the full text was not accessible.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-009
- **Would settle it:** The LuPtSb entry in the full text of [16].

## Group E summary

- Verdicts: 4 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-02, E-05 (used by F-02, F-04, C-07)
- Registry changes made in this phase: none

