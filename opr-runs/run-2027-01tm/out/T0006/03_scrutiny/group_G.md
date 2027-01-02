# Group G: Hall transport

### G-01: Carrier type

**Check.** The sign change of the fitted R0 is shown. With several bands crossing EF (Fig. 9) R0 depends on densities and mobilities together, and near TC the high-field slope still contains a field-dependent anomalous term.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4 inset
- **Would settle it:** A two-band fit, or R0 described as an effective coefficient.
- **Summary:** The sign change of R0 is shown; in a multiband metal it need not mean a carrier switch.

### G-02: Carrier density

**Check.** Fig. 5a shows the values (the minimum magnitude, about 3.9×10^21, is at 40 K rather than 50 K, where it reads 4.2×10^21). n = 1/(R0 e) assumes one band. A 6.4-fold change with temperature in a metal indicates band compensation, not a real change of filling. No uncertainties.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a
- **Would settle it:** Multiband analysis with uncertainties.
- **Summary:** These are single-band effective densities that vary 6-fold with temperature.

### G-03: Scaling exponent

**Check.** The slope is reproduced from the plotted points (about 1.8). Nagaosa et al. [C-011] state that side jump is independent of the scattering time and so hard to distinguish from the intrinsic term. The fit covers a window (about 15-40 K) and has no uncertainty. Supported: a dominantly ρxx^2-like term.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b; C-011
- **Would settle it:** Vary residual resistivity independently of temperature.
- **Summary:** β near 2 disfavours skew scattering but cannot separate intrinsic from side-jump.

### G-04: Skew scattering

**Check.** With ρxx0 = 17.6 µΩ cm the skew term is 0.42 µΩ cm: about 6 % of ρA at 40 K, but about half of the 0.75 µΩ cm at 15 K. A least-squares line through the six plotted points against ρxx^2 gives intercept 0.56 µΩ cm and slope 990 S/cm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c
- **Would settle it:** State that skew scattering is small only at the higher temperatures.
- **Summary:** The skew term is small at 40 K but about half the signal at the lowest points.

### G-05: Intrinsic anomalous Hall conductivity

**Claim (verbatim).** "the value of σxy int turns out to be 990 S/cm, which is 93 % of total σxy A at T = 40 K" (Sec. IV.D, p. 6; Abstract)

**Internal evidence.** A straight-line fit of ρA to ρxx^2 on the six plotted points reproduces 990 S/cm. The points curve systematically about it (up to 0.4 µΩ cm). Refitting by eye-read values: the upper four points give about 900 S/cm, the lower three about 1350 S/cm. ρA/ρxx^2 point by point runs from about 1030 to 1510 S/cm. No uncertainty is quoted, and the temperature window is not stated.

**Literature.** The scaling cannot separate intrinsic from side-jump terms [C-011]; the paper estimates side jump at 4 S/cm (G-06).

**Alternatives.** M and the electronic structure change between 15 and 40 K, across the 42 K region, so the coefficients need not be constant. The sample is polycrystalline, so 990 S/cm is an orientational average.

**Standard practice.** Fit window, uncertainty and residuals (P-3, P-11, P-22).

**Strongest reading.** The ρxx^2-scaling conductivity is of order 1000 S/cm, with an uncertainty of some tens of percent.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c, Fig. 6c
- **Would settle it:** Quote the fit window and uncertainty, and the result for other windows.
- **Summary:** 990 S/cm follows from the six points but shifts by tens of percent with fit window.

### G-06: Side jump negligible

**Check.** (e^2/ha) × 0.01 = 4.1 S/cm is recomputed correctly, using the generic ε_SO/E_F ≈ 0.01 that [48] uses [C-006]. The heuristic carries large uncertainty for Nd 4f/5d states. Supported: the data are compatible with a mainly Berry-curvature origin.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-006
- **Would settle it:** A first-principles side-jump estimate or disorder-controlled scaling.
- **Summary:** The side-jump figure is an order-of-magnitude rule, not a measurement.

### G-07: Maximum anomalous Hall conductivity

**Claim (verbatim).** "The maximum (AHC) was found to be 1170 Ω−1 -cm−1 at 30 K" (Sec. IV.D, p. 8; Abstract; Sec. V)

**Internal evidence.** The inset of Fig. 6c gives σA of about 1.18×10^3 S/cm at 20-30 K, and the 30 K curve reaches the same at 9 T. Dividing ρA (Fig. 4 inset) by zero-field ρxx^2 gives larger values (about 1.3-1.5×10^3), within what magnetoresistance and reading error can cover. No uncertainty is given; geometric-factor uncertainty in a bar sample is not stated.

**Literature.** Comparison compounds are treated under G-15.

**Alternatives.** A geometric-factor error scales σ directly; it does not create the signal.

**Standard practice.** Uncertainty from sample dimensions (P-5).

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6c
- **Summary:** Fig. 6c shows about 1.16-1.18×10^3 S/cm at 20-30 K.

### G-08: Scaling coefficient SH

**Check.** The sample is one, so impurity scattering was not varied. Slopes read from Fig. S4 differ by about 10-15 % between 25 K and 50 K; SH values per temperature and the unit conversion are not given. Both axes are divided by H, which makes a straight line easy to obtain.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. S4
- **Would settle it:** Tabulate SH(T) and compare samples of different residual resistivity.
- **Summary:** Constancy over temperature does not test impurity dependence, and SH values are not tabulated.

