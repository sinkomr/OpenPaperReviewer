# Phase 3: Group A

### A-01: Origin of polarization in HfO2

**Check.** The polar Pca21 structure breaks inversion symmetry through displacements of oxygen ions, not of vacancies: a computational review states that it is "mainly due to local displacements of oxygen anions" [C-001]. Vacancies affect phase stability and switching, but are not the displaced entity. No conclusion of the paper rests on the sentence.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** Replace "oxygen vacancies" with "oxygen ions".
- **Summary:** Polarization in Pca21 HfO2 comes from oxygen-ion, not oxygen-vacancy, displacements.

### A-02: Perovskite limits cited to [14]

**Check.** [14] is the 2011 IEDM report of hafnia FeFETs; its abstract [C-009] reports the discovery and does not discuss perovskite scaling, lead or CMOS limits. The full text was not reached. The difficulties themselves are widely discussed. Refs [12], [13] are listed but never cited, which suggests a numbering slip.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-009
- **Would settle it:** Full text of [14], or cite a review that states the limitations.
- **Summary:** The cited item could not be shown to support the sentence.

### A-03: Architecture optimized for cryogenic compatibility

**Claim (verbatim).** "we propose a ferroelectric capacitor architecture optimized for cryogenic compatibility" (Abstract)

**Internal evidence.** Two stacks are compared that differ in bottom electrode. No parameter of either is optimized, and no third electrode, barrier layer or process variant is measured. The Pt/HZO/Pt stack switches down to −175 °C (Fig. 2a,c).

**Literature.** Pt and TiN electrodes are both long used with HZO [C-011]; TiN/HZO/TiN capacitors have been cycled at 4 K with sustained polarization [C-002].

**Alternatives.** The better result may follow from this group's TiN process (ozone ALD on PEALD TiN, air exposure not stated) rather than Pt being the optimum.

**Standard practice.** An optimization claim needs a comparison over choices and a figure of merit (P-12, P-14). Endurance and retention at low temperature are not measured.

**Strongest reading.** Of the two stacks tested, Pt/HZO/Pt retains switching to −175 °C where Pt/HZO/TiN as fabricated here does not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2; Sec. 3.6; C-002
- **Would settle it:** Compare electrode and process variants, including a low-oxidation TiN, with endurance and retention at temperature.
- **Summary:** One stack outperforms one other; nothing was optimized.

### A-04: HZO as a promising material

**Check.** A background statement in line with the literature cited in the introduction; [C-011] illustrates HZO ferroelectricity at 10 nm. No issue bears on the paper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-011
- **Summary:** Routine background consistent with the field.

## Group A summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
