# Group A: Filter design and response

### A-01: two notches give broadband protection

**Check.** Fig. 1(c) shows two deep minima in measured and simulated |S21|, and Fig. 3 shows two maxima in T1,P. The intrinsic-notch method follows Sunada et al. [C-001].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(c); paper: Fig. 3; C-001
- **Summary:** Measured and simulated transmission show two notches, and the extracted Purcell limit peaks between them.

### A-02: reset stub creates a low-frequency mode

**Check.** Measured |S21| has a band near 4.1 GHz and Fig. 3 shows T1 falling to about 0.1 µs at 4.22 GHz. Eq. (1) with stub lengths scaled from the stated notches gives θrs ≈ 39° at 4.1 GHz, or ≈ 47° at 5 GHz, close to the design line of Fig. 2.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(c); paper: Fig. 3
- **Summary:** A transmission band near 4.1 GHz is measured, and the measured T1 collapses on approaching it.

### A-03: notch frequencies

**Claim (verbatim).** "the two transmission zeros at ωint /2π = 5.6 GHz and ωbs /2π = 4.9 GHz correspond to the intrinsic and bandstop notches, respectively." (Sec. II)

**Internal evidence.** Fig. 1(c) places the upper zero at 5.62 GHz (simulated) and 5.59 GHz (measured). The Fig. 3 caption gives ∼5.46 GHz for the notch in T1,P, the Fig. 3 simulation peaks at 5.44 GHz, and Fig. 7 places it near 5.55 GHz. The lower notch agrees (≈4.94 GHz) in all.

**Literature.** No outside source is needed.

**Alternatives.** Qubit-port loading could shift the admittance maximum from the transmission zero, or the figures may use different design parameters. The paper states neither.

**Standard practice.** One set of parameters per device, or a note on which figure uses which (P-8).

**Strongest reading.** The S21 zeros of Fig. 1(c) are near 4.9 and 5.6 GHz; the notch that limits Q1 is near 5.45 GHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(c); paper: Fig. 3 and caption; paper: Figs. 2, 7
- **Would settle it:** State the circuit parameters of each simulation and why the qubit-port notch differs from the S21 zero.
- **Summary:** The upper notch is 5.6 GHz in Fig. 1(c) but 5.44 to 5.55 GHz in other figures, unexplained.

### A-04: band linewidths

**Claim (verbatim).** "The extracted linewidths of the readout and reset bands are 300 MHz and 100 MHz, respectively." (Sec. II)

**Internal evidence.** Fig. 1(c) shows broad maxima near 4.15 and 7.25 GHz. No fit, definition of linewidth or uncertainty is given, and ripple on the measured trace makes a 3 dB width depend on the baseline.

**Literature.** None needed.

**Alternatives.** Line transmission and the amplifier chain shape |S21| in addition to the filter.

**Standard practice.** State the definition and fit (P-6).

**Strongest reading.** Both passbands have widths of order 100 MHz or more.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 1(c)
- **Would settle it:** The fit and the calibrated background used.
- **Summary:** Passbands of this order are visible, but the extraction method is not given.

### A-05: readout bandwidth up to 800 MHz

**Claim (verbatim).** "Adjusting the readout-node position together with the reset-stub length can increase the readout bandwidth to as much as 800 MHz" (Sec. II; App. B, Fig. 7(b))

**Internal evidence.** The broadest curve of Fig. 7(b) (δθs = −18°) is a shallow maximum at about −15 dB on a background of about −17 dB at higher frequency, so a 3 dB width is not defined by the curve as drawn. The number 800 MHz appears only in the text.

**Literature.** None cited.

**Alternatives.** The apparent width may include the non-resonant transmission floor.

**Standard practice.** Quote the external quality factor or pole linewidth of the simulated mode (P-6).

**Strongest reading.** The simulation shows the readout resonance broadening strongly for negative δθs.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(b)
- **Would settle it:** Pole-fit linewidths for each curve of Fig. 7(b).
- **Summary:** Fig. 7(b) shows broadening, but no bandwidth is defined or extracted from it.

### A-06: compensation of the readout frequency

**Check.** Differentiating Eq. (B2) in θs gives Eq. (B8). The compensated peaks of Fig. 7(b) coincide near 7.2 GHz. Eq. (B4) omits the 50 Ω port that shares the bandstop node (Figs. 6, 9), so (B6) is a lossless approximation; the plotted curves are taken as the full simulation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(b); paper: Eqs. (B2), (B7), (B8)
- **Summary:** The simulated peak stays fixed with compensation; the paper presents this as a calculation.

### A-07: reset and readout independently optimized

**Claim (verbatim).** "Here we present a broadband Purcell filter that decouples the reset and readout paths, enabling both operations to be independently optimized without compromising qubit coherence." (Abstract; also Sec. I and V)

**Internal evidence.** Appendix B states that the reset-mode bandwidth is set by the bandstop stub length, which the protection band already fixes, and that compensating the readout frequency changes the readout linewidth. One parameter set is built. Coherence is shown as a Purcell limit far above the measured T1 for one qubit; T2 of that device is not reported.

**Literature.** Ref. [30] (preprint) also separates reset and readout branches [C-004].

**Alternatives.** Interdependence through the shared nodes, shown by Figs. 7(a) and 7(b) themselves.

**Standard practice.** Fabricated variants or measured tolerance to parameter changes (P-7).

**Strongest reading.** Simulation shows the reset frequency can be moved with the readout frequency restored by one length, on a filter that in one device gives protection, 500 ns readout and a 100 ns reset.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: App. B, Figs. 2, 7; paper: Fig. 3
- **Would settle it:** Measure two devices with different reset-stub lengths, reporting both band frequencies and linewidths.
- **Summary:** Frequencies can be set nearly independently in simulation, but linewidths are coupled and no second design is measured.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-04, A-07
- Registry changes made in this phase: none
