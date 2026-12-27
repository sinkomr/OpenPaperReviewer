# Phase 3: Group D

### D-01: inversion confirms helicity

**Claim (verbatim).** "Helical (and hence chiral) character was confirmed by observing that DPC images were identical before and after the sample was inverted." (Abstract; p.6; Fig. 3a-f)

**Internal evidence.** Figs. 3c and 3f both show clockwise vortices; the hole positions in 3b and 3e show the lamella was turned over. The images have the same sense, not identical content as the abstract's wording says.

**Alternatives.** (i) A planar vortex in the sample: excluded, since its apparent sense reverses when viewed from the other side. This step is sound, and a torsion dθ/dz is indeed unchanged by the flip. (ii) A contribution fixed in the instrument frame: a pattern that is really radial (converging or diverging), displayed with an uncorrected angle between scan and detector axes, appears as a swirl of the same sense before and after the flip. The paper reports no rotation calibration. S3 notes a radial component, and S6 includes one. Separate BF and ADF senses (B-02) make a pure calibration error less likely but do not remove it, since radial signals can differ in sign between apertures. (iii) Beam-side asymmetries of an inclined lamella are not discussed.

**Literature.** No cited work is offered for the inversion test.

**Standard practice.** DPC vector maps are normally accompanied by the rotation calibration (P-8). The test was shown once, on one region, with twist angle unstated (P-6).

**Strongest reading.** The contrast is not that of a simple in-plane vortex; if the rotation was calibrated, it reflects a chiral (torsional) structure. Since ptychography independently shows a rotational sense (C-03), chirality of the structure is likely; this particular test establishes it only with the calibration.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a–f; Methods p.9
- **Would settle it:** Calibrate the scan–detector rotation on a sample with a known radial field, or repeat at several scan rotations and on a second instrument after flipping, on the same identified region.
- **Summary:** The sense survives inversion, but a fixed instrument rotation offset would also survive it.

### D-02: right-handed assignment

**Claim (verbatim).** "perfectly consistent with helices, which in this case would have right-handed chirality." (p.6)

**Internal evidence.** The text reads right-handedness from the clockwise DPC sense. No handedness convention, image-orientation convention or contrast model is given, and bright-field and dark-field senses are opposite (Fig. S4.1).

**Alternatives.** Either handedness could produce a clockwise image depending on detector range and sign convention.

**Strongest reading.** One sense of contrast, consistent with one handedness. Which one is fixed by the sign of the twist, which is not stated for Fig. 3.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.6, Fig. S4.1
- **Would settle it:** State the convention and derive handedness from the twist sign, or from the depth-resolved rotation with a stated z direction.
- **Summary:** No convention or derivation maps the clockwise DPC sense to right-handedness.

### D-03: uniform handedness

**Check.** Fig. 1d shows many cells with the same colour winding. This is the DPC sense in one field of view, as expected for a single twist sign.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d
- **Summary:** The vortex sense is uniform across Fig. 1d.

### D-04: chirality established by CD-SHG

**Claim (verbatim).** "Chirality was also established through second harmonic optical circularly-polarised dichroism measurements" (Abstract; p.6; Fig. 3g,h, S10)

**Internal evidence.** Fig. 3g shows right > left (1.00 against 0.59). This is the same trace as Fig. S10.1a. After a 180° rotation of the sample in its own plane, Fig. S10.1c,d shows left > right (1.00 against 0.71).

**Symmetry.** Take circular light along the sample normal z. Turning the sample by 180° about z is the same as turning light, analyser and detector by 180° and then turning the whole experiment back. A circular beam is unchanged by this apart from a phase, a linear analyser axis is unchanged, and an on-axis objective collects the rotated pattern equally. So I_L and I_R from the same spot must be the same before and after, for any χ(2) tensor, chiral or not. An observed swap therefore means that something else changed: a different spot, a tilted sample or interface (which makes an orientation-odd, "extrinsic" term), or misalignment.

S10 argues that the instrument is unchanged, so the reversing part belongs to the sample, and that the sample's chirality is unchanged while its "projection" changes. The first step shows the signal depends on how the sample sits; the second does not follow, because a pseudoscalar has no projection.

