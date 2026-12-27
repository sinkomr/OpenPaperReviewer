# Phase 3: Group C (optical)

### C-01: sharp edge, single narrow peak

**Check.** Fig 1b,c show steep edges with excitonic maxima near 413, 445 and 475 nm and one PL peak per sample near 413, 443 and 474 nm. No widths are quoted.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig 1b,c
- **Summary:** Visible directly in Fig 1b,c.

### C-02: Tauc band gaps

**Claim (verbatim).** "The corresponding optical band gap values, extracted from Tauc plots (see Figure S3), are summarized in the inset of Figure 1b." (p6)

**Internal evidence.** Fig S3 intercepts 2.95, 2.71, 2.53 eV. The PL peaks correspond to 1239.84/413 = 3.00, /443 = 2.80 and /474 = 2.62 eV, all above these "gaps", and the absorption maxima (3.00, 2.79, 2.61 eV) are excitonic. Absorption was measured in diffuse reflectance "operated in absorption mode" with no Kubelka-Munk conversion stated; inset error bars are unexplained.

**Literature.** Excitons in 2D perovskite wells are tightly bound (470 to 125 meV for n = 1-5 in iodides) [C-002], so the electronic gap lies well above the absorption onset.

**Alternatives.** The intercept is the low-energy side of the exciton line.

**Standard practice.** P-19: not distinguished.

**Strongest reading.** The values are optical absorption onsets that fall with n.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs 1, S3; C-002
- **Would settle it:** Call them optical onsets, or extract the continuum edge.
- **Summary:** The numbers are excitonic absorption onsets, not band gaps.

### C-03: blue shift with decreasing n

**Check.** Fig 1b,c show it directly, as expected from confinement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig 1b,c
- **Summary:** Directly visible and expected.

### C-04: lifetime rises with n

**Check.** Recomputed from Table S1: amplitude-weighted averages 1.16, 6.40, 22.89 ns and intensity-weighted 1.6, 20, 48 ns. The ordering holds under either definition, although the tabulated n = 1 value is wrong (C-05). Power and detection wavelength are limited details.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S1; Fig S4
- **Summary:** The increase with n holds under either averaging.

### C-05: n = 1 average lifetime

**Claim (verbatim).** "n = 1 410 0.957 1.006 0.043 4.556 - - 4.90" (SI Table S1, n = 1 row (average lifetime 4.90 ns))

**Internal evidence.** From the row: amplitude-weighted (0.957×1.006+0.043×4.556)/1.000 = 1.16 ns; intensity-weighted (0.957×1.006²+0.043×4.556²)/(0.957×1.006+0.043×4.556) = 1.861/1.159 = 1.61 ns. The n = 2 and n = 3 entries (6.40, 22.89) are amplitude-weighted averages. 4.90 ns follows from neither. The caption says biexponential although three components are used for n = 2 and 3.

**Literature.** Not needed.

**Alternatives.** A transposed or mistyped value; an undisclosed averaging rule would have to differ from the other rows.

**Standard practice.** P-11.

**Strongest reading.** The n = 1 decay is dominated by a component of about 1 ns.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1
- **Would settle it:** Correct the entry and state the averaging formula.
- **Summary:** 4.90 ns does not follow from the fit parameters in the same row.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: C-05 added
