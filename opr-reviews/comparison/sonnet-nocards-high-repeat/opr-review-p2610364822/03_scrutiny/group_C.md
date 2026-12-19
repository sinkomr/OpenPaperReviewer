# Group C: Transport and critical current

Sources used in this group: C-003 and C-004 (Rosenblatt et al., abstracts), C-002 (abstract). The extracted Ic(H) curve with its fits is not in the PDF; only its caption and text are.

### C-01: Hall-sensor field calibration

**Claim (verbatim).** "A micro-Hall sensor with ten transverse voltage bridges (5.0 × 0.2 × 0.01 mm³) was used to calibrate the magnetic field actually applied to the sample." (Abstract; Sec II.III)

**Internal evidence.** The paper gives two calibrations of the residual field, 0.19 and 0.23 Oe (mean 0.21 Oe, arithmetic correct), and subtracts 0.21 Oe. It states that the "experimental calibration data ... can be found elsewhere or at the supplementary material section for this manuscript"; the supplementary section holds only a private note about EDS curves (Q-15). The sensor type, sensitivity, resolution, position relative to the sample, drive current and temperature are not given; the sensor is "connected in series" with the sample, so it carries the bias current (up to 0.18 A), which is not discussed. The arXiv abstract gives the sensor size in μm, the PDF in mm.

**Literature.** None opened. (From recollection and not relied on: superconducting magnets commonly carry a remanent field of order 10 Oe after high-field excursions unless reset, which would make the stated 0.2 Oe remarkable and should be documented.)

**Alternatives.** Not applicable.

**Standard practice.** Document the calibration (P-5): sensor, reference, procedure, and the field after the preceding high-field runs.

**Strongest reading.** A Hall sensor was used and a residual field of about 0.2 Oe was measured twice; its accuracy cannot be judged.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** The calibration data and the sensor specification, with the residual field after high-field runs.

### C-02: No granular anisotropy

**Claim (verbatim).** "there is no evidenceof granular anisotropy in the magneto transportR dc ( V , H ,T , θ )properties of the sample Cu20wt%Nb" (Sec II.III p21)

**Internal evidence.** Figs 14-15 give R(T) at θ = 0, 45, 90 degrees with onsets at 8.2 K for all three, the basis stated for the conclusion ("Não muda para θ = 45°: Tc = 8.2 K"). The zero-field onset is trivially angle independent. The field-dependent parts differ in range (fields to 10, 8 and 3 kOe respectively) and in measurement conditions: Fig 14 is "without strict control" of the ac excitation, Fig 15 "with the control". No overlay at matching fields is shown. The plots do not permit a quantitative angular comparison of the field-dependent parts.

**Literature.** Not needed.

**Alternatives.** An isotropic response is expected for roughly spherical grains, as the paper says; but a null result from non-comparable runs is weak.

**Standard practice.** Compare R(T) at the same fields and excitation for different angles (P-6, P-19, P-21).

**Strongest reading.** The resistive onset is the same for the three orientations; the field-dependent anisotropy is not examined.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs 14-15
- **Would settle it:** Matched-field, matched-excitation R(T) for the three angles on one sample.

### C-03: Double transition in transport, depending on current

**Claim (verbatim).** "Magnetization and transport reveal a double superconducting transition that depends on the applied field and current" (Abstract)

**Internal evidence.** The magnetisation part is supported (B-01, B-05). In transport, Figs 14-15 show a single onset at 8.2 K with a broad, field-dependent foot; the paper says explicitly that the resistance curves were not taken "with the interest of visualizing the double transition" (Sec II.III p20). No second transition is marked in any R(T) curve. The I-V curves (Figs 16-18) are taken at fixed 2 K and 4 K, so no current dependence of TcJ is shown; the current dependence of Ic with field is a different quantity. The abstract states both a transport double transition and a current dependence.

**Literature.** Not needed.

**Alternatives.** A broad resistive tail may reflect granularity, current inhomogeneity, or contacts; none is distinguished.

**Standard practice.** Show dR/dT or R(T) at different currents with both features marked (P-13).

**Strongest reading.** Magnetisation shows two steps that depend on field; transport shows the onset, a field-dependent tail and a field-dependent Ic.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec II.III p20; Figs 14-18
- **Would settle it:** R(T) at several bias currents on the same sample with both transitions identified.

### C-04: Critical-current extraction

**Claim (verbatim).** "These measurements, I × V were very important so that we could extract the spectrum of the I c points, with a cut-off voltage criterion: V cut-off = 10^-7 V." (Fig 17 caption; Sec II.III)

