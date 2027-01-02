# Phase 3: Group G, Angle-dependent transport

### G-01: Anisotropy of magnetotransport
**Claim (verbatim).** "angle-dependent magnetotransport measurements reveal pronounced anisotropy" (Abstract; Sec. VII)

**Internal evidence.** Fig. 5: 0.79 % (H∥c) against 0.13 % (H∥ab) at 9 T. The angle data do not agree with this: Fig. 7b at 0° reaches about 0.17 % at 9 T, not 0.79 %, and Fig. 7c is zero at θ = 0° and 0.78 % at 180°, although H and −H must give the same resistance after symmetrization. The anisotropy is under 1 % of R.

**Literature.** None needed.

**Alternatives.** Contact mixing, rotator wobble or drift can produce an angle dependence with 360° period.

**Standard practice.** Both field polarities and agreement with fixed-angle sweeps (P-2, P-5).

**Strongest reading.** The two field sweeps of Fig. 5 show a sizeable anisotropy of a small magnetoresistance (the text calls panel (b) longitudinal, so transverse-versus-longitudinal geometry is mixed with crystal direction); the rotation data cannot be used to quantify it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5a,b; Fig. 7b,c
- **Would settle it:** Repeat the rotation at ±12 T and symmetrize.
- **Summary:** H∥c and H∥ab magnetoresistance differ, but the angle-sweep data break required field-reversal symmetry and disagree with the field sweeps.

### G-02: Anisotropy attributed to Fermi surface and bulk–surface mixing
**Claim (verbatim).** "pronounced anisotropy associated with an anisotropic Fermi surface topology and mixed bulk-surface transport behavior" (Abstract)

**Internal evidence.** No calculated or measured Fermi-surface anisotropy is compared with the angle data, and no analysis apportions current between surface and bulk.

**Literature.** None.

**Alternatives.** The layered structure gives bulk mass anisotropy; measurement artefacts (G-01, G-05); the difference between Fig. 5a and 5b may be transverse versus longitudinal geometry.

**Standard practice.** A transport calculation or thickness series (P-7).

**Strongest reading.** The resistance and transverse voltage change with angle; why is not determined.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. VII; Fig. 7
- **Would settle it:** Boltzmann calculation from the DFT bands compared with corrected angle data; thickness series.
- **Summary:** No Fermi-surface model of the angle dependence and no separation of surface from bulk conduction is given.

### G-03: Twofold sin² form
**Claim (verbatim).** "the angular dependence can be described by the relation a + b sin2 θ. Such sin2 θ behavior is consistent with an anisotropic Fermi surface topology" (Sec. VII, Fig. 7c)

**Internal evidence.** Digitized 2 K data: 0, 0.09, 0.30, 0.65, 0.78 % at θ = 0, 45, 90, 135, 180°. a + b sin²θ with b > 0 peaks at 90° and returns to its minimum at 180°. The inset curve drawn peaks at 180°, so it is not the function named. The text also calls the dependence twofold; it is onefold.

**Literature.** The cited [45] concerns layered bulk carriers in Bi2Se3, where the perpendicular field component controls transport [C-001]; it does not report this form for hexagonally warped states.

**Alternatives.** A 360° term from Hall mixing or misalignment.

**Standard practice.** Symmetrization in field (P-5).

**Strongest reading.** The 12 T resistance varies smoothly with θ with 360° period, which symmetry does not allow for magnetoresistance alone.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7c; C-001
- **Would settle it:** Symmetrized R(θ) and the fit actually used.
- **Summary:** sin²θ has minima at 180°, where the data have their maximum; the curve has period 360°.

### G-04: Temperature dependence of AMR
**Check.** Digitized peaks are 0.78 % (2 K) and 0.35 % (10 K), a 55 % drop. The 5 K curve is close to 2 K. Because the angle data carry a 360° component (G-03), what this amplitude measures is uncertain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7c
- **Summary:** The amplitude falls from 0.78 % to about 0.35 %, a little over half.

### G-05: Angular dependence of the WAL cusp
**Claim (verbatim).** "a pronounced low-field WAL cusp that is strongest near θ = 0◦ and becomes significantly suppressed around θ = 60◦ . A weak WAL feature reappears near θ = 90◦" (Sec. VII, Fig. 7b)

