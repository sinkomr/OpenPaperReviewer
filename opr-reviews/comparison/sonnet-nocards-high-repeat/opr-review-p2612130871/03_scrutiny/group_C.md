# Group C: Mechanism

### C-01: Zero-field emission excludes the ordinary Nernst effect for that signal

**Check.** The Lorentz-force (ordinary) Nernst current is proportional to B and vanishes at B = 0, so a finite signal at 0 T (Fig. 1c; remanence 34 percent in Fig. 2c) cannot be Lorentz-driven. The claim is limited to the zero-field signal and is correct as worded. It does not address the field-odd signal at 7 T, where an ordinary Nernst term of the same symmetry is allowed (see C-05, D-03, D-05). In Fig. 1c the 0-T pulse in the easy-plane configuration has Eeven of about 0.2 (Fig. 2c), so the zero-field signal is predominantly the remanent odd part there.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: Demagnetization dipole radiation negligible

**Claim (verbatim).** "In Mn3Ga, because the nearly compensated 120° spin texture carries only a tiny net magnetization [27, 28], magnetic-dipole radiation from ultrafast demagnetization is negligible [38, 39]." (p. 2)

**Internal evidence.** Asserted. The film's net moment is not measured; no estimate of the demagnetization amplitude, of the expected dipole field, or of the ratio to the observed signal is given. THz amplitudes are in arbitrary units throughout (P-5, P-26).

**Literature.** [28] (C-006) reports about 0.05 µB per formula unit (0.04 at 10 K) for Mn2.4Ga, i.e. about 0.02 µB per Mn; [9] (C-007) calls about 2 mµB per Mn in Mn3Sn "very tiny". On that comparison the moment in Mn3Ga is roughly ten times larger per Mn (see 07_verification.md for the arithmetic). [27] (C-010) says only that the structure gives "a weak ferromagnetic phase with a small formula moment" and gives no value. [38] (Beaurepaire et al., ferromagnetic films) was not opened beyond its record (C-017, unverified) and [39] (C-016, abstract only) is on a single ferromagnetic Fe layer; neither concerns weak antiferromagnets. Prior work on Mn3Sn films ([22], C-008, abstract only) ascribed a field-dependent, kagome-orientation-dependent emission in part to "magnetic-dipole" radiation.

**Alternatives.** The same field- and angle-dependent signal could contain a dipole-radiation part from the in-plane net moment (rigidly tied to the octupole). Per [35] (C-003), demagnetization emission has a sign "independent with the film side and the pump direction", so the paper's sample-flip test (preserved polarity) does not distinguish it from a bulk ANE.

**Standard practice.** A quantitative estimate or a measurement that separates the two (for example thickness dependence; magnetization from M(H); a pump-direction reversal) accompanies the exclusion of demagnetization emission (P-7, P-22, P-26).

**Strongest reading.** The net moment of Mn3Ga is small relative to a ferromagnet; that its dipole radiation is negligible compared with the observed field-odd emission is not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2, no estimate; C-006; C-007; C-003
- **Would settle it:** the net moment of the film (M(H) at 10 K) with an estimate of the dipole-radiation amplitude, or a pump-direction-reversal and thickness series.

### C-03: Octupole-driven bulk ANE and Eq. (1)

**Claim (verbatim).** "Instead, the cluster magnetic octupole K breaks time-reversal symmetry and induces a large Berry curvature, driving a bulk ANE [3, 9, 11]. The resulting transverse charge current jc (t) follows jc (t) ∝ ∂zT (t) (ẑ × K)." (p. 2)

**Internal evidence.** Eq. (1) is a symmetry-allowed form (an axial vector octupole combined with a thermal gradient gives a current along ∇T × K for an isotropic response). The paper does not measure the dc anomalous Nernst effect of this film, does not estimate the transient gradient or the current amplitude, and does not comment on the strong anisotropy of the response of Mn3Ga ([43], C-002, notes a Hall response "dominated by the σzx component") which a cross product assumes away.

