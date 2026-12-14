# Group C: Magnetotransport and critical current

### C-01: Transport reveals a double transition

**Claim (verbatim).** "Magnetization and transport reveal a double superconducting transition that depends on the applied field and current" (Abstract)

**Internal evidence.** The resistance curves (Fig. 14, 15) show a single onset at 8.2 K and a broad tail. The text states that they were not taken to view the double transition: "we do not do these measured with the interest of visualizing the double transition", and the ac excitation was "without strict control" in Fig. 14. No transport feature is assigned to T_cJ, and no current dependence of a double transition is shown.

**Literature.** No outside source is cited for this claim or needed to judge it.

**Alternatives.** The tail of R(T) may be field-broadened single-step behaviour or a distribution of Tc.

**Standard practice.** R(T) at small fields with a derivative plot; transport Ic(T) to place T_cJ (P-13).

**Strongest reading.** Magnetisation (B-01) shows two steps; transport shows a single onset and a tail.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II.III, text on Fig. 14-15 says the double transition was not looked for
- **Would settle it:** dR/dT of R(T) at 0-200 Oe for the same stripe, with the T_cJ from magnetisation marked.

### C-02: No granular anisotropy in R(T) with angle

**Check.** R(T) curves at theta = 0, 45 and 90 degrees show the same onset (8.2 K) and normal-state R of about 1.56e-4 ohm; the field shifts of the curves look alike. The test is weak for near-spherical grains in a strip, where no anisotropy is expected, but the observation is as stated. Fig. 14 is called ac with uncontrolled excitation and Fig. 15 controlled, so the comparison mixes conditions.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-03: Hall sensor calibrates the applied field

**Claim (verbatim).** "A micro-Hall sensor with ten transverse voltage bridges (5.0 × 0.2 × 0.01 mm³) was used to calibrate the magnetic field actually applied to the sample." (Abstract; Sec. II.III)

**Internal evidence.** The mean of the two residual-field readings is 0.21 Oe (arithmetic correct), a 0.21 Oe correction is small against a 24 Oe period but not against the 2 Oe steps used in Fig. 17-18. The sensor type, its sensitivity and noise, its own calibration, and whether the field at the sample and at the sensor are the same (a 5 mm sensor in series with the sample, field changes across 10 bridges) are not given. It is not stated whether the I-V field values on the legends are the corrected or nominal ones.

**Literature.** No outside source is cited for this claim or needed to judge it.

**Alternatives.** Not an interpretation; no ordinary alternative applies beyond the points above.

**Standard practice.** Sensor specification and calibration against a known field (P-5).

**Strongest reading.** The residual field of the magnet was measured as 0.21 Oe on two occasions; the accuracy of the field at the sample is not documented.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.III, two readings only; no sensor specification
- **Would settle it:** Hall sensor calibration and uncertainty, and the statement whether Fig. 16-18 show corrected fields.

### C-04: Resistivity close to 1e-24 ohm cm found

**Claim (verbatim).** "Also, we found values close to ... for the resistivity." (Sec. IV, Conclusion; Sec. II.III)

**Internal evidence.** The text of Sec. II.III says that for superconductors rho will have values close to 1e-24 ohm cm (the paper points to references [36] and [40]): it is a literature bound, not a result of this work. The measured quantity is the normal-state R of about 1.56e-4 ohm, and the voltage criterion for Ic is 1e-7 V at about 0.1 A, i.e. a resolution of order 1e-6 ohm. A resistance of 5e-23 ohm (C-05) cannot be measured with this set-up. The Conclusion nevertheless lists the value among "we found" results.

**Literature.** No outside source is cited for this claim or needed to judge it.

**Alternatives.** Not an interpretation; no ordinary alternative applies beyond the points above.

**Standard practice.** No gap beyond those in the internal evidence.

