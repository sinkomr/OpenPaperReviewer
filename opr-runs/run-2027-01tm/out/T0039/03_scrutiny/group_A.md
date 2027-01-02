# Group A: Magnetism

### A-01: Curie-Weiss behaviour and transition

**Claim (verbatim).** "The temperature-dependent magnetization exhibits Curie-Weiss behavior at high temperatures and reveals long-range magnetic order below Tc ≈ 2.4 K." (Abstract; Fig. 1)

**Internal evidence.** Fig. 1(c) shows linear 1/chi from roughly 50 K up. The inset shows chi flattening at 2.31 ± 0.05 K. A flat chi alone does not prove long-range order; neutron diffraction (2.4 K, C-001) and heat capacity (2.4 K, C-005) on this compound do. The dashed line sits at 2.3 K while its label says 2.4 K, and no criterion for Tc is stated (cosmetic).

**Literature.** Sources: C-001; C-005.

**Alternatives.** Demagnetization-limited plateau or impurity: excluded by the independent work, not by this paper alone.

**Standard practice.** Checklist P-9, P-15.

**Strongest reading.** Read with the literature, the claim holds.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1; C-001; C-005
- **Summary:** Plateau in chi(T) near 2.3 K with neutron and heat-capacity work on the same compound; linear 1/chi at high T.

### A-02: Literature transition temperatures

**Claim (verbatim).** "Previous bulk measurements, including electrical transport, heat capacity, and magnetization, have reported magnetic transitions at 2.3 K [17], 2.4 K [38], 2.7 K [39], and 3.71 K [40] in HoV6Sn6." (Sec. III.A, p. 5)

**Internal evidence.** [17] gives TN = 2.3 K (C-002) and [38] 2.4 K (C-005). [40], read as arXiv:2206.05653v1, reports a heat-capacity anomaly at 2.5 K (C-003); no 3.71 K appears in it. The published version was not opened and could differ. [39] was not opened, so 2.7 K is unverified (C-004).

**Literature.** Sources: C-003.

**Alternatives.** A value changed at publication; the preprint cannot exclude it.

**Standard practice.** Checklist P-9.

**Strongest reading.** [17] and [38] report 2.3 and 2.4 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-003
- **Would settle it:** Check the published Table of [40].
- **Summary:** The opened copy of [40] gives 2.5 K for HoV6Sn6, not 3.71 K.

### A-03: Curie-Weiss parameters

**Claim (verbatim).** "The fit yields a Curie constant of C = 15.427(1) emu K mol−1 Oe−1 and a Weiss temperature of θCW = 6.63(1) K." (Sec. III.A, p. 5; Fig. 1(c))

**Internal evidence.** The numbers are self-consistent: (300 − 6.63)/15.427 = 19.0 mol Oe/emu, as plotted at 300 K. No fit range or constant term chi0 is given. The data leave the line below about 50 K, so theta depends on the range. [51] fits 150–300 K with chi0 and gets theta_c = 9.29 K and mu_eff = 10.41 (C-001); [17] gets 4.5 K and 10.9 (C-002). The spread, about 5 K and 0.7 muB, dwarfs the quoted 0.01.

**Literature.** Sources: C-001; C-002.

**Alternatives.** Sample-to-sample differences account for part of the spread.

**Standard practice.** Checklist P-2, P-6.

**Strongest reading.** theta_CW is positive and a few kelvin along c; C is about 15 emu K/mol Oe.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 1(c); C-001; C-002
- **Would settle it:** State the fit range and chi0 and give the variation across ranges.
- **Summary:** Values are consistent with the plot, but the fit range is unstated and the quoted errors cannot include the choice of range or a constant term.

### A-04: Agreement of CW parameters

**Claim (verbatim).** "These fitted parameters are in good agreement with previously reported values [17, 39, 40] for HoV6Sn6." (Sec. III.A, p. 5)

**Internal evidence.** [17]: theta_c = 4.5 K, mu_eff = 10.9 (C-002). [40]: mu_eff 10.29–10.33 and a low-temperature theta_c of −0.66 K in its text, 0.66 K in its table (C-003); its high-temperature theta was not located. [39] not opened. The agreement holds for the effective moment, not clearly for theta.

**Literature.** Sources: C-002; C-003.

**Alternatives.** Different fit ranges.

**Standard practice.** Checklist P-9.

**Strongest reading.** Effective moments are broadly similar.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-002; C-003
- **Would settle it:** A table of the compared values with fit ranges.
- **Summary:** Effective moments agree to within about 8 %, but Weiss temperatures differ: 4.5 K in [17] and −0.66 K (low-T fit) in [40].

### A-05: Effective moment near free ion

**Check.** sqrt(8C) = 11.11 muB, as stated. The excess over 10.61 (C 10 % above 14.07) points to mass, demagnetization or background errors of that order, far above the quoted 0.01; the statement 'close' holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Summary:** sqrt(8 × 15.427) = 11.11; 4.7 % above free ion, which is close but outside the quoted error.

### A-06: M(H) anisotropy

