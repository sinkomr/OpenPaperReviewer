# Group D: Angular magnetoresistance and the 4 T field scale

### D-01: Measurement geometry

**Check.** The main-text statement is geometrically consistent: B in the plane normal to I is perpendicular to I at every angle, and Fig. 3(a) draws it so. The Fig. 3 caption instead says B rotates in the (001) plane, which for I along [010] would contain the current direction, contradicting the perpendicularity. The supplement labels the same data as "I || [100], B rotates in (100) plane" (S4, equivalent only by cubic symmetry, unstated) and shows a second geometry in Fig. S5 whose caption (010 plane) conflicts with its drawing and whose panels are cited as (c), (d) while labelled (b), (c). Fig. S5 is not discussed in the text. The geometry is thus recoverable but not recorded consistently.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3 caption, Sec. III.C, Fig. S4, Fig. S5

### D-02: Two-fold to four-fold evolution

**Check.** The polar plots in Fig. 3(b)-(m) and the Cartesian plots in Fig. S4(a), (b) show a two-lobed shape at 2 T and an increasing four-lobed content at higher field. At 4 K already the 2 T and 3 T curves in S4(b) show a second harmonic bump, so "two-fold up to 4 T" is approximate. Fig. S4(d) shows |C4| exceeding |C2| from about 3.5 T at 4 K, consistent with the text. Read by eye, the statement is a fair description.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. S4(a), (b), (d)

### D-03: Two-fold and four-fold components

**Claim (verbatim).** "Angular magnetoresistance measurements revealed occurrence of two-fold and four-fold symmetry components" (Abstract; Sec. III.C; Fig. 3; Fig. S4)

**Internal evidence.** Both harmonics are present in Fig. S4(a), (b) and in the fitted amplitudes C2 and C4 (Fig. S4c, d), so the observation stands. Its meaning is not examined. The crystal is cubic (F-43m) and I lies along a 4-fold axis with B rotating in the plane normal to it. In that geometry the symmetric second-order term in B (B_x^2 and B_z^2 enter with equal weight) gives no cos(2 theta) term, so a two-fold component that dominates at low field needs a source that breaks the 4-fold symmetry about I: a field-direction-dependent magnetic anisotropy of the antiferromagnet, a slight misorientation, the sample or contact geometry, or Hall pickup (B-01 does not say it is removed from the angular scans). The paper does not say which; it reads the combination as intrinsic electronic anisotropy (D-07, F-07). The phases phi2 and phi4 of Eq. 2 are not reported, so the orientation of the lobes relative to the crystal axes cannot be checked.

**Literature.** [17] (C-001, full text) observes the four-fold symmetry of the lattice in the angular dependence of the Shubnikov-de Haas frequencies of GdPtBi, with I along [100]. It does not bear on the origin of a two-fold term in the present geometry.

**Alternatives.** Misalignment or sample-shape anisotropy; contact pickup; magnetic anisotropy of the Dy moments; current jetting.

**Standard practice.** Repeat on a second crystal and a second contact set, give phi2 and phi4, and state the rotation-axis alignment accuracy (P-6, P-24).

**Strongest reading.** Both a cos(2 theta) and a cos(4 theta) component are present in rho(theta) at 2 and 4 K; their intrinsic origin is not shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S4(a)-(d); C-001

### D-04: Sign change near 4 T

**Claim (verbatim).** "both of which change sign near magnetic field of 4 T at 2 K" (Abstract; Sec. III.C, p. 5; Fig. S4(c))

**Internal evidence.** Fig. S4(c) plots C4 (left axis, red stars) and C2 (right axis, blue circles) against field at 2 K. C4 runs from about -0.07 mOhm cm at 2-3 T through zero near 4 T to +0.24 at 9 T, so C4 changes sign near 3.8 T. C2 runs from about -0.09 at 2 T to -0.13 at 3 T and 4 T and -0.14 at 7-9 T: it is negative at every field and never crosses zero. The statement that both components change sign near 4 T is therefore wrong for C2 as plotted in the paper's own figure. Two further cautions. With free phases phi2 and phi4 (Eq. 2), a sign change of an amplitude is equivalent to a pi phase shift, so the sign convention should be stated (it is not). And the C4 zero crossing is interpolated between points at 3, 4 and 5 T.

