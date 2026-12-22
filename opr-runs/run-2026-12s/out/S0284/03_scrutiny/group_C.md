# Group C: Mechanism

### C-01: Area scaling

**Claim (verbatim).** "the current density is constant. This indicates that the change in conductance occurs homogeneously, in contrast to RRAM based on filament formation" (Sec. III-C, Fig. 4(a))

**Internal evidence.** Fig. 4(a): at 4000 and 5000 µm² the densities agree within a few per cent in both states; at 2000 µm² LRS spans 0.021-0.036 A/cm² around the same mean. Area range is only 2.5×.

**Literature.** Scaling of resistance with area is the usual sign of interface-type, non-filamentary switching [C-004].

**Alternatives.** Many parallel filaments would also scale; unlikely to be resolved over 2.5× but not excluded.

**Standard practice.** A wider area range is good to have (P-13).

**Strongest reading.** Conduction is distributed over the area. This says nothing about ferroelectricity (C-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a); C-004
- **Summary:** LRS and HRS current densities are flat from 4000 to 5000 µm², consistent with area-distributed conduction.

### C-02: Remanent polarisation

**Claim (verbatim).** "PUND measurement at 100 kHz, averaged over 8 cycles on one device, resulting in 2Pr of 22.1 µC cm−2" (Fig. 4 caption)

**Internal evidence.** Fig. 4(b) shows peaks near +1.4 and −2.2 V present only in P and N. I integrated the shaded area from a 350 dpi render: 21.5 (positive V) and 17.6 (negative V) A·V/cm². Assuming a symmetric bipolar triangle, ±3 V at 100 kHz, dV/dt = 4 × 3 V × 1e5 /s = 1.2e6 V/s, so Q = area/(dV/dt) = 17.9 and 14.7 µC/cm². The quoted 22.1 is higher. A different waveform definition changes the result by up to about 2×, so this is not a disagreement that can be decided. Leakage at −3 V is about 160 A/cm², several times the switching current there.

**Literature.** Lossy samples can give loops that mimic switching charge [C-005]; PUND is the remedy and was used.

**Alternatives.** History-dependent leakage or trapping can leave a residual P−U; no frequency series is shown.

**Standard practice.** State waveform, delays, device state; show frequency dependence and more than one device (P-14).

**Strongest reading.** Switchable charge of order 15-25 µC/cm² in one device.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 4(b)
- **Would settle it:** Give the PUND waveform and P, U, N, D transients at two or three frequencies.
- **Summary:** Switching peaks are clear, but the waveform is not stated and the plotted area gives 15-18 µC/cm² for a triangle assumption.

### C-03: Merz-like kinetics

**Claim (verbatim).** "1/|Vc| increases linearly as log(twrite) increases. This observation is consistent with the Merz law" (Sec. III-C, Fig. 5(b))

**Internal evidence.** Peak positions in Fig. 5(a) (±0.03 V): positive 0.97, 0.79, 0.62, 0.52 V; negative 1.95, 1.58, 1.43, 1.32 V (500 ns to 500 µs). Their reciprocals are 1.03, 1.27, 1.61, 1.92 and 0.51, 0.63, 0.70, 0.76 V⁻¹. Fig. 5(b) plots the 1.04-1.93 series on the axis "−1/Vc−, potentiation" and the 0.55-0.75 series on "1/Vc+, depression". By Fig. 3(a), potentiation is at negative voltage, so the labels are exchanged. Linear fits of 1/V against log10 t give R² = 0.99 (positive) and 0.97 (negative); ln V against log10 t gives 0.997 and 0.95, so four points do not single out Merz.

**Literature.** Merz's law is from BaTiO3 domain reversal [C-014].

**Alternatives.** Other thermally activated processes, including ion motion, also give a slowly varying V(log t).

**Standard practice.** Show the fit and its parameters.

**Strongest reading.** The switching voltage falls with pulse length in a way compatible with Merz's law.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(a); paper: Fig. 5(b)
- **Would settle it:** Correct Fig. 5(b); extend the pulse range and fit competing laws.
- **Summary:** The trend holds on four points, but Fig. 5(b) assigns the potentiation and depression series and axes the wrong way round.

### C-04: Three observations

**Claim (verbatim).** "Ferroelectric switching was established by three independent observations: an area-independent current density, a PUND response with 2Pr of 22.1 µC cm−2, and switching kinetics following the Merz law" (Sec. IV)

**Internal evidence.** PUND shows switchable charge in one device (C-02). Area independence shows distributed conduction (C-01). Four-point kinetics are compatible with Merz (C-03).

**Literature.** Area scaling marks interface-type switching, which includes ionic and trapping mechanisms [C-004].

**Alternatives.** Interface-type oxygen-vacancy motion or charge trapping in WOx or HZO would give the first and third observations.

**Standard practice.** Independent lines must each discriminate (P-10).

**Strongest reading.** The film shows ferroelectric switching (PUND); the other two observations are consistent with it but do not establish it. No diffraction or phase data are shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III-C; C-004
- **Defence pass:** Sec. III-C hedges the mechanism and PUND is specific to switchable charge, but the Summary counts three independent observations; one PUND device with no phase data carries the claim.
- **Would settle it:** Phase identification (GIXRD) and PUND on several devices and frequencies.
- **Summary:** Only the PUND test is specific to ferroelectricity; area scaling and activated kinetics also occur without it.

### C-05: Origin of the weight update

**Claim (verbatim).** "these experiments support that the weight update originates from ferroelectric domain reversal in BEOL integrated W/TiN/WOx/HZO-ML/Mo/SiO2/XP018 synaptic weights, likely paired with charge trapping and ionic redistribution" (Sec. III-C)

**Internal evidence.** No plot compares switched charge with conductance change at the same pulse amplitude and width. PUND peaks (+1.4, −2.2 V at 100 kHz) and pulsed-conductance midpoints (+0.8, −1.6 V at 5 µs) are at different voltages, which partial switching could explain but is not shown. Both states relax by 7-10 % in 2 h.

**Literature.** Earlier work from the same line attributed switching in WOx/HZO to the HZO polarisation using field-driven pulse tests [C-002]; that was a different stack (TiN bottom) and anneal.

**Alternatives.** Field-driven oxygen-vacancy migration and interface trapping; the paper names both as likely partners and does not separate them.

**Standard practice.** Correlate ΔG with switched charge, vary temperature, apply sub-coercive stress (P-15).

**Strongest reading.** A ferroelectric contribution is plausible; its share of the conductance change is not measured. The hedged wording is noted; the title and summary treat the weights as ferroelectric.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III-C; C-002
- **Defence pass:** Sec. III-C already says "likely paired with charge trapping and ionic redistribution"; it does not say that the ferroelectric share is unmeasured, and the title and Summary treat the weights as ferroelectric.
- **Would settle it:** Measure switched charge and conductance after identical partial-switching pulses (first-order reversal or PUND versus Vwrite).
- **Summary:** Polarisation switching exists, but no measurement ties the conductance change to it or bounds trapping and ionic shares.

### C-06: Voltage offset

**Check.** From Fig. 5(a) peaks, (V+ + V−)/2 = −0.49, −0.40, −0.41, −0.40 V for 500 ns, 5, 50, 500 µs (±0.03 V). Independence holds over 5-500 µs; the 500 ns point differs by about 0.09 V and its peaks are broad. A built-in field is a reasonable reading; the paper offers the work-function cause only as possible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a)
- **Summary:** Midpoints are −0.40 V for 5-500 µs but about −0.49 V at 500 ns.

## Group C summary

- Verdicts: 1 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
