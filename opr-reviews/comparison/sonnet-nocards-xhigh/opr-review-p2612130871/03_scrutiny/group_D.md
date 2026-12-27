# Group D: Azimuthal dependence

### D-01: Sinusoidal 360 degree patterns at 0 T

**Check.** I digitised Fig. 3a and fitted a single harmonic with an offset to each channel. Ey: amplitude 1.65, maximum at 211.6 degrees, rms residual 0.16. Ex: amplitude 1.31, maximum at 108.3 degrees, rms residual 0.12. The phase difference of the maxima is 103 degrees and the amplitude ratio is 0.79. A single harmonic describes both channels to within about 10% of the amplitude, so "sinusoidal 360 degree-periodic" holds; "about 90 degrees" is a loose description of 103 degrees. Markers lie near the fitted curves with a scatter compatible with noise (P-23); no uncertainty is given.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-02: At 0 T the octupole in the remanent state rotates with the crystal

**Claim (verbatim).** "At 0 T, the octupole in the remanent state rotates with the crystal" (p. 3)

**Internal evidence.** Fig. 3a shows that the emission vector rotates with the crystal. For an octupole K in the plane at angle phi, Eq. (1) gives Ey proportional to cos phi and Ex to -sin phi. The digitised fits are Ey = -1.40 cos phi - 0.86 sin phi and Ex = -0.41 cos phi + 1.24 sin phi (offsets -0.06 and -0.18). The terms that Eq. (1) does not produce (-0.86 sin phi in Ey, -0.41 cos phi in Ex) are 33-61% of the main terms. The paper reports a crystal-locked, field-independent emission, Eeven, of about 1.8 for the orientation phi = 90 degrees (Fig. 2d), of the same size as the whole 0 T amplitude (1.65), that changes sign on a 180 degree rotation and so also rotates with the crystal. At 0 T there is no field reversal to separate it; the decomposition into Eodd and Eeven that the paper uses elsewhere is not applied to Fig. 3a. The preparation of the remanent state is not stated: the sign of Ey at phi = 0 is -1.5 in Fig. 3a and about +1.6 in Fig. 1c (same orientation, 0 T), and whether the state was re-set at each angle is not said. The "peak amplitude" time sample is not defined. In the authors' favour, at phi = 0 (the easy-plane orientation of Fig. 2c) the field-even part is only about 0.1 against a zero-field emission of about 1.5, so at that one angle the 0 T signal is nearly pure field-odd and agrees with the fit (-1.46); the other angles are not decomposed, and the field-even part is about 1.8 at the orientation of Fig. 2d.

**Literature.** [41] (C-009): the transverse thermoelectric emission is fixed to the crystal, reverses on a 180 degree rotation about the surface normal and does not depend on pump polarization. [24] (C-010): in Mn3Sn films, THz emission with azimuth dependence and a polarization-independent background was found with no field dependence (tested only at ±0.86 mT). The abstract of [23] (C-016) reports field-independent, azimuth-dependent THz emission from the AFM phase of Mn3Ga/Pt, explained by magnetic-dipole and nonlinear-optical models.

**Alternatives.** (1) A crystal-locked nonmagnetic emission (transverse thermoelectric, photon drag, or a nonlinear response). (2) Emission by the exchange-locked net moment (see D-09). Neither is separated from the octupole at 0 T.

**Standard practice.** Odd and even parts at each angle: prepare the remanent state with +7 T and -7 T at each (or several) angles and take half the difference (P-8, P-27). Not done.

**Strongest reading.** The emission vector at 0 T rotates with the crystal, as the octupole direction would; part of the pattern may come from crystal-locked, field-independent sources.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Fig. 2d, p. 3; C-009; C-010; C-016
- **Would settle it:** the 0 T azimuth pattern measured after +7 T and after -7 T preparation at each angle; the odd part is the octupole signal, the even part the crystal-locked emission.

### D-03: Periodicity reduces to 180 degrees at 7 T

**Check.** In Fig. 3b Ey is |cos phi|-like with a maximum of about 5 near 0 and 180 degrees; Ex has two lobes with extremes of about ±4 near 45 and 135 degrees, so both channels repeat after 180 degrees.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-04: Field-driven 180 degree flip of the octupole across 90 and 270 degrees

**Claim (verbatim).** "once the kagome plane passes φ = 90° and 270°, perpendicular to the x-axis magnetic field, the field projection onto the easy plane points opposite to the octupole and forces it to flip by 180°, keeping its x component positive (top of Fig. 3b) [9]." (p. 3)

