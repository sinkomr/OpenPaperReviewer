# Phase 3: group G, Conclusions and significance

### G-01: First demonstration of nanowire SAW transduction

**Claim (verbatim).** "These results demonstrate, for the first time, that a meandered superconducting nanowire can transduce acoustic waves through piezoelectric coupling" (Sec. V; Abstract)

**Internal evidence.** The evidence is Fig. 5 (not passive, D-01; dips mostly at transmission minima, D-03), Fig. 6 (E-02, E-03) and Fig. 7 (F-01, F-02). There is no control, second length or raw data.

**Literature.** The paper says the concept was proposed in a patent application [C-007], which could not be opened in this run; priority was not otherwise established.

**Alternatives.** A meander with micrometre pitch on ScAlN would be expected to couple to SAWs at some level, so the claim is plausible. Plausibility is not the demonstration: feedthrough, reflections and processing are not excluded.

**Standard practice.** Delay scaling with length, or optical imaging of the wave, plus a calibrated low-power measurement.

**Strongest reading.** A superconducting meander delay line was built on ScAlN/SiC and its transmission has delayed components.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; paper: Fig. 6; paper: App. B
- **Would settle it:** Two delay lengths measured below the switching power, with the packet delay scaling as length.
- **Summary:** None of the three measurements separates an acoustic path from the electrical response of the assembly.

### G-02: Lithographic frequency limit removed

**Claim (verbatim).** "This decoupling removes the lithographic upper frequency limit that has historically constrained IDT-based devices, opening a path toward acoustic transduction at frequencies inaccessible to conventional fabrication." (Sec. VI; Sec. II.A)

**Internal evidence.** In a linear device the acoustic frequency equals the drive frequency, as App. B itself assumes. Phase matching needs the spatial period to fit the SAW wavelength, v/f, and Sec. II.A says the meander pitch sets that wavevector. A longer aperture or higher EM harmonic changes the EM resonance, not v/f. So the highest frequency is still tied to the pitch, apart from spatial harmonics, which IDTs have too. Fig. 3b changes the EM harmonic and keeps the same acoustic frequency.

**Literature.** f = v/lambda is stated by the paper in Sec. II.A for IDTs.

**Alternatives.** The authors may mean that EM and acoustic resonances are set by different dimensions; that narrower statement is B-05. It does not remove the pitch limit.

**Standard practice.** Not a matter of further data at this design; a mechanism that launches a wavelength shorter than the pitch would have to be shown.

**Strongest reading.** EM resonance and acoustic wavelength are set by different dimensions.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. II.A; paper: App. B; paper: Fig. 3
- **Would settle it:** Measured acoustic transduction at a frequency well above v/(2 x pitch), shown not to be a spatial harmonic.
- **Summary:** An acoustic wave at the drive frequency still needs a wavelength v/f set by the meander pitch.

### G-03: Independent tuning for optimization

**Claim (verbatim).** "This architecture allows the electromagnetic drive frequency to be tuned independently of the acoustic operating point, enabling optimization of insertion loss and electromechanical coupling without sacrificing frequency range." (Sec. VI)

**Internal evidence.** No insertion loss or coupling is measured for any design. The drive cannot be at one frequency and the acoustic wave at another without a nonlinear or time-varying element, which the paper does not invoke (App. B assumes linearity).

**Literature.** Not needed.

**Alternatives.** 'Drive frequency' may mean the EM resonance of the meander, which is a design parameter; it must still coincide with the acoustic one for coupling.

**Standard practice.** Not applicable.

**Strongest reading.** The EM resonance is a separate design parameter that must be matched to the acoustic frequency.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: App. B; paper: Sec. II.A
- **Would settle it:** A demonstration of different electrical and acoustic frequencies with a stated mixing mechanism.
- **Summary:** The electrical drive frequency is the acoustic frequency in a linear transducer.

### G-04: Emerging class with quantum implications

**Claim (verbatim).** "establishing superconducting nanowires as an emerging class of acoustic transducers with direct implications for cryogenic signal processing and integration with superconducting quantum circuits." (Abstract; Sec. VI)

**Internal evidence.** No insertion loss, k^2, directivity or efficiency is reported, and the measurements are at 0.9 K with classical drive levels.

**Literature.** [29] is cited for quantum acoustics generally and was not opened.

**Alternatives.** Not applicable.

**Standard practice.** A calibrated transducer figure of merit.

**Strongest reading.** The concept is a possible route that remains to be demonstrated.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** G-01
- **Basis:** paper: Sec. V
- **Would settle it:** Demonstration (G-01) with insertion loss and coupling values.
- **Summary:** It rests on the unestablished demonstration, and no loss, coupling or quantum-regime figure is given.

## Group G summary

- Verdicts: 0 Supported, 0 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
