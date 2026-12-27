# Group D: Angular magnetoresistance

Re-read before this group: Sec. III.C, Sec. IV (AMR paragraph), Sec. V, Fig. 3 (rendered at 300 dpi), Figs. S4 and S5 (rendered at 250 dpi).

Values read from Fig. S4(c),(d) (C4 on the left axis, C2 on the right axis, both in mOhm cm):

| Field | C4, 2 K | C2, 2 K | C4, 4 K | C2, 4 K |
|---|---|---|---|---|
| 2 T | -0.07 | -0.085 | 0.06 | -0.115 |
| 3 T | -0.075 | -0.127 | 0.10 | -0.178 |
| 4 T | -0.005 | -0.124 | 0.165 | -0.173 |
| 5 T | 0.05 | -0.138 | 0.23 | -0.181 |
| 7 T | 0.15 | -0.143 | 0.29 | -0.170 |
| 9 T | 0.24 | -0.142 | 0.31 | -0.150 |

The C2 axis at 2 K runs from -0.08 to -0.15 mOhm cm; every C2 point is negative. The dashed zero line in Fig. S4(c) belongs to the C4 (left) axis.

### D-01: AMR geometry

**Claim (verbatim).** "electric current is applied along the [010] direction while the magnetic field is rotated in the (010) plane. In this measurement configuration, magnetic field remains perpendicular to the direction of current." (Sec. III.C)

**Internal evidence.** The Fig. 3(a) schematic shows I along [010] and B at angle theta from [001] in the plane of [001] and [100], i.e. the (010) plane, as the text says; the Fig. S4 caption (I || [100], B in the (100) plane) is equivalent by cubic symmetry. The Fig. 3 caption says B rotates "in the (001) plane", which would take B through the current direction and is inconsistent with the text and schematic; it appears to be a caption error (P-16, P-18). The Fig. S5 geometry (I || [100], B in the (010) plane) does pass through B || I and is a different measurement, not discussed in the text.

**Literature.** Not needed.

**Alternatives.** If the caption were right, the two-fold term would simply be the difference between TMR and LMR; the schematic argues against that reading.

**Standard practice.** One consistent statement of the geometry, with the angle origin stated.

**Strongest reading.** As stated in the text, with a wrong plane in the Fig. 3 caption.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-02: Two-fold at low field, higher harmonics at high field

**Check.** Figs. 3(b)-(m) and S4(a),(b): at 4 K and 2-4 T rho(theta) has maxima at 90 and 270 degrees and only weak structure at 0 and 180 degrees; from 5 T sharp extra lobes at 0 and 180 degrees appear and |C4| exceeds |C2| (table). At 2 K the curves at 2-3 T already have four-lobed shapes, and at 4 T the curve is almost purely two-fold. The description holds as an observation. The polar plots use an offset radial axis (for example 4.5 to 4.7 mOhm cm at 2 K, 2 T), which visually exaggerates anisotropies of a few percent; the Cartesian plots in Fig. S4 are the reliable view.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-03: Two-fold and four-fold components are present

**Claim (verbatim).** "Angular magnetoresistance measurements revealed occurrence of two-fold and four-fold symmetry components" (Abstract)

**Internal evidence.** Fig. S4 fits Eq. 2 at 2 and 4 K, 2-9 T, and returns non-zero C2 and C4 at every field (table); the raw curves (Fig. S4(a),(b)) show both periods directly, so the occurrence of both components is established as a property of the measured signal. Only one crystal and one geometry are analysed (P-20), and no uncertainties are given on C2 and C4 (P-3).

**Literature.** For a cubic Td crystal with the current along a cube axis, the symmetry-allowed resistivity to second order in the magnetization direction is rho_yy = A + B m_y^2 [C-011, Eq. 3]. With B, and so M, rotating in the plane perpendicular to the current, m_y = 0 and no two-fold term is allowed; B || [001] and B || [100] are equivalent. Four-fold terms come in at fourth order.