**Alternatives.** Different voxel (Fig. 3h shows both signs within one map); tilt of the interface; birefringence with a misaligned c axis; laser drift. None is excluded.

**Literature.** No cited work supports reading a rotation-odd CD-SHG signal as chirality.

**Standard practice.** Azimuth series on one spot, tilt control, bulk reference (P-13, P-14). One rotation, no control sample.

**Strongest reading.** The interfacial region shows a circular-polarisation-dependent SHG whose sign depends on how the specimen is placed. This does not establish chirality.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: S10, Fig. S10.1a–d, pp.33–34; Methods p.9
- **Would settle it:** Repeat on the same fiducial-marked spot at several azimuths with the sample normal aligned to the beam; a chiral signal must not change sign. Add bulk and untwisted-bonded controls.
- **Summary:** The dichroism reverses when the sample is turned 180° about the beam, which a handedness cannot do.

### D-05: unusually large signals

**Claim (verbatim).** "in which unusually large interfacial signals were seen." (Abstract)

**Internal evidence.** Fig. 3g is in arbitrary units; the polar plots give counts per pixel. A difference of about 0.25 in normalised CD is quoted nowhere against a reference.

**Alternatives.** Not applicable.

**Standard practice.** A comparison needs a stated benchmark (P-13).

**Strongest reading.** A clear left–right difference was measured at the depth of the interface.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3g; p.6
- **Would settle it:** Give the SHG and CD values for bulk LiNbO3 and an untwisted bonded interface under identical settings.
- **Summary:** No comparison is given by which the signals are unusually large.

### D-06: SHG from the interface

**Claim (verbatim).** "As expected, second harmonic generation (SHG) was primarily associated with the interface." (p.6; Fig. 3g)

**Internal evidence.** The SHG depth profile peaks near z = 11 µm with full width at half maximum of about 11–13 µm. The dashed "interface" line is not stated to come from an independent measurement. Fig. S10.1c has a second shoulder near 19 µm in one polarisation.

**Alternatives.** Surface or bulk SHG, and aberration broadening in a high-index crystal under a dry objective, are not quantified.

**Strongest reading.** SHG is enhanced in a depth range containing the interface.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3g, Fig. S10.1
- **Would settle it:** Show the depth response of the same optics on bulk LiNbO3 and on the free surfaces, and locate the interface independently.
- **Summary:** A peak about 12 µm wide, with no bulk reference, locates the source only roughly.

### D-07: chirality map with reversed patches

**Claim (verbatim).** "In fig. 3h, one can see a plan-view representation of chirality across a region of the interface in which most of it is right-handed." (p.6; Fig. 3h)

**Internal evidence.** Fig. 3h maps normalised CD from −0.3 to +0.3, mostly negative with positive patches. By Fig. S10.1 the sign of this quantity flips when the specimen is rotated.

**Alternatives.** Local tilt, birefringence or depth variation can produce patches.

**Strongest reading.** A spatial map of the CD-SHG signal for one specimen orientation, non-uniform on a scale of tens of micrometres.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-04
- **Basis:** paper: Fig. 3h, Fig. S10.1
- **Would settle it:** As for D-04; then map at two azimuths and show that the map follows the sample without changing sign.
- **Summary:** The map is of an orientation-dependent dichroism, so its colours are not handedness.

### D-08: odd signal behaves as pseudoscalar

**Claim (verbatim).** "The transformation behaviour of the odd contribution is consistent with a pseudoscalar nonlinear response associated with the interfacial chiral state." (S10, p.33)

**Internal evidence.** S10 defines the helicity density H = P·(∇×P) and states that a 180° in-plane rotation leaves it unchanged. The measured CD changes sign under that rotation (Fig. S10.1). A response proportional to a pseudoscalar cannot do both: its transformation under proper rotations is that of an ordinary scalar.

**Alternatives.** A rank-3 tensor term odd under a twofold rotation would change sign in the SHG field, but the intensities under circular excitation are still unchanged (see D-04). A tilt-induced term can reverse; it is not a property of the interfacial chirality alone.

**Strongest reading.** The odd term depends on specimen orientation.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S10.1 and its caption; S10, p.33
- **Would settle it:** The azimuth series of D-04.
- **Summary:** A pseudoscalar is invariant under rotation; the measured term changes sign under rotation.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
