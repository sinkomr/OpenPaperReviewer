# Phase 3: Group B, Frequencies and angle dependence

### B-01: Oscillations above 2 T in torque

**Check.** Oscillations are visible by eye in Fig. 2(a) and its inset and repeat in magnetization on three crystals (Fig. 5).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a)
- **Summary:** Visible in the raw and subtracted torque.

### B-02: Two major frequencies

**Claim (verbatim).** "Quantum oscillation measurements identify two major dHvA frequencies: Fα ≈ 20 T and Fβ ≈ 200 T" (Abstract; Figs. 5, 6)

**Internal evidence.** FFTs of S1–S3 magnetization show peaks near 19 and 204 T (Fig. 5b); Table I gives 18.6–21.0 and 203–204 T. The values are the H∥ab ones; the abstract omits the orientation, and at H∥c they are 11 and 361 T.

**Literature.** An independent dHvA study of a nearly stoichiometric Lu crystal (y = 0.00, x = 0.004) with B∥[100] shows peaks near 25, 120 and 220 T in Fig. 8(a) (read by eye) [C-002]. The low and high ones agree roughly; a third is stronger there.

**Alternatives.** Noise or background residue is excluded for these two by repetition across crystals and by temperature damping (Fig. 6). Further frequencies near 40 and 110–120 T are visible (Figs. 3c, 5b) and are treated in B-08.

**Standard practice.** Met for H∥ab.

**Strongest reading.** Two dominant frequencies near 20 and 204 T for H∥ab.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 5, 6; Table I; C-002
- **Summary:** Both appear in magnetization of three crystals with H∥ab.

### B-03: Frequencies across samples

**Claim (verbatim).** "Two dominant frequencies, Fα = 19 T and Fβ = 204 T, are observed in all samples" (Sec. III, p. 5; Fig. 5(b))

**Internal evidence.** In Fig. 5(b) the low peak sits at 18.2–18.9 T in all three crystals (read at 600 dpi), which matches the sentence. Table I gives Fα = 18.60(2), 20.98(5), 19.75(7) T for S1–S3, spread 2.4 T, against quoted uncertainties of 0.02–0.07 T. Fβ spreads over 1.25 T.

**Literature.** Not a literature point.

**Alternatives.** Different windows, a small misorientation (Fα changes near θ = 90° only slowly) or real doping differences; the paper does not discuss any.

**Standard practice.** Uncertainties should cover sample-to-sample scatter or the scatter be stated (P-3, P-8).

**Strongest reading.** Both frequencies recur in all three crystals; Fα is near 19 T in Fig. 5(b) but 21.0 T for S2 in Table I.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I; Fig. 5(b)
- **Would settle it:** FFTs of the three crystals with identical windows and a stated peak-position uncertainty.
- **Summary:** Fig. 5(b) shows about 19 T in all three crystals, but Table I gives 18.6–21.0 T with much smaller uncertainties.

### B-04: Three-sample consistency in both techniques

**Claim (verbatim).** "the frequencies observed in both torque and magnetization measurements are consistent across three samples" (Sec. IV, p. 10)

**Internal evidence.** Figs. 2–4 are all “Sample S1”. Page 5 says magnetization confirmed the torque result of S1 on three crystals.

**Literature.** Not a literature point.

**Alternatives.** The sentence may mean that the two techniques together agree over three crystals. No torque data for S2 or S3 are shown or mentioned, but the paper does not say torque disagreed on them.

**Standard practice.** Samples behind each result should be listed correctly (P-11).

**Strongest reading.** Magnetization frequencies agree across three crystals; torque was reported for one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3 and 4 captions; Sec. III, p. 5
- **Would settle it:** Torque data for S2 and S3, or a corrected sentence.
- **Summary:** Magnetization agrees across three crystals; torque is shown for S1 only.

### B-05: VSM agrees with torque

**Claim (verbatim).** "are consistent with those derived from the torque measurements." (Sec. III, p. 5; Fig. 4)

**Internal evidence.** VSM and torque agree at 90° within a few tesla and for Fα at 0°. At 0°, Fβ is about 390 T in torque and 360 T in VSM (Table I: 360.36(6) T), far outside the plotted error bars.

**Literature.** Not a literature point.

**Alternatives.** Torque vanishes by symmetry for an extremum along c, so the θ = 0 torque signal is weak (Fig. 3a); the 8–14 T window also resolves only about 1/(1/8 − 1/14) ≈ 19 T.

**Standard practice.** The disagreement should be stated (P-8).

**Strongest reading.** Agreement except for Fβ at θ = 0.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(b); Table I
- **Would settle it:** Torque at a few degrees either side of c, fitted jointly with the VSM point.
- **Summary:** At θ = 0 the β values differ by about 30 T (8 %).

### B-06: Ellipsoidal pockets from angle dependence

**Claim (verbatim).** "their angular dependence is consistent with ellipsoidal Fermi surface (FS) pockets." (Abstract; Fig. 4)