**Alternatives.** The four-fold term is symmetry-allowed. The two-fold term, which at 4 K (above TN = 2.2 K) is about 3-4% of rho, is not allowed for an ideal paramagnetic cubic crystal in this geometry, so it must come from something outside the ideal configuration: a tilt of the rotation plane that brings B partly along I (at 4 K the LMR, about -14%, and the TMR, about -28%, differ strongly above 3 T, Fig. 2(b),(c), so a tilt of a few degrees already matters at the per-cent level); a non-uniform current path; strain; or the sample shape through demagnetization (an order-of-magnitude estimate: with about 3.6 muB/f.u. at 4 K and 3 T and an assumed lattice parameter of about 6.5 Å, typical of RPtSb compounds since none is reported, mu0 M is about 0.6 T, which shifts the internal field by a few tenths of a tesla between orientations of a plate-shaped bar; this matters where the TMR is steep, near 2 T at 4 K, but less on the plateau above 3 T, where C2 stays about constant, so it cannot be the whole story). Below TN, antiferromagnetic domains could also break the symmetry. If the rotation plane in fact contained the current, as the Fig. 3 caption could be read, the two-fold term would simply be the TMR-LMR difference, which is equally ordinary. The paper discusses none of these; sample dimensions are not given.

**Standard practice.** Relate the observed harmonics to the symmetry-allowed ones; check misalignment by a second geometry or by rotating through B || I; correct for demagnetization (P-6, P-23).

**Strongest reading.** The measured angular resistivity contains two-fold and four-fold components at 2 and 4 K; the two-fold one is very likely extrinsic or due to symmetry lowering, and is not shown to be an intrinsic electronic property.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S4(a)-(d); Fig. 3; C-011

### D-04: Quality of the Eq. 2 fits

**Claim (verbatim).** "The solid lines in Figs. S4(a) and (b) [35] show that this expression reproduces the experimental data reasonably well over the entire field range." (Sec. III.C)

**Internal evidence.** At 4 K and at 2 K up to 4 T the fitted lines follow the data closely. At 2 K and 5-9 T they miss systematically: at 9 T the data have sharp peaks near 0 and 180 degrees with a dip at 180 degrees and narrow minima near 45 degrees that a two-harmonic expression cannot reproduce, and at 5 T the flat regions near 0 and 180 degrees are fitted by a wavy line. These are the fields at which C4 changes sign. No residuals, no uncertainties and no test with higher harmonics are given (P-11, P-21).

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Show residuals; add C6 and C8 terms and check that C2 and C4 are stable.

**Strongest reading.** Eq. 2 describes the data well at 4 K and at 2 K up to 4 T; at 2 K and 5-9 T higher harmonics are present and the extracted C2 and C4 depend on truncating them.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S4(a), 5-9 T curves
- **Would settle it:** fits including six- and eight-fold terms with residuals and parameter uncertainties.

### D-05: Both components change sign near 4 T at 2 K

**Claim (verbatim).** "both of which change sign near magnetic field of 4 T at 2 K" (Abstract); "In particular, both component changes sign around 4 T" (Sec. III.C)

**Internal evidence.** Fig. S4(c), the only place the components are quantified, shows C4 crossing zero near 4 T (from -0.075 at 3 T to +0.05 at 5 T), but C2 stays negative at every field, between -0.085 and -0.143 mOhm cm; it changes in magnitude between 2 and 3 T and is nearly constant from 3 to 9 T. The Fig. 3(n) map at 2 K shows the 90/270 degree maxima at all fields from 2 to 9 T, consistent with a C2 that keeps its sign. Sec. IV itself mentions only "the sign reversal of the four-fold contribution around 4 T", contradicting the abstract and Sec. III.C (P-16, P-18). In addition, Eq. 2 has free phases phi2, phi4; whether they were fixed is not stated (P-9), and with a free phase the sign of an amplitude is not defined (a sign change and a 90-degree phase shift of the cos 2 theta term are the same thing). As plotted, C2 does not change sign.

**Literature.** Not needed.

**Alternatives.** A sign change of C2 could be hidden in a jump of phi2, but no phases are reported, and the raw curves (Fig. S4(a)) keep their 90/270-degree maxima.

**Standard practice.** Fixed phases or reported phases with amplitudes; consistent statements across abstract, text and figures.

