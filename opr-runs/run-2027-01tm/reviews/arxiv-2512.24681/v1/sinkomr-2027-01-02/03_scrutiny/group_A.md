# Group A: Device, strain and static calculations

### A-01: TDBG twist angle

**Claim (verbatim).** "The TDBG device, consisting of two bilayer graphene sheets stacked with a twist angle of 1.1◦" (p.5)

**Internal evidence.** Fig. 2f gives n = 3.46×10^12 cm^-2 at ν = 4.356, so n(ν=4) = 3.18×10^12 cm^-2; the n and ν axes of Figs. 2-4 agree. With n(ν=4) = 8θ²/(√3 a²), a = 0.246 nm, θ = 1.17°. A 1.1° twist gives 2.81×10^12 cm^-2, 12 % lower. The published SI list of figures (S8) calls the TDBG twist angle 1.16°.

**Literature.** Not needed: geometry of the moiré cell.

**Alternatives.** A rounded nominal angle, or a different definition of ν, which the text does not state.

**Standard practice.** The angle and how it was extracted are normally stated (P-7).

**Strongest reading.** A TDBG device with a twist angle near 1.1-1.2°.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2f caption; Fig. 2e axes; SI list of figures (S8)
- **Would settle it:** The gate-capacitance and angle extraction (SI section X.1, not recovered).
- **Summary:** Stated densities imply about 1.17°, not 1.1°.

### A-02: DC strain changes Rxx

**Check.** Fig. 2f shows a monotonic 0.09 kΩ (2 %) change over about 180 V, larger than the scatter. It shows a response to the DC piezo voltage; it gives no strain value and says nothing about AC transmission at 1.5 K. Repeat or return sweeps are not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Monotonic resistance change with DC piezo voltage.

### A-03: AC strain applied

**Claim (verbatim).** "A sinusoidal strain of frequency ωm , δum (t) ∝ sin(ωm t) is applied to the devices via the strain cell. ωm is kept low to ensure adiabatic evolution of the electronic wavefunction." (p.5)

**Internal evidence.** The drive is a 10 V peak-to-peak voltage at 177 Hz. No main-text measurement gives the delivered AC strain, its amplitude or its phase at the sample. Adiabaticity is certain: ħω_m is about 10^-12 eV.

**Literature.** AC-strain transport normally reports the measured strain, as in the elastoresistance method of Hristov et al. [C-003].

**Alternatives.** The signals could follow the drive voltage electrically rather than mechanically (see B-10).

**Standard practice.** A calibrated strain amplitude per volt at the measurement temperature (P-2).

**Strongest reading.** An AC voltage was applied to the strain cell; the DC actuator does strain the device.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.5, Fig. 2f
- **Would settle it:** A strain-gauge or capacitance-sensor reading of the AC strain at 1.5 K.
- **Summary:** Drive applied; dynamic strain at the sample not measured in the main text.

### A-04: Calculated strain sensitivity

**Check.** SI section I (published version) gives the strained continuum model, with strain applied to the bottom bilayer only, which the main text does not say; a homogeneous strain through a membrane would strain both. No numerical parameters for the plotted k point or Fermi level are given in the recovered pages. Ω_z changes by only about 2.6 % over ±0.3 % strain, so 'sensitivity' applies mainly to the dipole.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c,d; SI section I, p.6
- **Would settle it:** A calculation with both bilayers strained, with k point and filling stated.
- **Summary:** The calculation shows a dipole that depends on strain, for a one-bilayer strain model.

## Group A summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
