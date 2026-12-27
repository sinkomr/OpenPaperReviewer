# Phase 3: Group D, angular magnetoresistance

Figures re-read for this group: Fig. 3 (polar plots and maps), Fig. S4(a)-(d), Fig. S5, Sec. S4. The symmetry argument and the readings of Fig. S4(c) are written out in `07_verification.md`, section 2.

Registry change made in this phase: the first version of D-03 ("two-fold and four-fold symmetry components, both of which change sign near magnetic field of 4 T at 2 K") joined two separable statements, one of which holds and one of which does not. It is split into D-03 (four-fold component, verbatim from Sec. IV) and D-07 (two-fold component, verbatim from Sec. III.C); `02_claims_registry.md` carries the same change.

### D-01: measurement geometry

**Claim (verbatim).** "electric current is applied along the [010] direction while the magnetic field is rotated in the (010) plane. In this measurement configuration, magnetic field remains perpendicular to the direction of current." (Sec. III.C, p. 5; Fig. 3(a))

**Internal evidence.** Four descriptions disagree. The text: I along [010], B in the (010) plane, so B stays perpendicular to I. The Fig. 3 caption: I along [010], B in the "(001) plane", which contains [010], so B would pass through I. The supplement list for Fig. S4: I along [100], B in the "(100) plane" (perpendicular to I). Fig. S5: I along [100], B in the "(010) plane", which contains [100], so B would pass through I (its drawing measures theta from the current axis). The magnitudes in Fig. S4(a) (at 9 T and 2 K the resistivity never exceeds about 4.65 mOhm cm) sit well below the longitudinal value of Fig. 2(c) (about 5.7 mOhm cm), which fits B perpendicular to I at all angles; that is my inference, since the two data sets use different current directions. No alignment accuracy is given.

**Literature.** None needed for a statement of geometry.

**Alternatives.** The differences may be labelling slips or may reflect different configurations for different figures. The paper does not say which.

**Standard practice.** An angular scan is reported with the current direction, rotation axis and plane stated once and consistently, with a schematic that agrees, and with the alignment accuracy (P-15, P-17, P-26). The symmetry reading of D-02 to D-07 needs this.

**Strongest reading.** The text's description is one of four inconsistent ones; the data are compatible with B perpendicular to I, but the paper does not establish the geometry.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Would settle it:** One consistent statement of the current direction, rotation axis and plane for Figs. 3, S4 and S5, with the Laue-based alignment accuracy.

### D-02: two-fold and four-fold components

**Claim (verbatim).** "Angular magnetoresistance measurements revealed occurrence of two-fold and four-fold symmetry components" (Abstract; Sec. III.C, pp. 5-6; Fig. 3)

**Internal evidence.** Figs. 3 and S4(a),(b): rho(theta) at 2 and 4 K has structure with both 180 degree and 90 degree periods; the Eq. (2) fits give C_2 between about -0.09 and -0.14 and C_4 between -0.07 and +0.24 mOhm cm at 2 K (Fig. S4(c)), both non-zero except C_4 near 4 T. The fits are poor at some fields (2 K, 5 and 9 T: the plateau at 0 and 180 degrees and the notch at 90 degrees are missed, with residuals of about 0.05 to 0.2 mOhm cm, comparable to the fitted amplitudes). The phases phi_2 and phi_4 are not reported; Eq. (2) defines C_2 and C_4 as relative changes (Delta rho / rho_0) while Fig. S4(c), (d) label them in mOhm cm (P-15); and there are no repeat scans, second crystal or contact details.

For the stated geometry (B perpendicular to I along a cube axis) a cubic Td crystal permits only 4n harmonics (my derivation, `07_verification.md` section 2), yet rho(90 degrees) exceeds rho(0 degrees) by 0.17 to 0.43 mOhm cm at every field in Fig. S4(a). The two-fold term is therefore not allowed by crystal symmetry for the stated geometry, and the paper does not discuss it.

**Literature.** Symmetry expansions of the resistivity tensor of cubic crystals exist [C-019, abstract level; written for ferromagnets and magnetization direction; the application to field direction here is mine].

