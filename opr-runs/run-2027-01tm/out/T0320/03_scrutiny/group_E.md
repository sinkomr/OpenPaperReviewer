# Group E: Charged calculations

### E-01: Calculated gap shrinkage and renormalization

**Claim (verbatim).** "Fractional-charge calculations demonstrate that added electrons shrink the band gap and drive band renormalization." (Abstract)

**Internal evidence.** Read from Fig. S7 (about 0.01 eV, 900 dpi): indirect gap 0.24 eV at neutrality, 0.23, 0.22 and 0.21 eV at +0.015, +0.03 and +0.05 electrons per cell (up to 1.0e13 /cm2), with valence shapes essentially unchanged; closed at +0.25 per cell (5.2e13 /cm2), where the band edges also change shape. The apparent move of the valence band to about -0.23 eV in panels d-f is E_F being re-referenced to the conduction-band bottom. Densities between 0.05 and 0.25 per cell were not computed. The compensating background and vacuum dependence are not described or tested.

**Literature.** C-009 notes that charged periodic slabs with a uniform background can spill charge into vacuum and differ from a field-effect geometry.

**Alternatives.** Background-charge artefacts at large filling; not tested.

**Standard practice.** Vacuum-size convergence or a gate-plane geometry (P-15).

**Strongest reading.** As a statement about the calculations the claim holds: the gap falls monotonically with added charge and closes by 0.25 electrons per cell, with a change of band shape there. The paper labels each panel with its density. At gate densities the effect is small, which bears on E-03 and F-01 rather than on this claim; vacuum convergence is a missing check, noted and not counted against the verdict.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4c, S7c-g; C-009
- **Would settle it:** Tabulated gap and valence dispersion against charge, with vacuum convergence.
- **Summary:** The calculations show it; the effect is small up to 1e13 /cm2.

### E-02: Hole charging

**Claim (verbatim).** "Fig.S7 also shows that the band gap shrinkage and eventual closure also occur when removing one electron per unit cell" (p. 14)

**Internal evidence.** Fig. S7a (-1 electron per cell) shows the gap closed, and Fig. S7b (-0.048 per cell) shows it reduced from 0.24 to about 0.16 eV.

**Alternatives.** Same background-charge caveat as E-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S7a,b
- **Summary:** Panels a and b show the gap shrinking and closing.

### E-03: 0.52e14 agrees with data

**Claim (verbatim).** "The band gap reduction picture in Fig.4c at ne = 0.52 × 1014 /cm2 agrees with the gated and dosed ARPES data, which weakly suggest a U-shaped conduction band appearing on top of the valence band." (p. 14)

**Internal evidence.** Fig. 4c's last panel is at 5.2e13 /cm2. The gate can supply at most about 2.2e13 /cm2 in total at 8 V for 8-10 nm hBN with permittivity up to 4, and the paper's hole-side estimate is 1e13. Cs dosing can supply more, but the charge reaching TaIrTe4 is not measured. The 'agreement' is a conduction band the paper calls weakly suggested. Calculations at gate densities (Fig. S7d-f) keep the gap open.

**Literature.** C-004 gives the comparison capacitance.

**Alternatives.** Cs transfers an unmeasured charge to TaIrTe4, which could be larger; it is not determined.

**Standard practice.** Compare data and calculation at a measured density (P-3).

**Strongest reading.** No calculation at the gated density shows gap closing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4c, S4, S7; p. 4; C-004
- **Would settle it:** A measured carrier density in TaIrTe4 for each data set.
- **Summary:** No measured density supports the comparison; the quoted one exceeds the gate range.

### E-04: Chemical-potential pinning

**Claim (verbatim).** "the chemical potential between for the two monolayers are pinned to the tip of the monolayer TaIrTe4 valence band until the conduction band appears as the band gap shrinks." (p. 14)

**Internal evidence.** Offered because the calculation predicts E_F at the conduction band while the data do not show it. No calculation includes graphene, no charge-transfer estimate is given, and the passage also says extra electrons leave for the graphene, whereas Fig. S4 shows graphene taking little.

**Alternatives.** E_F inside the TaIrTe4 gap, or trapped charge, would explain the data without pinning.

**Standard practice.** A heterostructure calculation or electrostatic model (P-6).

**Strongest reading.** Asserted hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 14, Fig. S4
- **Would settle it:** An electrostatic or heterostructure calculation of charge partition.
- **Summary:** Asserted to reconcile model and data; not calculated or measured.

## Group E summary

- Verdicts: 2 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
