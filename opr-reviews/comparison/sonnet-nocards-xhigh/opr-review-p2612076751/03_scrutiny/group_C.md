# Phase 3: Scrutiny, Group C: Angular magnetoresistance

### C-01: Measurement geometry of the angular scan

**Claim (verbatim).** "Fig. 3(a) shows the measurement geometry, where electric current is applied along the [010] direction while the magnetic field is rotated in the (010) plane. In this measurement configuration, magnetic field remains perpendicular to the direction of current." (Sec. III.C, p. 5; Fig. 3(a) and caption; Sec. S4)

**Internal evidence.** Four descriptions appear. Text (p. 5): I along [010], B rotated in the (010) plane, perpendicular to I. Fig. 3 caption (p. 6): I along [010], B in the (001) plane, which contains [010], so B passes through I. SM contents (p. 1): Fig. S4 has I along [100], B in the (100) plane. Fig. S5 (SM p. 6): I along [100], B in the (010) plane, which contains [100]. Eq. (2) uses theta, the text phi; the SM calls the crystal's upper face (100), the main text a (001) surface. It is not stated which scan produced Fig. 3 and Fig. S4, nor the alignment accuracy.

**Literature.** None. Symmetry argument (recalled, no source opened): for a cubic crystal with I along a cube axis and B rotating in the plane perpendicular to I, the fourfold improper rotation about I makes the resistivity 90-degree periodic, so only 4n-fold harmonics are allowed; a strong two-fold term (C-02) needs B with a component along I, another plane, or misalignment; the caption's plane would allow it.

**Alternatives.** Mislabelled planes; sample misalignment; current inhomogeneity on a small crystal. The paper offers no test.

**Standard practice.** Current, rotation plane, crystal axes and alignment accuracy stated once and consistently (P-27); harmonics checked against symmetry (P-28).

**Strongest reading.** A rotation measurement at 2 and 4 K exists; which geometry it is cannot be established from the paper.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III.C, p. 5; paper: Fig. 3 caption, p. 6; paper: SM p. 1 contents; Fig. S5, SM p. 6
- **Would settle it:** State current direction, rotation plane and alignment for each dataset; show one scan with B perpendicular to I and one containing I.

### C-02: Two-fold at low field, higher harmonics with field

**Check.** Fig. 3(b)-(g) and Fig. S4(a) show a dominant two-lobed pattern at 2 and 3 T that develops additional structure at higher field. The description matches the plots. (Which geometry is plotted is C-01; whether the two-fold term is allowed by symmetry for the stated geometry is discussed there.)

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-03: Quality of the C0 + C2 + C4 fit

**Claim (verbatim).** "The solid lines in Figs. S4(a) and (b) [35] show that this expression reproduces the experimental data reasonably well over the entire field range." (Sec. III.C, p. 5; Eq. (2); Fig. S4(a),(b))

**Internal evidence.** Fig. S4(a) shows the fits (solid lines) following the data at 2 to 5 T but visibly missing additional structure at 7 and 9 T at 2 K. No residuals, parameter table, uncertainties or phases phi_2 and phi_4 are given, C_2 and C_4 are plotted in mOhm cm although Eq. (2) is written for the relative change, and the fit has only six fields.

**Literature.** None needed.

**Alternatives.** An extra harmonic (e.g. sixth or eighth order) would capture the 7-9 T structure; an overparametrised fit with free phases could absorb a sign flip as a phase shift.

**Standard practice.** Fit parameters should come with uncertainties, residuals and the phases used (P-3, P-22, P-29).

**Strongest reading.** The fit describes the main two- and four-fold structure; at high field at 2 K it is not fully adequate.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4(a),(b); paper: Eq. (2)
- **Would settle it:** Parameter table with uncertainties, phases and residuals; test of a sixth-order term.

### C-04: Both components change sign near 4 T at 2 K (abstract)

**Claim (verbatim).** "Angular magnetoresistance measurements revealed occurrence of two-fold and four-fold symmetry components, both of which change sign near magnetic field of 4 T at 2 K" (Abstract; Sec. III.C, p. 5; Fig. S4(c))

**Internal evidence.** Judged through its two parts. The four-fold amplitude C_4 changes sign between 3 and 5 T in Fig. S4(c) (C-05, Supported). The two-fold amplitude C_2 does not: its plotted values stay between about -0.085 and -0.145 mOhm cm at all six fields at 2 K (C-06, Contradicted). The discussion on p. 9 mentions only the four-fold reversal. The abstract sentence therefore overstates the result.