### G-09: Topological Hall resistivity

**Claim (verbatim).** "the maximum value of ρT xy ∼ -3.9 µΩ-cm for Nd4Sb3" (Sec. IV.D, p. 7; Abstract; Sec. V)

**Internal evidence.** The residual is ρxy - R0H - RS M, with M from a separate VSM measurement. Neither specimen's shape, the field orientation nor any demagnetization correction is stated. In Fig. 6a ρxy is the M-based curve stretched along H by about 2. At 50 K, µ0Ms ≈ 0.44 T (7.8 µB per 208 Å^3), comparable to the field range of the residual. Reviewer calculation on values digitized from Fig. 6a: evaluating the M-based curve at H - ΔN µ0M with one fitted number, ΔN = 0.41, reproduces measured ρxy from 0.05 to 1 T with r.m.s. 0.2 and maximum 0.4 µΩ cm, against a residual of up to 3.9. The peak residual is also a nearly constant 0.32-0.41 of ρA from 25 to 65 K.

**Literature.** Fe3Sn2 [39] and MnSi [55], both cited for comparison, correct for demagnetization before extracting the term [C-001] [C-002].

**Alternatives.** Demagnetization mismatch (not excluded; reproduces the data). Two anomalous Hall components from different grains or bands (not excluded). A real scalar-chirality term (not needed to fit 50 K).

**Standard practice.** M on the Hall specimen itself, same field direction, or both on the internal field (P-24).

**Strongest reading.** A low-field difference exists between the Hall curve and a scaled magnetization curve from another measurement; it has not been shown to be topological.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a, Fig. 6b, Fig. 4 inset; C-001; C-002
- **Would settle it:** Measure M on the Hall bar with H along the Hall-measurement direction, or correct both to internal field, and recompute the residual.
- **Summary:** One fitted demagnetization-type field shift reproduces most of the 50 K residual, and the paper states no correction.

### G-10: Temperature range of the residual

**Claim (verbatim).** "The pronounced THE develops in the same low-temperature regime in which Nd4Sb3 undergoes spin reorientation and departs from the predominantly collinear FM state." (Sec. IV.E.2, p. 10)

**Internal evidence.** Fig. 6b: peak magnitudes about 0.9, 1.55, 2.3, 3.1, 3.9, 3.7, 3.4, 2.1 µΩ cm at 25, 30, 35, 40, 50, 60, 65, 70 K. The text itself puts the maximum at 50 K. The reorientation is at 42 K.

**Literature.** Not needed.

**Alternatives.** The residual follows ρA(T), which peaks near 60 K, as an anomalous-Hall-related artefact would.

**Standard practice.** Compare the H-T region of the residual with the measured magnetic phase boundaries (P-14).

**Strongest reading.** The residual is present below 42 K, where it is smaller than above.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6b, Fig. 2a
- **Would settle it:** Same measurement as for G-09.
- **Summary:** The residual peaks at 50 K and is still large at 65 K, above the 42 K reorientation.

### G-11: Comparison with other materials

**Check.** Opened: Fe3Sn2 0.875 µΩ cm [C-001]; MnSi 4.5 nΩ cm [C-002]; Fe3GeTe2 2.04 µΩ cm, a planar geometry [C-003]. The cited Fe5Sn3 work reports anomalous Hall effect and no topological term in the preprint or published abstract [C-004]. MnGe and Mn3Ga values were not reached [C-005] [C-013]. The comparison also needs G-09.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** G-09
- **Basis:** paper: p. 7; C-001; C-002; C-003; C-004
- **Would settle it:** Give the numbers compared and cite the Fe5Sn3 topological Hall work.
- **Summary:** Holds for the opened values; the cited Fe5Sn3 paper is an anomalous Hall study.

### G-12: Anomalous Hall angle

**Check.** The inset of Fig. 6c peaks at about 10 % at 50 K, with about 9.6 % at 60 K; ρA/ρxx from Figs. 4 and 2d gives about 9-10 %. The size is right; peak value and position differ from the text.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 6c inset
- **Summary:** The plot peaks near 10 % at 50 K.

### G-13: Hall angle criterion

**Check.** A Hall angle depends on both σA and the carrier scattering; a large value is suggestive but examples of topological materials with large angles do not set a threshold that diagnoses Berry curvature. No source for the criterion is given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7
- **Would settle it:** A source that derives or surveys such a threshold.
- **Summary:** No such threshold is established by the examples listed.

### G-14: Quoted Hall angles

**Check.** Co2MnAl: tan ΘH = 0.21 [C-007], supported. The published full text of [48] contains no anomalous Hall angle [C-006]. The Fe3GeTe2 value is not in the preprint of [53] [C-003]. The error does not affect any conclusion.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-006; C-007; C-003
- **Would settle it:** Cite the work that reports the Co3Sn2S2 angle.
- **Summary:** [48] as opened states no Hall angle; the Co2MnAl value is supported.

### G-15: Comparison with Gd4Sb3

**Check.** Han et al. report an intrinsic value of about 233 S/cm for polycrystalline Gd4Sb3 (abstract) [C-009], about a fifth of the value here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-009; paper: Fig. 6c
- **Summary:** The Gd4Sb3 abstract gives about 233 S/cm.

## Group G summary

- Verdicts: 2 Supported, 9 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: G-02, G-05, G-09
- Registry changes made in this phase: none