**Internal evidence.** Fig. 3b: Ey stays positive across 90 and 270 degrees apart from small negative dips (about -0.8 and -0.4), and Ex steps between about -3.3 and +3.3 (D-07). The flip is inferred from this pattern, not observed.

**Literature.** [9] (C-001) states that the tiny moment is what lets a field switch the structure. The logic assumes the net moment is locked to the octupole; it is the standard Zeeman argument.

**Alternatives.** Any vector locked to the crystal in the easy plane and coupled to the field through a locked weak moment gives the same pattern (D-11).

**Standard practice.** A model fit of Fig. 3b with the switching angle as a parameter; optional.

**Strongest reading.** As written, as a model-consistent interpretation of the 7 T pattern.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-05: V-shaped minima in Ey

**Check.** Fig. 3b: Ey follows an offset |cos phi| curve with sharp V-shaped minima near 90 and 270 degrees at about -0.8 and -0.4.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-06: The two minima differ because of Eeven and canting

**Claim (verbatim).** "The two observed minima differ in amplitude and deviate from zero because Eeven is fixed to the crystal and changes sign along y under a 180° rotation, while the field-induced canting contribution does not." (p. 3)

**Internal evidence.** The values the paper gives for the hard-axis orientation are Eeven of 1.8 and the canting-induced Eodd of -2.4 at 7 T (Fig. 2d). At 90 degrees the octupole contribution to Ey vanishes, so Ey would be -2.4 plus or minus 1.8, that is -0.6 and -4.2 at 90 and 270 degrees, a difference of 3.6. The observed minima are about -0.8 and -0.4, a difference of about 0.4, and their mean (-0.6) is much smaller than -2.4. The two sets of numbers agree if the time sample used for "peak amplitude" in Fig. 3 differs from that of Fig. 2d, which is not stated; Fig. 2d may be taken at the 0.8 ps canting peak while the main peak of Fig. 3 may be at 0 ps.

**Literature.** Not applicable.

**Alternatives.** Other contributions of both signs, or different time samples.

**Standard practice.** Show Eodd and Eeven at the 90 and 270 degree orientations at the same time sample (P-11).

**Strongest reading.** Qualitatively, a sign-changing crystal-locked term plus a field-induced term explains unequal, nonzero minima; the quantitative bookkeeping cannot be checked.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, Fig. 2d
- **Would settle it:** the odd and even parts and their time dependence at 90 and 270 degrees.

### D-07: Skewed 180 degree variation of Ex

**Check.** In Fig. 3b Ex steps from about -3.3 to +3.3 within about 20 degrees around 90 degrees (and likewise near 270 degrees), steeper than the cos 2 phi reference curve, as stated. A pure flip model (Ex proportional to sin phi times the sign of cos phi, with the 5.1 amplitude of Ey) would give about ±3.6 at 45 degrees, in line with the data, and about ±5 at the step, against about ±3.3 observed, so the steps are rounded. The claim is a description of the figure and holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-08: Angular dependence shows octupole and not net magnetization (headline)

**Claim (verbatim).** "The angular dependence in Mn3 Ga demonstrates that the emission stems from the easy-plane magnetic octupole rather than net magnetization, consistent with magnetotransport studies of Mn3 X [9, 10, 28]." (Abstract; p. 3-4)

**Internal evidence.** Fig. 3a,b show that the emission vector follows the crystal at 0 T and folds to 180 degrees at 7 T (D-01, D-03). Both a large Ex (parallel to the field) and the angular modulation distinguish this emission from a ferromagnet whose moment follows the field. They do not distinguish an octupole from a net moment that is locked to the octupole (D-09), and the 0 T pattern is not separated from a crystal-locked nonmagnetic emission (D-02).

**Literature.** [9] (C-001) and [10] (C-014) report anomalous Hall and Nernst effects of Mn3Sn that follow the field direction relative to the crystal axes; they establish the symmetry of the response, not an emission test. [28] (C-007): the weak moment arises from the frustrated triangular structure and "such configuration is robust against an external field of up to 16T", so the net moment is locked to the structure and rotates with it.

**Alternatives.** Emission from the locked net moment, by magnetic-dipole radiation or by a net-moment-driven Hall-type current; a crystal-locked nonmagnetic emission of the size of Eeven.

**Standard practice.** A measurement whose outcome differs between the octupole and the locked net moment, for example a comparison of emission against independently measured moment and AHE during switching, or against a composition or temperature where the moment changes at fixed octupole (P-8, P-12, P-13, P-29). None offered.

