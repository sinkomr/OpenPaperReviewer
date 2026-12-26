# Group A

### A-01: sequential assembly

**Check.** Fig. 1c–f shows straight chains of the stated lengths. "Defect-free region" is visible only over the 5 × 5 nm frames; nothing contradicts it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1
- **Summary:** Manipulated chains of four lengths are shown.

### A-02: normal-metal tip

**Check.** For a metallic tip with flat density of states, dI/dV is the sample LDOS at the tip position convolved with thermal and modulation broadening. The paper states 30 mK and a 30 µV lock-in excitation (S1) but no effective energy resolution (P-11).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper
- **Summary:** Standard interpretation of normal-tip spectroscopy; resolution not stated.

### A-03: J is not the single-adatom fit

**Claim (verbatim).** "each Cr atom is represented by local potential and exchange scattering terms fitted to the single-adatom YSR spectrum [23]." (p. 2)

**Internal evidence.** The main text says the potential and exchange terms are fitted to the single-adatom YSR spectrum [23]. S2 gives Uj = 5.5 eV and Jj = 2.5 eV as "taken from fits to single-Cr YSR spectra". No single-adatom spectrum or fit is shown.

**Literature.** Ref. 23 [C-003] reports U = 5.5 eV but says J is "about 2 eV as estimated from fittings to a single-Cr YSR states". There J is raised to 2.0, 2.1 and 2.3 eV to follow the measured dimer, trimer and tetramer, and 2.5 eV is used as the value that puts the chain in the topological phase; the transition is placed near 2.3 eV.

**Alternatives.** A different fit made for this paper could give 2.5 eV; none is reported, and the citation given is ref. 23.

**Standard practice.** A fitted parameter that decides the phase should be shown with its fit (P-15).

**Strongest reading.** U comes from the single-adatom fit; J = 2.5 eV is the value ref. 23 chose above its single-adatom estimate.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-003; paper: p. 2, S2
- **Would settle it:** Show the single-Cr spectrum with its J fit, and the chain results at J ≈ 2.0 eV.
- **Summary:** The cited source gives about 2 eV for a single Cr atom; 2.5 eV was its topological-phase choice.

### A-04: Mn/Nb precursors

**Check.** Ref. 11 [C-007] reports end states of Mn chains on Nb(110) whose energies oscillate with length and are at zero only for some lengths. The paper states this correctly.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-007
- **Summary:** Cited source reports the stated oscillation.

### A-05: Prediction of moiré suppression on Bi2Pd

**Claim (verbatim).** "Its low electronic density and strong spin–orbit coupling were predicted to suppress the moiré-like oscillatory splitting of Shiba-chain end modes [20]" (p. 1)

**Internal evidence.** The statement is the premise for choosing the material, and on p. 3 and S5 ref. 20 is again cited for "no moiré pattern is observed for Cr chains on Bi2Pd", used to set cos(kF L) ≃ 1. No length series of end-mode energy in this paper shows the absence of oscillation.

**Literature.** Ref. 20 [C-004], read as arXiv:2203.05934v1, models moiré oscillations of edge states and applies them to Mn chains on Nb(110). Its text mentions neither Bi2Pd nor Cr, predicts nothing for Bi2Pd and reports no observation. The published version could not be opened and may differ.

**Alternatives.** A small kF does lengthen the oscillation period, so suppression is plausible; plausibility is not the cited prediction. With the paper's own kF and L, cos(kF L) = 0.86, not 1.

**Standard practice.** A premise should rest on a source that states it (P-14).

**Strongest reading.** Ref. 20 shows that oscillations depend on kF and lattice spacing; it does not make the Bi2Pd prediction in the version read.

**Weight.** The measured end profiles (Fig. 4b) do not rest on ref. 20, and using cos(kF L) = 0.86 in place of 1 in Eq. (1) moves ξ by about 2% (11.15 to 11.33 Å for 16.8 µeV). The citation and premise need correcting; no result changes.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; paper: p. 1, p. 3, S5
- **Would settle it:** Point to the passage, or a calculation, giving the length dependence of end-mode energy for Cr/Bi2Pd.
- **Summary:** The preprint of the cited work does not mention Bi2Pd or Cr.

### A-06: earlier prediction

**Check.** Ref. 23 [C-003] states that at 8 atoms the features of end modes can already be differentiated and a gap appears at the centre, using J = 2.5 eV. The paper reports this correctly. The prediction is conditional on that J (see A-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-003
- **Summary:** The cited calculation says this.

### A-07: kF attributed to ref. 32

**Claim (verbatim).** "where L = 12 × 4.75 = 57 Å is the geometric chain length and kF ≃ 0.18 a−1 0 for Bi2 Pd [32]." (p. 3; S5)

**Internal evidence.** kF enters Eq. (1). S2 states that the model uses vF = 0.15 a.u., which for a free-electron mass is kF = 0.15 a0⁻¹, not 0.18.

**Literature.** Ref. 32 [C-005] (arXiv:1506.01411v1) gives no kF. Its Table I gives bare Fermi velocities of two bands, 0.09 and 0.4 × 10⁶ m/s. The larger, converted with a free-electron mass, is 0.18 a.u.

**Alternatives.** The authors may have made that conversion; it is not stated.

**Standard practice.** State the band, the mass and the conversion.

**Strongest reading.** The number equals one band's bare velocity from ref. 32 in free-electron units.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; paper: p. 3, S2
- **Would settle it:** State how kF was derived and why that band applies.
- **Summary:** Ref. 32 reports velocities, not kF; the model itself uses a different value.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: A-07 added (value attributed to ref. 32).
