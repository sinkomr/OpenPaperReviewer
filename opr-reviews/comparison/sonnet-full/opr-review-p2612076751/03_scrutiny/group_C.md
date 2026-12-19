# Phase 3: Group C, Angular magnetoresistance

### C-01: Two-fold and four-fold components

**Check.** Fig. 3(b)-(m) and Fig. S4(a),(b) show a two-fold rho(theta) at low field and additional narrow features (four-fold or higher) at higher field, at 2 K and 4 K. Fit amplitudes C2 and C4 are listed in Fig. S4(c),(d). The visible features at 7 and 9 T are not all four-fold (C-03), but a four-fold component is present.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: Evolution with field

**Check.** Fig. 3(b),(c) (2-3 T) show a two-lobed rho(theta); features at 5-9 T develop satellites. Matches the text. This is a statement about shape, not yet about the cause.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-03: Quality of the harmonic fit

**Claim (verbatim).** "The solid lines in Figs. S4(a) and (b) [35] show that this expression reproduces the experimental data reasonably well over the entire field range." (Sec. III.C, p. 5; SM Fig. S4(a),(b))

**Internal evidence.** In Fig. S4(a) (2 K), the 2-5 T curves are reproduced; at 7 T and 9 T the data show narrow extra peaks, with a minimum at about 0 and 180 degrees and satellite maxima, which the two-harmonic fit (smooth black line) does not capture; the fitted maxima are lower than the data by up to about 0.2 mOhm cm. In Fig. S4(b) (4 K) the 5-9 T fits are close to the main lobes but miss shoulders. No residuals or goodness of fit are given.

**Literature.** None needed.

**Alternatives.** More harmonics (6- and 8-fold) are evidently present at high field, so C2 and C4 obtained from a two-harmonic fit are partly aliased.

**Standard practice.** Residuals and a test of additional harmonics are standard for a harmonic analysis (P-59, P-67); neither is shown.

**Strongest reading.** The two-harmonic fit describes the data adequately up to about 5 T at 2 K and approximately at 4 K; at 7-9 T (2 K) it fails to reproduce clear features.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM Fig. S4(a), 7 T and 9 T curves at 2 K
- **Would settle it:** Fit residuals and a refit including 6- and 8-fold terms, with C2 and C4 reported for each choice.

### C-04: Two-fold sign change

**Claim (verbatim).** "two-fold and four-fold symmetry components, both of which change sign near magnetic field of 4 T at 2 K" (Abstract; Sec. III.C, p. 5; SM Fig. S4(c) [two-fold part])

**Internal evidence.** Fig. S4(c) shows C2 (right axis, blue) at 2 K as -0.09, -0.13, -0.12, -0.14, -0.145, -0.14 m Ohm cm for fields from 2 to about 8.5 T: negative at every field, never crossing zero. Only C4 (left axis, red) crosses zero, from about -0.07 at 2-3 T to +0.24 at 9 T, near 4 T. The sentence in Sec. III.C ('both component changes sign around 4 T') and the abstract ('both of which change sign') therefore do not describe the plotted C2. This claim is judged for the two-fold part; the four-fold part is C-05.

**Literature.** None needed.

**Alternatives.** The sign of C2 could be defined by a phase phi2 that the fit left free; the paper gives no phi2 values. A shift of phi2 by pi at 4 T would reverse the sign without any change in the data, but then the plotted C2 would not be continuous at the fields shown.

**Standard practice.** P-66: report phases or fix them by symmetry; the plotted sign changes need both amplitude and phase.

**Strongest reading.** The fitted two-fold amplitude stays negative and changes magnitude by about 50 % between 2 and 7 T; only the four-fold amplitude changes sign.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-03
- **Basis:** paper: SM Fig. S4(c) (C2 axis, all values negative)
- **Would settle it:** Report phi2(B) and phi4(B) alongside C2(B) and C4(B), or plot the signed amplitudes with a symmetry-fixed phase.

### C-05: Four-fold sign change

**Claim (verbatim).** "both component changes sign around 4 T, indicating a change in the phase of the different symmetry contributions" (Sec. III.C, p. 5; SM Fig. S4(c) [four-fold part])

**Internal evidence.** C4 at 2 K (Fig. S4c) is about -0.07 (2 T), -0.075 (3 T), -0.005 (4 T), +0.05 (5 T), +0.15 (7 T), +0.24 (about 9 T): a zero crossing near 4 T, with only six field values and no uncertainties. The fit phase phi4 is free and not reported, so 'sign change' and 'phase change' cannot be told apart (P-66). The fit fails to reproduce the high-field data (C-03), so the later values (7-9 T) are model dependent. At 4 K (Fig. S4d), above TN, C4 is positive at all fields from 2.4 T (0.06) to 8.6 T (0.31) with no sign change, so the sign change at 2 K occurs only below TN and below 4 T, consistent with an AFM-related change; but the large positive C4 at 4 T and above at both temperatures looks like the same high-field state.

**Literature.** None needed.

**Alternatives.** Aliasing of higher harmonics into C4 (C-03); a change of the isotropic and anisotropic MR (the MR itself changes sign near the same field, so C0, C2, C4 all change with it); sample misalignment.

**Standard practice.** P-66 to P-68: phase convention, harmonic completeness, and reproducibility on a second plane or crystal.

**Strongest reading.** In the two-harmonic fit with free phase, the four-fold amplitude at 2 K goes from negative below 3 T to positive above 4 T.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: SM Fig. S4(c),(d)
- **Would settle it:** C4 and its phase with uncertainties at finer field steps, with 6- and 8-fold terms included, on a second crystal or rotation plane.

