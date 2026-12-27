# Group E: Comparisons and significance

Passages re-read: p. 2 (end of introduction), p. 5 (discussion, conclusion), abstract. Sources opened: [34], [28].

### E-01: Slight roughness gives an order-of-magnitude enhancement

**Claim (verbatim).** "slight increase in the interfacial roughness in Nb(160nm)/Pt(15nm)/Ni(20nm)/Pt(15nm)/Nb(160nm) vertical device leads to an order of magnitude enhancement in the resistance difference between the parallel and antiparallel states" (p. 2)

**Internal evidence.** The numbers the paper gives are ≈1 mΩ (earlier devices) and ≈400 mΩ (this work) (p. 5): a factor ≈400, about 2.6 orders of magnitude, not one. That understates the size rather than overstating it. The finding concerns the comparison and the attribution. The comparison is between different stacks: [34] used Nb(160)/Pt(5 nm)/Ni(20)/Nb(160), with no top Pt, measured at 4.8 K and ±150 µA [C-002]; here Pt is 15 nm on both sides of Ni, measured at 2 K, at an unstated current. Roughness of the earlier device is not given in this paper, so "slight increase" is not quantified. The causal attribution to roughness is therefore not isolated from stack, temperature and current. Within this paper the controlled comparison is rough vs smooth (C-02, C-03), with a ratio ≥400.

**Literature.** [34] Fig. 4(c) shows |ΔR| ≈ 1–1.7 mΩ [C-002].

**Alternatives.** Temperature alone (4.8 vs 2 K) changes the superconducting state substantially; ΔR here falls sixfold from 2 to 4 K (C-10).

**Standard practice.** Compare at equal temperature, current density and stack (P-17, P-4).

**Strongest reading.** The rough devices here show ≈400 times the ΔR of the earlier Nb/Pt(5)/Ni/Nb device, under different conditions; the enhancement is not shown to be caused by roughness alone.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** C-07, E-02
- **Basis:** paper: p. 2, p. 5; C-002
- **Would settle it:** smooth and rough devices of the same stack measured at the same temperature and current
- **Summary:** The paper's own numbers give a factor ≈400, not ten, between different stacks and temperatures; roughness is not isolated as the cause.

### E-02: Earlier Nb/Pt/Ni/Nb junctions gave ≈1 mΩ

**Check.** [34] (opened) reports a Nb(160)/Pt(5)/Ni(20)/Nb(160) pillar at 4.8 K with |ΔR| ≈ 1–1.7 mΩ for ±150 µA [C-002]: "≈1 mΩ" is right. "Relatively smoother interface" is not documented in [34] for that device or in this paper.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** the interface roughness of the earlier device
- **Summary:** Value matches ref. [34]; the earlier device's smoother interface is asserted, not shown.

### E-03: The spin valve can be controlled by field or by current

**Claim (verbatim).** "Since the magnetic moment of the Ni layer and the current-induced triplet spin moment in the Pt layer are independently switchable using a magnetic field and bias current, respectively, the spin valve can be controlled via either parameters." (abstract; conclusion)

**Internal evidence.** Field control is shown: steps at the Ni switching fields (C-03). Current control is inferred from ΔR changing sign between separate ±I field sweeps (C-08); no measurement switches the resistance state by reversing the current at fixed field, and the current magnitude is not stated. The premise that a Pt spin moment is "independently switchable" by current is D-03/D-04, not shown.

**Literature.** For any resistance odd in I and M [C-010], reversing I at fixed M also changes R, so a current-direction-dependent resistance level would be expected whatever its origin.

**Alternatives.** As C-05.

**Standard practice.** A fixed-field, current-reversal demonstration with both states read at the same |I|.

**Strongest reading.** The resistance level depends on both the Ni magnetization direction (set by field) and the current direction, as the ±I sweeps show.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** C-08, D-04
- **Basis:** paper: Fig. 4(a),(d), Fig. S2(c); C-010
- **Would settle it:** resistance read at fixed field in the hysteretic window while the current sign is toggled
- **Summary:** Resistance depends on field history and current sign; independent switching of a Pt moment by current is not shown.

### E-04: A novel approach to using spin-polarized triplet pairs in spintronics

**Check.** Rests entirely on D-01, which is not established. The device behaviour (a current-direction- and magnetization-dependent switching in rough S/F pillars) is new as reported, but its use of triplet pairs is not shown; no narrower form of a claim about utilizing triplet pairs stands, so the headline rule makes it Critical.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-01
- **Depends on:** D-01
- **Basis:** paper: abstract, p. 5
- **Would settle it:** the tests listed for D-01
- **Summary:** Significance depends on the triplet mechanism of D-01, which the evidence does not establish.

### E-05: Satchell et al. saw no triplet signature with canted Co/Ni

**Check.** [28] (opened): with Pt and canted [Co/Ni]n/Co, "we find no evidence in this work for spin-orbit coupling mediating singlet-triplet conversion" [C-004]. Accurate. The paper's further statement that they "attributed this to the micron-sized junctions" is looser: [28] names "the multi-domain magnetic state" as one possible discrepancy and poor conversion efficiency as another; junction size is not the stated reason.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Ref. [28] reports no evidence of SOC-mediated triplets with canted magnetization, as cited.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
