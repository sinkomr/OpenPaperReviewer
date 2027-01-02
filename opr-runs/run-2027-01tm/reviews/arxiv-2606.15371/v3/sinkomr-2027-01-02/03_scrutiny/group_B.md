# Phase 3: Group B: Method and instrument

### B-01: Eq. 2 needs no constitutive relation

**Claim (verbatim).** "Eq. 2 is applicable to general systems, including those where the Hall conductivity is not even defined." (p.2, Eq. 2; SM derivation)

**Internal evidence.** Re-derived by combining Eq. 2 with SM Eq. 39: it returns Eq. 4 identically. The 60/45 degree geometry factors are 2.806 and 3.527. It assumes a zero-thickness sheet, s-polarized input, known n1 and n2, and negligible bulk response.

**Literature.** Standard thin-film boundary conditions.

**Alternatives.** Not needed.

**Standard practice.** Assumptions are stated or evident. (P-12)

**Strongest reading.** As written, for a thin sheet with known indices.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 2, 39
- **Summary:** Follows from the electric boundary conditions for a thin sheet.

### B-02: Sub-milliradian precision

**Claim (verbatim).** "we achieve sub-milliradian Faraday rotation precision" (Abstract)

**Internal evidence.** Figs. 2 and 3 show SEM bands of about 0.1-0.3 mrad at 45 and 60 degrees. The number of repeats is not given and no separate null or calibration measurement is shown.

**Literature.** Tagay et al. quote standard deviations of 0.02 mrad from three scans with a dedicated polarimeter [C-006], so sub-mrad is unremarkable.

**Alternatives.** SEM does not include systematic offsets; antisymmetrization removes field-even ones.

**Standard practice.** Repeat count and a null measurement would complete it. (P-3, P-5, P-13, P-14)

**Strongest reading.** Statistical precision below 1 mrad.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3; C-006
- **Summary:** Error bands are a few tenths of a milliradian.

### B-03: Polarizer misalignment error bounds

**Claim (verbatim).** "The relative error in θF is found to be less than 2% under this misalignment range. Even for a generous ±5◦ misalignment range, the error remains below 6%." (SM error analysis, Eq. 12)

**Internal evidence.** Recomputed Eq. 12 over random and corner angle sets: maximum 0.24% at 1 degree and 6.4% at 5 degrees. The first bound holds with margin; the second is slightly exceeded.

**Literature.** —

**Alternatives.** —

**Standard practice.** — (P-12)

**Strongest reading.** Below 2% at 1 degree and about 6.4% at 5 degrees.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: SM Eq. 12
- **Would settle it:** Quote 7%.
- **Summary:** The 5-degree bound is slightly exceeded.

### B-04: Antisymmetrization removes non-sample rotation

**Claim (verbatim).** "antisymmetrizing the signals obtained under opposite polarities of BDC eliminates any Faraday rotation not originating from the sample" (p.2)

**Internal evidence.** Data are taken at zero applied field after +/-1 T, so only magnetization-odd signals survive. A bare-substrate run is not shown; vanishing of the signal at 10-12 K (Fig. 3) acts as a partial null.

**Literature.** —

**Alternatives.** Remanent fields in cryostat parts would be odd in the training field; the temperature dependence argues against a large contribution.

**Standard practice.** A substrate-only run is optional here. (P-6)

**Strongest reading.** Field-even backgrounds are removed; odd ones are small by the temperature series.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.2, Fig. 3
- **Summary:** Protocol removes field-even backgrounds.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
