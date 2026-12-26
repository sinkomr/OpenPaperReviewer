# Phase 3: Group B, Apparatus, processing and controls

### B-01: Apparatus isolates a genuine helicity response

**Claim (verbatim).** "To overcome these challenges, we designed a novel, low-noise homodyne transport apparatus to isolate the genuine helicity-dependent response." (Introduction, p. 2)

**Internal evidence.** The switch-and-hybrid scheme and lock-in are described. The data do not show isolation: the helicity-modulated signal is about 0.9 nV at every power over 14.5 dB (a factor of 28), and the linear on-off control reads about 0.46 nV, also at every power (Fig. 2A).

**Literature.** No outside source is needed.

**Alternatives.** Switching pickup at fH through leads and grounds; unequal amplitude of the two hybrid ports at the sample, which would modulate the absorbed power at fH. Neither is measured.

**Standard practice.** Bias-current reversal, a zero-bias run, a measured axial ratio and port balance, and a source-off run are absent (P-3, P-8).

**Strongest reading.** The apparatus modulates the drive helicity and demodulates the sample voltage at the switching frequency.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2A; paper: Methods p. 8
- **Would settle it:** Repeat the sweep with the bias reversed, at zero bias, and with the source terminated.
- **Summary:** Helicity is modulated, but a power-independent signal dominates and no bias-reversal or zero-bias test isolates a Hall response.

### B-02: Contacts measure the optomagnetic Hall voltage

**Claim (verbatim).** "Modulating the induced magnetic field at an intermediate frequency enables a non-zero Hall voltage measurement" (Transport Signature, p. 4)

**Internal evidence.** Eq. (3) gives a Hall resistivity; with a dc bias it assumes a transverse electric field that the contacts can read while the film is superconducting at 80 K.

**Literature.** Contacts read the electrochemical potential, which is constant through a condensate at rest or in steady flow; the Bernoulli-type Hall potential of the Meissner state was therefore measured capacitively, not with ohmic contacts [C-011]. [15] predicts a Hall field for this geometry [C-001], but as theory.

**Authors' reply.** Eq. (3) keeps the finite frequency ωH (σxx contains jωH σs0), and its derivation is deferred to the Supplementary Information, which is missing. As printed, though, it treats each fluid as free carriers and does not give the electrochemical potential difference between contacts.

**Alternatives.** An 83 kHz field reversal can induce an EMF in the lead loop, and vortices already present (E-02) could give a flux-flow signal. Neither is the Meissner-state Hall voltage of Eq. (3).

**Standard practice.** A demonstration with a known applied ac field of similar size, showing that the contacts register a Hall voltage at 80 K, would be expected (P-9).

**Strongest reading.** Modulation moves any field-odd voltage to fH; it does not by itself create a dc-bias Hall voltage in a superconductor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Eq. (3), p. 3-4; C-011
- **Would settle it:** Apply a calibrated ac magnetic field of about 1 µT at 83 kHz at 80 K with the drive off and record the transverse voltage.
- **Summary:** Nothing shows that ohmic contacts can read a Hall voltage in the condensed state, and established contact theory says they cannot in the Meissner state.

### B-03: Rectification and heating are excluded

**Claim (verbatim).** "ruling out parasitic contributions from microwave rectification or bolometric heating." (Observation, p. 4)

**Internal evidence.** The control switches the drive on and off through one port, with the hybrid bypassed. It tests neither switching between the two hybrid paths nor circular polarization at the sample. It reads 0.46 nV, so some non-helical mechanism does produce a signal at fH.

**Literature.** No outside source is needed.

**Alternatives.** Different amplitude or field pattern for the two ports would give rectification or heating at fH that the on-off control cannot reproduce.

**Standard practice.** Balance the two ports, or compare the two linear polarizations with each other (H/V switching) at equal power.

**Strongest reading.** On-off modulation switches the whole H-port drive, so it is a strong test of heating; it shows no trend with power (Methods p. 8, Fig. 2A). That bounds heating and rectification from the H port at about 0.07 nV per point. It does not cover the second port or circular drive, so "ruling out" does not follow.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods p. 8; paper: Fig. 2A
- **Would settle it:** An H/V switching control through the same switch with measured power balance.
- **Summary:** On-off drive shows no power trend from one port; the two-port switching is untested and the control has a non-zero signal of its own.

### B-04: No power-dependent counterpart under linear drive

**Claim (verbatim).** "exhibits no power-dependent counterpart under linearly polarized excitation." (Abstract)

**Internal evidence.** The linear series is compatible with a constant (weighted mean 0.464 nV, chi2 = 28.6 for 29 degrees of freedom; slope from −4.5 to −2 dBm +0.04 ± 0.03 nV/dB). Referenced like Fig. 2B (first point minus later points), it makes excursions of up to 0.14 nV, against 0.19 nV for the helical Meissner-state points.

**Literature.** No outside source is needed.

**Alternatives.** The control's sensitivity is not enough to see a counterpart of the size claimed for the helical drive, and its power delivery and field pattern differ.

**Standard practice.** The same processing should be applied to the control and shown next to Fig. 2B (P-4).

**Strongest reading.** No significant power trend is seen in the linear control at about 0.07 nV per point.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2A
- **Would settle it:** Show the control referenced as in Fig. 2B, with enough averaging to resolve 0.05 nV.
- **Summary:** No significant trend, but the control shows excursions comparable to the claimed effect and cannot exclude one.

### B-05: Error bars are the SEM of independent blocks

**Claim (verbatim).** "Data points in (A and B) correspond to the means of block-averaged time-series data taken across statistically independent segmentation periods; error bars represent the standard error of the mean (SEM)." (Fig. 2 caption, p. 5)

**Internal evidence.** Fig. 2A: each point is 270 s of data (nine 30 s blocks). From the stated preamplifier noise alone, the standard error of a 270 s mean is 4 nV/√Hz × sqrt(1/(2 × 270 s)) = 0.17 nV per quadrature (about 0.11 nV for a magnitude at the noise floor). The plotted mean SEM is 0.067-0.070 nV, 1.6 to 2.6 times smaller. Nine-block SEMs scatter by about 25%, which does not cover a factor of that size across 90 points. In Fig. 2B the plotted bars are each point's own SEM; the uncertainty of the subtracted −4.5 dBm value (0.084 nV) is not propagated, so the caption's description does not hold for the plotted difference.

**Literature.** No outside source is needed; ENBW = 1/(8τ) = 0.042 Hz agrees with the paper.

**Alternatives.** The preamplifier's noise at 83 kHz may be lower than the quoted 4 nV/√Hz, or the quantity plotted may be processed in a way not described.

**Standard practice.** State the channel recorded (R, X or Y), show a source-off noise record, and propagate the baseline error (P-2, P-10).

**Strongest reading.** The Fig. 2A bars may be block SEMs; the Fig. 2B bars omit the baseline uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods p. 8; paper: Fig. 2A, 2B
- **Would settle it:** A source-off record with the same settings, and the raw block values.
- **Summary:** Fig. 2B omits the baseline error, and the Fig. 2A bars are smaller than the stated preamplifier noise implies.

## Group B summary

- Verdicts: 0 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-05
- Registry changes made in this phase: none