**Literature.** [9] (C-007) demonstrates the large dc ANE tied to the chiral order in Mn3Sn; [11] (C-012, abstract) is an ab initio calculation of the ANE in Mn3X including Mn3Ga (a separate erratum record exists, not read); [3] (C-013, abstract) gives the cluster-octupole theory. Together they support the framework for the family; none measures THz emission or the film.

**Alternatives.** Same symmetry from the net moment locked to the octupole (see E-06), from a photo-induced anomalous-Hall-type current, or from ordinary photo-Nernst (see C-05).

**Standard practice.** Quantitative comparison of the observed amplitude with the dc ANE coefficient and an estimated ∇T (P-26).

**Strongest reading.** Eq. (1) is the symmetry-allowed form for an ANE-type current in the Mn3X family; applying it to the film's emission as the dominant term is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: p. 2 Eq. (1); C-007; C-012; C-013
- **Would settle it:** dc anomalous Nernst and Hall measurements on the same film and an amplitude estimate from them.

### C-04: Polarization orthogonal to gradient and octupole

**Check.** Follows from Eq. (1) and Maxwell's equations for a transient current in a thin film: E ∝ ∂j/∂t, with j along ∇T × K. It is a consequence of the model, not an independent assertion.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-05: Symmetries identify a bulk ANE driven by a longitudinal gradient

**Claim (verbatim).** "Pump-polarization, field-reversal, and sample-flipping symmetries identify a bulk anomalous Nernst current driven by a laser-induced longitudinal thermal gradient." (Abstract)

**Internal evidence.** Fig. 1e (pump-polarization independence), Fig. 1f (field reversal inverts; sample flip preserves polarity) and the Ey-orthogonal-to-K geometry of Fig. 3. These establish that the emission is field-odd, polarization-independent, and unchanged by flipping the film, and that it carries the symmetry of Eq. (1). They exclude interfacial ISHE and AHE-type sources (B-06) and polarization-dependent nonlinear terms (B-04). In the easy-plane configuration the non-hysteretic, field-linear part of Eodd above 2 T (about 1 of 4.5 units, roughly a quarter of the 7-T signal; Fig. 2c) bounds any ordinary-Nernst-type contribution to that fraction, so the dominant easy-plane signal is magnetic-order dependent (hysteretic, saturating); in the hard-axis configuration no such bound exists. The tests are silent on the following ordinary candidates that have the same symmetries: (a) magnetic-dipole radiation from demagnetization, unchanged by sample flipping per [35] (C-003); (b) an ordinary (Lorentz) photo-Nernst current in a film in the bulk-gradient regime: it is field-odd, polarization-independent, linear in B, perpendicular to B, and unchanged by the flip, and the same group has shown it to be efficient in metal films at 10 K and 7 T ([32], C-001); (c) a net-moment (not octupole) ANE.

**Literature.** [35] (C-003) says the ANE and demagnetization contributions are separated by reversing the pump direction as well as flipping the sample, and by a thickness series; the paper does neither. The photo-Nernst study [32] (C-001) shows polarity reversal on flipping only in thin films; in a thick film its sign would be preserved, as here. No source cited gives the ANE coefficient of Mn3Ga films.

**Alternatives.** (a)-(c) above plus a non-magnetic thermoelectric term, which the paper itself finds at a comparable size in one orientation (D-06).

**Standard practice.** A quantitative amplitude comparison with the dc ANE, a pump-direction reversal, a thickness or fluence series (P-22, P-23, P-24, P-26).

**Strongest reading.** The emission is a magnetic-order- and field-dependent, bulk-gradient-driven transverse thermoelectric current; its attribution to the anomalous Nernst effect of the octupole rather than to dipole radiation from the moment locked to it, or to an ordinary Nernst component at 7 T, is consistent with, but not established by, the symmetry tests shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-07, C-02, C-03
- **Basis:** paper: Fig. 1e-f; C-003; C-001
- **Would settle it:** a pump-direction reversal and a thickness series, and a dc anomalous Nernst measurement of the same film to calibrate the expected amplitude.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate. (C-01, C-04 Supported; C-03, C-05 Partially Supported; C-02 Unsupported)
- Claims that other groups depend on: C-02, C-03, C-05
- Registry changes made in this phase: none