### C-06: Coincidence of 4 T scales

**Check.** C4 crosses zero between 3 and 4 T (interpolation gives about 4 T); the 2 K TMR minimum is at about 3.5-4 T and the LMR minimum at about 3.3 T (Fig. 2). Within the field resolution (steps of 1 T) these agree. The coincidence is real within resolution; its meaning is the subject of C-07 and C-08.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-07: Connection of MR and AMR scales

**Claim (verbatim).** "The recurrence of the same characteristic field scale in both the magnetoresistance and angular magnetoresistance measurements points to an intimate connection between the anisotropic transport properties and the field-dependent evolution of the electronic state." (Sec. III.C, p. 5)

**Internal evidence.** The MR (Fig. 2) and the AMR (Fig. 3, S4) come from the same crystal and the same rho(B, theta) surface: C0, C2, C4 are components of rho(B, theta), so the field at which the isotropic MR slope changes is bound to change the harmonic composition. They are not two independent measurements (the Discussion calls them 'independent'). 'The field-dependent evolution of the electronic state' is not defined. At 4 K, above TN, C4 grows through the same 3-5 T range (Fig. S4d) and the polar plots cross over from two-fold to four-fold near 4 T (Fig. 3 text), which shows the field scale does not require AFM order.

**Literature.** None cited.

**Alternatives.** Orbital MR with anisotropic Fermi surface, which also gives four-fold terms growing as (mu*B)^2 near mu*B of about 2 (4 T for mu of about 5000 cm2/Vs); spin-flop or domain effects in the AFM state.

**Standard practice.** An electronic-structure claim would be supported by quantities that probe the electronic structure (quantum oscillations, spectroscopy, Hall under field).

**Strongest reading.** A characteristic field of about 4 T is seen in rho(B) and in C4(B) at 2 K, and a similar crossover in AMR at 4 K.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S4(d); Fig. 3 text on 4 K crossover; Sec. V ('two independent transport measurements')
- **Would settle it:** A field-dependent probe of the Fermi surface (quantum oscillations or Hall with rho_xx jointly) across 3-5 T, at 2 K and at 4 K.

### C-08: Field-induced electronic-structure change

**Claim (verbatim).** "suggesting a field-induced modification of the electronic structure near the crossover from the antiferromagnetic to the spin-polarized regime" (Abstract; Secs. III.C, IV, V)

**Internal evidence.** Evidence for something at about 4 T: MR upturn at 2 K only (B-05), C4 zero crossing at 2 K (C-05), a similar AMR crossover at 4 K. Against identifying it as an AFM to spin-polarized crossover: heat capacity shows AFM suppressed by about 3 to 5 T (A-11); M(7 T) is about 6 of 10 muB, not saturated (A-10); the 4 K crossover occurs above TN. The calculations (Sec. IV) compute non-magnetic and ferromagnetic states only, without any field dependence, antiferromagnetic state or Fermi surface; the paper says 'a detailed description of the Fermi surface evolution under magnetic field is beyond the scope'. The Hall bands used as extra support are inconsistent with transport (B-13).

**Literature.** [43] and [44] only suggest Fermi-surface changes for their own materials and do not demonstrate them [C-007, C-008]. [33] was not opened.

**Alternatives.** Orbital MR competing with spin-disorder MR (B-09); AFM domain or spin-flop reorientation; current-jetting artefacts in LMR; aliasing in the AMR fit (C-03).

**Standard practice.** P-55: a calculation that could disagree with the interpretation (field-dependent bands or Fermi surface with the AFM state) is absent; P-13: no second independent probe.

**Strongest reading.** Transport at 2 K has a characteristic field scale of about 4 T in the isotropic MR and the four-fold AMR component. That this reflects a field-induced electronic-structure change at an AFM to spin-polarized crossover is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-09, C-05
- **Basis:** paper: Fig. 1(d) inset vs Fig. S4; Fig. S4(d) at 4 K; Sec. IV last paragraph of Fig. 7 discussion; C-007; C-008
- **Would settle it:** Quantum oscillations or Hall effect jointly with rho_xx under field at 2 K across 3-5 T, with a calculation of the AFM state in field.

### C-09: Four-fold term at 4 K

**Check.** Fig. S4(d): C4 (red stars) rises from about 0.06 (2.4 T) to about 0.31 (8.6 T), all positive. Same caveats on the fit as in C-03.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-10: Two-fold to higher-order at 4 K

**Check.** In Fig. S4(d) the magnitude of C4 exceeds that of C2 from about 4 to 5 T (0.16 vs 0.17 at about 4 T, 0.23 vs 0.15 at 5 T). The statement matches to within the field resolution. The point is relevant because it occurs above TN (C-07).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-11: Rotation geometry

**Check.** The text says I along [010] with B in the (010) plane (perpendicular, as stated). The Fig. 3 caption says B rotates in the (001) plane, which contains [010] and so would not stay perpendicular to I. SM Fig. S4 says I along [100] with B in the (100) plane and Fig. S5 says I along [100], B in (010). The drawing in Fig. 3(a) agrees with the text. The labelling is inconsistent but the schematic supports perpendicular rotation.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 caption vs Sec. III.C text vs SM Fig. S4 caption

## Group C summary

- Verdicts: 5 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-08
- Registry changes made in this phase: C-04 and C-05 were split from one sentence (two-fold and four-fold parts) during registry writing; no later change
