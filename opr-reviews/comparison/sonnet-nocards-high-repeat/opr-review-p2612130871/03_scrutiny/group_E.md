# Group E: Azimuthal dependence (Fig. 3)

### E-01: 0-T sinusoidal 360-degree variation in both polarizations

**Claim (verbatim).** "At 0 T, the octupole in the remanent state rotates with the crystal and produces sinusoidal 360°-periodic variations in both THz signals with a phase difference of about 90° (Fig. 3a)." (p. 3)

**Internal evidence.** Fig. 3a shows both Ex and Ey following smooth sinusoids with amplitude about 1.1-1.7. Reading the figure, Ex peaks near 110 degrees and Ey near 210 degrees, a phase difference of about 100 degrees, "about 90" within reading error; no fit parameters or uncertainties are given. Three things limit the attribution to the octupole alone. (i) The 0-T data are single traces with no field reversal, so the field-even, crystal-locked component cannot be removed; Fig. 2d shows that component to be about 1.8 for c along x (kagome plane along y), the same size as the entire 0-T amplitude (about 1.7), and it changes sign on a 180-degree rotation, so it adds a 360-degree-periodic term that shifts the apparent phase. (ii) The preparation of the 0-T state (field sign, angle at which it was poled, whether field-cooled) is not stated: at phi = 0 the 0-T Ey is negative (about -1.5), whereas the 7-T Ey at phi = 0 is positive (about +5), so the remanent state was evidently set with the opposite sign or at another angle, but this is not said. (iii) The window background (Fig. 1c, about 1.5 at 3 ps) is not subtracted in the peak amplitudes, if the peak is taken there.

**Literature.** Not applicable beyond the model (C-03).

**Alternatives.** A crystal-locked non-magnetic emitter (D-06, D-07) and a net moment locked to the octupole (E-06) give the same 360-degree periodicity.

**Standard practice.** Odd/even separation (impossible at 0 T), subtraction with a reference at saturation, and a stated poling protocol (P-6, P-8, P-9, P-20).

**Strongest reading.** At 0 T and 10 K, after an unstated preparation, the Ex and Ey peak amplitudes vary sinusoidally with the sample angle with a phase difference near 90-100 degrees; the part of that pattern due to a remanent octupole, as opposed to a crystal-locked non-magnetic component of comparable size, is not separated.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-07
- **Basis:** paper: Fig. 3a; Fig. 2d
- **Would settle it:** the same scan after poling in a stated field of both signs (the half-difference is the magnetic part) and a state of known preparation.

### E-02: 180-degree periodicity at 7 T

**Check.** Fig. 3b: Ey has two maxima (about +5 at 0 and 180 degrees) and two V-shaped minima near 90 and 270 degrees; Ex has two positive and two negative lobes. The 180-degree periodicity is evident.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-03: Octupole flip, |cos φ| shape, and the minima

**Claim (verbatim).** "This switching rectifies Ey into a |cos φ|-like dependence with sharp V-shaped minima near these angles. The two observed minima differ in amplitude and deviate from zero because Eeven is fixed to the crystal and changes sign along y under a 180° rotation, while the field-induced canting contribution does not." (p. 3)

**Internal evidence.** The |cos φ| form with sharp V minima at 90 and 270 degrees is what Fig. 3b shows for the Ey data, and a field aligning an in-plane vector order parameter (K·B > 0) gives that form for any easy-plane order parameter (octupole or locked moment alike). On the quantitative side the explanation does not close with Fig. 2d. At +7 T Fig. 2d gives Eodd of about -2.3 and Eeven of about +1.8 for the hard-axis geometry. At phi = 90 degrees that predicts Ey of about -0.5, matching the data (about -0.8). At phi = 270 degrees the paper's own explanation (Eeven changes sign, the canting term does not) predicts -2.3 - 1.8 = about -4.1, whereas the nearest data in Fig. 3b are near zero to slightly positive and the plotted reference curve has minima of about -1 at both angles. The peak time used is not stated, so the mismatch may reflect a different time point, but as drawn the two minima do not differ by the amount the explanation requires (about 3.6). Neither the reference curve ("offset |cos φ|") nor the explanation is fitted.

**Literature.** [9] (C-007) is cited for the field-flip picture in Mn3Sn.

**Alternatives.** Any uniaxial easy-plane magnet with a net moment gives the same |cos φ| rectification.

**Standard practice.** A micromagnetic or Stoner-Wohlfarth-type calculation compared quantitatively with the data (P-15, P-16).

**Strongest reading.** At 7 T the field-odd Ey follows a rectified, 180-degree-periodic cosine; the sign-change explanation for the minima is qualitative and does not match Fig. 2d numerically.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; Fig. 2d
- **Would settle it:** plotting Eodd and Eeven separately against phi at the stated time point.

