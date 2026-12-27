# Group A: Device and readout characterization of single-orientation nanomagnets

### A-01: Uniform current across the array

**Check.** SI Fig. 1a (COMSOL, 48 mA) shows a smooth current density over the array, with crowding only near the arm junctions at the corners of the cross. The colour scale reads about 0.8 × 10^12 A/m² at the array (reading uncertainty ±0.15 × 10^12 A/m²), which is below the 0.98 × 10^12 A/m² obtained from I/(6 µm × 8.2 nm) that SI Fig. 4 uses; the model evidently shares current with the other metal layers. The statement concerns uniformity, not the absolute value. It rests on a simulation, not on a measurement, which is the usual practice for a 4 µm array in a 6 µm channel (P-4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The simulated current density is nearly uniform over the array; the absolute value differs by about 20% from the one used in SI Fig. 4.

### A-02: Reversal threshold of about 6 mT

**Check.** Fig. 1d shows R_H minima at about ±5 to ±6 mT for both initial states, as the text states. This is a threshold at one field angle (θH = 20°) for θnm = 90° nanomagnets, and the text uses it in claim A-03 and B-06 as the coercive field.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1d shows the reversal at about ±6 mT for the stated angles.

### A-03: Probing field of 5 mT

**Check.** The reversal threshold of 6 mT (A-02) is measured at one angle. The Stoner–Wohlfarth switching field depends on the angle between the field and the easy axis, with a minimum of 0.50 of the anisotropy field at 45° and 0.57 at 70° (my calculation from the astroid, h = (cos^(2/3) + sin^(2/3))^(−3/2)); the angle in Fig. 1d is 70° from the easy axis, so for other field angles the threshold could be up to about 12% lower, which is 5.3 mT: the probe field of 5 mT sits close to the threshold at some angles. The experimental R_H(H) curves in SI Fig. 2 (all θH, ±10 mT) show kinks at about ±5 to ±6 mT and the ΔR levels in Figs. 3 and 4a stay constant between pulses, which shows that the probe does not switch the magnets in practice (P-5).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The 5 mT probe is just below the measured threshold, and the stable levels between pulses show that it does not switch the magnets.

### A-04: ΔR vanishes at θH = θnm and changes sign

**Internal evidence.** For a small probing field the expected form is ΔR ∝ cos(2θnm) sin(θH − θnm) (my derivation from R_H ∝ sin 2θ), zero when the field is parallel to the long axis. Fig. 2e (±0.7 mΩ) gives for θnm = −20° a sign change between θH = −20° (+1.8 mΩ) and −10° (−0.5 mΩ), a zero crossing at about −11°; the residual at −20° is 12% of the 15.3 mΩ amplitude. For θnm = 40° the crossing is at about +15° to +20° and the value at 40° is +0.8 mΩ of 5.7 (14%); SI p. 10–11 says this contribution "vanishes" at 40°. For θnm = −80° the crossing is near −86°. The shifts (about +9°, −20° to −25°, −6°) are not a common offset, so a misalignment of the stage does not explain them. Fig. 1e, 1f show the sign reversal between −30° and −10°.

**Literature.** The form is standard for the differential planar Hall method (refs. 36, 37; records and abstract only).

**Alternatives.** Misaligned field, canted easy axis from edge roughness or Oersted field, non-uniform magnetization of the stadium (SI Fig. 3b). Fig. 2e is not simulated.

**Strongest reading.** The signal is largest for fields perpendicular to the long axis and passes through zero within about 10 to 25° of the parallel direction; it is not zero exactly at θH = θnm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, Fig. 1e–f, SI p. 10–11
- **Would settle it:** a simulated ΔR(θH) on the axes of Fig. 2e and the angle calibration of the stage.
- **Summary:** The zero crossing for the −20° magnets is at about −11° (12% residual at −20°); the small effect leaves the selective readout intact.

### A-05: Micromagnetic simulation reproduces the angular dependence

**Internal evidence.** SI Fig. 2 compares R_H(H) curves in stacked panels, experiment above and simulation below. The shapes of the loops change with θH in the same way (sign of the peaks, near-flat curves near the parallel direction). The simulated reversal occurs at about ±12 to ±18 mT (SI Fig. 2 and 3a), against about ±6 mT measured (Fig. 1d); the simulated R_H is in arbitrary units and no ΔR(θH) curve is calculated, so the comparison is not quantitative. The discrepancy of the switching field by a factor of 2 to 3 is not mentioned, while the sentence in the SI states that the simulated results "agree well". The simulation sets α = 1 and no thermal or edge-roughness effects, which explains a higher switching field. Only the qualitative angular dependence is compared.

**Strongest reading.** The qualitative dependence on θH and the sign changes are reproduced; the field scale is not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Fig. 2, SI Fig. 3a, Fig. 1d
- **Would settle it:** a simulated ΔR(θH) at ±5 mT for the three orientations overlaid on Fig. 2e, and a statement of the reduced switching field.
- **Summary:** The shapes of R_H(H) agree, but the simulated switching field (about 12–18 mT) is 2–3 times the measured one (about 6 mT) and no ΔR(θH) comparison is given.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-04
- Registry changes made in this phase: none