**Literature.** None needed.

**Alternatives.** A change of sign of an amplitude can be a phase change by pi absorbed in phi_2 or phi_4, so "sign change" depends on the phase convention (P-29); the paper does not give the phases.

**Standard practice.** See C-05 and C-06.

**Strongest reading.** Both a two-fold and a four-fold component are present at 2 K and the four-fold one changes sign near 4 T; the two-fold one does not.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S4(c); paper: Sec. IV, p. 9
- **Would settle it:** Table of C_2, C_4, phi_2, phi_4 with uncertainties at finer field steps.

### C-05: Four-fold amplitude changes sign

**Check.** In Fig. S4(c), C_4 is about -0.07 at 2-3 T, near zero at 4 T and about +0.235 at 9 T at 2 K, so it passes through zero between 3 and 5 T. The location rests on six field values and an unstated phase convention (P-29, P-30); it is accurate to about plus or minus 1 T.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-06: Two-fold amplitude changes sign

**Claim (verbatim).** "both component changes sign around 4 T, indicating a change in the phase of the different symmetry contributions" (Sec. III.C, p. 5; Fig. S4(c))

**Internal evidence.** Fig. S4(c) (right axis) shows C_2 at 2 K between about -0.085 and -0.145 mOhm cm at 2, 3, 4, 5, 7 and 9 T; it never crosses zero. Fig. 3(n) shows the pattern change at about 4 T but not a sign change of C_2. A genuine two-fold sign change would need C_2 to cross zero. The abstract and p. 5 text both say "both".

**Literature.** None needed.

**Alternatives.** If the claim means a phase change in the two-fold pattern, phi_2 is not reported, so it cannot be checked.

**Standard practice.** Fit amplitudes and phases should be shown with uncertainties (P-29).

**Strongest reading.** C_2 keeps its sign; only C_4 changes sign near 4 T.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S4(c)
- **Would settle it:** Report phi_2 and C_2 with uncertainties, or correct the statement to the four-fold component only.

### C-07: Behaviour at 4 K

**Check.** Fig. S4(d) shows C_4 at 4 K positive at all fields; Fig. 3(h)-(m),(o) show a crossover from two-fold to four-fold dominance near 4 T (C_4 overtakes |C_2| near 4.3 T). The 4 K measurement is above T_N = 2.2 K, so the same angular crossover occurs without antiferromagnetic order; this is reported but its consequence for the interpretation is not drawn (see C-08, F-01).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-08: The 4 T scale in MR and AMR is the same and connected

**Claim (verbatim).** "Remarkably, this field coincides with the field above which the magnetoresistance starts to follow and upward trend from its maximum magnitude. The recurrence of the same characteristic field scale in both the magnetoresistance and angular magnetoresistance measurements points to an intimate connection between the anisotropic transport properties and the field-dependent evolution of the electronic state." (Sec. III.C, p. 5; Fig. 2(b), Fig. 3(n), Fig. S4(c))

**Internal evidence.** At 2 K the TMR minimum is at about 4-5 T (Fig. 2(b)) and C_4 crosses zero between 3 and 5 T (Fig. S4(c)); within the field spacing (2, 3, 4, 5, 7, 9 T) the two coincide. At 4 K the AMR crossover is also near 4 T (Fig. 3(o)) with no MR upturn (Fig. 2(b)). MR and AMR are both rho_xx(B, theta) of one sample, not independent probes. The 2 K anisotropy also tracks the longitudinal-minus-transverse difference: LMR minus TMR is about +10 points at 4 T and +30 points at 9 T, of one sign over 4-9 T, as C_2 is.

**Literature.** None.

**Alternatives.** A non-Fermi-surface origin: the LMR-TMR difference (field-dependent scattering for B along and across I) controls C_2, and fourth-order orbital terms control C_4. A magnetic transition near 4 T (DyPtBi has one at 3.7 T [C-014]) is another ordinary cause.

**Standard practice.** A test would compare the AMR amplitudes with measured TMR and LMR at the same fields and show the angular maps at several temperatures through T_N and a non-magnetic analogue (P-6).

**Strongest reading.** Both anomalies occur near 4 T at 2 K within the coarse field grid; a connection through a Fermi-surface change is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b); paper: Fig. S4(c); paper: Fig. 3(o); C-014
- **Would settle it:** Angle-dependent MR on a finer field grid at 1.8, 2.5, 4, 6 K, with TMR and LMR at identical fields.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-05, C-08
- Registry changes made in this phase: none