**Strongest reading.** The paper's data are consistent with zero resistance to within about 1e-6 ohm; they give no value for a superconducting-state resistivity.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV, "we found values close to"; Sec. II.III, value attributed to [36], [40]
- **Would settle it:** Reword as a literature bound, or give the measurement and its resolution.

### C-05: R = 5e-24 ohm from rho = 1e-24 ohm cm

**Check.** Eq. 20: 1e-24 ohm cm x 0.20 cm / (0.01 cm x 0.40 cm) = 1e-24 x 50 = 5e-23 ohm, a factor of 10 above the printed 5e-24. The length used (0.20 cm) is the strip width, and the section used (0.01 x 0.40) is thickness times length, while the same section gives l x w x t = 0.40 x 0.20 x 0.01 cm; for current along the 0.40 cm length the result would be 1e-24 x 0.40/0.002 = 2e-22 ohm.

- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Eq. 20 recomputed, 5e-23 ohm

### C-06: Maxwell estimate of the alloy resistivity

**Check.** Setting rho_Nb = 0 in the printed Eq. 22/23 gives rho_alloy = rho_Cu (1 - f)/(1 + 2 f), not rho_Cu (1 - 3 f). At f = 0.2 the first is 0.571 rho_Cu (1.21e-9 ohm cm) and the second 0.4 rho_Cu (8.48e-10 ohm cm, the printed value). (1 - 3 f) is only the first-order expansion for small f, and f is the weight fraction, not the volume fraction (about 0.21 for 20 wt% Nb). The measured normal-state R of 1.56e-4 ohm corresponds to about 7.8e-7 ohm cm for L = 0.40 cm and A = 0.002 cm^2, about 900 times the Maxwell value; the paper does not comment on that.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 22-25; limit rho_Nb = 0 gives (1 - f)/(1 + 2 f)

### C-07: Debye cubic temperature dependence explains the resistivity mismatch

**Check.** The mismatch compared is between a normal-state mixture estimate near Tc (8.5e-10 ohm cm) and the zero-resistance state (about 1e-24 ohm cm); the difference is the superconducting transition itself, not the temperature law of Cu. Maxwell's formula contains no temperature dependence, and at 8 K Cu is in its residual-resistivity regime. No calculation is shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.III after Eq. 26, no calculation
- **Would settle it:** Delete, or compare the normal-state resistivity above Tc with the Maxwell value.

### C-08: Jc of 406 A/cm2 (Cu20, 2 K) and 152.5 A/cm2 (Cu10, 4 K)

**Claim (verbatim).** "≈ 406 A / cm at T =2 K ... ( H ) ≈ 152.5 A / cm at T =4 K" (Sec. II.III)

**Internal evidence.** Using the Cu20 section 0.20 x 0.01 = 0.002 cm^2 (stated in Table 1 and Eq. 20), Ic at 4 K is 0.156 A in Fig. 18 (78 A/cm^2) and about 0.04 A in Fig. 17 (20 A/cm^2). 406 A/cm^2 at 2 K would need 0.81 A, while the current axis of Fig. 16 ends at 0.18 A, and Fig. 16 is labelled Cu10wt%Nb, not Cu20. No 4 K I-V trace of Cu10 and no 2 K trace of Cu20 is shown. The section used for Cu10 is not stated (Table 1 gives 0.15 x 0.016 = 0.0024 cm^2, which makes 152.5 A/cm^2 equal to 0.37 A). The field at which the values apply and the criterion are not stated, and no uncertainty is given.

**Literature.** No outside source is cited for this claim or needed to judge it.

**Alternatives.** Not an interpretation; no ordinary alternative applies beyond the points above.

**Standard practice.** No gap beyond those in the internal evidence.

**Strongest reading.** 

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 16-18 and Table 1, values not reproducible from the traces shown; labels of Fig. 16 vs text
- **Would settle it:** The I-V traces behind each Jc, the cross-section used and the field.

### C-09: Central maximum of Ic at low field

