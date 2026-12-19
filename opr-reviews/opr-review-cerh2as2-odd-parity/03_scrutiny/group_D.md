# Group D: Knight shift and spin state

Values read from the figures (this review's readings, +- about 0.003% for K and +- the plotted error bars for Delta K): Fig. 3B gives Delta K(As1) = -0.078 +- 0.027% (1.2 T), -0.072 +- 0.024% (4.5 T), -0.045 +- 0.031% (6 T), +0.012 +- 0.003% (8 T), +0.010 +- 0.012% (10 T). Fig. 2F (8 T) gives K(As1) = 2.020% at 0.05-0.1 K, 2.019% at 0.15-0.2 K, 2.027-2.030% at 0.25-0.3 K, 2.035-2.040% at 0.4-0.6 K, 2.044-2.049% at 0.7-0.8 K.

### D-01: Two-Gaussian fits with nu_Q and theta correction

**Claim (verbatim).** "the NMR spectra were fitted using a two-peak Gaussian model, and the Knight shift was extracted using peak frequency together with the NQR frequency νQ and the misalignment angle θ relative to the c axis." (p. 6)

**Internal evidence.** At 1.2 T and 8 T the two lines are well separated and the Gaussian fits (dotted curves, Fig. 2A, 2C) describe them. At 4.5 and 6 T in the SC state (Fig. 2B, Fig. S4) the spectra are broad and structured: As(2) is split into several peaks spanning ~0.6 MHz and overlaps the As(1) line; a two-peak model cannot describe the split As(2) line, and how As(1) was separated is not stated. Residuals, fit uncertainties and the nu_Q values used are not given (P-32, P-33). The normal-state K(As1) varies by ~0.17% between 1.2 and 8 T (1.86% vs 2.04% at 0.6 K), which the paper ascribes to "a slight deviation in the estimation of θ"; that offset cancels in Delta K only if theta is fixed within each field.

**Literature.** Standard practice in this group's earlier work (C-002).

**Alternatives.** Fit bias of the As(1) position from an overlapping split As(2) line at 4.5 and 6 T.

**Standard practice.** Fit model justified, residuals shown, fixed parameters stated (T-MODEL-FITTING 1, 4, 6).

**Strongest reading.** Adequate at 1.2 and 8 T; at 4.5 and 6 T the As(1) position in the SC state is extracted from a spectrum the stated model does not describe, which the larger error bars may partly reflect.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2B, S4; p. 6
- **Would settle it:** the SC-state fits at 4.5 and 6 T with all components and residuals shown.

### D-02: Weak normal-state decrease

**Check.** Figs. 2D-F show K(As1) decreasing on cooling from 1 K to T_SC at all three fields (about 0.1%/K at 1.2 T, 0.02-0.04%/K at 8 T). Ref. 24 (C-004) reports that K_c has a broad maximum at 3 K, so a decrease below it is consistent.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-03: Additional reduction below T_SC at 1.2 and 4.5 T

**Claim (verbatim).** "Below TSC, however, the Knight shift shows an additional reduction beyond the normal-state temperature dependence at 1.2 T and 4.5 T." (p. 8)

**Internal evidence.** Fig. 2D: K(As1) falls from 1.83% at T_SC to 1.71% at 0.06 K, a clear change of slope at T_SC. Recomputing Eq. 1 from Fig. 2D: K(0.06) - K(0.6) = 1.71 - 1.855 = -0.145%, normal-state slope from 0.6-1.0 K about 0.10%/K, correction +0.054%, Delta K about -0.09%, consistent with -0.078 +- 0.027% (Fig. 3B). At 4.5 T (Fig. 2E) K falls from ~1.91% to ~1.86-1.88% below T_SC; Delta K = -0.072 +- 0.024%. Both are about 3 sigma. Using K_orb(As1) = -0.24% (C-004), the spin part of K at 1.2 T is about 2.1%, so the reduction is about 4% of the spin shift.

**Literature.** Ref. 17 (C-002) also found a reduction in SC1 and SC2 up to 5 T, larger in magnitude (~-0.2% in SC1).

**Alternatives.** Diamagnetism: ~0.004% at 1.2 T (D-05), negligible. AFM internal field: addressed in E-01. Heating would reduce, not create, a drop. The onset at T_SC, not T0, at 1.2 T ties it to superconductivity.

**Standard practice.** Diamagnetic correction and heating test (T-NMR-MUSR 2; P-23): both done at these fields.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2D, 2E, 3B, S3

### D-04: No reduction below T_SC at 8.0 T

**Claim (verbatim).** "In sharp contrast, no reduction was observed below TSC at 8.0 T." (p. 8)

**Internal evidence.** Fig. 2F: K(As1) is flat at 2.019-2.020% from 0.2 K down to 0.05 K, i.e. below T_SC ~ 0.20 K. Above T_SC it falls on cooling (2.049% at 0.8 K, 2.035-2.040% at 0.4-0.6 K, 2.027-2.030% at 0.25-0.3 K). The raw difference K(0.06) - K(0.6) is about -0.015%. Eq. 1 adds the normal-state slope times 0.54 K: with the slope fitted over 0.25-0.8 K (~0.04%/K) Delta K is about +0.007%; over 0.4-0.8 K (~0.022%/K) about -0.003%. Fig. 3B plots +0.012 +- 0.003%. So the sign of Delta K at 8 T depends on the slope, and the plotted error bar does not include the slope uncertainty; but every reasonable choice gives |Delta K| below about 0.015%, against -0.078% at 1.2 T. Fig. 3B's positive value beyond its error bar is not discussed (Q-3). Measured in setup 2 (theta ~ 7.3 deg).

**Literature.** Ref. 35 (C-011) is the field's warning that an unchanged Knight shift can be a heating artefact.

**Alternatives.** (i) RF heating: at the chosen power the sample stays superconducting (A-07), with electron temperature bounded below ~0.13-0.15 K; partly addressed. (ii) The flattening of K below T_SC while the normal-state K was still decreasing could itself be a SC-state effect of either sign; the review cannot tell. Nothing else in view for the observation itself.

**Standard practice.** Heat-up test at this field: done (P-23). Robustness to the slope choice (P-10): not shown.

**Strongest reading.** At 8 T, the As(1) Knight shift shows no reduction below T_SC larger than about 0.015%, i.e. less than a fifth of the 1.2 T reduction.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2F, 3B, S3E-F

### D-05: Diamagnetic contribution negligible (~0.003% at 1.2 T)

**Check.** Recomputed from Eq. S1 with mu0 H_c2 = 14 T and mu0 H_c = 31 mT: xi = (Phi0/2 pi H_c2)^1/2 = 4.85 nm, kappa = H_c2/(sqrt 2 H_c) = 319, mu0 H_c1 = H_c ln kappa/(sqrt 2 kappa) = 0.40 mT, lambda_d = 44.6 nm at 1.2 T, giving K_dia = -(0.40 mT/1.2 T) x ln(0.38 x 44.6/(1.649 x 4.85))/ln 319 = -0.0043%. The paper's ~0.003% is the same order; either value is negligible against Delta K. The 31 mT input could not be located in the version of ref. 4 read (C-003).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-06: No anomaly at H*; consistent with ref. 17

**Claim (verbatim).** "The field dependence of ΔK shows no discernible anomaly across μ0H∗ ∼ 4 T, consistent with our results on the early-state sample (17)." (p. 9)

**Internal evidence.** Delta K is -0.078 +- 0.027% at 1.2 T and -0.072 +- 0.024% at 4.5 T: equal within errors. With no point between 1.2 and 4.5 T, a small step at H* cannot be excluded, but none is seen.

**Literature.** Ref. 17 (C-002) also reported no anomaly at H*. It reported a larger SC1 reduction (~-0.2%), which the paper does not mention.

**Alternatives.** None needed for the observation.

**Standard practice.** Adequate.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B; C-002

### D-07: |Delta K| progressively suppressed above H*

**Claim (verbatim).** "Above H∗, however, |ΔK| is progressively suppressed with increasing field" (p. 9)

**Internal evidence.** Above H* there are points at 4.5 T (-0.072 +- 0.024%), 6 T (-0.045 +- 0.031%), 8 T (+0.012 +- 0.003%) and 10 T (+0.010 +- 0.012%). The 4.5 and 6 T values agree within errors; the only significant change is between 6 and 8 T, which is also where the setup changes and where AFM and phase I end. One intermediate point cannot distinguish a gradual decrease from a step near H0 (P-16, P-20).

**Literature.** None bears on the shape.

**Alternatives.** A step at H0 (or at the setup change) would give the same four points.

**Standard practice.** A field dependence claim needs points spaced closely enough to resolve its form.

**Strongest reading.** |Delta K| is finite at 4.5 T and absent at 8 T; whether it falls gradually or abruptly between 4.5 and 8 T is not resolved.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B
- **Would settle it:** Delta K at 1 T steps from 4 to 9 T, including overlapping fields in both setups.

### D-08: No reduction at 8.0 and 10.0 T, well below H_c2

**Claim (verbatim).** "no Knight-shift reduction is observed at 8.0 T and 10.0 T, both well below Hc2." (p. 9)

**Internal evidence.** 8 T: as D-04. 10 T: +0.010 +- 0.012%, consistent with zero, but with an error bar a third the size of the 1.2 T reduction, no spectra or K(T) shown, and no heat-up test (A-07). At 10 T, T_SC is about 0.15-0.16 K (Fig. 1C), so 0.06 K is T/T_SC ~ 0.4. H_c2 is given as ~13 T (p. 8), 14 T (SM) and the chi_ac sweep in Fig. 3C jumps at ~12.2 T (Q-6); 10 T is 0.7-0.8 H_c2 on any of these.

**Literature.** None beyond C-011.

**Alternatives.** Heating at 10 T is untested; RF heating rises with field in Fig. S3.

**Standard practice.** Heat-up test at each field (P-31).

**Strongest reading.** At 8 T there is no reduction larger than ~0.015%; at 10 T the data are consistent with no reduction, without a heating check.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-07
- **Basis:** paper: Fig. 3B, Fig. S3
- **Would settle it:** a heat-up test and K(T) curve at 10 T.

### D-09: Differs fundamentally from the Volovik effect

**Claim (verbatim).** "This behavior differs fundamentally from the field-induced quasiparticle density-of-states enhancement (Volovik effect) expected for a spin-singlet superconductor, where |ΔK| decreases continuously to zero at Hc2 (27, 28)." (p. 9)

**Internal evidence.** Extrapolating the 1.2 T value to zero field and assuming a continuous decrease to zero at 13 T: with |Delta K| proportional to (1 - sqrt(H/H_c2)) the zero-field value is 0.115% and the 8 T value 0.025%; with a linear law, 0.088% and 0.034%. The measured 8 T value is between -0.005 and +0.012% depending on the slope choice (D-04). The difference, 0.02-0.04%, is larger than the 8 T error bar but comparable to the slope-choice spread (~0.015%) and to the 1.2 T error bar (0.027%), which sets the extrapolation. So the 8 T point disfavours a smooth Volovik decrease to 13 T at roughly the 1.5-3 sigma level, not decisively.

**Literature.** Refs 27, 28 (C-012, C-013) were not opened; unverified. Ref. 17 (C-002), from the same group, read the same field decrease as Volovik behaviour with an extrapolation to 14 T; the paper does not say it has revised that reading.

**Alternatives.** An even-parity state whose spin-susceptibility reduction is already small (strong Rashba SOC, C-001) and further suppressed by field could leave a residual below the resolution at 8 T.

**Standard practice.** A comparison with a model curve, with its uncertainty band, against the data (P-7, P-19).

**Strongest reading.** The 8 T point lies below a smooth Volovik extrapolation of the 1.2 T value to 13 T, at modest significance once the normal-state-slope uncertainty is included.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B, Fig. 2F; C-001; C-002
- **Would settle it:** Delta K at 8 T with the slope uncertainty propagated, plus points at 2-3 T to pin the low-field Volovik curve.

### D-10: H_P(0) ~ 3.9 T from Delta K at 1.2 T

**Claim (verbatim).** "At 1.2 T in the low-field SC (SC1) phase, ΔK ∼ -0.08% at the As(1) site yields μ0HP(0) ∼ 3.9 T, in agreement with μ0H∗ ∼ 4 T." (p. 9)

**Internal evidence.** Recomputed: delta chi = N_A mu_B Delta K / A_hf = (5585 emu G/mol)(8 x 10^-4)/(15.5 kG) = 2.88 x 10^-4 emu/(mol Oe); molar volume from a = 4.2801 A, c = 9.8616 A, Z = 2 (C-003) is 54.4 cm3/mol; volume susceptibility 5.3 x 10^-6 (cgs) = 6.66 x 10^-5 (SI); mu0 H_P = 0.031 T / sqrt(6.66 x 10^-5) = 3.80 T. At 4.5 T (-0.07%) the same gives 4.06 T. Both agree with the paper's 3.9 and 4.0 T. With the 1.2 T error bar (+-0.027%) the range is 3.3-4.8 T, so "agreement with 4 T" holds within a wide band; the uncertainty is not stated (P-4). Delta K at 1.2 T is a finite-field value and underestimates the zero-field reduction, so 3.8 T is an upper estimate.

**Literature.** A_hf = 1.55 T/mu_B is in ref. 24 (C-004). H_c = 31 mT was not found in the arXiv version of ref. 4 read (C-003). Ref. 17 (C-002, arXiv v1) gives 3.4 T from Delta K = -0.2%, which by the same formula would be 2.4 T; the present value is the internally consistent one.

**Alternatives.** Not applicable.

**Standard practice.** Uncertainty propagated into H_P (C-UNCERTAINTY 2): missing; optional for this order-of-magnitude argument.

**Strongest reading.** As written, with an unstated uncertainty of roughly +-0.7 T.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 9, SM Eq. S2; C-003; C-004

### D-11: SC1 is even-parity, spin-singlet-like and Pauli limited

**Claim (verbatim).** "This consistency indicates that the SC1 state behaves as an even-parity, spin-singlet-like state which is limited by Pauli-limiting effect." (p. 9)

**Internal evidence.** SC1 shows a spin-susceptibility reduction below T_SC (D-03) whose Pauli field matches H* (D-10). The reduction is small (about 4% of the spin shift), which the paper does not discuss.

**Literature.** Ref. 4 (C-003) identifies SC1 as the even-parity, Pauli-limited state from thermodynamics; ref. 2 (C-001) shows that in a bilayer with strong Rashba SOC an even-parity state's c-axis susceptibility is only partly reduced, consistent with a small reduction.

**Alternatives.** An odd-parity state with a c-axis pseudo-d-vector component would also reduce K for H || c, but would not be Pauli limited at H*; the H_P/H* agreement and the thermodynamic evidence favour even parity.

**Standard practice.** Knight-shift reduction plus consistency with the Pauli limit and with bulk thermodynamics: met (P-12, P-23).

**Strongest reading.** As written; the wording "spin-singlet-like" fits the small reduction.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B, p. 9; C-003; C-001

### D-12: SC2 at 4.5 T is not a conventional spin singlet

**Claim (verbatim).** "At 4.5 T in the high-field SC (SC2) phase, the Knight shift still decreases (ΔK ∼ -0.07%) and the corresponding Pauli-limiting field μ0HP(0) ∼ 4.0 T remains far below μ0Hc2 ∼ 13 T. This discrepancy indicates that the SC2 state cannot be described as a conventional spin-singlet state" (p. 9)

**Internal evidence.** H_P(0) recomputes to 4.06 T (D-10); superconductivity persists to ~12-13 T (Fig. 3C). A singlet state with that spin-susceptibility drop cannot exist at 4.5 T, let alone 13 T, without some protection from Pauli depairing. The argument is sound for "conventional".

**Literature.** Consistent with ref. 4 (C-003): SC2 is not Pauli limited.

**Alternatives.** An FFLO/PDW-type singlet state could exceed H_P; the paper's word "conventional" covers this.

**Standard practice.** Adequate.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B, 3C, p. 9; C-003

### D-13: Absence of a decrease is consistent with odd parity

**Claim (verbatim).** "The absence of a Knight-shift decrease at a field far below the upper critical field μ0Hc2 ∼ 13 T is consistent with the behavior expected for an odd-parity SC state (2)." (p. 8)

**Internal evidence.** D-04.

**Literature.** Ref. 2 (C-001): the odd-parity state's c-axis susceptibility is unchanged. The same source shows that an even-parity state's reduction also shrinks toward zero as Rashba SOC grows relative to interlayer hopping, so "consistent with odd parity" does not by itself exclude a strongly SOC-protected even-parity state; the contrast with the 1.2 T reduction does.

**Alternatives.** See D-14.

**Standard practice.** A consistency statement: adequate.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2F; C-001

### D-14: Compelling evidence for a field-induced transition to odd parity

**Claim (verbatim).** "These results provide compelling experimental evidence for a field-induced transition to an odd-parity SC state." (p. 8)

**Internal evidence.** The As(1) Knight shift is reduced below T_SC at 1.2, 4.5 and 6 T (-0.08, -0.07, -0.05%) and not at 8 and 10 T (|Delta K| below ~0.015% at 8 T). Superconductivity survives at 8 T during the NMR pulses (A-07). H_P from the low-field reduction is ~4 T, far below H_c2 (D-10, D-12). Against this: (a) every negative Delta K comes from setup 1 (theta ~ 1.6 deg, horizontal magnet) and every non-negative one from setup 2 (theta ~ 7.3 deg, vertical magnet), with no field measured in both, although setup 2 was used at ~5.8-6 T in the normal state (Fig. S2B) (P-6, Q-2); (b) the change happens between 6 and 8 T, not at H* (D-06, D-07); (c) the even/odd contrast is between a reduction of about 4% of the spin shift and none, so the 8 T measurement must exclude a residual of ~0.02-0.03% (D-09), comparable to the slope-choice spread; (d) one crystal (P-18); (e) the heating bound at 8 T is T_e below ~0.13-0.15 K, and 10 T is untested (A-07).

**Literature.** The odd-parity reading follows ref. 2 (C-001) and agrees with thermodynamic and angle-dependent evidence that SC2 is odd parity (refs 4, 5; C-003, C-009). Ref. 35 (C-011) shows why heating must be excluded; it is, at 8 T, to the bound above.

**Alternatives.** (i) Setup-dependent systematics (heating differences, sample mounting, frequency-dependent RF penetration at ~58 MHz vs ~9 MHz): partly addressed by the 8 T heat-up test, not by an overlap measurement. (ii) Even-parity state with field-suppressed residual (Volovik, strong SOC): disfavoured at modest significance (D-09). (iii) Heating: excluded at 8 T in the sense of A-07, untested at 10 T.

**Standard practice.** The decisive control is the same measurement under the same conditions on both sides of the change (P-6), and a second sample (P-18). Neither is present. These are needed for "compelling", not for "consistent with".

**Strongest reading.** Above ~7 T the superconducting state of this crystal shows no resolvable spin-susceptibility reduction for H || c, while below 7 T it does; together with the Pauli-limit argument this is strong evidence that the high-field state is not Pauli limited and is consistent with the predicted odd-parity state. That the change is a parity transition, rather than a setup-dependent or residual-resolution effect, is likely but not shown with the controls a decisive claim needs.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2D-F, 3B, S2, S3; SM p. S3; C-001; C-011
- **Would settle it:** Delta K measured at the same field (e.g. 6 or 8 T) in both setups, or a continuous series across 6-8 T in setup 2, with a heat-up test at each field.

## Group D summary

- Verdicts: 9 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-04, D-06, D-07, D-11, D-14
- Registry changes made in this phase: none
