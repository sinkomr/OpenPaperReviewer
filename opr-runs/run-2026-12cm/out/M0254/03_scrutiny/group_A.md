# Phase 3: Group A, System and control parameters

### A-01: No biochemical actin-MT interaction

**Check.** No component is a known actin-MT linker. The cited composite paper [C-009] describes coupling through sterics and flows; neither paper tests for a weak interaction directly.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-009; paper: Methods
- **Summary:** Consistent with the components used and with the earlier description of the composite.

### A-02: Active stress magnitude

**Check.** [C-006] estimates active stress from interface fluctuations and wetting on a mPa scale. [C-005] gives a yield stress of 2.2 mPa for the network, a related but different quantity.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-006; C-005
- **Summary:** The cited interface measurements put the stress in the mPa range.

### A-03: Stress rises with motor concentration

**Check.** [C-006] reports interface tangent-angle fluctuations, its proxy for stress, increasing linearly with activity set by KSA concentration.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-006
- **Summary:** The cited work reports fluctuations rising linearly with motor concentration.

### A-04: Passive and active stresses tuned independently

**Claim (verbatim).** "We independently tune the viscoelasticity of the passive actin network and the stress of the microtubule (MT) active fluid." (p. 1, introduction)

**Internal evidence.** Fascin is varied at 200 nM KSA and KSA at 1.0 µM fascin (Methods, p. 7). No rheology or stress measurement is reported. PEP also differs between the two series (21 and 30 mM).

**Literature.** [C-005] shows that kinesin clusters also passively crosslink microtubules, so KSA changes the MT network mechanics as well as the drive. [C-001] states that PEP level changes the degree of bundling.

**Alternatives.** A change of KSA could act partly through MT network elasticity; a change of PEP between series could shift the passive state. Neither is excluded.

**Standard practice.** A statement about tuning viscoelasticity and stress normally comes with a measurement of each, or is worded in terms of concentrations (P-10).

**Strongest reading.** Fascin and KSA concentrations were varied independently, and are expected to change passive stiffness and active drive respectively.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods; C-005
- **Would settle it:** Rheology of the passive network against fascin, and a stress measurement against KSA.
- **Summary:** Two concentrations are varied independently; neither mechanical property is measured.

### A-05: Lowest motor concentration

**Claim (verbatim).** "We varied the KSA motor concentration from 25 to 250 nM" (p. 3)

**Internal evidence.** Methods (p. 7): "the KSA concentrations were 30, 70, 140, and 250 nm", from 110 nM stock: 110 nM × 3.6 µL / 13.6 µL = 29 nM. Results, Fig. 4 and its x axis use 25 nM.

**Literature.** No outside source bears on this.

**Alternatives.** A rounding or transcription slip; nothing in the conclusions depends on 25 against 30 nM.

**Standard practice.** One value per sample everywhere (P-12).

**Strongest reading.** The lowest sample had a motor concentration of about 25-30 nM.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Methods, KSA dilution series
- **Would settle it:** One value used consistently.
- **Summary:** Methods give 30 nM; the recipe computes to 29 nM.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-04
- Registry changes made in this phase: none
