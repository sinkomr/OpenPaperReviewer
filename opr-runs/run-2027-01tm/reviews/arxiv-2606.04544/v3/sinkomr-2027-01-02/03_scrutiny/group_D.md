# Group D: Magnetic field

### D-01: Resonance moves down with B_y

**Check.** Fig. 4a and raw traces: 241.85, 241.14, 240.64, 239.99, 238.49 and 236.21 MHz at 0, 0.2, 0.3, 0.4, 0.5 and 0.6 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Monotonic shift in the data.

### D-02: Kinetic inductance explains the shift

**Claim (verbatim).** "We attribute this shift to the increase in kinetic inductance of the superconducting spiral inductors, as the magnetic field reduces the Cooper-pair density." (Sec. IV, p. 4)

**Internal evidence.** The 2.3% frequency fall by 0.6 T needs about 5% more inductance if only L changes. No estimate of the kinetic-inductance fraction of the Nb spiral is given.

**Literature.** Magnetic field raises the kinetic inductance of superconducting spirals [C-003].

**Alternatives.** Vortex dissipation and vortex inductance, or changes in capacitance. The resonance is taken with the device pinched off, so the nanowire is unlikely to contribute.

**Standard practice.** No test such as temperature dependence or an inductor-only chip.

**Strongest reading.** The shift is consistent with a field-induced rise of the spiral's inductance.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-003
- **Would settle it:** Estimate the kinetic fraction, or measure a bare resonator in field.
- **Summary:** Plausible and consistent with known behaviour, not isolated.

### D-03: Suppression at 0.7 T, stable to 0.3 T

**Check.** Raw traces [C-001]: fitted width 2.8–3.3 MHz from 0 to 0.6 T, depth within 0.5 dB up to 0.3 T, centre moving 1.2 MHz; no narrow dip at 0.7 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Supported by the raw traces.

### D-04: Mapping barely changes below 0.4 T

**Claim (verbatim).** "The mapping barely changes for fields below 0.4 T." (Sec. IV, p. 5)

**Internal evidence.** Fig. 4c adds vertical offsets so that curves meet at G = 2.5 × 2e²/h; the notebook values are 0, 0, −1.3, −10.3, −21.6 and −47 µV at 0–0.6 T [C-001]. Even after offsetting, the pinched-off ends in Fig. 4c differ (about 333 µV at 0 T, 350 µV at 0.4 T). Without offsets the pinched-off V_rf is 335, 343, 349 and 364 µV at 0, 0.2, 0.3 and 0.4 T, on a full range of about 115 µV. Applying the zero-field polynomial to the deposited field data: a true G = 0.50 reads 0.56 (0.2 T), 0.65 (0.3 T), 0.93 (0.4 T); a true 0.10 reads 0.14, 0.17, 0.27; a true 1.00 reads 1.08, 1.26, 2.06.

**Literature.** Not applicable.

**Alternatives.** The offsets could stand for a line-background change that a user could calibrate at high conductance; then a calibration at each field is needed, which is the opposite of an unchanged mapping.

**Standard practice.** P-3, P-6: offsets are mentioned (p. 5) but their sizes are not.

**Strongest reading.** After a per-field offset the shape stays similar up to about 0.3 T. The paper states that offsets were added (Sec. IV, p. 5) and measures V_rf and G together at each field, so the compatibility conclusion stands with recalibration.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c; C-001
- **Would settle it:** Plot V_rf against G without offsets, or give a per-field calibration and its error.
- **Summary:** Only the shape is preserved; without the added offsets the zero-field conversion errs by 30% at 0.3 T.

### D-05: Feasible at fields where zero modes can emerge

**Claim (verbatim).** "Furthermore, the feasibility of rf reflectometry is verified under finite magnetic fields where zero-energy modes can emerge." (Abstract)

**Internal evidence.** At 0.2 T out of plane the resonance is 0.7 MHz lower, equally narrow and slightly deeper; V_rf stays monotonic in G up to 0.5 T (Fig. 4). Gate maps at 0.2 and 0.4 T resemble zero field.

**Literature.** The group's PbTe-Pb zero-bias peaks are reported at 0.14–0.30 T in one device [C-007], and field-induced inner-state crossings near 0.1–0.2 T [C-008]; the direction is nearly, not exactly, out of plane.

**Alternatives.** The test field is B_y, whereas [C-007] uses a direction 19° from y; the in-plane data suggest this tilt is benign.

**Standard practice.** P-13: no sensitivity figure in field. Feasibility does not need it.

**Strongest reading.** The resonator and a recalibrated rf readout work at 0.2 T and up to about 0.5 T out of plane.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; C-001; C-007
- **Summary:** The resonance and its gate response survive the relevant fields.

### D-06: In-plane fields up to 1 T

**Claim (verbatim).** "the resonance dip barely changes up to 1 T for both Bz and Bx , as shown in Figs. 8(a) and 8(d). This behavior is also evident from the Vrf versus G mapping" (Appendix D, p. 7)

**Internal evidence.** Resonances: 241.3 MHz at B_z = 1 T and 241.4 MHz at B_x = 1 T against 241.85, similar width. The V_rf–G relation changes more than stated: at B_x = 1 T the pinched-off V_rf is 352 µV against 335 µV, and the zero-field polynomial reads a true 0.50 as 0.60; at B_z = 1 T it reads 0.56 [C-001]. Figs. 8c,f are offset (the B_x offsets reach −17.6 µV). The text points to Fig. 8(d) for the mapping; the panel is 8(f).

**Literature.** Not applicable.

**Alternatives.** As for D-04.

**Standard practice.** P-6, P-9.

**Strongest reading.** The resonance survives 1 T in plane; the conversion shifts noticeably.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8; C-001
- **Would settle it:** Show the mapping without offsets.
- **Summary:** Resonance stable, mapping less so.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
