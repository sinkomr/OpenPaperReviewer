# Phase 3: Group C, Magnetic-field and field-angle response

### C-01: Junction A field map symmetric

**Check.** Fig. 2a is symmetric in I and B at the map's resolution, and Fig. 2e shows |η| ≲ 1% for A over ±3 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 2e
- **Summary:** Fig. 2a is symmetric and Fig. 2e keeps A within about 1%.

### C-02: No measurable JDE in B and C

**Claim (verbatim).** "indicating negligible non-reciprocal supercurrent transport and the absence of a measurable JDE. Qualitatively similar behavior is observed for Junctions B and C" (§3.2, p. 7, Figs. 2a-c)

**Internal evidence.** Fig. 2e (400 dpi, ±0.5%): B runs monotonically from -6.5% at -3 T to +8.4% at +3 T and changes sign with B. C is positive, up to about 5%, for both field signs. The maps in Figs. 2b,c are too coarse in current to show a few percent.

**Literature.** η odd and linear in field is the signature Kim et al. use for an intrinsic magnetochiral diode effect [C-006].

**Alternatives.** Field misalignment giving an out-of-plane component, trapped flux, or self-field could produce an odd η; none is tested.

**Standard practice.** Field reversal analysis and resolution stated (P-13, P-18).

**Authors' reply.** §3.2 p. 8 says η in B and C rises slightly at higher field, below 8%. But §4 says η "remains near zero in all cases" and calls D's 11% enhanced, so the caveat is not carried into the conclusions.

**Strongest reading.** A shows no response above about 1%; B and C show responses of several percent above about 1 T.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2e
- **Would settle it:** Repeat B and C with forward and backward field sweeps and a tilt series.
- **Summary:** Fig. 2e shows a smooth field-odd η in B reaching about +8% and -7%, a measurable diode response.

### C-03: Envelope of the field dependence

**Claim (verbatim).** "follows an approximately symmetric dependence that can be described by a broadened sinc-like or parabolic envelope" (§3.2, p. 8, Figs. 2a-c)

