# Phase 3: Scrutiny, Group C: Magnetotransport and critical current

Claims with two-digit ids (C-05) are claims; three-digit ids (C-003) are citations in `citations.json`. Checklist items P-n are in `01_checklist_and_references.md`.

### C-01: Hall-sensor calibration of the applied field

**Claim (verbatim).** "A micro-Hall sensor with ten transverse voltage bridges (5.0 × 0.2 × 0.01 mm³) was used to calibrate the magnetic field actually applied to the sample." (Abstract; Sec. II.III; Conclusion)

**Internal evidence.** The mean of 0.19 and 0.23 Oe is 0.21 Oe (checked). The sensor material, sensitivity, resolution, excitation current and offset handling are not given; the sensor is wired in series with the sample, so it carries the same current, up to 0.2 A. The Hall-voltage resolution needed for 0.02 Oe is not shown. No calibration data are shown ("found elsewhere or at the supplementary material"). The sensor measures the field at its own position, and no statement links it to the sample position. The measured values are used only to define a zero offset of 0.21 Oe; whether the V(I) fields (1.9-86 Oe) were corrected is not stated.

**Literature.** No source is cited for the method. A magnet remanent field after 90 kOe is, in my recollection, tens of oersted for a PPMS magnet unless a reset or oscillate mode is used; I did not verify this in this run, and it is not relied on.

**Alternatives.** The remanent field of the magnet, and the sensor's own offset and thermal drift, could be larger than the stated 0.2 Oe.

**Standard practice.** Sensor characterisation, calibration data, offset handling and the reset history before each run (P-5, P-48, P-49). (checklist: P-5, P-48, P-3)

**Strongest reading.** A sensor was used and gave a residual-field estimate of 0.21 Oe (two readings); it is not shown to establish the field to the accuracy that the 24 Oe period requires.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II.III (no sensor specification or data)
- **Would settle it:** Sensor type and sensitivity, raw Hall data against known fields, and the magnet history before the Ic(H) runs.

### C-02: Double transition in transport, dependent on current

**Claim (verbatim).** "Magnetization and transport reveal a double superconducting transition that depends on the applied field and current" (Abstract; Sec. II.III; Figs. 14-15)

**Internal evidence.** Figs. 14 and 15 show an onset at 8.2 K and a broad foot down to a low-resistance state, field dependent. The text says: "we do not do these measured with the interest of visualizing the double transition". No R(T) at different currents is shown, so the current dependence is not shown; the only current dependence is the V(I) criterion at fixed temperatures. No zero-resistance value is given. The 90° panel has an axis of 10^-5 Ω with a normal-state value of about 1.6 × 10^-4 Ω (the panel and the text use different scales and a normalised plot).

**Literature.** None needed for the observation; [34] concerns magnetization.

**Alternatives.** A single, broadened transition with a field-dependent foot (flux flow in an inhomogeneous sample) has the same shape.

**Standard practice.** R(T) at several excitation currents showing the second step and a four-terminal zero-resistance value (P-24, P-28, P-33). (checklist: P-24, P-27, P-28, P-33)

**Strongest reading.** Transport shows a single onset at 8.2 K and a field-broadened foot; a distinct second transition or a current dependence of one is not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: Sec. II.III, text before Fig. 14 (not taken to show the double transition); paper: Figs. 14-15
- **Would settle it:** R(T) at different currents and fields, with the second step marked by a criterion and the same temperature as in chi'(T).

### C-03: No granular anisotropy in transport

**Check.** The onset at 8.2 K is unchanged with angle (labelled "não muda"). The fields shown in Figs. 14-15 reach 1 T (10 kOe), not the 90 kOe stated in the abstract. The field-induced broadening is not compared quantitatively between angles, and for a thin strip a perpendicular field has a large demagnetisation effect, so the absence of angular difference in the onset is expected for any granular sample. The narrow statement (onset Tc independent of orientation) is established.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 14-15
- **Would settle it:** Resistance at fixed temperature versus field at the three angles, with the strip geometry.