### E-04: Skewed Ex

**Check.** In Fig. 3b the Ex points rise steeply between about 90 and 130 degrees and fall less steeply elsewhere, giving a sawtooth-like shape that departs from the cos 2φ reference in the sense claimed. The statement is qualitative and matches what is drawn.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-05: Ferromagnetic emitters are angle-independent on rotation

**Check.** For an in-plane magnetized ferromagnetic film saturated by a field that exceeds the anisotropy, the emission perpendicular to M and its independence of sample rotation are standard behaviours (C-003 gives the form E ∝ ... M × ∇T for ANE, with the sign tied to M). The statement is correct for films whose anisotropy is small compared with the 7-T Zeeman energy, which is the case discussed.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-06: Angular dependence shows the octupole, not the net magnetization

**Claim (verbatim).** "The angular dependence in Mn3Ga demonstrates that the emission stems from the easy-plane magnetic octupole rather than net magnetization, consistent with magnetotransport studies of Mn3X [9, 10, 28]." (p. 3-4)

**Internal evidence.** Fig. 3 shows that the emission tracks an in-plane vector whose orientation is locked to the crystal at 0 T and which flips to stay along the field at 7 T. The contrast offered is with ferromagnets, whose magnetization follows the field irrespective of the crystal. In Mn3X the weak net moment is not an independent degree of freedom: it exists because of the chiral order and is rigidly tied to the octupole ([9], C-007: the "very tiny magnetization ... is essential to switch" the structure), and the strong easy-plane anisotropy prevents it from following a field that is not in the plane. The moment therefore also rotates with the crystal at 0 T and flips at 7 T for phi near 90 and 270 degrees. An emission proportional to the net moment (by dipole radiation or by an ANE ∝ M) would show the same angular dependence. The data cannot discriminate between the two; the discriminating information would be the size of the emission compared with what the moment alone could give, which is not estimated (C-02). The 0-T pattern also contains a non-magnetic crystal-locked term (E-01).

**Literature.** [9], [28] (C-007, C-006) show dc anomalous transport much larger than the moment would give (the standard evidence that the octupole matters); the paper cites these as "consistent". [22] (C-008, abstract) assigned similarly field- and kagome-orientation-dependent THz emission from Mn3Sn films to magnetic-dipole radiation, so that reading is in the literature.

**Alternatives.** Net moment locked to K (ANE ∝ M or demagnetization dipole radiation); crystal-locked non-magnetic emission; hysteretic domain averaging.

**Standard practice.** Amplitude-level comparison with the dc anomalous Nernst effect and with the net moment, or a measurement in which M and K can be separated (for example near a spin reorientation or with a field out of plane).

**Strongest reading.** The emission is controlled by an in-plane magnetic order parameter that is fixed to the crystal and strongly anisotropic, which excludes a free-to-follow-the-field ferromagnetic magnetization; whether that order parameter acts through the octupole or through its locked weak moment is not decided.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02, E-01
- **Basis:** paper: Fig. 3a-b; C-007; C-008
- **Would settle it:** the ratio of the emission to the dc anomalous Nernst and to the film's net moment, or the same emission in a composition or temperature at which the two are decoupled.

### E-07: Contact-free readout of octupole orientation at zero field

**Claim (verbatim).** "The THz electric-field vector thus tracks the in-plane octupole orientation, providing contact-free readout even at zero field." (p. 4)

**Internal evidence.** The zero-field evidence is the one 10-K scan of Fig. 3a on a state whose preparation is not stated, with a crystal-locked non-magnetic term of comparable size not removed (E-01). Readout of an arbitrary orientation after writing it by field has not been demonstrated: the sample was rotated physically while the remanent state stayed locked to the crystal, so the scan shows a fixed state seen at different angles, not different states in a fixed sample. The remanent signal is 34 percent of the 7-T value at 10 K; no zero-field emission is shown at higher temperature (Fig. 4 is at 7 T), and above 190 K the emission declines steeply.

**Literature.** None specific.

**Alternatives.** As E-06.

**Standard practice.** A write-read demonstration: set the state by a field along several in-plane directions at fixed sample angle and read it out at zero field, with temperature dependence of the remanent signal.

**Strongest reading.** At 10 K the zero-field THz field of a pre-poled film carries the in-plane orientation of the remanent state relative to the lab, subject to the unremoved crystal-locked component.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01, E-06
- **Basis:** paper: Fig. 3a; Fig. 4 (7 T only)
- **Would settle it:** a write-read cycle at several temperatures, with the zero-field signal after poling in two field directions.

## Group E summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate. (E-02, E-04, E-05 Supported; E-01, E-03, E-06, E-07 Partially Supported)
- Claims that other groups depend on: E-01, E-06
- Registry changes made in this phase: none
