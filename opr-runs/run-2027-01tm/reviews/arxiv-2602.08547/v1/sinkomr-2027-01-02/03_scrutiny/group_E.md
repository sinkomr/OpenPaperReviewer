# Group E: DFT and structure

### E-01: Agreement of calculated and experimental lattice constants

**Claim (verbatim).** "are in good agreement with the experimentally reported values (a = 3.9830 Å, b = 14.87163 Å, and c = 13.6695 Å) [32]." (§III.C, p.6)

**Internal evidence.** The "experimental" b and c are identical, to five decimals, to the calculated ones.

**Literature.** The preprint of [32] reports single-crystal X-ray values for the CVT crystals of a = 3.9830, b = 14.493, c = 13.700 Å [C-002]. The paper's a matches it; b and c do not. Against these, the calculated b = 14.872 Å is 2.6% too large, c is 0.2% small and a is 1.3% large. The published version of [32] could not be opened.

**Alternatives.** A transcription error, or b and c held fixed in the calculation. The paper does not say.

**Effect.** §III.C says atomic positions and lattice parameters were optimized, so the quoted experimental values are not inputs to the bands or DOS. Correcting them weakens the stated agreement in b but leaves the calculated results unchanged.

**Strongest reading.** The calculated a is within about 1.3% of experiment.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; paper: §III.C
- **Would settle it:** State the relaxed and measured values and which parameters were free.
- **Summary:** The quoted experimental b and c are the calculated numbers; the cited source gives b = 14.493 Å.

### E-02: Interlayer compression

**Claim (verbatim).** "pressure reduces the interlayer spacing of ZrTe5 crystals to about 7 % of the original value at 6 GPa" (§III.C, p.6)

**Check.** Fig. 7c gives b/b0 ≈ 0.912 at 6 GPa: the spacing is reduced by about 9%, to about 91%, not "to about 7 %".

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7c
- **Would settle it:** Correct the sentence.
- **Summary:** Fig. 7c shows a reduction by about 9%, to 91% of the original.

### E-03: Spin-orbit coupling included

**Claim (verbatim).** "scalar-relativistic ultra-soft pseudopotentials were used. Spin-orbit coupling (SOC) has been considered while calculating bands and DOS." (§II, p.3)

**Internal evidence.** As written, the two sentences do not fit: SOC in Quantum ESPRESSO needs fully relativistic data sets [C-005].

**Literature.** The authors' related preprint says structures were relaxed with scalar-relativistic sets and bands and DOS computed with fully relativistic PSLibrary sets [C-003]. If the same was done here, the gap is only in the description.

**Strongest reading.** SOC was probably included in bands and DOS.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-003
- **Would settle it:** Name the pseudopotential files used for the SOC runs.
- **Summary:** The stated pseudopotentials cannot carry SOC; a related preprint suggests a second set was used.

### E-04: Gap at 1–3 GPa

**Claim (verbatim).** "At 1 GPa, there is an opening of the band gap at the Γ point. In this case, the CBM and VBM shifts along Γ-Y direction with ∆ ∼70 meV, Fig. 8(b). As the pressure increases, the band gap persists up to 3 GPa." (§III.C, p.7)

**Check.** Fig. 8b shows a gap of about 70 meV along Γ–Y at 1 GPa, and Figs. 14 and 15 keep a very low DOS at EF at 2 and 3 GPa. This is a statement about the calculation; semilocal functionals carry a known uncertainty in small gaps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 8b, 14, 15
- **Summary:** Consistent with the plotted bands.

### E-05: DOS at EF changes strongly

**Claim (verbatim).** "application of pressure drastically alters the density of states near the Fermi level." (Abstract)

**Internal evidence.** DOS(EF) in Fig. 8a goes from zero at 1 GPa to about 0.35 at 4 GPa and 1.1 states/eV at 6 GPa.

**Alternatives.** The structure used matters (E-01); the qualitative trend under compression is unlikely to reverse.

**Strongest reading.** As written, for the Cmcm structure calculated.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8a
- **Summary:** Large change of the calculated DOS is shown.

### E-06: Hole pockets from 4 GPa

**Claim (verbatim).** "multiple hole pockets emerge at the Fermi level from 4 GPa onward, and their contributions are further enhanced with increasing pressure." (Abstract)

**Internal evidence.** Bands cross EF near Z–Γ and Y at 4 GPa, and more strongly at 5 and 6 GPa. The plots are along high-symmetry lines only; no Fermi surface or carrier count is given.

**Literature.** Zhou et al. find a C2/m phase favoured above about 5 GPa [C-001]; the calculation keeps the ambient structure.

**Strongest reading.** In the calculated Cmcm structure, hole bands cross EF from 4 GPa and grow.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 8, 16
- **Summary:** Crossings are visible in the calculated bands for the structure assumed.

### E-07: DFT substantiates the experiment

**Claim (verbatim).** "Our experimental results are substantiated by density functional theory calculations" (Abstract; §IV, §V)

**Internal evidence.** The calculation gives a gap at low pressure and a metal at higher pressure, which matches the direction of the transport change. It is not compared quantitatively: no calculated carrier densities, Fermi-surface areas or conductivities are set against Figs. 5, 6, 9. At 4–5 GPa the fits have electrons exceeding holes by about 40–50 times, which the multiple-hole-pocket picture does not explain. The calculation stops at 6 GPa in one structure, so it says nothing about 7–8 GPa where superconductivity is claimed, and its lattice validation is faulty (E-01).

**Literature.** Zhou et al. report the transition to C2/m near 6 GPa [C-001].

**Strongest reading.** The calculation is qualitatively compatible with metallisation under pressure up to 6 GPa.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §III.C, Figs. 8, 9; C-001
- **Would settle it:** Calculated carrier densities for each measured pressure, including the high-pressure structure.
- **Summary:** Qualitative agreement only, and not at the superconducting pressure.

### E-08: Superconductivity follows an electronic and structural change

**Claim (verbatim).** "we demonstrate that the superconductivity occurs following a significant electronic structure modulation possibly due to pressure induced structural changes near 6 GPa" (Abstract; §IV, §V)

**Internal evidence.** The order in pressure is shown: transport changes sharply at 6 GPa and the resistance drop appears at 8 GPa. No structural measurement or high-pressure-phase calculation is made.

**Literature.** Zhou et al. report by X-ray diffraction and Raman a Cmcm to C2/m transition near 6 GPa linked to the superconductivity [C-001]; the structural part rests on that study.

**Strongest reading.** In pressure, the electronic change precedes the resistance drop; a structural cause is suggested by earlier work.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3f, 4f; C-001
- **Would settle it:** X-ray diffraction under pressure on these crystals, and the superconductivity tests of A-07.
- **Summary:** The sequence is observed; no structural change is shown here and the superconductivity is not demonstrated.

## Group E summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
