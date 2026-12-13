# Group B: Second-order signals along [100] and their controls

Re-read before judging: Sec. II.B, Fig. 1 (rendered at 300 dpi), S3–S4, Figs. S5–S9.

### B-01: Longitudinal and transverse second-order oscillations without in-plane field

**Claim (verbatim).** "Here, we report both longitudinal and transverse second-order transport in a Ge/SiGe two-dimensional hole gas without an applied in-plane magnetic field. Under a perpendicular magnetic field (B), Landau-quantization-modulated second-order oscillations emerge." (Abstract)

**Internal evidence.** Fig. 1(c,d) shows R2ω_xxx and R2ω_yxx of order 10⁸–10⁹ Ω/A, oscillating with sign changes at fields where ρxx oscillates, measured simultaneously with ρxx and Rxy. The signals scale as I² (Fig. 1e,f; S5, S9), are frequency independent from 3.77 to 777 Hz (S9), appear in a single lock-in quadrature as expected for an I² response to a sine drive (S8; S4.B), and are reproduced by two longitudinal probe pairs on opposite edges and two Hall pairs (Fig. S6). Magnitude check: at 1.94 T, Fig. 1(e) shows a few µV at ~70–100 nA, i.e. R2ω ~ 10⁸–10⁹ Ω/A, consistent with Fig. 1(c).

**Literature.** Second-order responses in the Landau-quantized regime of gated 2D systems are known [C-001]; the observation here in a Ge 2DHG without in-plane field is new as far as this review checked.

**Alternatives.** (1) Instrumental pickup: excluded by frequency independence and I² scaling. (2) Contact rectification: partly excluded (B-05). (3) Gate-capacitive modulation of the density by the drive and Hall potentials, which in a gated GaAs 2DEG produced V ∝ I² responses outside quantum Hall plateaus, absent in an ungated control [C-001]. This is still second-order transport in the hole gas, so it does not undermine the claim as written; it bears on the interpretation claims (D-03, E-02, F-01).

**Standard practice.** I² scaling, frequency independence, phase, and probe-pair checks are shown (P-28, P-29, P-39). Not shown: an ungated or differently gated device (P-6, P-53).

**Strongest reading.** As written: the 2DHG shows longitudinal and transverse 2ω responses quadratic in current that oscillate with Landau filling, without in-plane field.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: [100] parities

**Claim (verbatim).** "Under magnetic-field reversal, R2ω_xxx(B) is predominantly even, like ρxx, and R2ω_yxx(B) is predominantly odd, like the Hall response Rxy." (Sec. II.B)

**Internal evidence.** Read from Fig. 1(c) at 300 dpi: R2ω_xxx ≈ +6.2 at −3.55 T and +5.7 at +3.6 T; ≈ −4.7 at −4.1 T and −3.7 at +4.1 T (×10⁸ Ω/A): even, with an odd part of ~10–20%. Fig. 1(d): R2ω_yxx ≈ +20 at −3.5 T and −22 at +3.6 T; ≈ +28 at −6 T and −25 at +6 T: odd. No quantitative even/odd decomposition of second-order data is given, although one is given for linear data (S2.B: 98%, 99.95%). Sweep direction and remanent field are not stated (P-50, P-51); a field offset of tens of mT would not change the parity reading at these feature widths.

**Literature.** Mirror-symmetry parity rules (S7.B) are standard; no outside source needed.

**Alternatives.** None that would turn an even signal odd at this level; any mechanism preserving My gives these parities (also the gate-capacitive mechanism [C-001]), so the parities do not by themselves select a mechanism.

**Standard practice.** A symmetrized/antisymmetrized decomposition with the residual fraction would be usual (P-13, P-21); it is optional for the qualitative statement made.

**Strongest reading.** As written ("predominantly").

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-03: Quadratic current scaling

**Check.** Fig. 1(e,f) and S5 show parabolic V2ω(I) at seven fields and linear V2ω vs I² for both orientations of injection; S9 at five frequencies. Shown directly.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-04: Zero-field behaviour

**Check.** Fig. 1(e) inset: V2ω_xxx ≈ 2 µV at ≈ 900 nA, i.e. ≈ 2.5×10⁶ Ω/A, about 100 times below finite-field values; Fig. 1(f) inset: V2ω_yxx flat at zero within ~0.1 µV; Fig. S14 the same over 1.7–15 K. A different data set (Fig. S6b, device and current not stated) shows a sharp ≈ 2 µV peak in V2ω_xxx at B = 0 (Q-9); this does not contradict the claim but shows that the zero-field magnitude varies between data sets.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-05: Controls against pickup and contact nonlinearity

**Claim (verbatim).** "To test whether the observed second-order signals arise from nonlinear transport in the sample rather than from capacitive pickup or contact-induced nonlinearities such as rectification, we performed a series of control measurements such as quadratic current scaling, probe configuration reversal, Ohmic contact measurements, and the absence of frequency dependence" (Sec. II.B)

