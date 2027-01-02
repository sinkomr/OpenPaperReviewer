# Phase 3: Group B, Ambient transport and prior values

### B-01: Semiconducting resistivity

**Check.** Fig. 1d shows the stated rise, about 13 to 146 Ω cm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d
- **Summary:** ρ rises on cooling from 300 K to 182 K.

### B-02: Intrinsic semiconductor

**Claim (verbatim).** "exhibits intrinsic semiconducting transport characteristics." (Abstract; §3.1)

**Internal evidence.** ln(146.1/12.81) / (1/182 - 1/300 K^-1) = 1126 K, so A = 2 k_B × 1126 K = 0.19 eV. The introduction quotes measured optical gaps of 1.85 (indirect) and 2.18 eV [21], about ten times larger. The same data are also fitted by variable-range hopping, a mechanism for localised states.

**Literature.** The 0.206 eV in [C-001] is a DFT-PBE value for a predicted triclinic structure, not 1T; its HSE06 value is 0.831 eV.

**Alternatives.** Activation from impurity or defect levels (extrinsic); hopping; conduction through a second phase.

**Standard practice.** P-9.

**Strongest reading.** The crystal has thermally activated resistivity between 182 and 300 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §1, §3.1; C-001
- **Would settle it:** Hall coefficient and ρ(T) to higher temperature on several crystals.
- **Summary:** Semiconducting behaviour is shown; "intrinsic" is not, with A ≈ 0.2 eV against quoted optical gaps near 1.85 eV.

### B-03: Activation energy matches theory

**Claim (verbatim).** "obtained an activation energy A of about 0.2 eV, consistent with the previous theoretical" (§3.1, p.5)

**Internal evidence.** The value 0.2 eV is recomputed (0.19 eV). The Arrhenius fit is not shown. The introduction gives the calculated bulk gap as 2.02 eV, which is not consistent with 0.2 eV.

**Literature.** [C-001] gives 0.206 eV (bulk, PBE with spin-orbit) for its predicted triclinic P1 structure and 0.831 eV with HSE06.

**Alternatives.** Numerical agreement by chance between an extrinsic activation energy and an underestimating functional.

**Standard practice.** P-12.

**Strongest reading.** The number agrees with the PBE value for a different polymorph.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §1; C-001
- **Would settle it:** Compare with a calculation for the P-3m1 structure and with the measured optical gap.
- **Summary:** 0.2 eV matches only a PBE gap of a different, triclinic structure; the paper itself quotes 2.02 eV for bulk.

### B-04: Variable-range-hopping description

**Claim (verbatim).** "the ρ-T" (§3.1, p.5, Fig. 1d inset)

**Internal evidence.** The inset spans a 13% range in T^-1/4, and visibly bends at the low end. 'Whole temperature range' is 182-300 K. The printed formula ρ=ρ0·exp(T0/T)-1/4 is garbled.

**Literature.** Not needed.

**Alternatives.** Arrhenius activation fits the same narrow range.

**Standard practice.** P-16.

**Strongest reading.** A T^-1/4 form describes the 182-300 K data approximately.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1d
- **Would settle it:** Data over a wider temperature range with both fits and residuals shown.
- **Summary:** Linear only over T^-1/4 = 0.240-0.272 (182-300 K), which cannot select VRH over activation.

### B-05: Calculated band gaps

**Claim (verbatim).** "Theoretical calculation predicted that the band gaps of bulk and monolayer SiTe2" (§1, p.3)

**Internal evidence.** The monolayer 0.552 eV matches.

**Literature.** [C-001]: 'The bandgap is 0.206 eV for bulk and 0.552 eV for the monolayer.' HSE06: 0.831 and 1.222 eV.

**Alternatives.** A typographical slip.

**Standard practice.** Not applicable.

**Strongest reading.** [20] predicts a semiconductor with a sub-eV PBE gap.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** Correct the value and say which structure and functional it refers to.
- **Summary:** [20] gives 0.206 eV for bulk, not 2.02 eV, and for a triclinic structure.

### B-06: Measured optical gaps

**Check.** The source was not reachable beyond its bibliographic record.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-012
- **Would settle it:** Read the 1966 paper.
- **Summary:** [21] could not be opened.

### B-07: Origin of the theory-experiment discrepancy

**Claim (verbatim).** "This significant discrepancy likely originates from multiple factors" (§4, p.11)

**Internal evidence.** [22]'s 2.9 K prediction for SiTe2 is quoted correctly. A semiconducting sample against a metallic calculation could also follow from the structure or functional used.

**Literature.** [C-002] abstract: bulk SiTe2 Tc about 2.9 K. [C-001] finds a gapped, different structure with standard DFT, including SOC.

**Alternatives.** Band-gap error of the functional used in [22]; a different polymorph; sample off-stoichiometry.

**Standard practice.** P-9.

**Strongest reading.** The measured sample is insulating whereas [22] predicts a superconductor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §4; C-002
- **Would settle it:** DFT with a hybrid functional and SOC for the measured structure.
- **Summary:** No calculation or measurement tests correlations or spin-orbit coupling.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: splits or merges, or none: none