**Alternatives.** A current direction off the cube axis, current inhomogeneity, strain, or a tilt of the rotation plane (a component of B along I) would each allow a two-fold term. A tilt alone would need a large angle (at 2 K the longitudinal and transverse MR differ by 16 to 31 percentage points at 4 to 9 T, against a modulation of 6 to 10 percentage points in the scans) and could not account for the 2 T scan, where the two are equal (my digitization of Figs. 2(b), (c) and S4(a); `07_verification.md` section 2); the other causes are not excluded. The paper excludes none of them (no alignment accuracy, offset check or second crystal). Polarization of the Dy moments does not lift the restriction, since the magnetization follows the applied field through the same crystal symmetry, and the two-fold term is also present at 4 K, above T_N.

**Standard practice.** Report the fitted phases and residuals, repeat on a second aligned crystal, and compare with the symmetry-allowed harmonics (P-17, P-18, P-26).

**Strongest reading.** rho(theta) at 2 and 4 K contains 180 degree and 90 degree periodic components of comparable size; that they reflect the electronic state rather than the measurement geometry is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S4(a), Fig. S4(c); C-019
- **Would settle it:** A repeat on a second Laue-aligned crystal with the offset angle and fitted phases reported.

### D-03: four-fold component changes sign near 4 T at 2 K

**Claim (verbatim).** "the sign reversal of the four-fold contribution around 4 T" (Sec. IV, p. 9; also Abstract and Sec. III.C, four-fold part)

**Internal evidence.** Fig. S4(c): C_4 at 2 K is about -0.07 (2 T), -0.07 (3 T), about 0 (4 T), +0.05 (5 T), +0.15 (7 T) and +0.24 mOhm cm (9 T), crossing zero near 4 T. The raw scans agree in pattern: at 2 and 3 T the curves are double-humped with maxima near 50 and 130 degrees (Fig. S4(a), Fig. 3(b), (c)), and from 5 T they are single-peaked at 90 degrees with side lobes at 0 and 180 degrees. Only six fields are sampled; the symbols for C_2 and for the 4 K values sit up to 0.4 T away from the stated fields. The sign of C_4 has meaning only for a fixed phase convention, which is not stated, but the change of pattern is seen directly in the data. At 2 K and fields of about 2 T and above the sample is outside the antiferromagnetic state (A-06), so the reversal occurs in the field-polarized regime.

**Literature.** None cited.

**Alternatives.** A smooth change of the amplitude ratio of two harmonics with field would also pass through zero; the geometry and misalignment questions of D-01 and D-02 apply to the origin, not to the observation itself.

**Standard practice.** More fields around 4 T and the fitted phases would pin the crossing field (P-17, P-20); optional for the statement.

**Strongest reading.** The claim as written for the four-fold component: C_4 changes sign between 3 and 5 T at 2 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-04: Eq. (2) reproduces the data "reasonably well"

**Claim (verbatim).** "The solid lines in Figs. S4(a) and (b) [35] show that this expression reproduces the experimental data reasonably well over the entire field range." (Sec. III.C, p. 5)

**Internal evidence.** Fig. S4(a),(b): at 2 K the fits follow the data at 2 and 4 T and at 4 K at 2 and 3 T, but at 2 K and 5, 7 and 9 T they miss the plateau at 0 and 180 degrees, the shoulders and the notch at 90 degrees (peak values differ by up to 0.2 mOhm cm at 9 T); at 4 K the shoulders near 180 degrees are only roughly followed. No residuals, fit statistic or uncertainty on C_2, C_4 is given. The data contain features beyond two harmonics.

**Literature.** None.

**Alternatives.** More harmonics (6- and 8-fold) or a field-component model would fit better; the paper does not test them.

**Standard practice.** Show residuals and test the number of harmonics (P-3, P-10, P-21).

**Strongest reading.** Eq. (2) describes the main shape at most fields and misses detail at 5 to 9 T at 2 K.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** Fit residuals and a fit with additional harmonics at 2 K.

### D-05: recurrence of the same field scale in MR and AMR

**Claim (verbatim).** "The recurrence of the same characteristic field scale in both the magnetoresistance and angular magnetoresistance measurements points to an intimate connection between the anisotropic transport properties and the field-dependent evolution of the electronic state." (Sec. III.C, p. 5; Sec. V: "two independent transport measurements")