**Claim (verbatim).** "The critical current Ic(H,T) shows a central maximum at low fields, followed by a long tail" (Abstract; Fig. 16-18)

**Internal evidence.** Fig. 18 (4.0 K, labelled Cu20wt%Nb, 1e-7 V criterion) shows Ic falling from about 0.16 A at 0 Oe to about 0.09 A at 14-16 Oe, a central maximum of width of order 10 Oe. Fig. 17 (same label, T and field range up to 20 Oe) shows all I-V curves nearly overlapping with onset at about 0.04 A and no systematic decrease with field. The two figures disagree by a factor of 4 in Ic and in their field dependence. The 1e-7 V criterion is only about two to three times the noise amplitude in Fig. 18 and the baseline wanders by about -0.05 uV, so Ic carries an uncertainty that is not given. The "long tail" to 200 Oe is in the missing figure.

**Literature.** A peak of Ic at zero field is expected for coupled grains (the paper's [23]; not opened).

**Alternatives.** Thermal drift or contact changes between runs could explain the difference between Fig. 17 and 18; the paper does not say.

**Standard practice.** Ic(H) with error bars from repeated sweeps (P-3, P-23).

**Strongest reading.** Fig. 18 supports a low-field maximum of Ic in one run at 4 K; Fig. 17 does not reproduce it, and the long tail cannot be seen.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 18 versus Fig. 17, same label and temperature, Ic 0.16 A vs 0.04 A
- **Would settle it:** Ic(H) from repeated field sweeps on one stripe, with error bars.

### C-10: Small Ic oscillations of period about 24 Oe

**Claim (verbatim).** "followed by a long tail and small oscillations of period ΔH≈24 Oe" (Abstract; Sec. III, Eq. 56; figure cited as "Ref. [XX]")

**Internal evidence.** The diagram of Ic(H) normalised to Ic(0) = 156 mA with the 24 Oe oscillations and the model curve is cited about nine times as "Ref. [XX]" and once as "figure26"; it is not in the PDF. The text says the oscillations are "small" and that the model curve with exponent 1/2 shows them poorly, so a version with exponent 2 is drawn so that the oscillations can be seen with greater amplitude. The visible I-V families show a field step of 2 Oe (Fig. 17, 18), small compared with 24 Oe, and the right panel of Fig. 17 (66-86 Oe) shows curves lying on top of each other. No amplitude, no number of periods, no uncertainty and no repeat sweep is available to me.

**Literature.** Interference-type oscillations in networks with defined loop areas are well documented (C-006, abstract on commensurability structures in wire networks). For a random 3D assembly with a distribution of loop areas, the literature the paper builds on ([23d] title: quantum interference in a granular superconductor) is not opened.

**Alternatives.** Noise and the wandering baseline in the I-V traces at a 1e-7 V criterion; flux jumps; temperature drift between sweeps; heating at 0.1-0.16 A; a field step or Hall-sensor non-linearity; a single-junction diffraction pattern with a different period.

**Standard practice.** Raw Ic(H) with error bars from repeated sweeps, several criteria, and reversal of the field sweep direction (P-10, P-11, P-21, P-23).

**Strongest reading.** Nothing in the supplied pages shows an oscillation of Ic(H) with period 24 Oe.

- **Verdict:** Cannot Evaluate
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: the Ic(H) diagram cited as "Ref. [XX]" and "figure 26" is absent from the PDF
- **Would settle it:** The Ic(H) data (field, Ic, uncertainty) behind the 24 Oe oscillations, with the sweep protocol.

### C-11: Normal-state resistance of about 1.56e-4 ohm

**Check.** Fig. 14b shows R(T) at H = 0 saturating at 1.56e-4 ohm above 8.2 K, in agreement with Fig. 14a, 15 and with the voltage scale of Fig. 17 (about 10 uV at 0.1 A). No uncertainty is given; the scatter in Fig. 14b is about 1e-7 ohm.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 4 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-10
- Registry changes made in this phase: none
