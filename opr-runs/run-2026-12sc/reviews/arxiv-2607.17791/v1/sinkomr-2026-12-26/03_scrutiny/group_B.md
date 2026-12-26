# Group B: Measurements and their reading

### B-01: Resonance frequency

**Check.** c/(2 L sqrt(6.3)) = 4.595 GHz, 1.3% above the measured 4.536 GHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** c/(2 L sqrt(6.3)) = 4.595 GHz, 1.3% above the measured 4.536 GHz.

### B-02: Temperature turnover

**Check.** Fig.6b shows Qr rising from 7520 to 8030 and falling to 7620; no repeats or uncertainties are given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig.6b shows Qr rising from 7520 to 8030 and falling to 7620; no repeats or uncertainties are given.

### B-03: Low-temperature rise and TLS

**Check.** A rise of Q with temperature below about 0.3 K is the sign expected for two-level-system loss at 4.5 GHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A rise of Q with temperature below about 0.3 K is the sign expected for two-level-system loss at 4.5 GHz.

### B-04: Thermal quasiparticles above 0.5 K

**Claim (verbatim).** "With further increase in Tb , the quality factor decreases, indicating that thermally excited non-equilibrium quasiparticle losses become increasingly dominant. This behaviour is in qualitative agreement with the Mattis–Bardeen theory" (Sec.3, p.8)

**Internal evidence.** Fig.6b: Qr falls from 8030 (0.5 K) to 7904 (0.7 K) and 7622 (1.1 K); added loss 1/Qr of 2.0e-6 and 6.7e-6.

**Literature.** Thomas et al. Eq.62 [C-001] gives n_th = 2 N0 sqrt(2 pi k T Delta) exp(-Delta/kT). With Delta = 1.76 k Tc = 14.1 K, n_th(0.7 K)/n_th(0.5 K) = 3.7e3 and n_th(1.1 K)/n_th(0.5 K) = 6.9e6. Order of magnitude of thermal loss at 0.7 K: exp(-20) = 2e-9, before multiplying by factors below one, about 1000 times smaller than the 2.0e-6 observed.

**Alternatives.** A loss that sets in this far below Tc could come from residual TLS behaviour, a low-gap surface or interface layer, the Al wire bonds being normal or near-normal (Al Tc is about 1.2 K), or the package. None is tested.

**Standard practice.** Comparison of the fall with a Mattis-Bardeen calculation for the film (P-13), and the frequency shift with temperature, were not done.

**Strongest reading.** Q falls by 5% between 0.5 and 1.1 K. The cause is not identified, and bulk-gap thermal quasiparticles in Nb are not it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig.6b, p.6 (Tc about 8 K); C-001
- **Would settle it:** Measure fr(T) and Qi(T) to 2-4 K and fit Mattis-Bardeen with the measured Tc; repeat without Al bonds in the signal path.
- **Summary:** For Nb with Tc near 8 K, thermal quasiparticles at 0.5-0.7 K are many orders too few to lower Q as observed.

### B-05: Peak height against power

**Check.** Figs.7a and 8b show the peak rising up to about -40 dBm and falling above -20 dBm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Figs.7a and 8b show the peak rising up to about -40 dBm and falling above -20 dBm.

### B-06: Fall at high power assigned to QPH

**Claim (verbatim).** "As the power continues to rise, the magnitude decreases sharply, indicating that quasiparticle heating losses become dominant." (Sec.3, p.8)

**Internal evidence.** The only evidence is the fall itself and, later, the fits (D-05).

**Literature.** Heating of quasiparticles by readout power is established in principle [C-004, C-005]. Kinetic-inductance, heating, weak-link and vortex nonlinearities are also listed as possible by the literature [C-011].

**Alternatives.** Heating of the chip, package or cold stages (up to 3 dBm, about 2 mW at the VNA port); vortex loss; weak links; current-dependent loss at edges. No on-chip thermometry, pulsed or duty-cycle test, or second device is given.

**Standard practice.** Power referred to the chip and a thermal control would be expected (P-4, P-12).

**Strongest reading.** Loss increases strongly with drive above about -20 dBm VNA power. Quasiparticle heating is one candidate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec.3, Figs.7-8
- **Would settle it:** Vary duty cycle or sweep speed and add an on-chip or bath thermometer reading during high-power sweeps; state the on-chip power.
- **Summary:** A fall in peak height shows loss rising with power, not which mechanism causes it.

### B-07: Two-maximum line shapes

**Claim (verbatim).** "These experimental observations are in good qualitative agreement with the theoretical predictions shown in Fig.2" (Sec.3, p.9)

**Internal evidence.** Fig.7a, read at 500 dpi: at 0 dBm maxima of about -12.5 and -10.4 dB with about -12.8 dB between; at 3 dBm maxima of about -16.3 and -13 dB with about -16.7 dB between. Fig.2a shows single symmetric peaks.

**Literature.** Not applicable.

**Alternatives.** Proof for the model: Eqs.1 and 8 give |S21|^2 = 1/((u+a)^2+4w^2) = (u^2-uth^2)/(gamma u), which increases with u; and u decreases as |w| grows. So |S21| has one maximum, at w = 0, whatever Pc, uth and Qother are. A two-maximum trace therefore needs something the model lacks: frequency-dependent drive or background, a reactive nonlinearity, a second mode, or time-dependent heating.

**Standard practice.** Overlaying model and data for the traces would have shown this (P-11, P-14). The paper's caveat names other mechanisms only above 0 dBm and calls the morphology consistent.

**Strongest reading.** Single-peaked broadening and lowering up to -5 dBm agrees qualitatively with Fig.2; the 0 and 3 dBm traces do not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig.7a, Eq.8
- **Would settle it:** Overlay Eq.8 on the measured |S21| and phase at each power.
- **Summary:** Agreement holds for the single-peaked traces; the 0 and 3 dBm traces have two maxima, and Eq.8 allows only one for any parameters.

### B-08: TLS saturation in the circle diameter

**Check.** Diameter and Q rise from -80 to -40 dBm, the usual two-level-system behaviour.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Diameter and Q rise from -80 to -40 dBm, the usual two-level-system behaviour.

### B-09: Measured loci become oval

**Claim (verbatim).** "As the power increases further, the circle diameter decreases and the trajectory progressively develops into an oval-shaped distortion." (Sec.3, p.9; Fig.8a)

**Internal evidence.** Read at 600 dpi (width, height): -40 dBm 1.05, 1.08; -10: 0.79, 0.86; -5: 0.58, 0.75; 0: 0.34, 0.51; 3: 0.26, 0.35. Reading error about 0.01 in each.

**Literature.** Non-circular loci under power-dependent loss are predicted in [C-001].

**Alternatives.** Background removal or rotation could deform a locus, and neither is described; the change with power at fixed processing is too large to be produced by a fixed background.

**Standard practice.** Processing of the complex data should be stated (P-5).

**Strongest reading.** The measured loci are clearly non-circular at high power.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig.8a
- **Summary:** Height over width of the measured loci rises from about 1.03 at -40 dBm to 1.3-1.5 at -5 to 3 dBm.

## Group B summary

- Verdicts: 6 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04, B-09
- Registry changes made in this phase: none
