# Group C

### C-01: carrier density jumps, responsivity does not

**Check.** Fig. S5b: N_surf from 2.5e17 to 5e19 cm^-3 per mJ/cm2, about 200 times; Fig. 2c responsivity changes by a factor of 1.6. '100x' is the right order.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the paper's optical data.

### C-02: DECP is not an accurate model

**Claim (verbatim).** "This comparison suggests that DECP theory is not an accurate model for our data." (p. 3)

**Internal evidence.** Fig. 2c scales N_surf to the 0.275 eV responsivity, so it assumes the sub-gap oscillation is carrier-driven. From 0.275 to 0.355 eV N_surf rises about 130 times and the A1 responsivity 1.5 times: the sub-gap response cannot come mainly from the same per-carrier force, and a non-resonant Raman term, which the paper's Fig. S6a finds largest below gap, is the ordinary explanation. Above gap, N_surf at 0.429 and 0.470 eV is nearly equal while the responsivity falls four-fold; this is the real test. The DFT displacement (0.75 pm at 4.5 mJ/cm2) is never converted to a reflectivity amplitude.

**Literature.** DECP assumes quasi-equilibrium carriers and A1 displacement [C-005], whose authors report good fits for Te.

**Alternatives.** A DECP force plus a Raman term below gap; a detection or overlap change at 0.470 eV that also lowers the electronic signal (B-02). Neither is tested.

**Standard practice.** A two-channel fit (Raman plus DECP) and a control showing that the 0.470 eV setting has the same sensitivity (P-4, P-5).

**Strongest reading.** Total absorbed carrier density alone, normalized below gap, does not describe the measured spectral dependence; the failure of DECP above gap rests mainly on two energies.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Fig. S5, Fig. S6a; C-005
- **Would settle it:** Pump-energy sweep from 0.36 to 0.49 eV at matched fluence, reporting A1 and non-oscillatory amplitudes together.
- **Summary:** The comparison omits a non-resonant channel and relies above gap on points where the whole signal drops.

### C-03: DFT quasi-equilibrium displacement

**Check.** Recomputed: 4.54e-3 J/cm2 x 0.56 / 1.46e-4 cm / 0.485 eV gives 2.2e20 cm^-3, 0.13% of 1.77e23; Eq. S27 then gives 0.75 pm. Spin-orbit is omitted (see E-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The arithmetic and fit reproduce the stated values.

### C-04: weak carrier-temperature dependence

**Check.** No figure or table in the main text or SM shows the temperature variation; only 0.05 eV results appear (Fig. S7).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3; paper: SM p. 15
- **Would settle it:** A plot of uA1 against carrier temperature.
- **Summary:** Asserted without shown data.

### C-05: agreement with x-ray shift

**Check.** The ratio 0.8 pm at 0.14% matches 1.15 pm at 0.2% (5.7 against 5.75 pm per percent). The abstract of the cited work [C-001] reports a large A1 mode consistent with DFT but neither number; the full text was not reached.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** Read the full text of ref. [31].
- **Summary:** The measured values could not be checked in the source.

### C-06: DECP displacement equals amplitude

**Check.** For a step-like force short against the period, the oscillator swings about the new minimum with amplitude equal to the shift; DECP theory states the cosine response about displaced coordinates [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard DECP result.

### C-07: 50 times smaller than at 1.5 eV

**Claim (verbatim).** "This is 50 times larger than the amplitude of 0.04% measured here at the same probe wavelength at similar excited carrier densities … it indicates that DECP theory severely overestimates the observed coherent phonon amplitude." (p. 3)

**Internal evidence.** The plotted A1 FFT peak at 0.485 eV is 0.85e-4 (Fig. 2b). Its normalization is not stated: in Fig. S3 the 0.429 eV residual starts near 1.2e-3 while its FFT peak is 0.62e-3, so time-domain amplitudes are about twice the FFT values. The quoted 0.04% is then compatible with the peak-to-peak excursion of the 0.485 eV residual (about +/-0.2e-3, including noise). Whether it is defined like the 2% of ref. [32] cannot be told.

**Literature.** The 2% from ref. [32] is not in the abstract [C-002] and the full text was not reached.

**Alternatives.** Different pump energy and depth profile, and different analysis definitions of amplitude; the paper notes the depth difference.

**Standard practice.** Compare equally defined amplitudes on one instrument at both pump energies (P-9).

**Strongest reading.** The oscillation at 0.485 eV is small compared with strong-excitation values reported at 1.5 eV, if the cited number is as stated.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, Fig. S3; C-002
- **Would settle it:** An 800 nm pump measurement on the same setup and crystal.
- **Summary:** The cited 2% was not verifiable and the two amplitudes are not shown to be defined alike.

### C-08: size of the two-Raman rise

**Check.** Fig. 2c's magenta curve rises from about 6e-5 to 5e-3 (about 80 times), Fig. S6 from about 1 to 80, and the SM says nearly two orders of magnitude. The main text says 10x.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c, Fig. S6; paper: SM p. 13
- **Would settle it:** Correct the number.
- **Summary:** The paper's own figures show about 80x.

### C-09: two-Raman force disagrees with data

**Claim (verbatim).** "This clearly disagrees with the spectral dependence of the measured responsivity." (p. 4 (two-Raman-tensor force))

**Internal evidence.** Fig. 2c and Fig. S6 show a rise of about 80 times against a measured factor of 1.6, persisting for 50-300 fs pulses (Fig. S6b). Main-text Eq. 2 includes a derivative term that the SM says ref. [12] omits; that term is small above gap (Fig. S6a), so the conclusion does not depend on it.

**Literature.** The two-tensor model is that of Stevens et al. [C-006].

**Alternatives.** Finite electronic lifetime, momentum-dependent coupling, or errors in the literature dielectric function near the edge; the first two are the model assumptions the paper names.

**Standard practice.** Adequate for a qualitative rejection.

**Strongest reading.** The two-tensor force with momentum-independent coupling and infinite lifetime does not follow the measured spectrum.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c, Fig. S6; C-006
- **Summary:** The predicted contrast is far larger than the measured one.

## Group C summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
