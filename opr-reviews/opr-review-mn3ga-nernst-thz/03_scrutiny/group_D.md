# Group D: Azimuthal dependence

Values below are read from Fig. 3 rendered at 300 dpi.

### D-01: Zero-field 360° pattern from the remanent octupole

**Claim (verbatim).** "At 0 T, the octupole in the remanent state rotates with the crystal and produces sinusoidal 360◦-periodic variations in both THz signals with a phase difference of about 90◦ (Fig. 3a)." (p3R; Fig. 3a)

**Internal evidence.** Fig. 3a shows Ex and Ey following sinusoids with a 360° period. Ey is extremal near φ ≈ 30° (about -1.75 a.u.) and 215° (about +1.65); Ex peaks near 115° (about +1.1) and is minimal near 285° (about -1.55). The phase difference is about 100°, consistent with "about 90°". Three points are not addressed. (1) At 0 T no field-odd decomposition is possible, so the raw signal includes the crystal-locked Eeven, which the paper says changes sign under a 180° rotation (D-04) and is therefore also 360° periodic and rotates with the crystal; at φ = 90° it is reported comparable to the 7-T Eodd (C-08), larger than the remanent signal. The 0-T pattern is not decomposed into the two parts. (2) The pattern is offset by about 25-30° from the orientation drawn above the plot (octupole along -x at φ = 0, which predicts Ey extremal and Ex zero at φ = 0; measured Ex crosses zero near 20-25°). (3) Ex and Ey amplitudes differ (about 1.3 vs 1.7 a.u.) with no stated cross-calibration of the two channels (P-46). Also, if the Fig. 2d Eeven (about 1.8 a.u.) were taken at the same delay as Fig. 3, Ey at φ = 90° would be near +1.8 a.u. rather than the about -0.4 a.u. plotted; the delays used for "peak amplitude" are not stated (P-9), so this cannot be resolved from the paper. The field history before the 0-T scan (which remanent state) is not stated (P-36).

**Literature.** Not needed beyond Eq. (1).

**Alternatives.** The crystal-locked field-even signal (C-09) rotating with the sample; a φ-zero calibration offset; differences in channel sensitivity.

**Standard practice.** Separating the magnetic part at zero field would need the scan repeated after saturating in the opposite direction, with the difference taken (P-11, P-36).

**Strongest reading.** At 0 T, after magnetizing, both polarization components vary sinusoidally with 360° period and about 100° relative phase; the part due to the remanent octupole is not isolated from the crystal-locked signal.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Fig. 2d, p3R
- **Would settle it:** Zero-field azimuthal scans after +7 T and after -7 T saturation, with the difference and sum plotted.

### D-02: 7 T gives 180° periodicity

**Check.** Fig. 3b: Ey maxima near 0° and 180° (about 5 a.u.) and minima near 90° and 270°; Ex has two cycles per turn. The dominant periodicity is 180°, as written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-03: Octupole flips at 90°/270°, giving abs(cos φ)-like Ey

**Claim (verbatim).** "once the kagome plane passes φ = 90◦ and 270◦, perpendicular to the x-axis magnetic field, the field projection onto the easy plane points opposite to the octupole and forces it to flip by 180◦, keeping its x component positive ... This switching rectifies Ey into a |cos φ|-like dependence with sharp V-shaped minima near these angles." (p3R)

**Internal evidence.** Ey data in Fig. 3b follow the offset abs(cos φ) reference curve closely, with V-shaped minima near 90° and 270°. A switching angle close to 90° is expected: with a 0.4 T coercive field, the in-plane projection 7 T × cos φ exceeds it within about 3° of 90°. The reference curve is not a fit, and no residuals are shown (P-38, P-39); the minima lie a little above the curve.

**Literature.** Field-driven switching of the octupole via the weak moment [C-003].

**Alternatives.** Any order parameter confined to the kagome plane with a small coercive field gives the same rectification; this supports confinement to the easy plane, not by itself the octupole over a locked weak moment (D-07).

