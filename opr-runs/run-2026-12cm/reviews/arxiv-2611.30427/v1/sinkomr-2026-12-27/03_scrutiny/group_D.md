# Group D

### D-01: rf read-out demonstrated

**Claim (verbatim).** "We demonstrate radio-frequency (rf) reflectometry read-out of the sensor, by embedding the QD in an LC-resonator." (Abstract)

**Internal evidence.** Fig. 3b shows a matched resonance near 221.7 MHz; Fig. 3d shows Coulomb-blockade features in reflected magnitude alongside the dc current of Fig. 3c. Contrast is weak (colour scale 5 to 8 uV) but periodic features follow those in 3c. The gate period there (about 0.16 V) differs from Figs. 1e and 6 (about 0.07 V); the paper does not say why.

**Literature.** Ref. 27 (C-012) is cited for varactor tuning.

**Alternatives.** Pickup of the dc current or bias-dependent background: the periodic structure at zero bias in 3d argues for a real dot response.

**Standard practice.** P-3: no rf trace with the dot pinched off; not needed here.

**Strongest reading.** The dot conductance is read out through the resonator.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Coulomb features appear in the reflected signal.

### D-02: resonance bandwidth 290 kHz

**Claim (verbatim).** "we find a bandwidth of 290 kHz corresponding to the full-width at half-maximum of the resonance at 221.75 MHz." (p. 5)

**Internal evidence.** Digitising the 0.6 V curve of Fig. 3b gives about 0.3 MHz (0.22 to 0.33 MHz, the tip being a single sampled point) for the width measured 3 dB above the bottom of the dip, which is consistent with the quoted number; that this is how it was obtained is an inference. That is not the width at half maximum of the absorbed power. Measured 3 dB below a straight line joining the ends of the plot (-55 and -61 dBm) the width is about 8.5 MHz (crossings near 218.2 and 226.7 MHz); that line lies inside the resonance tails, so the true width is, if anything, larger. At half depth in linear amplitude it is 5.6 MHz. See figures/fig3b_width.png.

**Literature.** Ref. 22 (C-001) defines the bandwidth as the FWHM of the reflected-power dip, about -3 dB from the top in logarithmic units.

**Alternatives.** A different definition of width: none of the conventional ones gives 0.29 MHz (even half depth in dB gives 1.5 MHz). The plotted quantity could be processed differently from a power in dBm, which the paper does not say.

**Standard practice.** P-8 not met. No modulation-frequency sweep measures the readout bandwidth directly.

**Weight for the paper.** Neither the Abstract nor the Conclusions quote a bandwidth; D-01 rests on Fig. 3c,d and E-04 on read-out through a resonator, and a wider resonance does not weaken either. The number and the remarks on a modest bandwidth (p. 2, p. 5) need correcting, in the paper's favour; no conclusion has to be narrowed.

**Strongest reading.** The resonance is several MHz wide (loaded Q of order 40 or lower, 26 for 8.5 MHz).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b; C-001
- **Would settle it:** A fit of the complex reflection, or SNR against modulation frequency.
- **Summary:** Fig. 3b shows a width roughly 20 to 30 times the stated 290 kHz.

### D-03: rf sensitivity

**Claim (verbatim).** "yielding an experimental voltage sensitivity of 3.9 × 10−3 V Hz" (p. 5)

**Internal evidence.** Eq. 3 is evaluated with 0.02 e rms, but SNR, resolution bandwidth, rf power and the spectrum are not given, so the value cannot be recomputed. The conversion to charge is consistent: 3.9e-3 x 2.3 aF / e = 0.056 e/rtHz. The modulation is at 90 Hz.

**Literature.** Ref. 22 (C-001) gives the formula with sqrt2 for combining both sidebands by homodyne detection; dropping it for an SNR read on an already demodulated signal is consistent with that reasoning.

**Alternatives.** Low modulation frequency places the measurement where 1/f noise and the dc response also matter.

**Standard practice.** P-9 not met.

**Strongest reading.** An order-of-magnitude figure that cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. III; C-001
- **Would settle it:** The sideband spectrum, the SNR and the resolution bandwidth.
- **Summary:** Inputs to the calculation are missing.

### D-04: substrate loss

**Claim (verbatim).** "it is probable that a large fraction of the incident rf power is dissipated by the finite conductivity of the highly doped Si cantilever substrate[28]" (p. 5)

**Internal evidence.** No loss measurement or circuit model. The broad resonance (D-02) shows that the circuit is heavily damped or strongly coupled, which is compatible.

**Literature.** Ref. 28 (C-003, abstract) reports substrate losses of coplanar lines on silicon of 50 ohm cm and above, not on highly doped silicon.

**Alternatives.** Loss in wire bonds, varactor, inductor or radiation from unmatched leads.

**Standard practice.** No comparison with an undoped lever (P-3).

**Strongest reading.** A likely loss channel, stated as a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-003
- **Would settle it:** Compare the resonator Q with and without the cantilever bonded.
- **Summary:** A hedged hypothesis without a test.

### D-05: AlOx loss tangent

**Claim (verbatim).** "and the large loss tangent of the AlOx dielectric layer[29]." (p. 5)

**Internal evidence.** A resonance at least 5 MHz wide at 221.7 MHz means loaded Q of about 40 or less, internal Q of order 100 or less near matching, hence a total loss factor of order 0.01 or more.

**Literature.** Ref. 29 (C-004, abstract) reports an intrinsic loss tangent of 1e-3 for amorphous AlOx, in superconducting resonators at low temperature. Even with all the electric energy in AlOx this limits Q only near 1000.

**Alternatives.** Doped substrate, conductor or component loss.

**Standard practice.** No participation estimate (P-6).

**Strongest reading.** AlOx adds some loss but, on the cited value, cannot be the main part.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 3b; C-004
- **Would settle it:** A participation-ratio estimate or a lever without AlOx under the leads.
- **Summary:** The cited loss tangent is too small to matter at the observed Q.

## Group D summary

- Verdicts: 1 Supported, 0 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
