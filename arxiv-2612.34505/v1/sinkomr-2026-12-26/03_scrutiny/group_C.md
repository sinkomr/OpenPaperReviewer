# Phase 3: group C, Origin of the nonlinearity

### C-01: Size of motion needed to mimic the signal

**Claim (verbatim).** "estimates suggest that piezoelectric displacements of several tens of picometers would be required to account for the observed second harmonic signal" (p. 3)

**Internal evidence.** Only the result is given in the main text.

**Literature.** [C-003] calculates rf-induced displacements of about 0.1 pm (about 0.5 pm per V/nm) for Fe and TiH on MgO, consistent in order with tens of pm being about 100 times too large; it does not treat pentacene.

**Alternatives.** Not applicable.

**Standard practice.** Show the estimate with its inputs. (P-5)

**Strongest reading.** A mechanical origin is implausible if pentacene moves no more than the cited adatoms; the estimate itself is unseen.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-003; C-009
- **Would settle it:** The supplement's calculation.
- **Summary:** The estimate is in the supplement, which could not be opened.

### C-02: Similar spatial maps

**Check.** Fig. 3d,e show the same resonant-slice geometry at one field. The statement's extension to all fields investigated rests on the unseen supplement. The relative amplitudes are discussed under B-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d,e
- **Summary:** The two maps shown have the same shape.

### C-03: Electron transport as the source of the nonlinearity

**Claim (verbatim).** "this argues against a mechanical origin of the nonlinearity and points to the electron transport itself" (p. 4)

**Internal evidence.** The maps and the displacement estimate address junction motion. Similar 1f and 2f maps are also what one expects if a harmonic of the drive excites ordinary ESR, so maps do not separate that case. Fig. 4b,c largely do: such a tone would drive 2f with the 1f bias dependence, but the 2f/1f ratio varies several-fold with bias and ΔIs differs in sign at -250 mV.

**Literature.** [C-004] shows theoretically that intrinsic tunnel-coupling nonlinearity can give harmonic driving.

**Alternatives.** Source, amplifier or line harmonics (not addressed in the main text; the listed supplement contents do not mention them); mechanical motion (argued against); transport nonlinearity (favoured). The bias dependence makes a drive harmonic unlikely to be the main 2f source (assuming linear response to a weak tone), but the paper does not make that argument or bound the harmonic.

**Standard practice.** Measure or filter the drive harmonics (P-10); it is the standard first control for frequency multiplication. (P-4, P-5, P-10)

**Strongest reading.** A mechanical origin is made unlikely; transport is a plausible and probably leading explanation, not an isolated one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 3-4, Fig. 3d,e
- **Would settle it:** Repeat 2f and 3f with low-pass filters after the source, or inject a calibrated harmonic and compare its bias dependence.
- **Summary:** Drive harmonics are not addressed; the paper's bias data make them unlikely to dominate 2f.

### C-04: Explanation by barrier modulation and spin-dependent tunneling

**Claim (verbatim).** "our results are explained by the time-dependent modulation of the tunneling barrier and spin-dependent tunneling, which introduce transport nonlinearities in the presence of spin-polarized currents." (abstract)

**Internal evidence.** The model produces 1f and 2f from a squared sinusoidal coupling, Eq. (1), with an amplitude AT stated to be proportional to the rf amplitude, its value left to the unread supplement. It gives no 3f peak (p. 5), neglects the rf modulation of level alignment, and differs from experiment in bias dependence (E-05). The authors state that agreement is qualitative.

**Literature.** [C-006] is the model basis (linear hopping modulation); the preprint read does not discuss harmonic resonances.

**Alternatives.** As C-03.

**Standard practice.** A fit of the model to measured 2f/1f against bias and Vrf would test it. (P-6, P-7, P-10)

**Strongest reading.** A transport model with spin-polarized tunneling can produce 1f and 2f resonances and reproduces some trends, so it is a viable explanation of 2f.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 4-5, Figs. 4, 5; C-006
- **Would settle it:** The C-03 filter control, plus a quantitative prediction of 2f/1f against Vdc with parameters fixed from 1f.
- **Summary:** The model is a qualitative account of 2f; it misses 3f and several bias features, and drive harmonics are not bounded.

### C-05: Contrast with quantum-dot harmonics

**Claim (verbatim).** "Unlike multi-photon high harmonic generation found in quantum dots" (abstract)

**Internal evidence.** The introduction itself lists multiphoton transitions, nonlinear system response and Landau-Zener dynamics as distinct quantum-dot mechanisms (p. 1).

**Literature.** [C-002] attributes its 2f response mainly to an anharmonic confinement combined with a field gradient; [C-005] to Landau-Zener dynamics.

**Alternatives.** Not applicable.

**Standard practice.** Name which quantum-dot mechanism is contrasted. (P-6)

**Strongest reading.** Some quantum-dot experiments involve multiphoton processes; this system is argued to differ from those.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; C-005; paper: p. 1
- **Would settle it:** Reword to 'unlike harmonic mechanisms based on orbital motion in quantum dots'.
- **Summary:** Quantum-dot harmonics are not all attributed to multiphoton processes.

### C-06: Not higher-order photon excitation

**Claim (verbatim).** "higher harmonics are an intrinsic consequence of the periodically modulated electrode–spin coupling, rather than higher-order photon excitation processes" (p. 2)

**Internal evidence.** The support is a model in which 2f enters through the Fourier content of the coupling. No experiment is designed to distinguish it from other descriptions, and 3f is outside the model.

**Literature.** [C-002] gives expected drive scalings for two-photon-type processes; no such test is made here.

**Alternatives.** Drive harmonics; transport nonlinearity; strong-drive multiquantum processes.

**Standard practice.** Show a discriminating prediction. (P-5, P-7)

**Strongest reading.** The modelled 2f resonance needs no higher-order photon process.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 2, 5
- **Would settle it:** A predicted and measured difference (phase, bias or power dependence) between the two pictures.
- **Summary:** No measurement separates the two pictures, and the model does not account for 3f.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04
- Registry changes made in this phase: none