**Internal evidence.** Two 4 K data sets are labelled for the same sample (Cu20wt%Nb) and the same criterion. In Fig 17 the voltage reaches 1e-7 V at about 35-45 mA and the curves for H = 1.9-20 Oe superimpose (no visible field dependence); the curves for 66-86 Oe are similar in current. In Fig 18 the 1e-7 V crossing is at about 0.16 A at 0 Oe and falls to about 0.095 A at 16 Oe, a strong monotonic field dependence over the same 0-16 Oe range. The two differ by a factor of about 4 in Ic and in field dependence; the paper does not mention it. Fig 18's left and right panels show the same 0-16 Oe data on different axes, the left axis labelled "I [mA]" with values in A. The criterion is a voltage, not an electric field: the tap spacing is not given. The baseline noise in Fig 18 is about ±2e-8 V, one fifth of the criterion. The measurement protocol is described as "completely ac and dc".

**Literature.** None needed.

**Alternatives.** Different contacts, different thermal anchoring, or a different run; each would need to be stated.

**Standard practice.** An Ic criterion stated as an electric field with tap spacing, and reproducibility between runs (P-23, P-24).

**Strongest reading.** Ic was extracted with a 1e-7 V criterion from I-V curves whose internal consistency, for a given sample at 4 K, is not established.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs 17 and 18
- **Would settle it:** Raw I-V data with tap geometry and repeated runs at one temperature and field.

### C-05: Critical current densities

**Claim (verbatim).** "The values obtained were (a) J_C^{Cu20wt%Nb}(H) ≈ 406 A/cm² at T = 2 K and (b) J_C^{Cu10wt%Nb}(H) ≈ 152.5 A/cm² at T = 4 K." (Sec II.III p24)

**Internal evidence.** The Cu20wt%Nb strip is 0.40 x 0.20 x 0.01 cm (Table 1; Sec III p31). Ic(0) is 156 mA (Sec III) and the I-V curves give about 0.175 A at 2 K (Fig 16) and about 0.16 A at 4 K (Fig 18). With a cross-section 0.2 x 0.01 cm^2 these correspond to 78-88 A/cm^2; with 0.4 x 0.01 cm^2, 39-44; the value 406 A/cm^2 would need a cross-section of about 4e-4 cm^2, matching none of the stated dimensions. Jc(H) at a field above zero cannot exceed Jc(0) for a monotonically falling Ic. The Cu10wt%Nb value (152.5 A/cm^2) refers to I-V data that are not shown, and compares two different samples at two temperatures.

**Literature.** C-002 reports Jc <10 A/cm^2 in slowly cooled Cu-Nb and higher values at fast cooling, so the order of magnitude is plausible; this does not check the number.

**Alternatives.** A different cross-section (for example only the grain-carrying cross-section) or a different definition; none stated.

**Standard practice.** State the area, the field, the temperature and the uncertainty (P-3, P-17).

**Strongest reading.** The Jc of Cu20wt%Nb at 2 K is of order 90 A/cm^2 on the stated geometry.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec II.III p24 and Sec III p31-32; Table 1
- **Would settle it:** The cross-sectional area used and the corresponding Ic.

### C-06: Central maximum of Ic(H) and a long tail

**Claim (verbatim).** "The critical current Ic(H,T) shows a central maximum at low fields, followed by a long tail" (Abstract; Sec III)

**Internal evidence.** Fig 18 (4 K, 2 Oe steps) shows the Ic from 0.16 A at 0 Oe falling to about 0.095 A at 16 Oe, so a maximum at zero field is visible. Fig 16 (2 K, 5 Oe steps to 200 Oe) shows I-V curves moving to lower current with field, bunching together at higher fields. The extracted Ic(H) curve, which would show the "long tail", is the figure missing from the PDF. Ic(T) is not shown, though the abstract writes Ic(H,T). Fig 17 (C-04) shows no field dependence at 4 K for 0-20 Oe.

**Literature.** C-004 (abstract) reports that for a 3D assembly of about 1e6 Josephson-linked grains the "main features of the data are well reproduced by the model, particularly the critical current peak at H=0". A central peak is therefore expected for random-orientation junction assemblies and is consistent with the claim.

**Alternatives.** Self-field and thermal effects also reduce Ic at low field in a strip.

**Standard practice.** Plot Ic(H) with errors from the I-V data (P-10).

**Strongest reading.** At 4 K Ic is largest at zero field and falls with field; the form of the tail and the temperature dependence are not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig 18; C-004
- **Would settle it:** The Ic(H) curve with error bars for several temperatures.