### C-04: Critical current densities of 406 and 152.5 A/cm²

**Claim (verbatim).** "we used the data on the figures 17 and 18 tofind the value of the critical current density for the two samples" (Sec. II.III (after Fig. 18))

**Internal evidence.** For the Cu20wt%Nb cross-section (0.2 × 0.01 = 0.002 cm²), J_c = 406 A/cm² corresponds to 0.81 A; the V(I) data of Figs. 16-18 extend to 0.18 A at most. Ic(0) = 156 mA (Sec. III) gives 78 A/cm². The value for Cu10wt%Nb (152.5 A/cm² at 4 K) would be 0.37 A for its cross-section, and no Cu10wt%Nb V(I) data are shown (Figs. 17-18 are labelled Cu20wt%Nb). Fig. 17 (4 K) shows a voltage threshold near 40 mA for all fields; Fig. 18 (4 K) shows thresholds of about 100-170 mA.

**Literature.** None needed.

**Alternatives.** A different cross-section (a thicker strip, or a different current path) might explain the numbers, but none is stated.

**Standard practice.** State the cross-section used, the voltage-lead spacing, and show the data from which each J_c was taken (P-31). (checklist: P-16, P-17, P-23, P-31)

**Strongest reading.** Ic of order 0.1 A is shown for Cu20wt%Nb at 2 and 4 K, which is about 80 A/cm² for the stated cross-section; the quoted J_c values are not reproduced from the stated geometry and the figures.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.III J_c values vs Table 1 geometry and Figs. 16-18 current range; paper: Fig. 17 vs Fig. 18
- **Would settle it:** The cross-section and the data used for each J_c, and the Cu10wt%Nb V(I) curves.

### C-05: Central maximum and long tail of Ic(H)

**Claim (verbatim).** "The critical current I c(H,T) shows a central maximum at low fields, followed by a long tail and small oscillations of period ΔH≈24 Oe" (Abstract; Sec. III; "Ref. [XX]" figure on p. 32; Figs. 17-18)

**Internal evidence.** The extracted Ic(H) curve is not in the paper. The raw V(I) curves are partial evidence: in Fig. 18 (4 K) the threshold moves to lower current as H rises from 0 to 16 Oe (consistent with a central maximum); in Fig. 17 (4 K, same sample label) the curves for 1.9-20 Oe superimpose with no visible dependence, and the 66-86 Oe curves differ only by a few percent. The criterion is 10^-7 V, 0.1 µV, which in Figs. 17 and 18 is of the order of the baseline scatter. "Long tail" is not shown anywhere.

**Literature.** [23] (C-003, abstract) reports field dependence of critical currents of granular samples with a central peak at H = 0; and Raboutou et al. (C-005) report the same peak experimentally for a 3D assembly of about 10^6 Josephson-linked grains. A central maximum is thus the expected shape and does not discriminate between models.

**Alternatives.** A decrease of Ic with field from self-field, heating, or flux flow at the contacts; Ic defined at the noise floor.

**Standard practice.** Ic(H) with error bars and the unprocessed V(I) data (P-10, P-23). (checklist: P-10, P-18, P-22, P-23, P-51)

**Strongest reading.** Some V(I) data show a decrease of the threshold current with field; the Ic(H) curve itself, its tail and its oscillations are not shown.

- **Verdict:** Cannot Evaluate
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: p. 32 caption "Shown in Ref. [XX]", figure absent; paper: Fig. 17 vs Fig. 18
- **Would settle it:** The Ic(H) figure with data points, error bars and the V(I) curves from which it was extracted.

### C-06: Small oscillations of period 24 Oe

**Claim (verbatim).** "small oscillations of period ΔH≈24 Oe, attributed to quantum interference between coupled grains" (Abstract; Sec. III (Eq. 56); Conclusion)

