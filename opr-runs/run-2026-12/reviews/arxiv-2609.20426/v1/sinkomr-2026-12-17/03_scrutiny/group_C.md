# Group C: Role of the STO permittivity and the electrostatic modelling

### C-01: High permittivity enhances gate-channel coupling

**Claim (verbatim).** "The exceptionally high permittivity of SrTiO₃ enhances gate–channel coupling." (Abstract 4)

**Internal evidence.** Three pieces are offered. (i) The calculated capacitance scales with the substrate permittivity (Fig. 3c, p. 7), which holds by construction of the formula and of the simulation, both of which take the same Barrett eps(T) as input. (ii) At 300 K the lateral gates modulate the 42 nm flake far more than the 500 µm back gate (Fig. 2a-b), but the paper itself puts this down to distance (p. 8, 1.5 µm against 500 µm). (iii) A lateral-gated MoS2 on SiO2/Si shows no response (SI-2b), a different device (claim C-06). The coupling actually realised at 300 K is Cg = 0.1-0.3 pF over a 3.9e-10 m2 channel, i.e. 26-77 nF/cm2, equal to a 45-135 nm SiO2 gate oxide, and gives SS = 641 mV/dec, 10.8 times the thermal value. At low temperature the calculated capacitance grows about 80 times (Fig. 3c), yet the measured gate coupling shows no matching improvement: SS/(ln10 kT/q) rises from 10.8 to 34, and the current at fixed VLG falls (D-10).

**Literature.** Opened sources show STO used as a gate dielectric for MoS2 in a different geometry, with SS of 66 mV/dec (C-004), so permittivity can raise coupling; none tests lateral gating.

**Alternatives.** Proximity of the gates (1.5 µm), screening by the doped-Si plane in the SiO2 control, and the thickness of the flake explain the room-temperature observations without permittivity as the deciding factor.

**Standard practice.** A permittivity effect is shown by comparing otherwise identical devices on substrates of different permittivity, or by measuring capacitance (P-6, P-29).

**Strongest reading.** The calculated gate-channel capacitance of the lateral geometry increases in proportion to the STO permittivity; measured gating at 300 K is equal to that of a gate oxide of 45-135 nm SiO2; an experimental enhancement of coupling by the permittivity is not isolated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-06
- **Basis:** paper: Fig. 2a-b, Fig. 3c-d, SI-2b, SI-3; C-004
- **Would settle it:** a measured gate-channel capacitance, or matched lateral-gated devices on STO and on an insulating low-permittivity substrate without a conducting plane.
- **Summary:** Permittivity raises the calculated capacitance, but the experiments do not isolate its effect on the measured coupling.

### C-02: Attribution to field confinement

**Claim (verbatim).** "This is attributed to the enhanced electric field confinement and the resulting strong electrostatic gate control of the MoS2 due to the high dielectric environment created by the STO substrate." (p. 7)

**Check.** The lateral-versus-back-gate difference is explained by the stated distances; the role of the high permittivity rests on the SiO2 control (claim C-06) and on a simulation that varies permittivity only with temperature (Fig. 3c), not at room temperature between materials. At 300 K the capacitance estimate gives a lateral-gate coupling of 45-135 nm SiO2 equivalent, not a very large figure.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-06
- **Basis:** paper: Fig. 2a-b, SI-2
- **Would settle it:** a simulation of the same layout with SiO2 or vacuum in place of STO.
- **Summary:** The stronger lateral gate follows from proximity; the added role of permittivity is not isolated.

### C-03: Simulated channel potentials

