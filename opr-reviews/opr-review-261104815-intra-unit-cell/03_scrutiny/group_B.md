# Group B: Josephson origin of the zero-bias feature

### B-01: zero-bias enhancement grows with junction conductance

**Claim (verbatim).** "As the junction conductance, 1/RJ, increases, a pronounced zero-bias enhancement emerges and grows in intensity, as highlighted in the inset of Fig. 1(c)." (p2 R)

**Internal evidence.** Fig. 1(c) inset shows, at one location, a zero-bias peak that is absent at the lowest junction conductances and rises to ~38 nS at 1/R_J = 5 µS, standing above a background of ~15–20 nS at ±0.3 mV. Seventeen setpoints from 10 to 150 nA are shown. The peak is clearly resolved at the higher conductances; the modulation (200 µV) is comparable to the peak half-width, so the peak shape is resolution-limited but its presence is not in doubt (P-18). Only one location and one tip are shown (P-11, P-15).

**Literature.** The same kind of zero-bias feature, growing as R_N decreases, is the standard STM signature of phase-diffusive pair tunnelling in [31] and in Randeria et al. [C-002, C-006]; the independent Bi2212 data in [46] show a comparable zero-bias Josephson signal [C-004].

**Alternatives.** A zero-bias peak could also arise from a tip with a sub-gap state or a tip that has lost its Pb cluster; the hard gap with edges at ±1.4 mV in the same spectra argues against this. Thermal quasiparticles in the tip are negligible at 1.6 K for a 1.4 meV gap.

**Standard practice.** A single-point series is the usual first test. Repetition with another tip would be good to have (P-15) but is not required for the observation itself.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(c) and inset; C-002; C-006

### B-02: in the phase-diffusive regime g0 ∝ Ic²

**Check.** The Ivanchenko–Zil'berman form used by [31], I(V) = Ic,0² Z_env V / 2(V² + Vp²), gives a zero-bias slope proportional to Ic² [C-002]; Randeria et al. state that "the differential conductance at zero bias dI/dV (V = 0) [is] proportional to the square of the intrinsic Josephson critical current" [C-006]. The cited result is applied within its conditions (small-capacitance STM junction, EJ < kBT), which the paper asserts but does not quantify for its junction.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-03: g0 approximately linear in 1/R_J²

**Claim (verbatim).** "the measured zero-bias conductance exhibits an approximately linear dependence on the inverse square of the junction resistance; the solid line is a linear fit constrained through the origin." (p3 R)

**Internal evidence.** Fig. 1(d) shows 17 points from 1/R_J² ≈ 0 to 25 µS² with a through-origin line. Reading the points off the figure and fitting a power law to those above 1.8 µS² gives g0 ∝ (1/R_J)^1.8; the points between 5 and 10 µS² lie systematically 1.5–2.5 units above the line and the highest points slightly below it. So the dependence is close to, but slightly weaker than, quadratic; "approximately" is accurate. No residuals, uncertainties or alternative fits are given (P-20, P-21). Units: Fig. 1(d) labels g0 in µS, while the inset of Fig. 1(c) (same data) and Fig. 2 give g0 in nS with matching magnitudes (≈38 nS at 1/R_J = 5 µS; ≈12.5 nS at 85 nA, i.e. 1/R_J² ≈ 8 µS², where the Fig. 1(d) line gives ≈12.5). The µS label is a labelling error (P-3); it changes no conclusion.

**Literature.** A quadratic dependence is the expected scaling [C-002, C-006].

**Alternatives.** g0 as plotted is the raw zero-bias conductance; a quasiparticle component linear in 1/R_J would pull the exponent below 2, which could account for the slight sub-quadratic trend. The paper does not test a linear-plus-quadratic form.

**Standard practice.** A free-exponent or two-term fit with residuals would be expected for a claim resting on a scaling exponent (P-20); here the claim is only "approximately", which the data meet.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(c) inset, Fig. 1(d); values read from the figure

### B-04: consistent with phase-diffusive Josephson tunnelling; supports Cooper-pair origin

**Claim (verbatim).** "This behavior is consistent with phase-diffusive Josephson tunneling and provides further support for the Cooper-pair tunneling origin of the zero-bias enhancement." (p3 R)

**Internal evidence.** B-01 and B-03: a narrow zero-bias peak inside the tip gap that scales close to 1/R_J². The magnitude is plausible: at 85 nA the junction is ~0.35 MΩ, similar to the R_N range in which [31] saw phase-diffusive pair current.

**Literature.** [31] established pair tunnelling in STM with I(V) fits at µV bias, the R_N independence of the gap edge (no self-heating), and microwave response [C-002]; Randeria et al. compared extracted Ic with the Ambegaokar–Baratoff value [C-006]. The independent Bi2212 data in [46] show a similar signal with controls on s-wave Pb [C-004].

**Alternatives.** (i) Quasiparticle tunnelling: scales as 1/R_J, not 1/R_J², and is gapped at zero bias by the Pb tip; excluded by B-03. (ii) Andreev processes: also second order in transmission, but in Pb-tip junctions they appear at ±ΔPb rather than as a narrow zero-bias peak [C-006]; not excluded by a separate test, but the peak shape argues against them. (iii) Self-heating: the gap edge in Fig. 1(c) stays at ±1.4 mV as current rises, which argues against heating, though the paper does not make the point.

**Standard practice.** The ad hoc item P-26 asks for an independent Josephson test (µV-scale I(V), temperature or field dependence, Ic R_N vs expectation, or a normal-tip control, P-5). None is shown. For the claim as worded ("consistent with", "further support") the scaling suffices.

**Strongest reading.** As written: the data are consistent with, and support, a pair-tunnelling origin.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c,d); C-002; C-006; C-004

### B-05: Josephson response "established"

**Claim (verbatim).** "Having established the Josephson tunneling response in Pb-doped Bi2212, we next investigate its spatial variation within the crystallographic unit cell." (p3 R)

**Internal evidence.** The establishing evidence is one R_J series at one location (Fig. 1), whose interpretation the paper itself states as "consistent with" (B-04). No second test of pair tunnelling is presented.

**Literature.** As for B-04 [C-002, C-006].

**Alternatives.** As for B-04; none is positively excluded by a dedicated measurement.

**Standard practice.** "Established" in JSTM normally rests on more than one signature (P-26, P-5, P-7).

**Strongest reading.** The Josephson origin is supported and likely, not established: "the zero-bias peak is consistent with phase-diffusive pair tunnelling".

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1; C-002; C-006
- **Would settle it:** I(V) at µV bias fitted to the phase-diffusion form at several R_J, or the zero-bias peak's disappearance above the Pb Tc, at the same location.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04 (for A-03, C-10, E-01)
- Registry changes made in this phase: none
