# Phase 3: Group B, Anisotropic transport

### B-01: Both behaviours are plain in the Device 1 traces.

**Check.** Fig. 2a: the 90° trace rises from 0.64 to about 3 kOhm; the 0° trace rises from 0.74 to 0.99 kOhm and falls below 7 K. The labels refer to contact configurations (see B-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** Both behaviours are plain in the Device 1 traces.

### B-02: Non-collinear four-probe configurations mix both resistivity

**Claim (verbatim).** "radially arranged graphite contacts separated by 45◦ , allowing resistance measurements with electrical current passing along different inplane directions" (p. 3; Fig. 2a, 2d insets)

**Internal evidence.** The insets show S, V+, V- and D at four different contacts with S and D not opposite. Such a resistance depends on both resistivities and on geometry. A finite-difference model made for this review (anisotropic disk, contacts as in Fig. 2d, a axis along the source-drain line of the 0° configuration) gives R(90°)/R(0°) of about 120 at a resistivity ratio of 5 and 420 at 7.

**Literature.** In the Montgomery geometry the ratio of the two measured resistances grows roughly exponentially with the square root of the resistivity ratio, through the series in [C-002]; for a square, a ratio of 200 corresponds to a resistivity ratio of about 4.5.

**Alternatives.** Irregular flake shape, contact resistance and inhomogeneity also change R.

**Standard practice.** Converting with a geometry analysis is standard (P-12); none is given in the main text.

**Strongest reading.** The configurations sample different current patterns and show that the conductor is strongly anisotropic at low T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 2d insets; C-002
- **Would settle it:** Resistivity tensor from a Montgomery or finite-element analysis using the real contact positions, or Hall bars cut along a and b on one flake.
- **Summary:** Non-collinear four-probe configurations mix both resistivity components, so R is not a directional resistivity.

### B-03: True in absolute ohms only; in relative terms the 0° map als

**Claim (verbatim).** "both electron and hole doping strongly suppress the insulating response along the b axis, while the a-axis resistance is much less sensitive to doping" (p. 3; Figs. 2b-c)

**Internal evidence.** The 90° map runs from about 0 to 4500 Ohm. The 0° map runs from a few ohms to about 70 Ohm, a change of order ten.

**Literature.** None needed.

**Alternatives.** A geometric suppression of the 0° signal (B-02) makes absolute changes small.

**Standard practice.** Compare fractional changes (P-9).

**Strongest reading.** Doping removes the large 90° resistance.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 2c
- **Would settle it:** Fractional gate dependence of both configurations, or of the derived resistivities.
- **Summary:** True in absolute ohms only; in relative terms the 0° map also changes by a large factor.

### B-04: Largest near zero doping at low T, but Device 2 is already a

**Claim (verbatim).** "the extreme anisotropy is characteristic of the undoped stripe-CDW state" (p. 4)

**Internal evidence.** Device 1 is nearly isotropic at 200 K. Device 2 has R(90°)/R(0°) of about 4 at 200 K and its 90° and 45° upturns start near 100 K, above the stated T_CDW of 80 K (Fig. 2d-e).

**Literature.** 1T′ is a distorted lattice with intrinsic in-plane anisotropy.

**Alternatives.** Low-density localization near neutrality in an anisotropic lattice, or an inhomogeneous flake, would also give a doping-sensitive anisotropy.

**Standard practice.** A temperature scan tying the anisotropy onset to T_CDW on the same device (P-5).

**Strongest reading.** The anisotropy is strongest in the undoped low-temperature state.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2d, 2e
- **Would settle it:** Anisotropy and a CDW probe against temperature on the same flake.
- **Summary:** Largest near zero doping at low T, but Device 2 is already anisotropic at 200 K and turns up near 100 K.

### B-05: Device 2 gives 0°/180° differing by about 5 and 135°/315° by

**Claim (verbatim).** "Device 2, measured using a different contact configuration, reproduces the same behavior and exhibits a clear twofold symmetry" (p. 4; Figs. 2d-e)

**Internal evidence.** Two-fold symmetry requires R(θ) = R(θ+180°). At 2 K the figure gives 0.16 against 0.85 kOhm (0°, 180°) and 5.6 against 0.043 kOhm (135°, 315°); at 200 K, 0.68 against 1.45 kOhm (135°, 315°). The pairs 45°/225° and 90°/270° do agree.

**Literature.** Independently of symmetry: with the inset scheme rotated rigidly, θ and θ+180° are the same four contacts with current and voltage pairs exchanged (both pairs reverse sign, so R keeps its sign), and zero-field, linear-response reciprocity [C-001] requires equal resistances whatever the sample shape.

**Alternatives.** Non-ohmic or high-resistance contacts, current-dependent response, a sample change between runs, or configurations that are not rigid rotations of the inset. The text rules out none of these.

**Standard practice.** A reciprocity check is routine (P-11).

**Strongest reading.** Two of the four opposite pairs agree, and 90°/270° stay far above 0°/180°: a qualitative anisotropy survives, the stated symmetry and reproduction only in part.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2d, 2e; C-001
- **Would settle it:** The contact assignment and current for all eight traces, a two-terminal I-V of each contact, and a repeat of the reciprocal pairs.
- **Summary:** Device 2 gives 0°/180° differing by about 5 and 135°/315° by about 130 at 2 K.

### B-06: True against the 0° value (about 210-230); against its reciprocal 180° value the ratio is about 40-44, and it is not a resistivity ratio.

**Claim (verbatim).** "R90◦ /R0◦ exceeding 200 at 2 K" (p. 4)

**Internal evidence.** 37/0.16 is about 230 and 34/0.16 (270°/0°) about 210. But 90°/180° is about 44 and 270°/180° about 40, although 0° and 180° should be equal (B-05).

**Literature.** The geometry amplification of B-02 applies [C-002].

**Alternatives.** Contact or current-path anomalies in one configuration.

**Standard practice.** An uncertainty and a resistivity conversion (P-3, P-12).

**Strongest reading.** The ratio exceeds 200 as literally read with the 0° trace; with the 180° trace it is still about 40.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2e; C-001; C-002
- **Would settle it:** Resistivity anisotropy from reciprocity-consistent data.
- **Summary:** True against the 0° value (about 210-230); against its reciprocal 180° value the ratio is about 40-44, and it is not a resistivity ratio.

### B-07: The comparison holds only as a difference in kind between resistance configurations; no resistivity anisotropy shows that the magnitude is larger.

**Claim (verbatim).** "The transport anisotropy observed here exceeds that of established related systems, where anisotropy either manifests as direction-dependent Tc or is restricted to the normal state [21, 22, 48]" (Discussion, p. 6)

**Internal evidence.** The sentence compares in kind: elsewhere the anisotropy is a direction-dependent Tc or is confined to the normal state; here one configuration superconducts in part while the other stays insulating-like at 2 K (Figs. 2a, 2d). No number for the cited systems is given, and the paper's R ratio of about 200 corresponds to a resistivity ratio of only about 4-6 in model geometries (B-02).

**Literature.** Chu et al. report a resistivity ratio up to about two [C-009]; Liu et al. report large anisotropy in KTaO3(111) sheet resistance [C-008]. Ref. [22] was not read.

**Alternatives.** The difference in measurement geometry alone can produce a larger ratio.

**Standard practice.** Like-for-like quantities (P-12).

**Strongest reading.** At low temperature the two configurations here differ more in character than a shift in Tc.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; Figs. 2a, 2d, 2e; C-002; C-008; C-009
- **Would settle it:** The derived ρb/ρa against temperature with the cited systems’ values.
- **Summary:** The comparison holds only as a difference in kind between resistance configurations; no resistivity anisotropy shows that the magnitude is larger.

### B-08: The perpendicular-configuration resistance rises on cooling

**Claim (verbatim).** "directional transport and tunneling spectroscopy reveal superconducting correlations confined to the stripe direction and insulating behavior perpendicular to it" (Abstract (insulating-behaviour part))

**Internal evidence.** Device 1 90°: rise from 0.64 to about 3 kOhm; Device 2 90°: 2 to 37 kOhm, both saturating below about 7 K.

**Literature.** Tang et al. report an insulating state in monolayer 1T′-MoTe2 with a gap of about 7.3 meV [C-003].

**Alternatives.** A low-density gap or localization, not the stripes, could produce it; the verdict here is on the behaviour, not the cause.

**Standard practice.** Activation or localization analysis would be optional.

**Strongest reading.** Resistance in the perpendicular configuration has dR/dT < 0 with a finite low-T value.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 2d; C-003
- **Summary:** The perpendicular-configuration resistance rises on cooling and saturates, an insulating-like response. The confinement half is C-04.

### B-09: Ref. 32 sees both states in the same devices by changing den

**Claim (verbatim).** "This directional dichotomy provides a natural explanation for previous reports of both superconducting [31] and insulating [32] low-temperature behavior" (p. 3)

**Internal evidence.** No orientation information for the earlier devices is given.

**Literature.** Tang et al. tune one device from insulating to superconducting with gates and attribute the insulator to a band gap [C-003]; Rhodes et al. report semimetallic, superconducting monolayers [C-004].

**Alternatives.** Differences in carrier density, disorder or substrate.

**Standard practice.** Showing the earlier contacts were oriented accordingly.

**Strongest reading.** Direction could contribute in unoriented devices.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-004
- **Would settle it:** Crystal orientation relative to contacts in the earlier devices.
- **Summary:** Ref. 32 sees both states in the same devices by changing density, so current direction is not shown to be the reason.

### B-10: The bilayer transport control is only in Fig. S6.

**Check.** This is the main geometric control for B-02 and cannot be seen (P-4).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Would settle it:** Fig. S6 with the same configurations.
- **Summary:** The bilayer transport control is only in Fig. S6.

### B-11: The simulation is only in Supplementary Note 1.

**Check.** Nothing about the model is in the main text.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** Supplementary Note 1.
- **Summary:** The simulation is only in Supplementary Note 1.

### B-12: Fig. S7 is not supplied.

**Check.** Replication cannot be checked (P-10).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** Fig. S7.
- **Summary:** Fig. S7 is not supplied.

## Group B summary

- Verdicts: 2 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