**Strongest reading.** At 2 K the four-fold component changes sign near 4 T; the two-fold component does not.

- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. S4(c); Fig. 3(n); Sec. IV, p. 9
- **Would settle it:** C2, C4, phi2 and phi4 at each field with uncertainties, from fits with fixed phases.

### D-06: C4 at 4 K stays positive

**Check.** Fig. S4(d): C4 rises monotonically from 0.06 to 0.31 mOhm cm between 2 and 9 T without changing sign.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-07: Common characteristic field near 4 T

**Claim (verbatim).** "the magnetoresistance and angular magnetoresistance identify a common characteristic field near 4 T." (Sec. V)

**Internal evidence.** At 2 K the TMR minimum lies near 4.5 T (Fig. 2(b)) and C4 crosses zero near 4.1 T (Fig. S4(c)); the AMR is measured in a transverse geometry, so these are the right two quantities to compare, and they agree within the 1 T field spacing of the AMR data. The LMR minimum is lower, near 2.5-3 T (B-04), and C2 shows no feature at 4 T (D-05). The coincidence is between two quantities measured on (presumably) the same crystal at the same temperature; the field step of the AMR data (2, 3, 4, 5, 7, 9 T) limits it to roughly plus or minus 0.5 T. Both lie within the 3-5 T range where the heat capacity shows the AFM state disappearing (A-09).

**Literature.** Not needed.

**Alternatives.** As a statement about a common field scale, none; what the field means is D-08.

**Standard practice.** Finer AMR field steps around 3-5 T would sharpen the coincidence (optional).

**Strongest reading.** At 2 K the TMR minimum and the sign change of C4 occur at the same field, about 4-4.5 T, within the resolution of the data.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b); Fig. S4(c)

### D-08: Field-induced modification of the electronic structure

**Claim (verbatim).** "suggesting a field-induced modification of the electronic structure near the crossover from the antiferromagnetic to the spin-polarized regime" (Abstract; also Secs. III.C, IV)

**Internal evidence.** What is shown: at 2 K, below TN, the TMR turns up and C4 changes sign at about 4 T (D-07), the field where the heat capacity shows the AFM state being suppressed (A-09); at 4 K, above TN, C4 grows smoothly and no upturn appears. That establishes a change in the (anisotropic) resistivity at the magnetic phase boundary. What is not shown: any measurement that distinguishes an electronic-structure change from a change in magnetic scattering. The Sec. IV version rests in part on "the coexistence of two-fold and four-fold symmetry components", but the two-fold component is not symmetry-allowed in the stated geometry for a paramagnetic cubic crystal and is not shown to be intrinsic (D-03). The quoted sign change of C2 is not in the data (D-05). The calculations do not follow the electronic structure through the field (F-08).

**Literature.** Fermi-surface changes at metamagnetic boundaries are discussed for other compounds as possibilities that were not demonstrated [C-005], [C-006]. The symmetry constraint is from [C-011].

**Alternatives.** (i) A change in spin-dependent scattering when the AFM order (with its domains and anisotropic spin fluctuations) gives way to a field-polarized paramagnet, which changes the angular dependence of the scattering without any band change; (ii) orbital MR taking over once magnetic scattering saturates (B-09); (iii) for the two-fold part, extrinsic geometry effects (D-03). None is tested.

**Standard practice.** An electronic-structure probe across the transition (quantum oscillations, Hall carrier analysis with uncertainties, field-dependent calculation), and AMR at more temperatures below TN (P-6, P-8, P-23).

**Strongest reading.** At 2 K the magnetoresistance and its four-fold angular part change behaviour near 4 T, where the antiferromagnetic state gives way to the field-polarized state; whether this reflects a modification of the electronic structure or of magnetic scattering is not determined.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b); Fig. S4(c),(d); Fig. 1(d) inset; C-011
- **Would settle it:** quantum oscillations or a constrained Hall analysis below and above 4 T at 2 K, together with AMR at several temperatures below TN.

## Group D summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03 (F-08), D-05 and D-07 (D-08, G-02), D-08 (G-01)
- Registry changes made in this phase: none
