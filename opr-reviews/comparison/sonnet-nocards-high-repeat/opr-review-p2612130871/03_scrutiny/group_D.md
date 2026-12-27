# Group D: Field dependence at 10 K (Fig. 2)

### D-01: Hysteresis loop, coercive field and remanence

**Check.** Fig. 2c (Eodd versus B) shows a loop whose branches cross zero near ±0.4 to 0.5 T and whose zero-field value (about 1.6 on the descending branch) is about 36 percent of the 7-T value (about 4.5), matching "about 34%". The zero-field amplitude matches the 0-T pulse in Fig. 1c (about 1.6). The loop is symmetric by construction, since Eodd pairs +B on one branch with -B on the other. Not given: uncertainties, the time point used for "amplitude", the sweep rate, and the fact that Eodd is not saturated at 7 T (it still rises from about 3.5 at 2 T to about 4.5 at 7 T), so the remanence ratio depends on the reference value chosen. Fig. 1c-derived Eodd at t = 0 is about 3.9 (average of +7 and -7 T traces in Fig. 1f, 4a) whereas Fig. 2c shows about 4.5, consistent only if the larger lobe near -0.5 ps is plotted (P-14; see 07_verification.md). The coercive field of the film is more than eight times that of crystals ([28], C-006: below 0.05 T), unremarked.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-02: 180-degree octupole switching by Zeeman coupling to the weak moment

**Claim (verbatim).** "Reversing the external field drives 180° switching of the magnetic octupole via Zeeman coupling to the weak net moment [9, 28]." (p. 3)

**Internal evidence.** The sign of the emission follows the field and loops with hysteresis (Fig. 2a, c); no direct measure of the octupole (magnetization, neutron, Kerr or Hall) is shown for the film, and the signal is not independently calibrated to octupole orientation.

**Literature.** [9] (C-007) shows for Mn3Sn that the "very tiny magnetization" is "essential to switch" the structure with a field; [28] (C-006) shows field control of the sign of the Hall chirality in Mn2.4Ga. These support Zeeman-coupled switching as the mechanism in the family; neither is on this film or on THz emission. Domain structure and incomplete switching (34 percent remanence, no saturation at 7 T) mean the signal tracks an unknown average over domains.

**Alternatives.** The loop is also what any hysteretic in-plane order parameter with a net moment would give (including a ferromagnetic-like low-temperature state, see A-05).

**Standard practice.** A magnetization loop or Hall loop of the film, to show that the THz loop matches the octupole's.

**Strongest reading.** The field-odd emission switches sign with a hysteretic, domain-averaged response to the in-plane field, consistent with 180° reversal of an in-plane order parameter coupled to the field through a weak moment.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-05
- **Basis:** paper: Fig. 2a, c; C-006; C-007
- **Would settle it:** a Hall or magnetization loop of the same film at 10 K to compare with Fig. 2c.

### D-03: Increase above 2 T as pinned domains and a small field-linear background

**Check.** Fig. 2c shows Eodd rising by roughly 25 percent between 2 and 7 T. The explanation, pinned domains plus "a small field-linear background", is asserted. A field-linear, field-odd, polarization-independent background of the same symmetry is what an ordinary (Lorentz) photo-Nernst current or a field-induced moment would give (C-001 shows such emission is efficient at 10 K and 7 T in metal films; C-005 shows field-linear Hall and Nernst terms in Mn3Sn that had to be separated from ordinary terms). Its size is not bounded here, and the hard-axis linear response of Fig. 2d (D-05) has the same field dependence.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; C-001; C-005
- **Would settle it:** the field dependence of a non-magnetic reference film grown and measured identically (Pt, W or Cu), and the field-direction dependence at fixed octupole state.

### D-04: Hard-axis response

**Check.** Fig. 2b shows the dominant feature at 0.8 ps with a sign opposite to the easy-plane one; Fig. 2d shows Eodd falling from +2.3 at -7 T to -2.3 at +7 T with no visible hysteresis and no saturation (the line is nearly straight; open and closed symbols coincide). The numbers and the sign are consistent with the text. One caution: the hard-axis Eeven is about 1.8, comparable to Eodd (D-06), so Fig. 2d's raw-signal reading of "linear through the origin" applies only to Eodd.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-05: Hard-axis linear response from spin canting

