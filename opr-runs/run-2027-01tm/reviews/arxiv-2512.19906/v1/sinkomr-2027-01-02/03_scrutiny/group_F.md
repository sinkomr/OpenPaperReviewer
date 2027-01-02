# Phase 3: group F, Anomalous Hall effect

### F-01: Measured anomalous Hall value

**Check.** From the preprint's Figs. 1 and 2, an anomalous Hall resistivity of about 0.075 mOhm cm and ρxx of about 1.2 mOhm cm give σ ≈ ρyx/ρxx² ≈ 50 per ohm cm [C-001]. The symbol ρA xy should be σA xy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** An estimate from the preprint's resistivities gives about 50 per ohm cm; the symbol used is that of a resistivity.

### F-02: Kondo's interpretation

**Check.** Ref. 23 attributes the anomalous Hall effect to Weyl points formed by exchange splitting from the field-aligned Eu spins [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** Ref. 23 attributes the effect to exchange splitting by the Eu moments.

### F-03: Calculated AHC grows with field

**Claim (verbatim).** "the non-zero AH conductivity emerges with the external magnetic field increasing" (Sec. V A; Fig. 10)

**Internal evidence.** Near E_F the AHC rises from zero at 0 T to about 65 per ohm cm at 4 T. The 0 T curve reaches about +14 per ohm cm near +0.85 eV, where a compensated antiferromagnet must give zero.

**Literature.** The combination of time reversal and a half translation forces the AHC to vanish in this antiferromagnet [C-008].

**Alternatives.** The residue suggests the Wannier model or k-mesh breaks the symmetry; the k-mesh is not given.

**Standard practice.** Report the zero-field null and mesh convergence (P-20).

**Strongest reading.** In the model used, a field-induced term produces a Hall conductivity near E_F much larger than the zero-field residue.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 10; paper: Sec. V A
- **Would settle it:** Symmetrized Wannier model with a zero-field AHC at the numerical noise level, and k-mesh convergence.
- **Summary:** The curves grow with field, but the zero-field curve is not zero at all energies, although symmetry requires it.

### F-04: AHC calculation confirms observations

**Claim (verbatim).** "We also theoretically examine the magnetic-field-induced anomalous Hall conductivity, confirming previously reported observations." (Abstract; Sec. I; Sec. V A)

**Internal evidence.** No splitting energy per tesla is stated, no value is compared with experiment, and no canted spin structure is described. At 4 T the curve reads about 65 per ohm cm at calculated E_F, but between about 25 and 145 within 30 meV of the measured level near -0.1 eV.

**Literature.** The measured value is about 50 per ohm cm, and Ref. 23 already obtained the field-induced band structure from first principles [C-001]. Another study had computed the AHC of ferromagnetic EuMg2Bi2 [C-014].

**Alternatives.** With a freely chosen splitting, a non-zero AHC appears in nearly any multiband model; agreement in existence is weak evidence.

**Standard practice.** State the input, and compare at the measured carrier density (P-20).

**Strongest reading.** A model with an added spin splitting gives a non-zero AHC of the same order as measured near E_F.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 10; paper: Sec. V A; C-001
- **Would settle it:** The splitting values used, tied to the Eu magnetization, and σ at the experimental E_F against field.
- **Summary:** Only qualitative agreement: the field-to-splitting input is not given and the value varies strongly within tens of meV of the measured Fermi level.

### F-05: AHC peak attributed to Ref. 42

**Check.** Ref. 42 is an experimental study of susceptibility, heat capacity and resistivity; it reports no anomalous Hall calculation [C-002]. The energy may come from the paper's own Fig. 10 together with the Fermi level in Ref. 23, which is about -0.11 eV [C-001].

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** Cite the intended source.
- **Summary:** Ref. 42 contains no anomalous Hall or band-structure calculation.

### F-06: AHC from band spin splitting

**Claim (verbatim).** "can also be associated with magnetic-field-induced band spin-splitting." (Sec. VI, p. 8)

**Internal evidence.** The text distinguishes a 'local' Eu-moment effect from a 'global' Zeeman splitting. For g = 2 at 4 T the Zeeman splitting is 2 x 57.9 µeV/T x 4 T = 0.46 meV. The inset of Fig. 10 shows spin splittings of tens of meV, so the on-site term used must be far larger, and its size is not given.

**Literature.** Ref. 23 explains the effect by exchange splitting of the bands, reaching about 80 meV, from the aligned Eu spins [C-001]. That is band spin splitting driven by the rare-earth moments, not an alternative to them.

**Alternatives.** Exchange from Eu moments accounts for the splitting; no calculation here isolates an ordinary Zeeman contribution.

**Standard practice.** Separate runs with exchange only and bare Zeeman only (P-20).

**Strongest reading.** Spin-split bands carry Berry curvature and an AHC; a role for bare Zeeman splitting beyond Eu exchange is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. V A, VI; paper: Fig. 10; C-001
- **Would settle it:** AHC computed with the bare Zeeman term alone, and the on-site energies used.
- **Summary:** A spin-split model gives AHC, but a bare Zeeman term at 4 T is only 0.5 meV, and exchange splitting was already Ref. 23's mechanism.

## Group F summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
