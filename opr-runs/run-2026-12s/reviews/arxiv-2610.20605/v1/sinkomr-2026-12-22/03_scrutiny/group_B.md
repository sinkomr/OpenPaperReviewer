# Group B: In-plane field anisotropy at −3.8 V

### B-01: Two-fold anisotropy at zero bias

**Claim (verbatim).** "near zero bias, dI/dV exhibits a pronounced two-fold anisotropy as a function of θB , breaking the six-fold rotational symmetry of MATTG." (p. 6, Fig. 2a,b)

**Internal evidence and literature.** Fig. 2d, digitized from the PDF's vector points: at 0.7 T the peak-to-peak η is 13.3 %, the 2θ harmonic is 4.7 % of the mean and the 1θ harmonic only 0.17 %. Traces at θ and θ+180° agree to about 0.5 % on average. The same axis (≈31°) appears in Fig. 3a at 0.14 K.

**Alternatives.** Residual B⊥ from tilt: compensated to <1 mT (calibration not shown, B-02 does not depend on it). A simple uncompensated tilt with a √|B⊥| response would give sharp minima and broad maxima; the data show sharp maxima, so that form does not fit. An orbital or junction-related origin would still be two-fold; that bears on interpretation (E and F claims), not on the observation.

**Standard practice.** Checklist P-2, P-9. 

**Strongest reading.** The zero-bias conductance at −3.8 V, 105 mK has a two-fold dependence on field direction.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a,b,d
- **Summary:** A large 180°-periodic modulation is plainly resolved in several data sets.

### B-02: Field-alignment compensation

**Check.** Methods and Extended Data Fig. 3 are absent. Rxx in Fig. 3d starts to rise near B⊥ ≈ 10 mT, so 1 mT would be small if achieved.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6, Extended Data Fig. 3 absent
- **Would settle it:** Supply the calibration data and its angular residual.
- **Summary:** The calibration is referred to but not supplied.

### B-03: Insensitivity away from zero bias

**Claim (verbatim).** "For dI/dV at finite Vint away from zero bias, the signal is nearly independent of θB ." (p. 6, Fig. 2a)

**Internal evidence and literature.** Fig. 2a spans only |Vint| ≤ 0.07 mV, less than the ≈0.15 meV gap. At the window edges the colour changes little with θB; nothing is shown at the gap edge or above, where the model (Fig. 5a) predicts changes near the coherence peaks.

**Alternatives.** Junction-wide conductance changes with field direction would appear at high bias; this window cannot test it.

**Standard practice.** Checklist P-3. Needed: Angular sweeps of full spectra out to several meV; a high-bias θB sweep is the natural junction control.

**Strongest reading.** Narrower: the modulation weakens toward |Vint| ≈ 60 µV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Would settle it:** Angular sweeps of full spectra out to several meV; a high-bias θB sweep is the natural junction control.
- **Summary:** Shown only within ±70 µV, inside the gap.

### B-04: 13.3 % and 30° axis

**Check.** Recomputed η = 13.33 % at 0.7 T from Fig. 2d; maximum at 30°. No uncertainty is given; at 0.1 T η is 1.3 % with equal 1θ and 2θ harmonics, a practical floor well below 13 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b,d,e
- **Summary:** Recomputed from the plotted points.

### B-05: Axis fixed versus field strength

**Check.** Second-harmonic axis from Fig. 2d: 36°, 33°, 31°, 31°, 28°, 29°, 23° for 0.4–1.0 T; below 0.3 T the amplitude is too small to fix it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Summary:** The axis stays near 30° wherever the anisotropy is resolved.

### B-06: η rises then falls with field

**Check.** Digitized η(B∥): 1.3, 1.9, 3.1, 6.4, 9.3, 12.0, 13.3, 12.2, 9.3, 6.3 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2e
- **Summary:** The plotted values show a single maximum at 0.7 T.

### B-07: Peak and decline tie η to superconductivity

**Claim (verbatim).** "The field magnitude corresponding to the peak of η is close to the transport critical in-plane magnetic field (Bc,∥ ) observed in the resistivity measurement. Together with the systematic suppression of η" (p. 6, Fig. 2e)

**Internal evidence and literature.** Bc,∥ is not defined in the file. In Fig. 2e, Rxx is ≈0.04 kΩ at 0.7 T and ≈0.50 kΩ at 1 T. Against a normal resistance of 6.2–8.9 kΩ (Fig. 3b,d) that is 6–8 % at 1 T. Under a 50 % or 10 % criterion Bc,∥ exceeds 1 T, above the η peak. Only a near-onset criterion puts it at 0.7 T.

Ref 36's related device had Bc,∥ ≈ 2 T [C-001]; MATTG devices have shown superconductivity to 10 T [C-002], so a sub-tesla value would be unusual for this material.

**Alternatives.** η can fall at high B∥ because the zero-bias conductance itself keeps rising (about 50 % from 0.1 to 1 T, Fig. 2g), diluting a modulation, or because anisotropic pair breaking saturates. Neither needs Bc,∥ to sit at 0.7 T.

**Standard practice.** Checklist P-13. Needed: Rxx and η to fields where Rxx reaches normal value, with Bc,∥ defined.

**Strongest reading.** The peak lies near the field where dissipation first appears. That correlation does not "directly demonstrate" a superconducting origin.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, Fig. 3b; C-001; C-002
- **Would settle it:** Rxx and η to fields where Rxx reaches normal value, with Bc,∥ defined.
- **Summary:** η halves by 1 T while resistance is still under a tenth of normal.

### B-08: Shape of ZBC versus field

**Claim (verbatim).** "For all field orientations, dI/dV (V = 0) initially increases slowly with the magnetic field, followed by an approximately linear dependence on B∥ , and eventually saturates at higher fields." (p. 8, Fig. 2g)

**Internal evidence and literature.** Fig. 2g: slow start and near-linear middle for all traces. Clear flattening appears for the 30° and 210° traces; the others bend only slightly by 1 T.

**Alternatives.** Not applicable.

**Standard practice.** Needed: Data above 1 T.

**Strongest reading.** Narrower: saturation is seen near the major axis; elsewhere the slope only decreases.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2g
- **Would settle it:** Data above 1 T.
- **Summary:** Only two of the orientations clearly flatten by 1 T.

### B-09: Field slope is two-fold

**Check.** Fig. 2h: slopes ≈1.1 µS/T at 30° and 210° against ≈0.8 µS/T near 120° and 300°. The same data as Fig. 2d in another form, so not an independent check.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2g,h
- **Summary:** The slopes peak at 30° and 210°.

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-05
- Registry changes made in this phase: none
