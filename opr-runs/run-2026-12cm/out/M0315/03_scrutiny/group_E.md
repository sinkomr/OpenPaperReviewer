# Phase 3: Group E, Impedance analysis

### E-01: DRT peaks algorithm-independent

**Claim (verbatim).** "Although the distribution function γ depends on processing algorithms, the characteristic τ peak positions remained algorithm-independent." (§2.3, p. 12)

**Internal evidence.** Reading τ off a τ = 1/(2πf) axis at the drawn line reproduces the number used to draw it. For x = 0.16, τ3 = 80.72 µs means 1.97 kHz, while the -Z'' peak at 600 °C in Fig. 4a is near 1.2 kHz (133 µs), read ±10 %.

**Literature.** No outside source bears on this beyond what is noted above.

**Alternatives.** None needed beyond the above.

**Standard practice.** The missing material or analysis named below is what a careful demonstration would show. (checklist P-3)

**Strongest reading.** DRT gives one dominant peak for x = 0.16.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,c,f
- **Would settle it:** Overlay τ from two or more inversion methods and regularizations.
- **Summary:** The check offered is circular and no second algorithm is shown in the main text.

### E-02: Resistivity rises with x

**Claim (verbatim).** "This analysis revealed order-of-magnitude increases in grain resistivity with rising x, confirming successful suppression of leakage pathways in NN-xBCS" (§2.3, p. 13)

**Internal evidence.** Fig. 4a: -Z'' peak grows by more than 10x; Fig. 4d: conductivity of x = 0.16 is more than a decade below NN. This holds for the dominant element at 500-600 °C; its assignment to grains is E-03.

**Literature.** No outside source bears on this beyond what is noted above.

**Alternatives.** None needed beyond the above.

**Standard practice.** The missing material or analysis named below is what a careful demonstration would show. (checklist P-3)

**Strongest reading.** As stated in the summary.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The 600 °C spectra and Arrhenius plot show more than a tenfold rise from NN to x = 0.16.

### E-03: Grain boundary to grain transition

**Claim (verbatim).** "electrical modulus response of the material transits from grain boundary dominated to grain dominated" (§2.3, p. 13)

**Internal evidence.** Using C = 1/(2 M''peak) on Fig. 4b (±15 %): NN main 1.1e-10, minor 5e-10 F/cm; x = 0.16 main 5e-11, minor 2.4e-10 F/cm. NN's dominant element has a capacitance of the same order as the elements called grain elsewhere. No R or C values are given. The usual criterion (grain-boundary capacitance much larger than bulk) is recalled, not checked in this run.

**Literature.** No outside source bears on this beyond what is noted above.

**Alternatives.** NN's dominant element is already the grain response, and the shift of the M'' maximum is a change of resistance and permittivity with x.

**Standard practice.** Assignment from capacitance (P-21).

**Strongest reading.** The frequency of the dominant M'' peak falls with x.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Would settle it:** Report fitted R and C of every element versus T and apply the capacitance criterion.
- **Summary:** Capacitances estimated from the M'' peaks do not separate a grain-boundary element from a grain element.

### E-04: Z'' and M'' peaks overlap

**Check.** Read from Fig. 4a,b; for NN they differ by about a decade.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** At 600 °C the dominant peaks sit near 1.2 and 1.4 kHz.

### E-05: Unified dynamics deliver performance

**Claim (verbatim).** "This hierarchical atomic-to-electronic control reshapes the electrical microstructure, enabling unified charge dynamics (validated by DRT analysis) that deliver ultrafast field response" (Abstract)

**Internal evidence.** All spectra are low-field, 500-600 °C, Hz-MHz (µs-ms relaxations). The claimed consequences are ns switching and 700 kV/cm breakdown at room temperature.

**Literature.** No outside source bears on this beyond what is noted above.

**Alternatives.** Higher resistivity and single-phase homogeneity raise Eb and lower loss without any role for 'unification'; the ns pulse is set by the circuit.

**Standard practice.** A test separating relaxation-time width from resistivity. (checklist P-5, P-7)

**Strongest reading.** x = 0.16 shows a nearly single dominant relaxation at 600 °C.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §2.3; paper: Fig. 4
- **Would settle it:** Impedance, leakage and breakdown on the same samples near operating temperature, with x-independent-grain-size controls.
- **Summary:** A near-single relaxation at 600 °C is shown; its causal link to ns discharge and room-temperature breakdown is not.

### E-06: First use of electrical microstructure

**Claim (verbatim).** "This work pioneers in using electrical microstructure control as a paradigm to optimize functional materials." (Introduction, p. 5)

**Internal evidence.** The paper cites [26] for the impedance method but not as precedent. p. 5 also calls resistivity-modulus coupling 'previously overlooked'.

**Literature.** Ref. [26] states that the electrical microstructure of its NaNbO3-based ceramic is engineered to give Eb = 750 kV/cm, using M'' and Z'' analysis [C-002].

**Alternatives.** Not applicable.

**Standard practice.** The missing material or analysis named below is what a careful demonstration would show. (checklist P-9)

**Strongest reading.** The approach is applied here to a new composition.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-002; paper: p. 12
- **Would settle it:** Cite the earlier work and state what is added.
- **Summary:** The paper's own ref. [26] already engineers the electrical microstructure of an NaNbO3-based capacitor ceramic.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
