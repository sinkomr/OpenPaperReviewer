# Group C: Polarization values

### C-01: Dy displacement vector in region 2

**Claim (verbatim).** "the Dy-ion displacement is δyDy ≈ 30.0 pm and δzDy ≈ 23.7 pm, yielding a displacement vector of Dyz ≈ 38.2 pm" (Sec. 2.1, p. 10)

**Internal evidence.** sqrt(30.0² + 23.7²) = 38.2 pm. No scatter, number of columns or systematic error is given.

**Literature.** None needed.

**Alternatives.** Tilt contribution, as in B-11.

**Standard practice.** Quote mean, standard error and tilt bound. (P-2, P-9)

**Strongest reading.** The measured apparent offset in the analysed image is 38 pm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1, p. 10; C-004
- **Would settle it:** Uncertainty from several images and a tilt simulation.
- **Summary:** The vector sum is correct; no uncertainty or tilt assessment is given.

### C-02: Polarization of 112.5 µC/cm2

**Claim (verbatim).** "our evaluation yields that Pyz = 112.5 μC cm-2 for R3c-like DyScO3, where Px = Py is assumed" (Sec. 2.1, p. 10)

**Internal evidence.** Calculation: 2.5 µC cm⁻² pm⁻¹ × 38.2 pm = 95.5 µC cm⁻². 112.5 equals 2.5 × sqrt(30.0² + 2 × 23.7²) = 2.5 × 45.0, which is a three-component vector with the unmeasured component set equal to δz, not to δy as "Px = Py" would suggest (that would give 2.5 × 48.6 = 121.5).

**Literature.** The 2.5 coefficient is attributed to BiFeO3 work [C-014]; its abstract does not state it and the full text was not opened. The transfer of a BiFeO3 coefficient (different cation, different Born charges) to DyScO3 is not justified in the paper.

**Alternatives.** A typographical slip in the stated assumption.

**Standard practice.** Compute P from Born effective charges of the DyScO3 R3c cell. (P-6)

**Strongest reading.** With the stated coefficient, the in-plane value is 95.5 µC cm⁻².

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.1, p. 10
- **Would settle it:** A corrected calculation with its assumption stated.
- **Summary:** 2.5 × 38.2 = 95.5, not 112.5.

### C-03: Polarization 65.4 from tetragonality

**Claim (verbatim).** "As evaluating its polarization by using P2 = λ (c/a − 1) by referring to PbTiO3 (c/a = 1.064, P = 87 μC cm-2) [38], the polarization of R3c-like DyScO3 is P ≈ 65.4 μC cm-2" (Sec. 2.1, p. 10)

**Internal evidence.** Calculation: 87 × sqrt(0.0362/0.064) = 65.4. The same formula applied to region 1 (bp/cp = 1.0253), which the paper does not treat as strongly polar, gives 54.7 µC cm⁻². The paper's own DFT R3c cell has bp/cp = 1.0 (p. 10), which in this formula gives P = 0, against its DFT P = 51.8.

**Literature.** Ref. 38 is a study of domain walls in Pb(Zr0.1Ti0.9)O3 [C-013]; the P² ∝ c/a − 1 relation is for tetragonal ferroelectrics with displacement along c.

**Alternatives.** The departure of bp/cp from 1 may largely be scan distortion (B-03).

**Standard practice.** Berry-phase P for the DFT structure, or an electrical measurement. (P-5, P-6)

**Strongest reading.** None: the number follows from a relation that does not apply.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2.1, pp. 6, 10; C-013
- **Would settle it:** A macroscopic switching-current measurement of P, or a Berry-phase calculation for a verified structure.
- **Summary:** A PbTiO3 tetragonality law does not apply to a rhombohedral-like phase, and the input ratio is unreliable.

### C-04: Polarization 56.9 from ABF

**Claim (verbatim).** "the polarization is measured as Px = Py = 27.86 μC cm-2 and Pz = 49.58 μC cm-2, which gives rise to an overall polarization of P = 56.9 μC cm-2" (Sec. 2.1, p. 10)

**Internal evidence.** Calculation: sqrt(27.86² + 27.86² + 49.58²) = 63.3 µC cm⁻². 56.9 equals sqrt(27.86² + 49.58²), which leaves out one component. The conversion from ABF shifts to P (charges, cell volume) is not given. These are computed from image displacements, not measured electrically.

**Literature.** None.

**Alternatives.** A transcription slip.

**Standard practice.** Give the charges and formula used. (P-6)

**Strongest reading.** The stated components imply 63.3 µC cm⁻² if correct.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.1, p. 10
- **Would settle it:** The displacement values and charges used.
- **Summary:** The three stated components give 63.3, not 56.9.

### C-05: 65.4 µC/cm2 experimentally measured

**Claim (verbatim).** "Supported by experimental measurement of spontaneous polarization (~65.4 μC cm-2) in the R3c-like phase" (Abstract, p. 2)

**Internal evidence.** Section 2.1 (p. 10) obtains 65.4 by "evaluating its polarization by using P2 = λ (c/a − 1)". No P-E loop, PUND or switching-current measurement of DyScO3 is reported; the Introduction says such a loop cannot be obtained (p. 4). The other routes give 56.9 (stated), 112.5 (stated) and 51.8 (DFT).

**Literature.** Not needed: the paper's own text settles it.

**Alternatives.** None.

**Standard practice.** Electrical measurement of remanent or switched polarization. (P-6)

**Strongest reading.** The authors could say the inputs are measured spacings and displacements, and that the corrected ABF sum (63.3) is close to 65.4. Both are conversions of image positions: the ABF route states no charges, assumes a third component from a projection, and rests on offsets not separated from tilt (B-11).

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. 2.1, p. 10; paper: Sec. 1, p. 4
- **Would settle it:** Switched-charge measurement on the DyScO3 films.
- **Summary:** The value is computed from a PbTiO3 scaling law and STEM spacings; no polarization measurement was made.

## Group C summary

- Verdicts: 0 Supported, 1 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03
- Registry changes made in this phase: none