**Literature.** None needed.

**Alternatives.** Not applicable; a plotted quantity either crosses zero or not.

**Standard practice.** State the phase convention and show the fitted phases with uncertainties (P-10, P-17).

**Strongest reading.** The four-fold amplitude C4 changes sign near 4 T at 2 K (about 3.8 T); the two-fold amplitude C2 does not.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S4(c) against the abstract and Sec. III.C
- **Would settle it:** Report fitted phases with the amplitude sign convention and uncertainties.

### D-05: Fit of the angular dependence

**Claim (verbatim).** "The solid lines in Figs. S4(a) and (b) [35] show that this expression reproduces the experimental data reasonably well over the entire field range." (Sec. III.C, p. 5; Fig. S4(a), (b))

**Internal evidence.** At 4 K and at 2 K for 2-5 T the black lines follow the data closely. At 2 K for 7 T and 9 T the data show additional sharp features (peak shoulders near 0, 180 and 360 degrees, and flatter minima at about 4.1 against a fitted 3.85 mOhm cm), and the fitted peaks reach about 4.45 against data near 4.65: residuals of about 0.2 mOhm cm. The fitted C4 at 9 T is 0.24 mOhm cm, so at the highest fields the residual is as large as the amplitude being extracted, and the angular dependence there contains harmonics above fourth order that Eq. 2 omits. The statement is not true for 2 K above about 5 T. The sign change near 4 T (D-04) comes from fields where the fit is good, so the key observation does not depend on the poorly fitted range.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** Show residuals and include higher harmonics when they are visible (P-21).

**Strongest reading.** Eq. 2 reproduces the data well at 4 K and at 2 K up to about 5 T; at 2 K for 7 T and 9 T the fit misses features as large as the fitted amplitude.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4(a)
- **Would settle it:** Residual plots and a fit with harmonics up to the eighth.

### D-06: Four-fold term at 4 K

**Check.** Fig. S4(d) shows C4 rising from about 0.06 at 2.4 T to 0.31 mOhm cm at 8.6 T, always positive, and C2 negative throughout (-0.11 to -0.18). The statement is correct. It also shows that at 4 K, above TN, the crossover from two-fold to four-fold dominance occurs between about 3 and 4 T, the same field as at 2 K (see G-01).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S4(d)

### D-07: Same field scale in MR and angular MR

**Claim (verbatim).** "The recurrence of the same characteristic field scale in both the magnetoresistance and angular magnetoresistance measurements points to an intimate connection between the anisotropic transport properties and the field-dependent evolution of the electronic state." (Sec. III.C, p. 5; also Sec. V)

**Internal evidence.** The paper calls the two measurements "independent" (Sec. V). They are one measurement in two slices: the MR(B) curve at fixed direction and the rho(theta) curve at fixed B are cuts through the same rho(B, theta) surface of the same crystal, so a field scale in one is expected in the other. The coincidence is real within the coarse field sampling (C4 zero near 3.8 T from points at 3, 4, 5 T; MR minimum near 4 T). It also appears at 4 K, above TN, with no sign change of C4, so it is not confined to the AFM state. The coincidence shows that something changes in the transport near 4 T; it does not say what. Orbital MR growing with mu*B (B-10) would put a feature in both slices at the field where mu*B approaches 1.

**Literature.** None cited.

**Alternatives.** Orbital MR, magnetic-scattering change as moments polarize, Hall admixture, current jetting; each yields a field scale in both slices.

**Standard practice.** A second probe at 4 T that does not share the transport channel (M(B), C(T,B), Hall, quantum oscillations), and the same data above TN (P-12).

**Strongest reading.** A characteristic field near 4 T appears in rho(B) and in the angular dependence at 2 K and, in modified form, at 4 K; no mechanism is identified by it.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(b-c), Fig. S4(c-d); paper: Sec. V ("two independent transport measurements")
- **Would settle it:** A non-transport probe of the state at 4 T, and field-dependent Hall on the same crystal.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-04
- Registry changes made in this phase: none
