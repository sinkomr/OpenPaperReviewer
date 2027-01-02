# Phase 3: Group B, Magnetotransport observations

### B-01: Quantum oscillations from about 5 T

**Check.** Inflections and local extrema appear near 5-7 T in all three panels and recur periodically in 1/B (Fig. 2, Fig. 3b).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d-f
- **Summary:** Structure is visible in all three resistivities from roughly 5 T.

### B-02: Hall plateau features at the rho_xx minima

**Check.** Read from the 600 dpi panel: rho_xy flattens and rho_xx has local minima near 8.5 and 23 T. The first minimum is shallow (0.44 against 0.46 mΩ cm at the neighbouring maximum). This verdict covers the features only, not quantization (C-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d,e
- **Summary:** Flattenings of rho_xy coincide with local minima of rho_xx near 8.5 and 23 T.

### B-03: rho_zz out of phase with rho_xx

**Claim (verbatim).** "the SdH oscillations of ρzz are out-of-phase with those of ρxx." (Sec. III A, p. 8; Fig. 1e,f)

**Internal evidence.** rho_zz has a local maximum near 9 T, close to the rho_xx minimum at 8.5 T, and a minimum near 11.5 T. Near 23 T, where rho_xx has its deepest minimum, rho_zz only rises through a shoulder (Fig. 1f).

**Literature.** Ref. [21] finds that sigma_zz and sigma_xx of BaMnBi2 oscillate alike once the resistivity tensor is inverted [C-001], so the phase of rho_xx against rho_zz depends on the Hall component.

**Alternatives.** A smooth rising background can turn a maximum into a shoulder. No background subtraction is shown.

**Standard practice.** Comparing conductivities, or background-subtracted oscillatory parts, would be usual (P-6). (P-11)

**Strongest reading.** The two resistivities are out of phase near 9 T; near 23 T the relation is a shoulder against a minimum.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1e,f
- **Would settle it:** Plot the oscillatory parts of both quantities against 1/B after background subtraction.
- **Summary:** Holds at the lower minimum; at 23 T rho_zz shows a shoulder, not a maximum.

### B-04: Interlayer tunneling despite metallic rho_zz

**Claim (verbatim).** "Therefore, the interlayer tunneling mechanism should also apply to BaMnBi2 and can explain why its ρzz and ρxx exhibits out-of-phase SdH quantum oscillations." (Sec. III A, p. 9)

**Internal evidence.** The anisotropy rho_zz/rho_xx of about 113-146 (S. Fig. 2b) shows weak interlayer coupling. rho_zz nevertheless rises with temperature, as the paper notes.

**Literature.** Ref. [25] reports large anisotropy and angle dependence suggesting that 3D transport may accompany quasi-2D transport [C-004]; it does not show a purely 2D band structure as cited. Ref. [30] reports metallic resistance of cleaved c-axis Sr2RuO4 junctions [C-010], which shows that metallic behaviour of a junction is possible, not that it is what happens here.

**Alternatives.** Coherent band transport along c with a warped cylindrical Fermi surface also gives metallic rho_zz and quantum oscillations. Nothing shown excludes it.

**Standard practice.** An angle-dependent magnetoresistance test of coherence would be usual; it is optional here. (P-5)

**Strongest reading.** Transport is strongly anisotropic; the tunneling picture is a plausible reading.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S. Fig. 2; C-004; C-010
- **Would settle it:** Angle-dependent interlayer magnetoresistance near 90 degrees to test for a coherence peak.
- **Summary:** Large anisotropy fits weak coupling; coherent or incoherent interlayer transport is not decided.

### B-05: Resistivity anisotropy

**Check.** S. Fig. 2b gives about 113 (C) and 141 (A) at the lowest temperature. The ratio divides rho_zz of sample B by rho_xx of other samples, so it carries their geometry errors; the order of magnitude is not affected.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: S. Fig. 2b
- **Summary:** S. Fig. 2b shows about 113 and 141 at 1.4 K.

### B-06: Plateau heights independent of tilt

**Check.** In Fig. 2a and S. Fig. 1a the flattenings keep their heights while moving to higher B as theta grows, as expected when only B cos(theta) matters. Any quasi-2D conductor behaves this way, so this shows two-dimensionality, not quantization by itself.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a; S. Fig. 1a
- **Summary:** Plateau heights stay on the dashed lines as features move to higher total field.

### B-07: Angle independence at 10 and 23 T

**Claim (verbatim).** "The angle-independent ρxy at 10 T and 23 T within the 0 ≤ θ < 40° range suggests that the Hall resistivity quantization remains unchanged" (Sec. III A, p. 10; Fig. 2b)

**Internal evidence.** At 10 T rho_xy stays near 0.57 mΩ cm to 40 degrees. At 23 T it falls from about 1.66 to about 1.45 mΩ cm (read from Fig. 2b, ±0.03), a drop near 13 percent, which the text calls slight.

**Literature.** No outside source is needed.

**Alternatives.** At fixed B, tilting lowers B cos(theta) from 23 to 17.6 T at 40 degrees; constancy only means the curve is flat over that interval. The 23 T drop follows from the shape of rho_xy(B) in Fig. 1d (about 1.4 mΩ cm at 17.6 T) without any valley splitting.

**Standard practice.** Plotting rho_xy against B cos(theta) would show directly over what range the value is flat (P-6). (P-8, P-10)

**Strongest reading.** Angle independence holds at 10 T; at 23 T the value changes as the B cos(theta) dependence predicts.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** Overlay all tilt angles against B cos(theta).
- **Summary:** rho_xy is flat to 40 degrees at 10 T but falls about 13 percent at 23 T.

### B-08: Departure from cos^2(theta)

**Claim (verbatim).** "These unusual angular dependences of ρxx and ρzz apparently do not follow the" (Sec. III A, p. 10; Fig. 2f,j)

**Internal evidence.** Fig. 2f,j compare rho_xx and rho_zz with dashed cos^2(theta) curves. The data differ from them.

**Literature.** A magnetoresistance proportional to (B cos(theta))^2 is the low-field result for one carrier type; it is not general at omega_c tau of order one or more.

**Alternatives.** Any quasi-2D conductor with field-dependent magnetoresistance, quantum or not, gives R(B cos(theta)), which differs from cos^2(theta) whenever R(B) is not quadratic. Fig. 2e shows that rho_xx(B) is far from quadratic.

**Standard practice.** The relevant test is against the measured perpendicular-field curve R(B cos(theta)), not cos^2(theta) (P-5). (P-5)

**Strongest reading.** The curves depart from cos^2(theta); this says nothing about a quantum Hall state.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e,f; S. Fig. 1f
- **Would settle it:** Compare the angle data with the zero-tilt R(B) evaluated at B cos(theta).
- **Summary:** The cos-squared line is not a discriminating null for a quasi-2D metal.

### B-09: Temperature range of plateaus and oscillations

**Check.** rho_xy at 10 and 23 T is flat to 20 K (Fig. 2d). Oscillatory structure is clear to about 50 K and faint at 75 K (Fig. 2g, Fig. 3b).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c,d
- **Summary:** Fig. 2d is flat to 20 K and structure remains at higher temperature.

### B-10: Temperature independence at 10 T

**Check.** The three values are flat to about 20 K. Resistivity of a degenerate metal with small disorder-limited scattering is also flat there (S. Fig. 2a at zero field), and the paper states that this observation is not conclusive.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d,h,l
- **Summary:** Consistent with, as worded; the paper itself calls it not conclusive.

### B-11: 23 T deviations attributed to valley splitting

**Claim (verbatim).** "both ρxx and ρzz exhibit significant temperature dependence even below 20 K (Fig. 2h & 2l), resulting from valley splitting" (Sec. III A, p. 11)

**Internal evidence.** At 23 T rho_xx rises from about 0.55 to 0.58 mΩ cm and rho_zz falls from 0.17 to 0.155 Ω cm between 1.4 and 20 K (Fig. 2h,l); both also vary with tilt (Fig. 2f,j). The text attributes both variations to valley splitting. The only feature offered as splitting is a weak maximum near 33 T (C-13), outside this field.

**Literature.** Ref. [21] sees added structure only above 20 T at fields up to 56 T and suggests a second oscillation frequency from the other pockets [C-001].

**Alternatives.** Overlap of neighbouring Landau levels, a parallel non-quantized channel (rho_zz has no minimum at 23 T, Fig. 1f), and the B cos(theta) shift of the whole curve (for the tilt data) give the same behaviour. None is excluded.

**Standard practice.** Splitting would be shown by resolved double extrema whose separation is analysed with temperature and tilt (P-5). (P-5, P-7)

**Strongest reading.** The 23 T state is less complete than a quantized state would be; the cause is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1e, Fig. 2g,h; C-001
- **Would settle it:** Higher-field data resolving a split level, analysed on the conductivity tensor.
- **Summary:** No split level is resolved near 23 T; incomplete quantization explains the same data.

### B-12: Reproduction in sample C

**Claim (verbatim).** "The QHE signatures seen in Sample #A were also reproduced in another sample #C" (Sec. III A, p. 11; S. Fig. 1)

**Internal evidence.** S. Fig. 1 shows Hall flattenings near 9 and 21 T with the same tilt and temperature behaviour as in A. But rho_xx of C rises with field throughout: near 23 T it has an inflection and no minimum (S. Fig. 1e,g). Read at 10 and 23 T: rho_xy = 0.72 and 2.01, rho_xx = 0.75 and 1.31 mΩ cm.

**Literature.** The paper gives no step height for C. With the paper's own formula, 1/rho_xy(10 T) - 1/rho_xy(23 T) = 0.89 (mΩ cm)^-1 = 8.9e4 S/m, and divided by Z* e^2/h = 3.20e4 S/m (c = 24.2 Å assumed) gives s = 2.8, not 4. Using the inverted tensor gives s = 1.0.

**Alternatives.** Dead layers or a thickness error could scale s in C; either would show that the step height is sample dependent, which is the point for C-04.

**Standard practice.** Replication should report the extracted quantity for each sample (P-13). (P-9, P-13, P-16)

**Strongest reading.** Flattened Hall curves are reproduced; a vanishing or minimal rho_xx and the degeneracy are not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: S. Fig. 1a,c,e,g
- **Would settle it:** Report sigma_xy and its step for A and C with measured dimensions.
- **Summary:** Hall flattenings recur; rho_xx has no 23 T minimum and the step height differs.

## Group B summary

- Verdicts: 6 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-06, B-09
- Registry changes made in this phase: none