**Internal evidence.** Ic falls by about 25 to 35% at 3 T with no minima. For A the area is 17.01 µm² (width about 4.1 µm for a square). The first Fraunhofer zero is B0 = Φ0/(W d_eff): with d_eff = 0.6 nm (the paper's spacing), 0.84 T; with d_eff = 20 nm (penetration into 20 to 55 nm flakes), 25 mT. At 3 T even d_eff = 0.6 nm puts 3.6 Φ0 through the junction, where a uniform junction's Ic is at most about 9% of its zero-field value. No zero below 3 T would need d_eff < 0.17 nm. Jc ≈ 7 kA/cm² gives a Josephson length of order 10 µm for d_eff of tens of nm, so the short-junction form applies (estimate).

**Literature.** In-plane Fraunhofer modulation is reported for a vdW NbS2 junction, period about 45 mT [C-007].

**Alternatives.** Strong spatial disorder can wash out minima but not keep Ic near 70% of its value; a current limited by flake, contact or lead, which has no interference, fits.

**Standard practice.** Resolve Fraunhofer oscillations with mT steps (P-16).

**Strongest reading.** The switching current falls smoothly and symmetrically; "sinc-like" is not supported.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a-c; §3.1 p. 6; C-007
- **Would settle it:** Ic(B) with steps of about 1 mT from 0 to 100 mT.
- **Summary:** The fall is smooth and roughly parabolic, with no interference minima up to 3 T, which a junction of this size should show.

### C-04: Junction D field response

**Check.** Fig. 2d shows the low-resistance region of D narrowing strongly by 2 to 3 T and a jagged boundary for |B| < 0.3 T, unlike A to C. The map is noisy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Summary:** The map shows D closing by about 2 to 3 T with a ragged boundary near zero field.

### C-05: Cause of D's field response

**Claim (verbatim).** "are attributed to a more weakly phase-coupled Josephson junction, likely arising from a combination of largest Fermi-surface misalignment (i.e., approaching θtwist = 30°)2,6,7,12 and increased interfacial inhomogeneity" (§3.2, p. 8)

**Internal evidence.** Weak coupling of D is measured (B-08). Inhomogeneity is not: D's TEM panel in Fig. 1b looks like those of A to C, and no other structural measure is given.

**Literature.** Ren et al. attribute strong diode response near 30° to the twist itself [C-002] (abstract).

**Alternatives.** Twist alone; a small Ic approaching the noise; disorder.

**Standard practice.** A second ~30° junction, and an independent measure of disorder (P-8, P-12).

**Strongest reading.** D is weakly coupled and at about 30°.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1b, 2d
- **Would settle it:** Several junctions near 30° with and without characterised disorder.
- **Summary:** No measurement shows D is more inhomogeneous than A to C, and twist and disorder cannot be separated in one device.

### C-06: Junction A efficiency negligible

**Check.** Fig. 2e: |η| ≲ 1% for A. The "experimental resolution" is never quantified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e
- **Summary:** A stays within about 1%; the resolution is not stated.

### C-07: B and C below 8%

**Claim (verbatim).** "For Junctions B and C, η remains near zero at low magnetic fields and increases only slightly at higher fields, remaining below 8% throughout the measured range" (§3.2, p. 8, Fig. 2e)

**Internal evidence.** Fig. 2e: B +8.4% at +3 T (±0.5), C up to about 5%.

**Literature.** Not applicable.

**Alternatives.** See C-02.

**Standard practice.** State the parity (P-18).

**Strongest reading.** |η| is at most about 8 to 9% in B and 5% in C.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2e
- **Would settle it:** Tabulated η with uncertainties.
- **Summary:** B reaches about 8.4% at +3 T, and its field-odd trend is not mentioned.

### C-08: Junction D irregular efficiency

**Check.** Fig. 2e shows D's η scattering between about -11% and +11% for |B| ≤ 1 T. Whether this is signal or noise is judged in C-09.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2e
- **Summary:** Fig. 2e shows scatter from about -11% to +11%.

### C-09: Irregularity implies extrinsic diode effect

**Claim (verbatim).** "the observed non-reciprocity originates primarily from extrinsic interface-related effects rather than intrinsic θtwist-dependent superconducting physics" (§3.2, p. 8)

**Internal evidence.** At 0.07 T and 2 K, Fig. 5b gives η ≈ +7%, Fig. 6f ≈ -7.6%, and Fig. 3e ranges from -10% to +9% with sign changes between 10° steps. On Ic ≈ 22 µA, ±10% is a ±2 µA difference between Ic+ and |Ic-|. Fig. 2e has error bars of a few percent for D, smaller than the scatter, but their meaning, the current step and the repeat count are not given. Fig. 5b and Fig. 6f do not state the field direction. Fig. 1d (no field stated) shows Ic+ ≈ 24.5 and |Ic-| ≈ 21 µA at 2 K, an asymmetry of about 8% that falls with T and is not discussed; an offset or a zero-field effect could produce it.

**Literature.** Villani et al. show disorder can give a reproducible diode effect in graphene junctions [C-012]; reproducibility is what would distinguish it from noise.

**Alternatives.** Stochastic switching (EJ/kBT ≈ 270), current-step quantisation, or drift. Nothing excludes them.

**Standard practice.** Switching-current statistics from many sweeps (P-13).

**Strongest reading.** D's Ic+ and |Ic-| differ erratically by about 10%; its origin is undetermined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2e, 5b, 6f
- **Would settle it:** Histograms of Ic+ and |Ic-| from hundreds of sweeps at fixed field, repeated at ±B.
- **Summary:** D's η is erratic and differs in sign between figures at the same nominal field; noise, offsets and interface effects are not distinguished.

### C-10: Phase boundaries independent of field angle

**Check.** Fig. 3a-c shows flat boundaries over 360° at 0.07 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a-c
- **Summary:** The boundaries in Fig. 3a-c are flat at the map resolution.

### C-11: No field-orientation-induced nonreciprocity

**Claim (verbatim).** "suggests that neither θtwist nor the field orientation induces measurable non-reciprocal supercurrent transport in these devices" (§3.3, p. 9)

**Internal evidence.** Fig. 3e, A (400 dpi, ±0.3%): η ≈ +1% near γ = 0 and 360°, ≈ -1% near 180°, smooth over 37 points with point-to-point scatter much smaller than the amplitude. This is η(γ+180°) = -η(γ). B and C are flat within about 0.5%.

**Literature.** Kim et al. take a sin-type dependence of η on field angle as a signature of magnetochirality [C-006].

**Alternatives.** A field tilt that puts an out-of-plane component on the rotating sample, or self-field asymmetry, also gives a first harmonic. Not tested.

**Standard practice.** Fit the harmonic and test it against field magnitude and tilt (P-18).

**Authors' reply.** §3.3 p. 9 states that A has a "finite but extremely small η", close to the resolution limit. This answers the size: the paper's conclusion of negligibly small η stands. It does not address the sinusoidal form.

**Strongest reading.** At 0.07 T, field orientation induces at most about 1% (A) and under about 0.5% (B, C); A's part is measurable and of unknown origin.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3e; §3.3 p. 9
- **Would settle it:** η(γ) in A at several field magnitudes, with tilt correction.
- **Summary:** Junction A shows a smooth, field-direction-odd sinusoid in η of about ±1%, clearly above its scatter.

### C-12: Absence of intrinsic JDE from 0.07 T data

**Claim (verbatim).** "Junctions B and C show η values that are nearly zero and independent of γ, further confirming the absence of an intrinsic JDE" (§3.3, pp. 9-10)

**Internal evidence.** B's slope in Fig. 2e is about 2.5 to 3%/T (7.5% per 3 T). At 0.07 T that predicts about 0.2%, below what Fig. 3e resolves. The null at 0.07 T therefore does not bear on a field-linear diode effect in B.

**Literature.** Field-linear η at low field is the behaviour reported by Kim et al. [C-006].

**Alternatives.** As C-02.

**Standard practice.** Test the angular dependence at the field where the response is largest (P-13).

**Strongest reading.** At 0.07 T, |η| < about 0.5% in B and C.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2e, 3e
- **Would settle it:** η(γ) for B and C at 2 to 3 T.
- **Summary:** At 0.07 T, B's own field-linear trend would give only about 0.2%, so this test cannot exclude an intrinsic effect.

### C-13: No symmetry in D's angular dependence

**Claim (verbatim).** "the angular dependence does not follow a well-defined symmetry or 60o periodicity expected from an intrinsic twist-angle-related mechanism" (§3.3, p. 10, Fig. 3e)

**Internal evidence.** Fig. 3e D is erratic; no period is evident.

**Literature.** The cited references are not shown to predict 60° periodicity of η in field angle; in-plane field direction and lattice twist are different angles.

**Alternatives.** Noise would also show no symmetry.

**Standard practice.** A harmonic analysis with error bars.

**Strongest reading.** No periodicity is resolved above the scatter.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e
- **Would settle it:** Harmonic analysis of repeated η(γ) scans.
- **Summary:** No symmetry is visible, but 60° periodicity in field angle is not an established expectation.

## Group C summary

- Verdicts: 5 Supported, 4 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05, C-08, C-09
- Registry changes made in this phase: splits or merges, or none: none