**Standard practice.** A fit with the full model (octupole term, canting term from the c-axis field component, Eeven) would be the normal test; optional for this qualitative claim.

**Strongest reading.** As written, qualitatively.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-003

### D-04: Unequal minima from Eeven sign change

**Claim (verbatim).** "The two observed minima differ in amplitude and deviate from zero because Eeven is fixed to the crystal and changes sign along y under a 180◦ rotation, while the field-induced canting contribution does not." (p3R)

**Internal evidence.** The minima of Ey in Fig. 3b are near -0.2 a.u. (90°) and -0.8 a.u. (270°), a difference of about 0.6 a.u. If Eeven at φ = 90° had the size shown in Fig. 2d (about 1.8 a.u.) and reversed at 270°, the minima would differ by about 3.6 a.u. The explanation is therefore not quantitatively consistent with Fig. 2d unless the amplitudes are read at different delays, which the paper does not state (P-9). No decomposition of Fig. 3b is shown.

**Literature.** None needed.

**Alternatives.** Imperfect centring of the beam on the rotation axis, φ-zero offset, or incomplete switching at one of the two angles.

**Standard practice.** Measuring the azimuthal scan at ±7 T and forming Eodd and Eeven at each angle would test this directly.

**Strongest reading.** The minima are unequal and non-zero; the cause is asserted.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, Fig. 2d
- **Would settle it:** Azimuthal scans at +7 T and -7 T with Eodd(φ) and Eeven(φ) plotted separately.

### D-05: Skewed Ex with steep zero-crossings at the switching angles

**Claim (verbatim).** "For E x, each flip reverses the y component of the octupole near its maximum magnitude, producing a skewed 180◦-periodic variation with steeper zero-crossings at the switching angles than the cos 2φ reference curve." (p3R)

**Internal evidence.** Fig. 3b: Ex jumps from about -3 a.u. near 80° to about +3.5 a.u. near 95°, and similarly near 270°; these crossings are steeper than the reference curve. However, the simple flip model stated in the claim predicts the largest magnitude of Ex just before and after each flip (Ky ≈ ±sin 90°); the data instead reach their extremes near 50° and 120°, about 35° from the switching angle, and fall toward the switch. A c-axis field component (B sin φ) also adds a canting term varying as sin 2φ to Ex, which the text does not include. No model curve is fitted.

**Literature.** None needed.

**Alternatives.** Gradual multidomain switching, the canting term, and Eeven together could produce the observed shape.

**Standard practice.** A fit with the stated model (P-38) would show whether the octupole term alone reproduces Ex.

**Strongest reading.** Ex is 180° periodic with abrupt sign changes at the switching angles, as switching predicts; its detailed shape is not reproduced by the simple flip picture, and the additional terms needed are not modelled.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** A global fit of Ex(φ) and Ey(φ) at 7 T with octupole, canting and crystal-locked terms.

### D-06: Distinguishes Mn3Ga from magnetization-driven emitters

**Claim (verbatim).** "The azimuthal modulation of both orthogonal THz channels and the large E x component parallel to the magnetic field distinguish Mn3 Ga from magnetization-driven emitters." (p3R)

**Internal evidence.** At 7 T a soft ferromagnet's magnetization would follow the field along x and give angle-independent Ey and no Ex. The observed large Ex and 180° modulation exclude a field-aligned magnetization. The comparison as the paper frames it (p3R-p4L: "the magnetization remains aligned with the applied field above saturation") is with emitters whose magnetization follows the field.

**Literature.** The ferromagnet emission geometry (polarization perpendicular to M) is consistent with [C-001]. The weak moment of Mn3X is not field-aligned at 7 T; it is pinned to the octupole by the in-plane anisotropy [C-006 describes the configuration as robust to field].

**Alternatives.** A magnetization-driven mechanism whose magnetization is the weak moment locked to the octupole (demagnetization radiation, B-11) would show the same modulation. So would a strongly anisotropic ferromagnet with a hard axis above 7 T.