**Check.** The ratio of the quoted potentials per volt is 0.056/3 = 0.019 for the lateral gate against 0.031/30 = 0.001 for the back gate, a factor of 18; the measured current ratio per volt (Fig. 2a-b) suggests 27-40, and the capacitance ratio 46-140; all say the lateral gate is much stronger. But the quantity quoted is not defined (the maps are in "a.u."), the back-gate value has the opposite sign for a positive gate voltage, and the colour of the region under the channel in Fig. 2d (bottom) corresponds to roughly 0.5-1 on a 0-3 scale (reading uncertain), not 0.056. The model also differs from the device (100 µm of STO and 1 µm gaps in SI-3, 500 µm and 1.5 µm in the experiment).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 8, Fig. 2d, SI-3
- **Would settle it:** the simulated potential defined and tabulated with the device dimensions of the experiment.
- **Summary:** The ordering (lateral gate stronger than back gate) is credible, but the numbers quoted are not defined and do not match the map or the device dimensions.

### C-04: The potential map "verifies" the coupling

**Check.** A map computed from the model illustrates the geometry. It does not verify the measurements, since nothing measured enters it other than the geometry, and the map shown does not vary the permittivity at room temperature. It is consistent with the stronger lateral gate (claim C-03).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: Fig. 2d, p. 8
- **Would settle it:** a quantitative comparison of the simulated and measured transfer curves.
- **Summary:** The map illustrates the geometry; it is a calculation, not a verification of the measured coupling.

### C-05: No lateral-gate effect on SiO2/Si

**Check.** SI-2b shows ISD flat (0.07, 0.22, 0.37 µA at VBG = 0, 5, 10 V) for side-gate voltages from -5 to +10 V, to within about 3 %. This is one device, with side-gate voltages up to 10 V.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** SI-2b shows no response to the side gate on the SiO2/Si device.

### C-06: SiO2 control "confirms" the role of low permittivity

**Claim (verbatim).** "confirming the limited efficiency of the architecture in a low dielectric-constant environment" (SI-2 caption, p. 20)

**Internal evidence.** In the SiO2/Si device, a doped silicon plane lies 300 nm below the channel; the 300 nm vertical distance to that plane is smaller than the micrometre-scale spacing of the side gates visible in SI-2a (scale bar 10 µm), so much of their field can terminate on it, whatever the SiO2 permittivity. In the STO device the nearest conducting plane is 500 µm away. The flake thickness, the gate-channel gap and the channel dimensions of the SiO2 device are not stated, nor is the grounding of the Si plane during side-gate sweeps. The conductor beneath the oxide, not the permittivity, may account for the missing response.

**Alternatives.** Screening by the doped-silicon plane; a larger gap or thinner flake; a different flake.

**Standard practice.** A control that isolates the permittivity changes it alone, for instance by moving the Si plane away or using an insulating substrate of low permittivity (P-6, P-30).

**Strongest reading.** A lateral gate had no effect on a MoS2 flake on 300 nm SiO2 over doped silicon; the reason is not isolated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI-2a-b, SI-2 caption
- **Would settle it:** the same geometry on an insulating substrate with low permittivity and no conducting plane, or a simulation of the SiO2/Si layout.
- **Summary:** The control confounds permittivity with a nearby conducting plane and its geometry is not given.

### C-07: STO permittivity values

**Claim (verbatim).** "STO has a high dielectric constant of approximately 300 at room temperature, which increases to about 25,000–30,000 below 4 K" (p. 3)

**Check.** The room-temperature value is the usual one and is reproduced by the SI-3 Barrett formula (306). For low temperature, the authors' own ref 34 (C-007, full text) gives "> 20,000", and SI-3 gives about 23,000 at 4 K from the same Barrett parameters; the 25,000-30,000 range is not supported by either. Refs 32 and 33 were not opened (C-014, C-013). The permittivity at the field in the experiment (3 V over 1.5 µm = 20 kV/cm) is not the zero-field value (D-06).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, SI-3; C-007
- **Would settle it:** the low-temperature value in refs 32 and 33 and the field used.
- **Summary:** About 300 at 300 K is right; the low-temperature range quoted is higher than the paper's own ref 34 and SI-3 give.

## Group C summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-06
- Registry changes made in this phase: none
