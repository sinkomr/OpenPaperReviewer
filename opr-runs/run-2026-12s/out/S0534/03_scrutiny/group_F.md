# Phase 3: Group F

### F-01: large ON-state currents

**Claim (verbatim).** "Low-barrier-height Hf1-x Zrx O2 ferroelectric tunnel junctions with large ON-state currents" (Title)

**Internal evidence.** The W/HZO/W devices have no polarization-set ON state: the hysteresis is attributed to traps, not switching (p. 5). Their current density at 1 MV/cm is about 1e-4 to 5e-4 A/cm2 at 2 K (Fig. 2g, h) and at 300 K about 0.01 (5 nm) and 0.15 A/cm2 (3.5 nm) (Figs. 2a, b, S3). The paper's Table S1 lists literature JON at the same field of 10, 2, 4e-3, 8, 5 and 3 A/cm2: five of six are at least 13 times the 3.5 nm value and 200 times the 5 nm value at 300 K. Only at 400 K does the 3.5 nm device reach about 2 A/cm2. The W/HZO/p+Si devices, which do switch, give 7.3e-2 (3.5 nm) and 8.5e-3 A/cm2 (5 nm) at 1.7 V.

**Literature.** Table S1 values were not rechecked against their sources; the verdict uses the paper's own table.

**Alternatives.** The authors could reply that Table S1 films are thinner and that lower barriers will give large currents (Sec. VII, Fig. S9). The 3 nm film with 1.5 nm Al2O3 still lists 3 A/cm2, and the lowered barrier is not established (E-01).

**Standard practice.** State the read condition and compare with benchmarks (P-8, P-18).

**Strongest reading.** The devices conduct modest currents; thinner films conduct more.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Title; Figs. 2a, b, g, h, S17; Table S1
- **Would settle it:** ON-state current density after a defined write pulse, at a stated read voltage, against Table S1.
- **Summary:** The measured currents are below most values in the paper's own comparison table, and the W/HZO/W devices have no ferroelectric ON state.

### F-02: three orders from barrier lowering

**Check.** Fig. S9 gives about 1e-9 (1.65 eV) and 1e-6 A/cm2 (0.85 eV). Recalculation with Eqs. 5-7, J0 = 1.3e-8, 3.5 nm, 1 MV/cm gives 1.4e-9 and 8.4e-7, a ratio of 600. The field and prefactor are not stated in SM Sec. 9, and 0.85 eV is not a fitted value.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S9; Eqs. 5-7
- **Summary:** The calculation reproduces; it is a property of the model, not a measurement.

### F-03: 1.5 nm stays tunneling dominated to 328 K

**Claim (verbatim).** "QT is predicted to be dominant well above room temperature (328 K) in 1.5 nm HZO device, which is favorable for temperature stable operation." (p. 8)

**Internal evidence.** Fig. 5c is an extrapolation at 1 MV/cm using the 3.5 nm parameters. It assumes the same U0, J0 = 1.3e-8, a defect band unchanged at 1.5 nm (under half the thickness studied), no trap channel, and a thermionic term little changed. The crossover moves with U0 and J0, which are not determined (D-08).

**Literature.** No source for a 1.5 nm device with these electrodes is used.

**Alternatives.** Interface layers and pinholes dominate many films this thin; not considered.

**Standard practice.** Give the sensitivity to U0 and J0 (P-7).

**Strongest reading.** Within the model and its assumptions, a thinner barrier raises the crossover temperature. The claim says "predicted" and the Fig. 5c caption gives the inputs, so it holds as a calculation, not as a forecast for a device. The 328 K value was not recomputed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c; Table I
- **Would settle it:** Measure J(T) on 1.5 nm devices.
- **Summary:** A model output from undetermined parameters for a thickness not made; it does not yet show temperature-stable operation.

### F-04: pathway to large current, high TER and stability

**Claim (verbatim).** "This finding reveals a previously unexplored pathway toward simultaneously achieving large ON-state currents, high tunnel electroresistance and improved temperature stability" (Abstract)

**Internal evidence.** No device here combines the three. W/HZO/W has TER near 1; the p+Si devices have TER 146-325 at 300 K with low current, and their temperature dependence is not measured. The vacancy route is not varied or tested. The text itself lists migration, drift and filament risks and says OFF current also rises.

**Literature.** Oxygen-vacancy effects on HZO barriers and leakage are already discussed [C-001, C-004], so 'previously unexplored' is not established; no search here can exclude or confirm priority.

**Alternatives.** A higher current from thinner films or interface engineering needs no defect band.

**Standard practice.** A pathway claim needs a demonstration or a stated hypothesis (P-9, P-18).

**Strongest reading.** Lowering a tunnel barrier raises current exponentially; whether TER and stability can be kept is open.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. VII; Figs. S16, S17; Table S4
- **Would settle it:** One device series with vacancy content varied, measuring ON current, TER and temperature stability.
- **Summary:** Only the textbook part, that a lower barrier raises current, stands; the combined goal is not demonstrated and rests on E-01.

### F-05: asymmetric electrodes raise TER

**Claim (verbatim).** "It has been shown that asymmetric electrodes are effective in increasing TER12–15 , an approach demonstrated explicitly in the current work (see SM)." (p. 8)

**Internal evidence.** Figs. S16b, S17b show hysteretic J-V with ratios near 325 and 146 at 1.7 V, against about 1-2 for W/HZO/W at dc fields up to 3 MV/cm. PUND shows switching peaks, with 2Pr asymmetric and large (42-53 µC/cm2), which the SM attributes possibly to SiOx charge trapping. One device per thickness; no write-read pulses or retention.

**Literature.** Refs. 12-15 were not opened beyond records, apart from ref. 14 [C-009], which concerns BaTiO3.

**Alternatives.** Resistive switching in SiOx or charge trapping could give the hysteresis; not separated from polarization.

**Standard practice.** Write-read with pulses, repeated on several devices (P-13, P-18).

**Strongest reading.** Devices with a p+Si electrode show much larger current hysteresis than W/HZO/W.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. S16, S17
- **Would settle it:** Pulsed write and low-voltage read with retention.
- **Summary:** A large loop ratio is shown once per thickness; that it is polarization-driven TER is not tested.

### F-06: switchable through 1e10 cycles

**Check.** Fig. S4: P rises from about 5.5 to 10.5 and falls to about 7.4 µC/cm2 by 1e10 cycles on one 3.5 nm device. How P was extracted and how leakage was removed are not stated, and the 3.5 nm film is leaky at 300 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4
- **Would settle it:** PUND-corrected 2Pr at each decade on several devices.
- **Summary:** One device keeps a signal to 1e10 cycles; that it is all switching polarization is not shown.

## Group F summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
