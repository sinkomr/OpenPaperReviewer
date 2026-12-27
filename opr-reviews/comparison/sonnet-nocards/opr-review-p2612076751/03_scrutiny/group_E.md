# Group E: Band-structure calculations

### E-01: Narrow-gap semiconductor, 27 meV, trivial order (MBJ-GGA, nonmagnetic)

**Claim (verbatim).** "suggests that this compound is a semiconductor with a very narrow band-gap of 27 meV." (Abstract ('narrow-gap semiconductor'); Sec. IV, p. 8; Fig. 6(a), (b))

**Internal evidence.** The 27 meV gap is for the 'nonmagnetic' phase. Dy3+ carries a 4f moment of about 10 muB; the paper does not say how the 4f shell is treated in the nonmagnetic calculation (PAW potential with f in the core, f in the valence with U, or something else), and the caption for Fig. 6 reads 'MBJGGA/MBJGGA+U' without saying which panels use U. The lattice parameter is 'obtained via geometry optimization' with the functional unstated, its value is not given and it is not compared with an experimental lattice parameter (none is measured here, A-01). The result is highly sensitive to that parameter: a 1 % reduction gives 0.25 eV (a ten-fold change, Fig. 6b), and GGA gives a zero gap with inverted order (Fig. S7a). A gap that changes by an order of magnitude with a 1 % lattice change and flips topology with the functional is not a prediction at the 27 meV level. The nonmagnetic phase is also not the state of the crystal at any measured temperature (paramagnetic Dy moments above 2.2 K, AFM below), and no calculation for the AFM state is given.

**Literature.** [16] and [62] are cited for 'the electronic structure of HH systems is strongly dependent on the exchange-correlation functional'. [62] Feng et al. (C-006, full text) compares LDA and MBJLDA for 24 half-Heuslers and states that the band-inversion results differ by functional; it supports the sensitivity statement. [16] was not opened (E-02).

**Alternatives.** Not applicable (calculation). The comparison point is the experiment: the resistivity (4-8 mOhm cm) and Drude plasma frequency (about 1200-1450 cm^-1) show a degenerate carrier system with E_F tens of meV from a band edge, which a 27 meV gap semiconductor in a nonmagnetic state would not have without extrinsic doping.

**Standard practice.** DFT claims for narrow-gap systems normally report the lattice constant against experiment, the treatment of f electrons, and the sensitivity to functional and structure; the paper reports the last but not the first two (P-25, P-1, P-2).

**Strongest reading.** MBJ-GGA with the optimized lattice constant gives a 27 meV gap and trivial order in the nonmagnetic phase; the paper's own GGA and 1 % lattice-parameter calculations show that this is not a robust prediction of the ground state.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a), 6(b), Fig. S7(a); C-006
- **Would settle it:** The optimized and experimental lattice parameters, the 4f treatment in the nonmagnetic run, and an AFM calculation with the experimental structure.

### E-02: Trivial band order similar to LuPtSb [16]

**Check.** [16] (Al-Sawai et al., PRB 82, 125208, 2010) is paywalled and was not opened (record confirmed, C-008). The review therefore cannot check what [16] reports for LuPtSb. For context, [62] Feng et al. (C-006, opened) lists LuPtSb among nine half-Heuslers that its MBJLDA calculation finds to be topological-insulator or topological-metal candidates (negative band-inversion strength), which does not match 'trivial', although Lu has a closed 4f shell and the functionals differ. A 2010 paper is also not 'recent'.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-008; C-006

### E-03: GGA gives zero gap with inverted order; 1 % compression gives trivial order

**Check.** Fig. S7(a) shows Gamma6 below Gamma8 with the bands touching at E_F, and S7(b) (1 % compression) a Gamma6 above Gamma8 and a small gap, as described. These are reported results of the authors' calculation, not independently reproduced; the same sensitivity is what makes E-01 non-robust.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S7(a), S7(b)

### E-04: Ferromagnetic MBJ: partial inversion and a 15 meV gap

**Check.** Fig. 6(c) is plotted on a 1 eV scale and the 15 meV gap cannot be read from it; Fig. 7 zooms to 0.15 eV but for the three magnetization directions without marking a gap. The qualitative partial inversion is visible; the 15 meV number is stated but not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 6(c), Fig. 7

### E-05: Valence bands depend on magnetization direction

**Check.** Fig. 7(a) overlays the FM bands for M along [001], [111], [011]; the valence-band top near Gamma and the crossing points differ by tens of meV between directions. This is a computed effect in a ferromagnetic configuration with Dy f states at U = 8 eV; the strength of SOC-induced anisotropy for a 4f moment depends on the f treatment (E-01).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7

### E-06: Calculated band anisotropy accounts for the observed transport anisotropy

**Claim (verbatim).** "reveals a strong anisotropy of the electronic bands, which can account for the observed transport anisotropy." (Abstract ('pronounced anisotropy of valence bands'); Sec. IV, p. 9; Fig. 7)

**Internal evidence.** The calculations show band changes with magnetization direction for a ferromagnetic state with a single direction; the experiment is a rotation of B in a crystal whose magnetization is partly polarized (about 5 of 10 muB at 4 T, A-06) with its direction lagging the field, and transport is dominated by carriers at E_F which is not marked in the Fig. 7 bands and whose position the calculation cannot fix (the carriers are extrinsic, E-01). No transport quantity (Fermi surface, Fermi velocity, conductivity tensor or MR) is calculated, no Fermi-surface calculation is shown (the SI list names 'Sec. S6 Fermi surfaces' but contains only GGA band plots) and the paper says that 'a detailed description of the Fermi surface evolution under magnetic field is beyond the scope of the present work'. 'Can account for' and 'a possible explanation' are hedged phrasings, but the abstract and the conclusions use the calculation as part of the evidence for the picture.

**Literature.** Not applicable.

**Alternatives.** A cubic crystal has an intrinsic angular dependence of orbital MR (non-spherical Fermi surface) and of spin-disorder scattering with the magnetization direction independent of any change of the band structure with magnetization direction.

**Standard practice.** Connecting calculated anisotropy to measured AMR requires a calculation of the conductivity or Fermi-surface cross-sections for the measured field directions (P-7, P-12).

**Strongest reading.** The calculation shows that the valence bands of a ferromagnetic DyPtSb depend on magnetization direction; no calculation links this to the measured angular magnetoresistance.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV last paragraphs; Fig. 7
- **Would settle it:** Compute the Fermi surface and a Boltzmann conductivity (or at least Fermi-surface cross-sections) for the measured field directions.

### E-07: DOS consistent with the optical conductivity

**Check.** The comparison is qualitative: the DOS is for the ferromagnetic phase and shows a gap-like minimum at E_F, whereas the measured response has a finite-carrier Drude term (omega_p about 1200-1450 cm^-1) at all temperatures, which the semiconductor-like DOS does not contain. No optical conductivity is calculated from the band structure, so the 'consistency' cannot be tested; the absence of a linear sigma_1 is, as in D-06, equally what a heavily doped linear-band system would show.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8, Fig. 4(b)

### E-08: Calculations done at the optimized lattice parameter

**Check.** True as stated, but the value, the functional used for the optimization and the comparison with experiment are missing, so the 27 meV gap (E-01) cannot be reproduced or assessed; the 4f treatment, the magnetic configuration and the combination of U with MBJ are also unstated.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.B

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01, E-03, E-06
- Registry changes made in this phase: none
