# Phase 3: Group D, derived defect quantities

### D-01: method

**Claim (verbatim).** "these parameters can be determined for graphene-based materials using visible excitation laser energies." (Sec. 3.2, eqs. 2-4)

**Internal evidence.** G widths of 51-66 cm-1 and D widths of 71-136 cm-1 (Fig. 3). Eq. 2 is a nanocrystallite relation, not a point-defect one.

**Literature.** Cançado et al. state their relations hold for LD ≥ 10 nm and give a G width near 14 cm-1 in that regime [C-001]. Eigler et al. describe conventional Hummers-type GO as carrying defects 1-2 nm apart on average [C-002]. The La formula in integrated intensities is from Cançado et al. 2006 [C-005], not [22].

**Alternatives.** None.

**Standard practice.** Check widths before choosing a regime (P-12, P-13).

**Authors' best reply.** Every LD in Table 2 (10.04-12.52 nm) is at least 10 nm, the stated limit. This is circular: eq. 3 assumes the low-defect regime when it turns a ratio into LD, and the same ratio also occurs at much higher defect density. The source separates the two by the G width, about 14 cm-1 in the low-defect stage and much larger beyond it [C-001].

**Strongest reading.** The formulas yield formal numbers from a ratio, not defect spacings.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: eqs. 2-4, Fig. 3; C-001; C-002
- **Would settle it:** A method valid for highly defective carbon (width-based analysis, XRD, TEM).
- **Summary:** The point-defect relations are valid only for LD ≥ 10 nm; the linewidths and literature place this GO far outside.

### D-02: quantity

**Claim (verbatim).** "increases from 3.80 × 10¹¹ cm⁻² for GO to 5.90 × 10¹¹ cm⁻² for the most extensively treated sample (GO-AA 5)." (Sec. 3.2, Table 2)

**Internal evidence.** Eq. 4 with 532 nm: 1.8e22/532^4 = 2.25e11 cm-2 per unit ratio; times 0.92 = 2.07e11 (table 3.80); times 1.43 = 3.21e11 (table 5.90). All six entries equal 4.13e11 × ratio, which is eq. 4 with λ = 457 nm. Table 2 also breaks nD = 1e14/(π LD^2): LD = 12.52 nm gives 2.03e11.

**Literature.** Same relations in [C-001].

**Alternatives.** A 457 nm laser actually used: then the Methods wavelength and the LD column would be wrong. Either way the table is inconsistent.

**Standard practice.** Recompute (P-9); validity (D-01).

**Strongest reading.** With 532 nm the formula gives 2.1 to 3.2e11 cm-2, and even these are outside its validity.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: eq. 4, Table 1, Table 2, Sec. 2.3
- **Would settle it:** Corrected table with the wavelength actually used.
- **Summary:** Recomputation shows nD was evaluated near 457 nm, not the stated 532 nm: values are 1.84 times too large.

### D-03: quantity

**Claim (verbatim).** "the crystallite size (La) decreases from 11.38 nm to 7.32 nm" (Sec. 3.2, Table 2, Fig. 4)

**Internal evidence.** Eq. 2 with 532 nm: 2.4e-10 × 532^4 = 19.2 nm; divided by 0.92 = 20.9 nm (table 11.38), by 1.43 = 13.4 nm (table 7.32). All six entries are reproduced to the last digit by λ = 457 nm (10.47 nm / ratio). The LD column does use 532 nm.

**Literature.** The relation is for integrated intensities [C-005]; the inputs are the 'intensity ratio' of Table 1.

**Alternatives.** As D-02.

**Standard practice.** Recompute (P-9); area ratios (P-13), which show no trend (C-07).

**Strongest reading.** A height-ratio proxy that falls because the ratio rose.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: eq. 2, Table 1, Table 2, Sec. 2.3
- **Would settle it:** Corrected La from fitted areas, or withdrawal.
- **Summary:** Every La value is 1.84 times too small for the stated 532 nm laser, and the relation is applied to peak heights.

### D-04: interpretation

**Claim (verbatim).** "The observed increase in ID/IG (from approximately 0.9 to 1.4) confirms that the material remains within the low-defect-density regime." (Sec. 3.2; Conclusions ¶2)

**Internal evidence.** The regime is inferred from ID/IG alone, which is double-valued; the widths are large.

**Literature.** ID/IG cannot separate the two stages without the G width [C-001]; Hummers-type GO has nm-scale defect spacing [C-002].

**Alternatives.** High-defect regime, where a rising ratio signals ordering.

**Standard practice.** Use widths (P-14).

**Strongest reading.** None for the low-defect regime.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3; C-001; C-002
- **Would settle it:** Width-based regime assignment.
- **Summary:** Widths of 50-140 cm-1 and known Hummers-GO defect spacings contradict a low-defect-density regime.

### D-05: interpretation

**Claim (verbatim).** "The simultaneous decrease in La and LD, along with the increase in nD, confirms that both boundary and point defects are being progressively introduced during the treatment." (Sec. 3.2)

**Internal evidence.** Each is a constant times the ratio or its inverse (square root for LD). Their joint change is arithmetic. 'Progressive' also fails (C-06).

**Literature.** Cançado et al. distinguish point-like and boundary defects and note they need different relations [C-001].

**Alternatives.** Not applicable.

**Standard practice.** Independent measurement for each defect type (P-7).

**Strongest reading.** One ratio changed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: eqs. 2-4, Table 2
- **Would settle it:** Independent measure of domain size, such as XRD or TEM.
- **Summary:** La, LD and nD are three functions of one measured ratio and cannot separate boundary from point defects.

## Group D summary

- Verdicts: 0 Supported, 0 Partially Supported, 1 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