**Internal evidence.** Panels are 0, 15, 30, 45 and 60°. No 90° trace exists. The centre at 60° is rounder than at 0° and 45°, but the flattest is at 15°, so no steady decrease is seen. Each panel has its own scale, and the text calls the dependence parabolic though the traces are near linear. The text says 12 T; the panel spans ±9 T.

**Literature.** None.

**Alternatives.** Noise of similar size to the cusp.

**Standard practice.** A common scale and extracted cusp amplitude versus angle (P-3).

**Strongest reading.** Cusp-like magnetoresistance persists from 0 to 60°; no angular trend is established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7b
- **Would settle it:** Add the 90° trace and plot cusp depth against θ.
- **Summary:** Fig. 7b has no 90° data, and no steady suppression of the cusp toward 60° can be read from its differently scaled panels.

### G-06: Hall resistivity versus angle
**Claim (verbatim).** "The Hall resistivity exhibits clear angular modulation with a maximum near 200◦ and a minimum around 30◦" (Sec. VII, Fig. 7d)

**Internal evidence.** At 12 T, Fig. 4b implies ρxy ≈ +4.9 µΩ·cm at θ = 0 and −4.9 at 180°. Fig. 7d runs from −49.6 to −39.2 µΩ·cm. The half-range, 5.2, matches the expected Hall amplitude, so the signal looks like a Hall term on an offset of about −44 µΩ·cm, with the opposite sign to Fig. 4b near 0° (a minimum where a maximum is required) and a further shift of some 20–30°.

**Literature.** None.

**Alternatives.** Longitudinal voltage mixed into the transverse contacts, which Eq. 3 was meant to remove.

**Standard practice.** Antisymmetrize with both polarities (P-15).

**Strongest reading.** A transverse voltage with an angular modulation of the expected Hall size.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7d; Fig. 4b
- **Would settle it:** Publish the antisymmetrized ρxy(θ).
- **Summary:** The trace is not a Hall resistivity: it is a large negative offset that never reverses sign.

### G-07: Angle-dependent carrier density
**Claim (verbatim).** "the carrier density increases gradually as the field orientation changes from θ = 0◦ to θ = 90◦" (Sec. VII, Fig. 7e,f)

**Internal evidence.** Hall voltage in this geometry follows the normal component B cos θ. Fig. 7e at 9 T gives 3.66, 3.8, 4.0, 3.75, 3.4, 2.7, 1.9 µΩ·cm at 0–90°, not 3.66 cos θ (which ends at 0). At 90° Fig. 7a puts H along I, where the Lorentz force vanishes, yet half of the 0° signal remains. Fig. 7f is B/(eρxy), and itself falls from 0° to 30° before rising, so even the plotted values do not increase steadily.

**Literature.** Tilted-field data on layered bulk carriers follow the perpendicular component [C-001].

**Alternatives.** Misaligned or mixed contacts, or a different geometry from the one drawn (also affects Fig. 4c).

**Standard practice.** A geometric null at 90° (P-5, P-15).

**Strongest reading.** The transverse signal depends weakly on angle up to 45°; it does not give a density.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7a,e,f; C-001
- **Would settle it:** State the geometry and verify ρxy ∝ cos θ.
- **Summary:** A carrier density cannot depend on field direction; the values come from B/(eρxy) without the field projection, and include a Hall signal with H parallel to the current.

### G-08: Hall anisotropy supports anisotropic electronic structure
**Claim (verbatim).** "The observed anisotropic Hall response further supports the presence of an anisotropic electronic structure" (Sec. VII)

**Internal evidence.** Rests on G-06 and G-07.

**Literature.** None further.

**Alternatives.** Contact geometry and mixing.

**Standard practice.** As G-06.

**Strongest reading.** An anisotropic electronic structure is expected for this layered crystal and seen in the calculation, but not demonstrated by these Hall data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** G-07
- **Basis:** paper: Fig. 7d–f
- **Would settle it:** As G-07.
- **Summary:** The Hall data it rests on do not behave as Hall data.

## Group G summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