**Internal evidence.** Fα(θ) follows the drawn curve within about 0.5–1 T. For Fβ the torque points at 30° (289 T) and 150° (317 T) differ by 28 T, about 14 T either side of the curve, although symmetry makes them equal; 45° and the mirror of 130° (plotted at 50°) are equal where the curve differs by about 10 T, which suggests angle errors of a few degrees or understated error bars. From about 50° to 130° a cylinder fits Fβ as well as the ellipsoid or better. The points at 0–45° do rule a simple cylinder out; the 15° one comes from a weak signal (Fig. 3c).

Calculation: for one ellipsoidal pocket with a single dispersion, the cyclotron mass scales with orientation as the area does (at fixed energy m_c ∝ dA/dE). For α, m(ab)/m(c) = 0.088/0.052 = 1.69 against F ratio 19.75/11.01 = 1.79: consistent. For β, m(ab)/m(c) = 0.28/0.22 = 1.27 ± 0.12 against F ratio 204.2/360.4 = 0.57: opposite in sense. The paper notes the mismatch and does not follow it up.

**Literature.** A published abstract by an overlapping group, 41 T torque with polar and azimuthal rotation, reports multiple branches up to about 2500 T, frequencies nearly independent of azimuth and a quasi-two-dimensional Fermi surface [C-007]. Only the abstract was read; it does not say how the 20 and 200 T branches behave. Its azimuth independence would itself be compatible with a surface of revolution about c.

**Alternatives.** A warped cylinder (finite along part of the angle range), several pockets at M rotated by 60° whose H∥ab frequencies depend on azimuth, or a misassigned β peak at H∥c. The azimuth of H∥ab is not stated.

**Standard practice.** Measurements at two azimuths and a mass at an intermediate angle would be expected (P-14).

**Defence.** “Consistent with” is modest, the data follow both curves to within about 15 T, and the paper reports the β mass anisotropy (p. 7). It does not reconcile that mass anisotropy with the areas, and one ellipsoidal pocket cannot give both.

**Strongest reading.** The 20 T branch varies as a closed anisotropic pocket would within the ac plane measured. The 200 T branch is not shown to be a three-dimensional ellipsoid.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4; Table I; C-007
- **Would settle it:** Fβ and its mass at finely spaced θ near c and at two azimuths.
- **Summary:** α behaves as an anisotropic pocket; β’s angle curve fits only roughly and its masses change opposite to its areas.

### B-07: Printed ellipsoid parameters

**Claim (verbatim).** "The best fits yield F0 = (10.14 ± 0.11) T and ϵ = (4.08 ± 0.15) for Fα" (Sec. III, p. 5)

**Internal evidence.** Calculation: F(90°) = F0·√ε = 10.14 × √4.08 = 20.48 T; F(0°) = 10.14 T. The curve in Fig. 4(a), read at 400 dpi, runs from 10.55 to 19.0 ± 0.1 T (ε ≈ 3.25). The β parameters give 202 and 389 T against about 206 and 386 T read, within reading error.

**Literature.** Not a literature point.

**Alternatives.** A different formula or a different fit from the one plotted.

**Standard practice.** Reported fits should reproduce their curves (P-9).

**Strongest reading.** The α curve in the figure is a reasonable description; the printed numbers are not that curve.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III formula, p. 5; Fig. 4(a)
- **Would settle it:** Corrected fit parameters, or the fitted function as used.
- **Summary:** The printed parameters give 20.5 T at 90°; the plotted curve gives 19.0 T.

### B-08: Third frequency near 41 T

**Claim (verbatim).** "A small peak around 41 T is also observed at a few angles; however, the amplitude of this peak is weak, and the signal is largely dominated by Fα and Fβ" (Sec. III, p. 4)

**Internal evidence.** In Fig. 3(c) the peak is present in all nine traces; at 15° it dwarfs the starred Fβ peak, and at 0° and 90° it is comparable. Another peak near 120 T appears at 75° and 90°.

**Literature.** [C-002] reports a third branch near 120 T in a Lu crystal.

**Alternatives.** Background residue: the 8–14 T window holds 45 × (1/8 − 1/14) ≈ 2.4 periods, where an imperfect second-order background or the low-frequency pocket can leak.

**Standard practice.** Show the spectrum for other windows and backgrounds (P-6).

**Strongest reading.** α and β are the features tracked with angle; an unexplained feature of similar size is also present.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(c)
- **Would settle it:** FFTs for several windows and background orders.
- **Summary:** A 40–50 T peak appears at every angle and exceeds Fβ in some traces.

### B-09: Landau-fan frequencies agree with FFT

**Check.** Extremum spacing read from Fig. 8(a,d) gives about 19 and 203 T, matching the FFT values.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8; Fig. 5(b)
- **Summary:** Slopes match the FFT peaks.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-06
- Registry changes made in this phase: none
