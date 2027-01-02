# Group D: Surface-state identification

### D-01: Surface states revealed

**Claim (verbatim).** "Here we unveil surface states in MnBi2Te4 nanostructures, using magneto-transport in very-high magnetic fields up to 55 T" (Abstract)

**Internal evidence.** For it: non-isotropic angular dependence (C-01), m* compatible with a Dirac state at this filling, EF near the ARPES Dirac-point depth. Against uniqueness: the density argument fails (C-03, C-04); m* also matches a bulk band (B-09); one period gives no Berry phase; the gate test that places it on the top surface is in the SI. The paper's own bulk model puts the light bulk bands at about 250 and 310 T (my estimate from its masses and energies), not 167 T, which is a mild argument for the authors if that model applies (E-02).

**Literature.** Lei et al. [C-005] and Lee et al. [C-009] assign oscillations in ferromagnetic-state MnBi2Te4-family samples to bulk bands.

**Alternatives.** Elongated bulk or Weyl pocket of the field-polarised state; surface accumulation states.

**Standard practice.** Berry phase, gate tuning, thickness dependence (P-9).

**Strongest reading.** The oscillations are consistent with a surface state; this is suggestive evidence.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Figs. 3c, 4a; p. 3
- **Would settle it:** Berry phase from an index plot, gate or thickness dependence of the frequency, and larger tilt.
- **Summary:** A surface state is compatible with the data but not singled out.

### D-02: Surface sheet density

**Check.** e/h × 167 T = 4.0e12 cm^-2 for one non-degenerate 2D pocket. With fB between 130 and 210 T it is 3.1 to 5.1e12 cm^-2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3
- **Would settle it:** An uncertainty on fB.
- **Summary:** Arithmetic is about right; it inherits the spread in fB and assumes the assignment.

### D-03: Fermi energy and ARPES

**Claim (verbatim).** "a Fermi energy EF TSS = ħ · vF · √(4π · nSdHO 2D) = 255 meV above the Dirac point in good agreement with ARPES [34, 35]" (p. 3)

**Internal evidence.** ħ × 5.5e5 m/s × sqrt(4π × 4.04e16 m^-2) = 4.13e-20 J = 258 meV.

**Literature.** vF = (5.5 ± 0.5)e5 m/s is in Gong et al. [C-002]. Hao et al. [C-004] put the Dirac point about 0.29 eV below EF in their crystal, consistent. Ref. [34] [C-010] gave no Dirac-point value in the part read and ref. [35] [C-011] was not reached, so the cited support itself could not be checked.

**Alternatives.** Agreement is expected for any pocket of this size if surface doping differs between crystals.

**Standard practice.** Uncertainties (P-2): fB alone gives 230-290 meV.

**Strongest reading.** EF of 230-290 meV, consistent with ARPES in other crystals.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-004
- **Would settle it:** Quote the ARPES Dirac-point energy and the uncertainty of EF.
- **Summary:** Roughly agrees with an ARPES Dirac point 0.29 eV deep; EF is uncertain.

### D-04: Top surface

**Check.** The argument needs the SI traces at 110 V and the oxide thickness. If the oxide is the common 300 nm, 110 V changes sheet density by about 8e12 cm^-2 (my estimate), enough to move a bottom-surface frequency; the conclusion could then hold.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3, SI referred to
- **Would settle it:** The gate-dependence data, the SiO2 thickness and the capacitance estimate.
- **Summary:** The gate data are only in the unavailable SI.

### D-05: Bottom surface invisible

**Check.** No measurement of the bottom-surface mobility is given; the sentence is worded as a possibility.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4, no data offered
- **Would settle it:** Devices on a different substrate or with top and bottom contacts.
- **Summary:** A hedged explanation with no measurement.

### D-06: Mass as a 2D check

**Claim (verbatim).** "we obtain m∗ = 0.148me, which is very close to the value extracted from the SdHO temperature dependence. This further confirms the 2D character of our SdHO." (p. 4)

**Internal evidence.** m* = EF/vF² = 255 meV/(5.5e5 m/s)² gives 0.148 me: correct arithmetic. It shows that fB, vF and the LK mass are mutually compatible with a Dirac cone. The paper itself says 0.16 me also matches the bulk band CB2, so the match cannot separate 2D from 3D. The summary item b) on p. 5 uses the same agreement.

**Literature.** None needed.

**Alternatives.** Bulk band with m = 0.15 me.

**Standard practice.** P-3.

**Strongest reading.** The mass is compatible with a Dirac surface state.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3, m* also matches CB2
- **Would settle it:** A test whose outcome differs between 2D and 3D.
- **Summary:** Mass agreement is a consistency check, not a dimensionality test.

### D-07: Mean free path

**Check.** le = µ EF/(e vF) = 0.025 m²/Vs × 0.255 V / 5.5e5 m/s = 12 nm. It inherits the factor-of-order-two uncertainty of µ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** A Dingle analysis.
- **Summary:** Arithmetic holds; it rests on the onset mobility and the assignment.

### D-08: Comparison with Bi2Se3

**Claim (verbatim).** "This is lower than the value measured in non-magnetic TIs like Bi2Se3 (21nm, [6])" (pp. 4-5)

**Internal evidence.** The paper compares a surface-state mean free path.

**Literature.** Dufouleur et al. [C-001]: "le =21 nm for BS and 28 nm for LSS and USS" (arXiv version).

**Alternatives.** The sentence does not say which carriers the 21 nm belongs to, and the published version was not opened and could differ.

**Standard practice.** Compare like with like.

**Strongest reading.** 11 nm is below the Bi2Se3 values, 21 nm (bulk) and 28 nm (surface), so the comparison's direction holds.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** Quote 28 nm for the surface states, or say 21 nm is the bulk value.
- **Summary:** Ref. [6] gives 21 nm for bulk states and 28 nm for surface states.

## Group D summary

- Verdicts: 0 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Registry changes made in this phase: none
