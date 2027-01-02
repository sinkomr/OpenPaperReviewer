# Group C: pulses and calibration

### C-01: calibrated responsivity and noise

**Claim (verbatim).** See registry.

**Internal evidence.** Consistency: 1.02 mrad / 5.9 mrad/keV = 173 eV (σ0 = 172 eV); Fig. 3 pulse 220 mrad / 37 keV = 5.9 mrad/keV (not independent, since the 37 keV label comes from the calibration). No amplitude spectra, variance-against-mean fit, number of LED settings, or Q and frequency at the 110 mK, -66 dBm operating point are shown. The stated ± 0.21 has no described components.

**Literature.** The method is cited (refs 33, 34), not opened here.

**Alternatives.** Excess amplitude broadening (position dependence, LED drift) biases a photon-statistics calibration; nothing shown excludes it.

**Standard practice.** Show the calibration fit and state its systematics (P-5).

**Strongest reading.** A response of order 6 mrad/keV was obtained with an LED photon-statistics calibration that the reader cannot inspect.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 3
- **Would settle it:** the calibration plot (variance against mean amplitude) with fit, events per point, and operating-point resonance parameters.
- **Summary:** Numbers are self-consistent but the calibration data and systematics behind them are not shown.

### C-02: optimum operating point

**Check.** No SNR map or scan is shown. 110 mK is near Tc/6 as the paper expects.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** SNR against temperature and power.
- **Summary:** The optimum is asserted without the scan.

### C-03: rise time and phonon lifetime

**Check.** Q/(π f) = 8000/(π × 715e6) = 3.56 µs; 6/3.56 = 1.7. Phonon collection times of microseconds are expected in such substrates [C-004]; the text says "can be".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** A hedged and plausible attribution; ring time recomputes.

### C-04: fast decay linked to low Qi

**Claim (verbatim).** See registry.

**Internal evidence.** One pulse with a 50 µs decay and a slower tail still above zero at 1 ms. No temperature or power dependence.

**Literature.** For Calder17, quasiparticle lifetime was about 220 µs at low power, and decay time could not be read as lifetime at high power where electrothermal feedback acts [C-001].

**Alternatives.** Electrothermal feedback at -66 dBm; phonon-limited timing; finite temperature. None is excluded.

**Standard practice.** Decay time against power and temperature.

**Strongest reading.** The decay is shorter than in Calder17; its cause is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-001
- **Would settle it:** decay time against readout power and bath temperature.
- **Summary:** A possible cause is offered with no test against readout or thermal effects.

## Group C summary
- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