**Internal evidence.** The observation of oscillations rests on a figure that is not in the PDF. No amplitude, number of periods, error bar, or reproducibility is stated. The 24 Oe period is taken from a dashed curve with the exponent changed from 1/2 to 2 so that the oscillations appear in greater amplitude (Eq. 55); a period read from a modified model curve is not a measurement. The raw V(I) curves (Figs. 16-18) show no visible periodic structure for fields of 1.9-20 Oe (Fig. 17), where one or two periods would occur. The field accuracy needed (a few oersted) is not demonstrated (C-01).

**Literature.** Oscillatory Ic(H) in granular networks is a topic of [23] and related work, but the model [23] (C-003) gives a central peak and a decay controlled by the sample penetration depth, not a train of oscillations with a fixed period set by a grain-scale area.

**Alternatives.** Noise at a 0.1 µV criterion, flux jumps or thermal instabilities, field-sweep steps of about the oscillation period, and field offset or hysteresis of the magnet.

**Standard practice.** Ic(H) with error bars, several field sweeps and samples, a definition of period and a power-spectrum or fit with uncertainty (P-21, P-23). (checklist: P-10, P-11, P-21, P-22, P-23, P-47, P-48)

**Strongest reading.** Nothing can be said about the oscillations from the material supplied.

- **Verdict:** Cannot Evaluate
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-05
- **Basis:** paper: p. 32 caption "Shown in Ref. [XX]", figure absent; paper: Eq. 55 text, exponent changed to 2
- **Would settle it:** The Ic(H) data with error bars, the V(I) curves, and repeat sweeps in fields up to about 200 Oe in steps well below 24 Oe.

### C-07: Resistivity of about 1e-24 Ohm cm

**Claim (verbatim).** "Also, we found values close to … for the resistivity." (Conclusion; Sec. II.III, Eqs. 19-20)

**Internal evidence.** The value ρ ≈ 10^-24 Ω cm is quoted from [36], [40] as the "typical" value for a superconductor; it is not a measurement from this sample. With the paper's numbers Eq. 20 gives 5 × 10^-23 Ω, not 5 × 10^-24 Ω, and it uses the width as length and the length as width. The only measured resistance quoted is 1.56 × 10^-4 Ω in the normal state, which with L = 0.4 cm and A = 0.002 cm² would be about 7.8 × 10^-7 Ω cm (assuming the voltage leads span the sample). No resistance resolution or residual value in the superconducting state is stated.

**Literature.** A resistivity of 10^-24 Ω cm is the order of an experimental upper bound from persistent-current experiments in the literature; I did not open a source for this in this run and do not rely on it.

**Alternatives.** Not applicable: the statement is that a literature value was found in the data.

**Standard practice.** The measured zero-state resistance and the voltage resolution in ohms, relative to the normal-state resistance (P-24). (checklist: P-24, P-31, P-17)

**Strongest reading.** No resistivity of this size was measured here; the figure is quoted from the literature.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 20 recomputed; Sec. II.III text before Eq. 19
- **Would settle it:** The zero-resistance floor in ohms, and the voltage resolution of the measurement.

### C-08: Cubic temperature dependence explains the Maxwell mismatch

**Check.** The comparison sets a normal-state estimate of the Cu-matrix resistivity at T_c (8.5 × 10^-10 Ω cm, Eq. 26) against 10^-24 Ω cm, the superconducting limit. The two are different physical states, so no mismatch is to be explained by a temperature law. The text uses 1 - 3f, the first-order form of Maxwell's formula; with ρ_Nb = 0 the full formula gives (1 - f)/(1 + 2f) = 0.57, not 0.40. The explanation is a non sequitur.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-07
- **Basis:** paper: Eqs. 21-26 recomputed
- **Would settle it:** Remove the comparison or compare the measured normal-state resistance with the effective-medium estimate for the same temperature.

## Group C summary

- Verdicts: 0 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-06
- Registry changes made in this phase: none
