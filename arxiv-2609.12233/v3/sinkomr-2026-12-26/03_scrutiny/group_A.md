# Group A: Design and standalone validation

### A-01: Low frequency permits 4.4 K

**Check.** Established physics: the BCS part of the surface resistance rises roughly as the square of the frequency. The measured G/Q0 (84.5 Ω over 1.7e9 to 2.4e9, i.e. 35 to 49 nΩ) gives 10 to 15 W at 21.4 J, compatible with 4.4 K operation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II, p. 2
- **Summary:** Standard frequency scaling of the BCS surface resistance.

### A-02: Emittance weakly dependent on gradient

**Check.** [C-002] Fig. 3 was opened: optimized 95% emittance is about 0.107 µm at 25, 0.093 µm at 30 and 0.093 µm at 35 MV/m (read ±0.003 µm), with intrinsic MTE fixed at 184 meV. These are simulations, and the sentence is worded as a design expectation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. I, p. 2
- **Summary:** The cited simulation gives 0.093 to 0.107 µm between 25 and 35 MV/m.

### A-03: Peak field at the plug edge

**Claim (verbatim).** "For the as-fabricated cavity after surface preparation, the cathode port inner diameter was larger than designed; at the design field with the plug in its nominal flush position, a model based on measurements of the prototype cavity predicts Epeak = 36 MV/m at the cathode plug edge, giving Epeak/Ec = 1.20 (with little change in the peak magnetic field Bpeak)." (Sec. II, p. 2)

**Internal evidence.** 36/30 = 1.20 agrees. The model, the measured dimensions and the assumed plug axial position are not given.

**Literature.** [C-001] reports the port at 13.2 mm against 12.0 mm design and the plug at 9.9 mm against 10.0 mm, which supports the premise but gives no peak field.

**Alternatives.** A different assumed plug protrusion or edge radius would change the number; nothing shown constrains them.

**Standard practice.** A field map or the model inputs and mesh sensitivity would normally accompany it (P-4).

**Strongest reading.** The port is larger than designed, so the edge field is higher than the 34 MV/m design value by an amount the authors model as 2 MV/m.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II, p. 2; C-001
- **Would settle it:** The simulation with the measured port and plug geometry and the plug axial position, with its sensitivity to that position.
- **Summary:** The as-built field model and its input dimensions are not given.

### A-04: HPR coverage by ray tracing

**Check.** No figure, reference or description of the ray-tracing calculation is given, so the number cannot be checked. Nothing downstream depends on it quantitatively.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II, p. 2
- **Would settle it:** A reference or figure for the ray-tracing calculation.
- **Summary:** The ray-tracing simulation is neither shown nor cited.

### A-05: Blank cavity reached 30 MV/m

**Check.** [C-001] was opened and states that the blank cavity reached 30 MV/m without measurable field emission with Q0 = 2.2×10⁹.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II, p. 2
- **Summary:** Ref. [24] reports 30 MV/m without measurable field emission, Q0 = 2.2e9.

### A-06: Full cavity cold test without plug

**Claim (verbatim).** "The cavity reached a field equivalent to Ec =30 MV/m (meaning that the RF stored energy in the test without the cathode plug was equal to the stored energy needed to reach Ec = 30 MV/m with the cathode in the flush position), while the FE-induced X-rays remained at the background level throughout the measurement." (Sec. II, p. 4, Fig. 2)

**Internal evidence.** Fig. 2, read from the embedded image, has Q0 points from 6.6 to 30 MV/m and X-ray readings flat at about 0.01 mR/h (0.008 to 0.014).

**Literature.** [C-001] Fig. 5 shows the same fourth vertical test, also reaching 30 MV/m with X-rays at its floor. It also reports that the first and second tests had field emission, and that the cathode touched the port in a fit check before a re-etch and the fourth test.

**Alternatives.** A field calibration error would move the equivalent gradient; no uncertainty is given (P-1).

**Standard practice.** A field uncertainty and a statement of the three earlier tests would be normal; the second is in [24] and the paper says this was the fourth test.

**Strongest reading.** In the fourth vertical test the unplugged cavity reached the design stored energy without detectable X-rays.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2; C-001
- **Summary:** Fig. 2 shows data to 30 MV/m equivalent with X-rays flat near 0.01 mR/h.

### A-07: Plug temperature range and novelty

**Claim (verbatim).** "An independent cooling circuit allows the plug temperature to be controlled from approximately 35 K to 300 K while the cavity remains at 4.4 K, a capability which has not been previously demonstrated in an SRF gun system." (Sec. II, p. 3)

**Internal evidence.** Sec. III gives helium at 30 to 40 K and says 'the plug temperature was not directly measured'. Sec. IV gives cooling-line temperatures near 45 K and a test in which the plug was heated to about 300 K. No measurement of the plug at 35 K is reported.

**Literature.** [C-009] measured a plug-to-holder conductance of 0.9 K/W in a bench heater test. [C-001] reports stalk cooling over 55 to 300 K in the same module with the blank cavity. No search can establish the priority statement; it is not tested here.

**Alternatives.** The plug may sit well above the gas temperature if the contact conductance is poor or RF heating is large.

**Standard practice.** Plug temperature measured, or inferred with a stated thermal model and uncertainty (P-4).

**Strongest reading.** The stalk has an independent gas circuit that was run at 30 to 45 K, and a heating test to about 300 K was done with the cavity at 4.4 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p. 6; C-001; C-009
- **Would settle it:** A measured or modelled plug temperature at both ends of the range, with its uncertainty.
- **Summary:** Cooling-line control is described but plug temperature was not measured and no 35 K datum is shown.

### A-08: Stalk bench test

**Check.** [C-009] (not cited at this sentence) reports a maximum gradient of 30 MV/m at bias below -250 V and above +400 V after pulse processing, at room temperature; [C-001] says multipacting was suppressed below 500 V.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II, p. 3
- **Summary:** An earlier stalk test reports 30 MV/m-equivalent fields with bias above +400 V or below -250 V.

### A-09: Iron-free magnet and hysteresis

**Claim (verbatim).** "The iron-free design eliminates magnetic hysteresis, providing reproducible magnetic fields without standardization procedures and a true zero field when the solenoid is off." (Sec. II, p. 3)

**Internal evidence.** The magnets are wound of NbTi [C-001, C-014]. No field measurement is reported in the paper.

**Literature.** [C-011] states that superconducting accelerator magnets have hysteresis from iron or from persistent currents in the superconducting filaments, and that in two NbTi corrector types the filament term dominates. [C-014], the design paper [28], describes an 'iron-free' NbTi design and gives no hysteresis measurement.

**Alternatives.** Removing iron does remove iron hysteresis and iron remanence; the residual filament term may be small for this geometry, but its size is neither given nor bounded.

**Standard practice.** A remanent-field measurement, or a calculated filament-magnetization residual compared with the emittance-compensation tolerance (P-11).

**Strongest reading.** The iron-free design removes the iron contribution to hysteresis; a persistent-current contribution of unreported size remains.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II, p. 3; C-011; C-014
- **Would settle it:** A measured on-axis field at zero current after a full excitation cycle.
- **Summary:** NbTi windings carry persistent-current magnetization, which is hysteretic with or without iron.

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