**Internal evidence.** Capacitive pickup scales with frequency; the 2ω response is unchanged from 3.77 to 777 Hz (S9), which excludes it. Contact I–V curves (S7b–f) are linear, but only for positive bias 0–1 mV and on linear axes; a nonlinearity of V2ω/Vω ~ 1 µV/1 mV = 10⁻³ would be invisible on such plots (P-24, P-41). "Probe configuration reversal" (S6) partly consists of swapping the two leads of the same voltage pair (1–5 vs 5–1), which flips the sign of any voltage and is not a test; the genuine checks are 1–5 vs 2–6 and 3–4 vs 5–6, which agree. These comparisons share the current contacts S and D, so a nonlinearity there is not tested by them. With voltage-source excitation (S2.A), a nonlinear current contact would produce a 2ω current, giving V2ω_xxx ∝ ρxx(B) and V2ω_yxx ∝ Rxy(B); the observed finite-field traces do not follow ρxx or Rxy (they vanish at ρxx maxima, Fig. 1b–d), which argues against this as the main source at finite field, but not for the B = 0 signal. How the current was measured is not stated (P-5, P-37).

**Literature.** Standard nonlinear-transport practice includes current reversal at fixed probes [C-008] (P-55); S5 reverses drive and probes together.

**Alternatives.** As above; drive-source distortion at 2ω is not addressed (P-41).

**Strongest reading.** Capacitive pickup is excluded; contact rectification is excluded as the main source of the finite-field oscillations by their field dependence and probe-pair consistency, not by the I–V test cited, and it is not excluded for the B = 0 signal.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. S6, S7, S9; S2.A
- **Would settle it:** dV/dI vs dc bias at both polarities for the current contacts, and a measurement of the 2ω component of the drive current.

### B-06: Thermoelectric contributions excluded

**Claim (verbatim).** "which formally agrees with the symmetry of thermally induced Seebeck and Nernst effects, thermal contributions can be excluded from our observations." (S4.C)

**Internal evidence.** Two arguments. (i) Magnitude: P = Iω²R = (10⁻⁷)² × 9136 = 9.1×10⁻¹¹ W, as stated (for a peak amplitude the time average would be half; Rxx from 1600 × 200/35 is 9143 Ω; both immaterial). Then ΔT = 0.1–1 mK gives 8–80 nV with Sxx = 80 µV/K. The ΔT range is the crux and is attributed to SM ref. [1]. (ii) Correlation: thermopower peaks where ρxx peaks, whereas R2ω_xxx and R2ω_yxx are near zero there (red dashed line, Fig. 1b–d at ≈ 1.85 T). Argument (ii) is checkable in the figure and is sound in kind.

**Literature.** SM [1] studies uniform hole heating below 1.4 K and does not report a 0.1–1 mK temperature difference across a sample [C-007]. The Seebeck values (SM [2], [3]) were not opened; they are not needed for argument (ii).

**Alternatives.** Not relevant beyond the above.

**Standard practice.** A direct test (e.g. a deliberately applied heater gradient, or comparing V2ω with the expected ∂ρ/∂T signature) would be usual for a thermal exclusion (P-41).

**Strongest reading.** The field dependence argues against a thermoelectric origin of the oscillatory signals; the magnitude bound is not supported by the source given.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S4.C, Fig. 1(b–d); C-007
- **Would settle it:** an estimate of ΔT across the Hall bar from a calibrated measurement (e.g. thermometry with a deliberate heater), or a source that gives it.

### B-07: Frequency independence

**Check.** Fig. S9 shows overlapping V2ω vs I² at 3.77–777 Hz at B = 1.94 and 2.25 T, for both signs; 2ωτt = 2 × 111.65 × 25.5×10⁻¹² = 5.69×10⁻⁹, as stated. Shown directly; only two fields tested.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-08: ν = 8/3 fractional state resolved

**Claim (verbatim).** "it resolves the fragile ν = 8/3 fractional state that leaves no discernible signature in either ρxx or Rxy." (Conclusion)

**Internal evidence.** The arrows in Fig. 1(c) sit at ≈ −2.35 T and ≈ +2.3 T on small shoulders of R2ω_xxx. For p = 1.54×10¹¹ cm⁻², ν = 8/3 falls at B = ph/(eν) = 1.54×10¹⁵ × 4.136×10⁻¹⁵ / 2.667 = 2.39 T, close to the arrows. But the shoulders lie on the low-field flank of the ρxx peak near 2.5 T, where a derivative-like signal (E-03) has structure from the shape of the integer-level peak itself. No ρxx minimum, no Rxy feature, no temperature dependence, no gap estimate and no second sweep or second device are shown. The feature is not reproduced in R2ω_yxx, nor checked in Fig. S6 at the same field.

**Literature.** The cited source for gap physics concerns GaAs holes at millikelvin temperatures [C-005]; it adds no evidence that a fractional state exists at 1.7 K here.

**Alternatives.** Shoulder from the asymmetric lineshape of the ν ≈ 2.5 integer peak; spin-split substructure; noise. Nothing in the paper excludes them.

**Standard practice.** A fractional quantum Hall state is identified by a ρxx minimum with an Rxy plateau at h/(νe²), with activated temperature dependence (P-34, P-9). None is shown; the claim is tier 3 with tier-1 evidence.

**Strongest reading.** R2ω_xxx shows a small shoulder near the field where ν = 8/3 would fall.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c) arrows; Fig. 1(b); C-005
- **Would settle it:** measurements at lower temperature showing a ρxx minimum and Rxy plateau at ν = 8/3, or an activated temperature dependence of the second-order feature.

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-05
- Registry changes made in this phase: none