**Strongest reading.** The emission is controlled by the in-plane magnetic structure of the crystal (the octupole or the net moment locked to it), not by a free, field-aligned moment.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02, D-09
- **Basis:** paper: Fig. 3a,b; C-007; C-001; C-010
- **Would settle it:** same-film moment and Hall/Nernst data compared with the emission through the switching, and the odd/even separation of D-02.

### D-09: Ferromagnet contrast

**Claim (verbatim).** "In ferromagnetic films and heterostructures, whether the radiation originates from ultrafast demagnetization [38, 44], the anomalous Nernst effect [35, 36], or the inverse spin Hall effect [17, 34], it is polarized perpendicular to the net magnetization. … rotating the sample yields an angle-independent output and a negligible signal parallel to the field [17, 34, 35]." (p. 3)

**Internal evidence.** None needed for the ferromagnet statement. The argument transfers it to Mn3Ga: Ex parallel to the field is large here (Fig. 3b), so the emission is not that of a free ferromagnet.

**Literature.** For a ferromagnet saturated along the field the polarity and amplitude do not rotate with the sample [35] (C-003); [17], [34] and [44] were not opened, and [38] only as an abstract. In the AFM, [28] (C-007) shows a weak net moment that is locked to the in-plane triangular structure and robust to 16 T; [9] (C-001) states that the tiny moment is what switches the structure. A net-moment emitter whose moment is a rigid partner of the octupole radiates with E perpendicular to the moment, so Ex and Ey would also vary with the sample angle and give a large Ex.

**Alternatives.** A locked-moment emitter or net-moment Hall-type current.

**Standard practice.** The contrast should be made with a moment that is locked to the crystal, not with a free ferromagnet (P-8).

**Strongest reading.** Correct for free ferromagnets, whose emission is angle-independent above saturation; it does not exclude a moment locked to the octupole.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-003; C-007
- **Would settle it:** an emission test whose outcome differs for a locked net moment and for the octupole (see D-08).

### D-10: The vector tracks the octupole and gives contact-free readout at zero field

**Claim (verbatim).** "The THz electric-field vector thus tracks the in-plane octupole orientation, providing contact-free readout even at zero field." (p. 4)

**Internal evidence.** The 0 T emission vector follows the sample rotation (Fig. 3a) and its sign follows the field history at one orientation (zero-field Eodd of about +1.5 and -1.5 in Fig. 2c). That is a readout of the sign of a remanent state at phi = 0. The angular readout at 0 T has the unresolved crystal-locked part of D-02; no state is written at an arbitrary angle and read back; no calibration from vector to octupole direction is given.

**Literature.** [9] (C-001) reports a zero-field Nernst signal in Mn3Sn whose sign is switched by a small field, which is the basis of readout by transport.

**Alternatives.** See D-02 and D-09.

**Standard practice.** Write-and-read: reverse the state at a fixed angle and show the zero-field signal reverse, at several angles.

**Strongest reading.** The zero-field emission reads out the sign of a field-written remanent state at one orientation; tracking of the octupole angle is not separated from a crystal-locked background.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Fig. 3a, Fig. 2c, Fig. 2d; C-009
- **Would settle it:** zero-field patterns after +7 T and -7 T preparation at several angles.

### D-11: 360 to 180 degree folding confirms the octupolar origin (headline)

**Claim (verbatim).** "Upon azimuthal sample rotation, the 360°-periodic zero-field polarization pattern folds into a 180° period at 7 T as the easy-plane octupole flips across the hard axis, confirming its octupolar origin." (p. 4, Summary)

**Internal evidence.** The folding is observed (D-01, D-03, D-05, D-07). It follows from any field-sensitive vector locked to the easy plane of the crystal: when the field component along the vector changes sign, the field selects the opposite sign. It therefore does not discriminate an octupole from a net moment locked to it. The 0 T pattern that is "folded" is not separated from a crystal-locked background (D-02).

**Literature.** [28] (C-007): the weak moment is locked to the triangular structure and robust to 16 T.

**Alternatives.** The locked net moment; Zeeman selection of any crystal-locked vector.

**Standard practice.** A discriminating test (P-8, P-13).

**Strongest reading.** At 7 T the sign of a crystal-locked in-plane vector is selected by the field, which folds the 360 degree pattern into a 180 degree one; this is consistent with, but not a confirmation of, an octupolar origin.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-09
- **Basis:** paper: Fig. 3a,b; C-007
- **Would settle it:** a measurement whose outcome differs between octupole and locked net moment (see D-08).

## Group D summary

- Verdicts: 5 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02 (D-08, D-10), D-09 (D-08, D-11), D-10 (F-03)
- Registry changes made in this phase: none