**Standard practice.** As above; separating octupole-driven ANE from locked-moment demagnetization needs P-43/P-47.

**Strongest reading.** The emission is not driven by a magnetization that follows the applied field; it is distinguished from conventional soft-ferromagnet emitters but not from magnetization-driven emission by the locked weak moment.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, p3R-p4L; C-001
- **Would settle it:** Bidirectional-pump measurement and the film's magnetization (see B-11).

### D-07: Emission controlled by the octupole rather than net magnetization

**Claim (verbatim).** "Rotating the sample about the film normal induces periodic angular variations in both orthogonal THz polarizations, confirming that the radiation is controlled by the easy-plane magnetic octupole rather than net magnetization." (Abstract)

**Internal evidence.** Figs. 2-3 together show that the emitting order parameter (i) lies in the kagome easy plane, (ii) is switched by a sub-tesla in-plane field, and (iii) is not rotated toward x by 7 T. That excludes a field-aligned net magnetization. It does not separate the octupole from the weak net moment of Mn3X, which by symmetry points along the octupole, switches with it and rotates with it; angular data cannot tell these apart. The distinction therefore rests on magnitude (the moment is small, the ANE is large), and the paper gives no magnitude comparison, no magnetometry of the film, and no reference emitter (B-11). The 0-T angular data are also mixed with the crystal-locked signal (D-01).

**Literature.** In Mn3Sn, Ikhlas et al. [C-003] show a large ANE with a moment of about 0.002 µB/Mn and argue it is not proportional to M, which makes an octupole-driven ANE plausible. For Mn3Ga films the moment is larger (up to about 0.042 µB/Mn [C-005]), and Mn-rich bulk Mn3-xGa becomes ferromagnetic-like below Td [C-008]. The cited sources make the interpretation reasonable but do not settle it for this film.

**Alternatives.** Demagnetization radiation from the locked weak moment; an ANE proportional to a weak ferromagnetic component in a distorted low-temperature phase.

**Standard practice.** Two independent lines would be normal for this headline (P-13): a pump-direction test (P-43) and the film's M(H,T) with an amplitude comparison to a reference emitter (P-47).

**Strongest reading.** The radiation is governed by an order parameter confined to the kagome easy plane and switched by small fields (the octupole together with its locked weak moment), not by a field-following magnetization.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-11
- **Basis:** paper: Figs. 2-3, p3R-p4L; C-003; C-005; C-008
- **Would settle it:** Film magnetometry M(H,T) and a bidirectional-pump measurement, with the emitted amplitude compared quantitatively with a reference ferromagnetic film of known moment.

### D-08: Contact-free readout even at zero field

**Claim (verbatim).** "The THz electric-field vector thus tracks the in-plane octupole orientation, providing contact-free readout even at zero field." (p4L)

**Internal evidence.** At 10 K the two remanent states give opposite zero-field Eodd (about ±1.5 a.u., Fig. 2c), so the two switched states can be read optically without contacts at zero field; this part holds. "Tracks the in-plane orientation" at zero field rests on D-01, where the crystal-locked contribution is not separated and a 25-30° offset is unexplained. Zero-field readout is shown only at 10 K; Fig. 4 is at ±7 T, so zero-field readout at room temperature is not shown. The remanent signal is 34% of saturation (multidomain).

**Literature.** Not needed.

**Alternatives.** As for D-01 and D-07: what is read out could be the locked weak moment.

**Standard practice.** A readout claim would normally show zero-field contrast between the two states at the operating temperature and its stability.

**Strongest reading.** At 10 K, the sign of the zero-field THz emission reads out which of the two remanent states the film is in; continuous orientation readout at zero field and readout at room temperature are not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 2c, Fig. 3a, Fig. 4
- **Would settle it:** Zero-field remanent emission after ±saturation at 300 K, and the 0-T azimuthal difference scan of D-01.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-07, D-08 (F-03)
- Registry changes made in this phase: none
