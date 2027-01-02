# Phase 3: Group A, Material, magnetism and calculations

### A-01: Magnetic ground state

**Claim (verbatim).** "The Eu sublattice hosts an ↑↑↓↓ AFM ground state configuration along the c-direction with the magnetic moments aligned parallel to the a-direction, as established by neutron diffraction measurements reported by Gazzah et al [29]." (Sec. III.A, p. 3; Fig. 1a)

**Internal evidence.** Fig. 1a draws the ↑↑↓↓ stacking with in-plane moments, which is also the input to the AFM calculation. The paper shows no diffraction data of its own.

**Literature.** Ref. [29] (preprint) reports q=(0,0,1/2), ↑↑↓↓, moments along a, TN ≈ 11.8 K [C-001]. The other preprint the paper cites, ref. [42], reports from spherical neutron polarimetry a transverse helix of about 2c period, two incommensurate vectors and a second transition at 8 K, and attributes the difference from [29] to possible sample dependence [C-002].

**Alternatives.** A helix averaged over domains can look collinear in unpolarized diffraction; [42] argues this. Sample dependence is the other possibility.

**Standard practice.** Say that the structure is disputed and which one the measured crystals have (P-6). The paper's Note added mentions the helix but the body states ↑↑↓↓ as established.

**Strongest reading.** One recent neutron study reports ↑↑↓↓ with moments along a; another reports a period-four helix.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.A; C-001; C-002
- **Would settle it:** Neutron diffraction with polarization analysis on crystals from the ARPES batch.
- **Summary:** The collinear structure is reported by [29] but disputed by the helix of [42], which the paper cites only in a note.

### A-02: Transition near 12 K

**Check.** Fig. 1d shows a maximum near 12 K and Fig. 1e a peak near 11–12 K; [29] and [26] agree [C-001, C-006]. Fig. 1d also shows a minimum near 10 K and ZFC/FC splitting below about 9 K that the text does not discuss; see topic 1 of the methods file.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III.A, p. 3–4; Fig. 1d,e
- **Summary:** Both measurements show an anomaly near 12 K.

### A-03: Dirac point from the C3 axis

**Claim (verbatim).** "close to the Fermi level, the conduction and valence bands cross along the Γ-A high symmetry direction as shown in the right panel of Fig. 1(b), forming a fourfold degenerate Dirac point (DP) protected by the C3 rotational symmetry [35]." (Sec. III.A, p. 3; Fig. 1b)

**Internal evidence.** Fig. 1b (zoom) shows the NM crossing along Γ–A at E ≈ 0.00 ± 0.02 eV on the computed scale. The paper then lowers the chemical potential by about 0.5 eV (dashed line, Fig. 1b). Subtracting: the Dirac point lies at E − E_F ≈ 0.0 − (−0.5) = +0.5 eV, unoccupied. 'Close to the Fermi level' holds only for the unshifted E_F that the paper itself rejects.

**Literature.** A C3/C6-protected fourfold crossing on Γ–A in the paramagnetic state agrees with [27] [C-003]. [42], which applies the same 0.5 eV shift to match its ARPES, states that the Weyl nodes predicted for its helical phase, near the calculated E_F, lie above the measured E_F and could not be probed [C-002].

**Alternatives.** None needed for the calculation; the issue is where E_F is.

**Standard practice.** State the Dirac-point energy relative to the experimental E_F (P-12).

**Strongest reading.** The NM calculation has a symmetry-protected Dirac point on Γ–A, about 0.5 eV above the Fermi level that matches the ARPES data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1b, Sec. III.A; C-002
- **Would settle it:** State E_DP − E_F(experiment); reach it by electron doping (e.g. K dosing) or time-resolved ARPES.
- **Summary:** The crossing exists in the calculation but sits about 0.5 eV above the paper's own shifted Fermi level.

### A-04: Chemical-potential shift

**Check.** The shift is stated and drawn in Fig. 1b; [42] uses the same 0.5 eV in its results section and Fig. 5 caption, although its introduction says about 0.8 eV [C-002]. Its physical origin (hole doping by defects, surface effect) is not discussed, and the agreement obtained is only approximate (topic 3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b; C-002
- **Summary:** A 0.5 eV rigid shift is applied and disclosed.

### A-05: Dirac-like bands preserved in AFM calculation

**Check.** In Fig. 1b the unfolded AFM weight follows the NM bands crossing the shifted E_F. This is a statement about dispersion in the ↑↑↓↓ calculation only; the topological reading is A-06.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III.A, p. 3; Fig. 1b
- **Summary:** The calculated steep bands near E_F change little in the assumed AFM state.

### A-06: Robust topology against magnetism

**Claim (verbatim).** "indicating robust electronic topology against magnetic ordering" (Sec. III.A, p. 3)

**Internal evidence.** The only evidence is that AFM and NM bands look alike at the scale of Fig. 1b. The zoom that shows the Dirac point is NM only. No gap size, symmetry analysis or invariant is given for the AFM state. Moments along a break the C3 axis that A-03 invokes for protection.

**Literature.** Ref. [29], the source of the magnetic structure, finds that in this AFM state with SOC the Γ–A crossing is lifted with a 1.05 meV gap [C-001]. Ref. [27] finds that in its q=0 state with the Néel vector in plane the original Dirac point is removed [C-003].

**Alternatives.** Bands can look unchanged on an eV scale while a symmetry-protected crossing opens a meV gap.

**Standard practice.** A topological claim needs the symmetry of the magnetic space group or an invariant (P-6, P-12).

**Defence.** The authors could answer that a 1.05 meV gap is far below the resolution, and that [27] and [29] still find topological surface states in in-plane AFM states [C-003, C-001]. That would support a narrower statement about particular states, by an argument the paper does not make; the Dirac-point protection it invokes does not carry over.

**Strongest reading.** The calculated dispersion changes little with AFM order on the scale of the figure.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1b; C-001; C-003
- **Would settle it:** Magnetic-space-group analysis and a meV-resolution Γ–A calculation for the AFM state.
- **Summary:** No invariant or symmetry argument is given, and the cited structure study finds the crossing gapped in the AFM state.

### A-07: Localized Eu 4f bands

**Check.** Fig. 1b shows flat bands between about −2 and −2.6 eV in the AFM calculation, on the unshifted scale. The value of U is an input, not a measurement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III.A, p. 3; Fig. 1b
- **Summary:** Flat Eu 4f bands appear about 2 eV down in the DFT+U calculation.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