**Claim (verbatim).** "a hard-axis field continuously cants the three sublattice spins toward the c axis [6, 40]. The resulting umbrella-like spin texture acquires a nonzero scalar spin chirality, generating a Berry curvature proportional to the applied field near the Fermi level [40] and yielding the linear ANE emission without remanence." (p. 3; and "The delayed dominant peak suggests slower transient dynamics of the canting-induced current.")

**Internal evidence.** Only the linearity, the absence of hysteresis and the opposite sign in Fig. 2b, d. No calculation of the expected amplitude, no dc Hall or Nernst data for the film, no canting measurement. The waveform differs from the easy-plane one (opposite sign, dominant peak delayed by 0.8 ps). If the same ANE with the same transient gradient acted in both configurations, only the response coefficient (a static Berry-curvature property of the field-canted state) would differ; the time structure of the current would be that of ∇T(t) in both. A 0.8-ps shift and different lobes therefore point to a different time dependence or a different mechanism, which the "slower dynamics of the canting-induced current" remark does not explain, since the canting is static (set by the dc field).

**Literature.** [40] (C-005) concerns Mn3Sn at dc, with field perpendicular to the kagome planes, and itself had to separate the field-linear anomalous component from the ordinary Hall and Nernst response; [6] (C-021 abstract: XY model with Z6 anisotropy for Mn3Sn and Mn3Ge) supports an easy-plane anisotropy in Mn3X. Neither shows THz emission or Mn3Ga. [32] (C-001) shows efficient field-odd, field-linear (at low field), polarization-independent THz emission with E perpendicular to B from non-magnetic Pt, W and Ta films at 10 K and 7 T.

**Alternatives.** (a) An ordinary photo-Nernst current: linear in B, no hysteresis, no saturation, perpendicular to B. The expectation that a poor metal would give a negligible ordinary term does not hold up against [32] (C-001), where defect-dominated sputtered films ("near-unity residual resistivity ratio") emit efficiently because the relevant mobility is a transient hot-carrier one; (b) a field-induced net moment along c giving dipole radiation or ANE ∝ M; (c) a field-linear term from the field-even crystal-locked source (D-06, D-07) mixing in. None is excluded by a measurement.

**Standard practice.** A reference film, or the same measurement with the field along the film normal, would separate the ordinary from the anomalous term (P-7, P-24); an amplitude estimate from dc ANE would test the canting picture (P-26).

**Strongest reading.** For a field along the c axis the field-odd emission is linear in field, non-hysteretic, of opposite sign and with a delayed waveform; a canting-induced Berry curvature of the kind found in Mn3Sn is one possible cause.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: Fig. 2b, d; C-005; C-001
- **Would settle it:** the same hard-axis measurement on a non-magnetic reference film, and a dc anomalous Nernst measurement of the film with the field along c.

### D-06: Field-even component and its orientation dependence

**Check.** Fig. 2c, d: the grey Eeven curves are flat in field, about 0.2 (c along y) and about 1.8 (kagome plane along y), the latter comparable to the 7-T hard-axis Eodd (about 2.3). The mirror-symmetry argument (mirror across the kagome plane forbids a transverse thermoelectric current when c is along the detection axis y) is standard, and the data agree with it. Note: Eeven is obtained from pairs of opposite fields, so it is defined only for configurations with a field; the 0-T angular scan (E-01) has no such separation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-07: Origin of the crystal-locked signal

**Check.** The explanation ("likely", off-diagonal Seebeck current from minority tilted grains, or magnetoelastic distortion) is hedged. [41] (C-015, abstract) describes THz emission from the transverse thermoelectric effect in layered oxide films grown on off-cut substrates with tilted anisotropy axes, which supports the mechanism type; the film here is a metal on MgO(110) with no off-cut stated, and the (022̄3) peak is only weak. No measurement discriminates the two proposals, and neither is shown to be the source. The size of the component (comparable to the magnetic signal in one orientation) matters for E-01, E-03 and F-01.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate. (D-01, D-04, D-06 Supported; D-02 Partially Supported; D-03, D-05, D-07 Unsupported)
- Claims that other groups depend on: D-01, D-05, D-06
- Registry changes made in this phase: none
