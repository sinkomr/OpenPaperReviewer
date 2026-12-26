# Group C: First-principles calculations

### C-01: DFT: reduced tilt and metallic layers at interface and surface

**Claim (verbatim).** "Our DFT results reveal that θtilt at the interface and surface of the LTO layer are significantly lower than in the interior, and that these layers are metallic" (p. 4, Fig. 3a, S7)

**Internal evidence.** Fig. 3a plots tilt only to 12 Å from the interface (≈ 18.7° at the interface, ≈ 23° inside); no surface value is shown, and Fig. S7 shows interface layers only.

**Literature.** The same mechanism and a threshold near 20° are in Maznichenko et al. [C-007].

**Strongest reading.** In the calculation the interfacial tilt is reduced and the interfacial layers are metallic.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; C-007
- **Would settle it:** Plot tilt and DOS for all eight layers.
- **Summary:** The interface layer is shown; the surface layer is not.

### C-02: DFT: interfacial ferromagnetic ground state

**Claim (verbatim).** "This configuration exhibits a finite interfacial ferromagnetic magnetization, with both out-of-plane and in-plane components, localized within the first three Ti layers" (p. 4, Fig. 3b, Table S1)

**Internal evidence.** Table S1 gives it lowest by 7, 18 and 25 meV/f.u. It is a statement about one 8-layer stoichiometric slab (about 1.8 nm, thinner than any film measured by magnetometry), one Ueff, and four starting states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table S1; paper: Fig. 3
- **Summary:** The calculation as described gives this state lowest among four.

### C-03: DFT: 0.06 µB per oxygen vacancy

**Claim (verbatim).** "oxygen vacancies in KTO can give rise to magnetic moments as large as ≈ 0.06 µB per oxygen vacancy" (p. 3, Fig. S6b)

**Internal evidence.** Fig. S6b: the per-vacancy series (red, right axis) reaches about 0.5-0.6 µB; the per-formula-unit series (black) reaches about 0.08.

**Strongest reading.** Vacancies give finite calculated moments.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S6b
- **Would settle it:** State the value and normalization consistently.
- **Summary:** Fig. S6b shows up to about 0.6 µB per vacancy; 0.06 matches neither axis at its maximum.

### C-04: Interfacial magnetism likely arises from TiO6 tilting

**Claim (verbatim).** "magnetism of the 2DEGs that likely arises from TiO6 octahedral tilting in the KTO/LTO interface" (Abstract)

**Internal evidence.** No tilt angle is measured. DFT gives Ti moments of 0.69-0.71 µB over three layers, far above the XMCD estimate of 0.011 µB/Ti, and assumes stoichiometric Ti3+ films (see A-03).

**Alternatives.** Defect or vacancy moments.

**Strongest reading.** In a stoichiometric model slab, interfacial undertilting allows a ferromagnetic state.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; paper: Table S1; paper: Fig. S5b
- **Would settle it:** Measured octahedral tilts (STEM or half-order diffraction) across the thickness series with matching moments.
- **Summary:** Tilting is a calculated possible mechanism; no measurement tests it.

### C-05: Tilting dictates the thickness evolution of both orders

**Claim (verbatim).** "This structural distortion likely dictates the thickness-dependent evolution of both magnetism and superconductivity in these heterostructures" (Introduction, p. 2)

**Internal evidence.** The thickness-dependent scenario (p. 5-6) is stated as conjecture; the slab is 8 layers only, and superconductivity is not calculated.

**Weight.** The paper itself calls this a conjecture (p. 5), and the Conclusion (p. 8) does not carry the thickness mechanism; no measured result depends on it.

**Strongest reading.** A hypothesis to test.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4-6
- **Would settle it:** DFT versus thickness and measured tilts.
- **Summary:** Only one thickness was calculated and no tilt was measured.

### C-06: 2DEG formed by Ta 5d and Ti 3d states

**Check.** Fig. S7 shows Ti-dominated weight at the Fermi level with a Ta contribution, within the calculation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S7
- **Summary:** The layer-resolved DOS shows this, for the model slab.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
