# Phase 3: Group A, Samples, devices and analysis formulae

### A-01: Space group

**Check.** The D8_8 (Mn5Si3) type is space group No. 193, P6_3/mcm, as stated for isostructural Mn5Si3 [C-003]. The group's Hall paper prints "P63/mmc, No. 193" [C-001], which is self-contradictory. The 2_1 screw used in the nodal-surface argument exists in both, so no conclusion changes.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Introduction p.3; C-001; C-003
- **Would settle it:** Correct the symbol.
- **Summary:** D8_8 (No. 193) compounds are P6_3/mcm, not P6_3/mmc (No. 194).

### A-02: Patterned and unpatterned films agree

**Check.** Fig. S1c peaks at about 515 S/cm near 200-225 K; ref. [16] reports 504 S/cm at 200 K [C-001]. The loops are not overlaid in this paper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S1c; C-001
- **Summary:** Patterned-device AHC (about 515 S/cm peak) is close to the 504 S/cm of ref. [16].

### A-03: Nernst formula

**Check.** The text prints S = L_x V_y / (L_y grad T_x). With grad T in K/m this has units V m K^-1, not V/K; it is correct only with the temperature difference in place of grad T. Figs. S1e,f (E_y against grad T) give about 1.5 uV/K at 300 K, so the data were evidently not scaled by the erroneous units.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.4 equation; paper: Fig. S1e
- **Would settle it:** Print S = (V_y/L_y)/(Delta T/L_x).
- **Summary:** The printed formula divides by a gradient and also by a length ratio, so its units are wrong.

## Group A summary

- Verdicts: 1 Supported, 0 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
