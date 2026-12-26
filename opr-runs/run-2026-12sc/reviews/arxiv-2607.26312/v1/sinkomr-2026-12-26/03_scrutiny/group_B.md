# Phase 3: group B, Multiphysics model

### B-01: Simulation validates the principle

**Claim (verbatim).** "The operating principle is validated through coupled full-wave electromagnetic and piezoelectric finite element method simulations" (Abstract; Sec. III; Sec. VI)

**Internal evidence.** The EM problem is solved at f_EM = 120 GHz (Sec. III). Its displacement field is then 'identity-mapped' as the drive for a piezoelectric and solid-mechanics frequency sweep near f_A = 3.9 GHz (Fig. 2c), a factor of about 31 lower. In a linear time-invariant device a source at 120 GHz drives a response at 120 GHz only. The model keeps the spatial pattern and discards its time dependence, and uses a periodic unit cell.

**Authors' reply considered.** Sec. III says the values were chosen for mesh efficiency and that the physics is independent of them. Scaling could justify another wavelength or frequency, but not different frequencies for source and response.

**Literature.** No cited work is offered for this method.

**Alternatives.** Any imposed source with period lambda_A = 1.4 um on this stack would give a SAW resonance near the same frequency, whether or not a nanowire could produce it.

**Standard practice.** One solve at a single frequency, with the EM and acoustic fields coupled and the meander finite or with a travelling-wave phase (P-11).

**Strongest reading.** The model shows that a source with the meander's spatial pattern, applied at acoustic frequencies, excites a SAW in the stack. It does not show that the nanowire supplies that source at those frequencies.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. III; paper: Fig. 2c
- **Would settle it:** A coupled solve at one frequency f, with the EM field computed at that f, showing the acoustic response.
- **Summary:** The EM field computed at 120 GHz is copied as a source into a 3.9 GHz mechanical solve, so frequency and phase-velocity matching are never tested.

### B-02: mBVD-like admittance

**Claim (verbatim).** "The spectrum exhibits the characteristic resonance and antiresonance feature consistent with a modified Butterworth-Van Dyke (mBVD) response, confirming electromechanical coupling between the nanowire excitation and the acoustic modes of the ScAlN on SiC stack." (Sec. III, Fig. 2c)

**Internal evidence.** Fig. 2c shows a sharp resonance-antiresonance pair near 3.911 GHz, about 1 MHz apart. No mBVD fit or coupling coefficient is given. The voltage is an average defined by the authors.

**Literature.** Standard behaviour of a piezoelectric transducer.

**Alternatives.** The result follows from the imposed source (B-01).

**Standard practice.** An mBVD fit with k^2.

**Strongest reading.** An imposed spatially periodic source couples to a SAW of the stack in the model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Would settle it:** An mBVD fit and k^2 from a single-frequency coupled model.
- **Summary:** Coupling of an imposed periodic source to the stack is shown; no mBVD fit is given.

### B-03: Cause of the frequency offset

**Claim (verbatim).** "The differences in the acoustic resonance (fA,o) likely come from the difference in transducer material and thickness, also impacting the transducer static capacitance [25]." (Sec. III)

**Internal evidence.** IDT and meander differ by about 30 MHz (Fig. 2c). No run isolates material, thickness, or the different excitation method.

**Literature.** [25] reports S0-mode lithium niobate resonators from 100 MHz to 1 GHz [C-005]; its abstract does not address this offset.

**Alternatives.** Mass loading and electrical boundary condition of 30 nm Al versus 15 nm NbN, electrode width, or the two different excitation methods.

**Standard practice.** One simulation changing one factor at a time.

**Strongest reading.** The two models differ in resonance frequency; the cause is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; C-005
- **Would settle it:** Simulate the IDT with 15 nm NbN electrodes.
- **Summary:** The attribution is not tested, and the cited abstract concerns lithium niobate resonators.

### B-04: Higher-order Rayleigh mode

**Claim (verbatim).** "The out-of-plane displacement at the same acoustic frequency, fA,o, is shown in Fig. 3(b), demonstrating the ability to launch a higher-order Rayleigh mode." (Sec. III, Fig. 3b)

**Internal evidence.** Fig. 3b is computed at the same f_A,o as Fig. 3a. Its difference is a sign change along the aperture (y), inherited from the mapped field for a drive at 2 f_EM,o. The period along the propagation direction is unchanged.

**Literature.** None cited.

**Alternatives.** A transversely patterned source excites the same SAW branch with a transverse profile.

**Standard practice.** A distinct eigenfrequency or wavenumber for the higher mode, from a single-frequency coupled solve.

**Strongest reading.** A source with a node along the aperture gives a displacement with a node along the aperture.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b; paper: Sec. III
- **Would settle it:** Dispersion or eigenmode analysis showing a distinct higher-order mode excited at the drive frequency.
- **Summary:** At the same acoustic frequency and period, Fig. 3b shows the imposed source pattern along the aperture, not a higher-order Rayleigh mode.

### B-05: Two independent geometric parameters

**Claim (verbatim).** "the meandered nanowire transducer achieves electromechanical coupling through a mechanism that is governed by two independently tunable geometric parameters: one controlling the electromagnetic resonance and one controlling the acoustic resonance." (Sec. III)

**Internal evidence.** Aperture sets the EM resonance and pitch the acoustic wavelength (Sec. II.A). The paper itself says both conditions must be met at once. The simulation does not test the coincidence (B-01).

**Literature.** None cited.

**Alternatives.** None.

**Standard practice.** A design with f_EM = f_A shown explicitly.

**Strongest reading.** Two parameters set two resonances; the drive frequency must satisfy both.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.A
- **Would settle it:** A worked design with numbers for both resonances of the fabricated device.
- **Summary:** Geometry sets the two resonances separately, but useful coupling needs them at one frequency.

## Group B summary

- Verdicts: 0 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