### C-07: Oscillations of period 24 Oe

**Claim (verbatim).** "small oscillations of period ΔH≈24 Oe" (Abstract; Sec III; Sec IV)

**Internal evidence.** The evidence is a plot of Ic(H)/Ic(0) with fit lines, referred to as "Ref. [XX]" and "figure 26" and described by a caption ("The line represents the adjustment made through the use of equation 45") that is present (pp30, 32) without the image. The supplied raw data, Fig 18 (4 K, 0-16 Oe at 2 Oe steps), show Ic falling monotonically from 0.16 to 0.095 A, with no recognisable oscillation in 16 Oe, two thirds of a 24 Oe period; the other Ic(H) data in the PDF are I-V curves at 2 K (5 Oe steps, Fig 16) from which Ic(H) cannot be read to the precision a small modulation would need. Fig 17 shows no field dependence at all at 4 K over 0-20 Oe. The paper also states that the period 24 Oe is "estimated" from the model curve (E-04), not extracted from data. No amplitude, no error bars and no number of periods is stated.

**Literature.** C-004 (abstract) reports measured Ic(H) with a peak at H = 0 and says nothing about periodic oscillations; the paper cites no source for oscillations in a random 3D assembly (F-03).

**Alternatives.** Statistical scatter between runs (as in C-04), field sampling, thermal drift, hysteresis and flux jumps, and geometric averaging over many junction areas would all produce small non-monotonic structure.

**Standard practice.** Show the data with error bars, field sweeps in both directions, and a test of periodicity (P-1, P-10, P-12, P-13, P-23).

**Strongest reading.** Nothing in the supplied PDF shows oscillations; what the paper says it shows is in a figure that was not included.

- **Verdict:** Cannot Evaluate
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: pp30 and 32 (captions without figures); Fig 18
- **Would settle it:** The missing Ic(H) figure with the underlying data and the sweep protocol.

### C-08: Resistivity of about 1e-24 Ohm cm

**Claim (verbatim).** "Also, we found values close to ρ ≈ 10^-24 Ω cm for the resistivity." (Sec IV)

**Internal evidence.** The value is quoted from [36] and [40] in Sec II.III as the resistivity "of superconductors" and is then carried into the Conclusion as something "found". The measured resistance in Figs 14-15 goes to the zero of an axis graduated in 1e-5 Ohm (Fig 14a, -2 to 16 x 1e-5 Ohm); a resistance of about 1e-6 to 1e-5 Ohm on the geometry stated corresponds to a resistivity of order 1e-9 to 1e-8 Ohm cm, so a value near 1e-24 Ohm cm cannot be resolved. Eq 20 is numerically wrong (1e-24 x 0.20/(0.01 x 0.40) = 5e-23, not 5e-24) and swaps length and width (L = 0.4 cm, cross-section 0.2 x 0.01 cm^2 would give 2e-22 Ohm).

**Literature.** [36], [40] are books not opened; the value is a standard persistent-current bound and not a measured quantity.

**Alternatives.** Not applicable.

**Standard practice.** State a measurement floor and say "below".

**Strongest reading.** The measured resistance falls below the resolution of the instrument; no resistivity of 1e-24 Ohm cm was measured.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs 14-15; Eq 20
- **Would settle it:** Stating the measurement floor.

### C-09: Transport fields up to 90 kOe

**Claim (verbatim).** "Transport properties, including magnetoresistance, V(I) curves and the critical current Ic(H,T), were measured at fields up to 90 kOe." (Abstract)

**Check.** The R(T) curves in Figs 14-15 go up to 1 T (10 kOe; Fig 14 caption "from 0 T to 1 T"), the I-V curves to 420 Oe (Fig 18) and the Ic(H) to about 200 Oe. 90 kOe is the capability of the PPMS, quoted again in the Conclusion; no 90 kOe data appear.

- **Verdict:** Unsupported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Figs 14-18
- **Would settle it:** Showing the high-field transport data or restating the range.

### C-10: Normal-state resistance plateau

**Check.** Fig 14b shows the plateau at 1.56 x 10^-4 Ohm above the 8.2 K onset at H = 0, θ = 0.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-11: Zero-field critical current of 156 mA

**Check.** The 4 K zero-field curve of Fig 18 reaches 0.1 µV at about 0.16 A, consistent with 156 mA; the temperature of the 156 mA is not stated and Fig 17 disagrees (C-04).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 3 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-04 (C-05, C-06, C-07), C-07 (E-01, E-02, E-03, E-07, F-03)
- Registry changes made in this phase: none