**Check.** Fig. 2 read at 300 dpi: 8.9 muB/Ho at 1 T, 9.4 ± 0.1 at 7 T, consistent with 'approximately 9.5'.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** Read from Fig. 2: 8.9 muB at 1 T, 9.4 ± 0.1 muB at 7 T; H||ab reaches 7.2 muB still rising.

### A-07: Saturation moments in abstract

**Claim (verbatim).** "Below Tc, the field-dependent magnetization reveals pronounced magnetic anisotropy, with saturation moments of ≈ 9.5 and 7 µB/Ho for fields applied along the out-of-plane and in-plane directions, respectively." (Abstract)

**Internal evidence.** Fig. 2 shows H||ab still rising at 7 T (7.2 muB). The text (p. 6), caption and Sec. IV all say it shows no clear saturation. The abstract calls it a saturation moment. The anisotropy itself is clear. The measurement was made at 2 K, only 0.4 K below Tc, so 9.4 muB is also a 2 K value.

**Literature.** Sources: no outside source needed.

**Alternatives.** Loose wording: likely, and it does not change the number at 7 T.

**Standard practice.** Checklist P-8, P-9.

**Strongest reading.** Out-of-plane about 9.4 muB at 7 T; in-plane 7.2 muB at 7 T, unsaturated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2; p. 6; p. 12
- **Would settle it:** Rewrite as 'moment at 7 T' or measure to higher field.
- **Summary:** The body, caption and conclusions say the in-plane magnetization does not saturate, so 7 muB is not a saturation moment.

### A-08: c-axis preference

**Claim (verbatim).** "The strong anisotropy, together with the larger saturation moment for H ∥ c, indicates that the Ho magnetic moments preferentially align along the c axis." (Sec. III.A, p. 6)

**Internal evidence.** Fig. 2 shows much faster polarization along c. Demagnetization in a thin c-normal plate would oppose this, so shape cannot produce it. [51] refines a collinear ferromagnet with moments along c (C-001).

**Literature.** Sources: C-001.

**Alternatives.** Shape anisotropy: works the other way.

**Standard practice.** Checklist P-5.

**Strongest reading.** Holds as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2; C-001
- **Summary:** Easy-axis behaviour in Fig. 2 and independent neutron refinement.

### A-09: Agreement with neutron work

**Check.** [51] (arXiv copy) says so (C-001). Its ordered moment, 6.4(2) muB at 1.8 K, is well below the 9.4 muB field-induced value here; the paper does not mention this, and it does not affect the direction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** [51] reports ferromagnetic order with moments along c.

### A-10: No hysteresis

**Check.** Fig. 2 shows no branch separation at its scale; the sweep sequence and the coercive-field bound are not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Summary:** Fig. 2 shows no visible loop opening at its resolution.

### A-11: Comparable literature M(H)

**Claim (verbatim).** "Similar anisotropic field-dependent magnetization and comparable saturation moments have been reported for HoV6Sn6 by other groups [17, 39, 40]" (Sec. III.A, p. 6)

**Internal evidence.** [17] reports c-axis easy magnetization for Ho (C-002). [40] reports 8.81 muB/Ho along c and 9.71 muB/Ho in the ab plane at 7 T and 0.4 K, calling the anisotropy weak (C-003), which does not match 9.4 and 7.2 muB here. [39] not opened.

**Literature.** Sources: C-002; C-003.

**Alternatives.** Crystal alignment or mass errors in either study.

**Standard practice.** Checklist P-9.

**Strongest reading.** [17] agrees on a c-axis easy direction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-003
- **Would settle it:** Compare the three data sets on one plot; note the disagreement with [40].
- **Summary:** [40] reports 8.81 muB along c and 9.71 muB in plane at 7 T, unlike this paper.

### A-12: Susceptibility at 5 mT and 0.1 T

**Claim (verbatim).** "The inset shows the low-temperature magnetic susceptibility measured under applied fields of 0.1 T and 5 mT, highlighting the magnetic transition." (Fig. 1 caption)

**Internal evidence.** Read from the inset: 12.7 against 17.1 emu/mol Oe at 2 K, 3.4 against 4.6 at 6 K, a constant ratio of 0.74. Above Tc, M(H) is linear or concave, so M/H at 5 mT must be at least that at 0.1 T, and equal to it in the linear regime. A constant factor suggests a field error (for example a remanent field of about −1.3 mT in the magnetometer, a hypothesis) or a rescaled or different-mass run. The transition temperature is unaffected.

**Literature.** Sources: no outside source needed.

**Alternatives.** Demagnetization: gives equal or larger M/H at low field. Different crystal or mass: would explain it and is not stated.

**Standard practice.** Checklist P-3, P-9.

**Strongest reading.** Both curves show a kink near 2.3 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b) inset
- **Would settle it:** State the crystals and masses, and remeasure 5 mT after a field reset with a Pd or paramagnetic standard.
- **Summary:** The 5 mT curve is 26 % below the 0.1 T curve at every temperature, which linear response does not allow.

## Group A summary

- Verdicts: 6 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