**Internal evidence.** At 2 K the transverse MR has its minimum near 4.5 T (Fig. 2(b)), the longitudinal MR near 2.5 T (Fig. 2(c)), C_4 crosses zero near 4 T (Fig. S4(c)) and the heat capacity shows the antiferromagnetic anomaly gone by 3 to 5 T (Fig. 1(d)): a scale of 4 T within about 1.5 T. The angular scans are magnetoresistance at fixed angles: rho(0 degrees) and rho(90 degrees) in Fig. S4(a) have their minima at 4 T (3.69 and 3.95 mOhm cm), which is the transverse-MR minimum seen again. The two are not independent measurements, although the sign change of C_4 does add a change of angular pattern at the same field; the 4 K data show no sign change of C_4.

**Literature.** None.

**Alternatives.** Both features follow from the polarization of the Dy moments (the field at which the magnetic scattering saturates and the orbital term takes over), a common cause that needs no change of the electronic structure.

**Standard practice.** A link to the electronic state needs a probe independent of resistance (P-7, P-12, P-18).

**Strongest reading.** The 2 K transverse MR minimum and the C_4 sign change both occur near 4 T in the same data set, consistent with a common field scale; an electronic-structure origin is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b), (c), Fig. S4(a), (c)
- **Would settle it:** A probe independent of resistance across 3 to 5 T, such as Hall or quantum oscillations.

### D-06: 4 K angular dependence

**Check.** At 4 K the polar plots Fig. 3(h)-(m) and the maps of Fig. 3(o) show lobes at 90 and 270 degrees at 2 to 4 T with only a weak waist at 0 and 180 degrees, and clear side lobes at 5 T and above; in Fig. S4(d) C_4 rises from about 0.06 to 0.31 mOhm cm and passes the size of C_2 (about -0.17) near 4 to 5 T. That matches "two-fold symmetry up to B = 4 T, beyond which higher-order symmetry becomes dominant" (P-6, P-17, P-18). The 4 K scans are above T_N, so this behaviour does not need antiferromagnetic order.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-07: two-fold component changes sign near 4 T at 2 K

**Claim (verbatim).** "both component changes sign around 4 T" (Sec. III.C, p. 5; Abstract: "both of which change sign near magnetic field of 4 T at 2 K"; two-fold part)

**Internal evidence.** In Fig. S4(c) the two-fold amplitude C_2 (right axis, range -0.15 to -0.08) is about -0.085, -0.127, -0.124, -0.139, -0.144 and -0.142 mOhm cm at six fields from 2 to about 9 T: negative at every field, never crossing zero; only the left-axis C_4 does. The dashed zero line belongs to the left axis; on the right axis it falls at about -0.131, and the C_2 symbols cross it between 3.9 and 4.8 T, so the panel can be misread as a two-fold sign change. The raw scans agree whatever the phase convention: rho(90 degrees) exceeds rho(0 degrees) at every field in Fig. S4(a) (the difference equals -2 C_2 cos(phi_2) in Eq. (2), independent of C_4; `07_verification.md` section 2), and the red maximum at 90 and 270 degrees in Fig. 3(n) persists from 4 to 9 T. Section IV mentions only "the sign reversal of the four-fold contribution".

**Literature.** None.

**Alternatives.** The paper says the change indicates "a change in the phase" of the components. A phase jump of the two-fold term would reverse the sign of rho(90 degrees) minus rho(0 degrees); it does not, and phi_2 is not reported.

**Standard practice.** The text and the figure of an observation stated in the abstract should agree (P-15, P-17).

**Strongest reading.** Only the four-fold component changes sign near 4 T (D-03); the two-fold component stays negative. The abstract's sentence therefore stands in a narrower form, carried by D-03, which is the headline record; this half is graded Major, not Critical, for that reason.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S4(c), Fig. S4(a)
- **Would settle it:** The fitted C_2(B) and phi_2(B) values in a table.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03 and D-05 (G-01), D-02 (F-04)
- Registry changes made in this phase: D-03 split into D-03 and D-07 (see the top of this file)
