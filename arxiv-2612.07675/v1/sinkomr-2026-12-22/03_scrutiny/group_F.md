# Group F: Electronic-structure calculations

### F-01: Narrow-gap semiconductor from calculation

**Claim (verbatim).** "The results of ab-initio electronic band structure calculations revealed that the compound is a narrow-gap semiconductor" (Abstract; Sec. IV; Fig. 6(a))

**Internal evidence.** MBJGGA, nonmagnetic, equilibrium volume gives 27 meV. GGA at the same setting gives a zero-gap inverted structure, and a 1 % change of lattice parameter moves the MBJ gap from 27 meV to 0.25 eV. The calculated equilibrium lattice parameter is not reported or compared with experiment. The body states the functional dependence; the abstract states the result without it.

**Literature.** Functional sensitivity is noted by the paper with refs. [16, 62].

**Alternatives.** A zero-gap or inverted semimetal, as GGA gives. The paper does not decide by measurement; transport and optics show no gap determination.

**Standard practice.** Lattice parameter against experiment and a higher-level or experimental check of band order (P-14).

**Strongest reading.** One functional gives a narrow trivial gap; another gives a gapless inverted structure.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a,b); paper: Fig. S7(a)
- **Would settle it:** Measured lattice parameter and ARPES or a hybrid-functional calculation.
- **Summary:** The gap and band order depend on functional and on a 1 % strain.

### F-02: Compression widens the gap

**Check.** Fig. 6b shows the Gamma6 state about 0.25 eV above the valence top. The tenfold change for 1 % strain is large and is not discussed; it matters for F-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(b)
- **Summary:** Calculated result as plotted.

### F-03: GGA gives an inverted zero-gap structure

**Check.** Fig. S7a shows Gamma6 below Gamma8 with bands meeting at E_F.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S7(a)
- **Summary:** Calculated result as plotted.

### F-04: Anisotropy and polarization sensitivity of valence bands

**Claim (verbatim).** "showing pronounced anisotropy of valence bands and strong sensitivity to magnetic polarization." (Abstract; Figs. 6, 7)

**Internal evidence.** Ferromagnetic alignment splits the valence bands near Gamma and Fig. 7 shows the valence top and E_F position differing by tens of meV between [001], [011] and [111] magnetization.

**Literature.** None.

**Alternatives.** These are fully polarized model states; at 4-9 T the measured moment is about 5-6 muB per Dy, not saturation.

**Standard practice.** Calculation settings are listed (P-14).

**Strongest reading.** In the calculation, band positions near E_F depend on magnetic polarization and its direction.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(c); paper: Fig. 7
- **Summary:** Figs. 6 and 7 show the calculated dependence on polarization.

### F-05: Calculated anisotropy accounts for transport anisotropy

**Claim (verbatim).** "reveals a strong anisotropy of the electronic bands, which can account for the observed transport anisotropy." (Sec. IV)

**Internal evidence.** No conductivity is computed. Fig. 7 compares magnetization directions in a ferromagnetic state, not the angle dependence of resistivity, and no harmonic, sign or field scale is predicted. The paper itself says the Fermi-surface evolution is beyond its scope.

**Literature.** None.

**Alternatives.** Anisotropic spin-disorder scattering from the crystal-field-split Dy moments, and orbital MR from anisotropic pockets, give two- and four-fold AMR too. Not addressed.

**Standard practice.** Boltzmann transport on the calculated bands for each field direction (P-14).

**Strongest reading.** Band anisotropy is one possible contributor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7; paper: Sec. IV
- **Would settle it:** Calculated rho(theta) for the rotation plane used, compared with C2 and C4.
- **Summary:** No transport quantity is calculated, so agreement is not shown.

### F-06: DOS consistent with optics

**Claim (verbatim).** "The overall DOS obtained from the calculations is consistent with the optical conductivity measurements." (Sec. IV; Fig. 8)

**Internal evidence.** No optical conductivity is calculated from the DOS or bands; a low DOS at E_F is qualitative and would fit many semiconductors and semimetals.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Calculated sigma1(omega) (P-14).

**Strongest reading.** Neither the DOS nor the spectra indicate a large metallic density of states.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; paper: Fig. 4(b)
- **Would settle it:** Computed sigma1 overlaid on the data; this would make the statement testable.
- **Summary:** Too qualitative to test without a calculated spectrum.

## Group F summary

- Verdicts: 3 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-04, F-05
- Registry changes made in this phase: none
