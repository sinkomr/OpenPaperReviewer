## Group D: Gate, temperature, order and thickness

### D-01: Maximum near charge neutrality

**Claim (verbatim).** "It reaches its maximum near the charge neutral point" (Abstract)

**Internal evidence.** Holds for the 5SL devices S1 (Fig. 3a, broad extremum near Vtg = 1 V) and S2 (Supplementary Fig. 8f, near 10 V). In S3 the third harmonic rises toward negative gate voltage and levels off between about −20 and −10 V, with no clear peak and no neutrality point shown (Supplementary Fig. 12f). In the 6SL device the Rxx ridge runs from about (Vtg, Vbg) = (10, 25) to (4, 60) V, while |V3ω|, |V5ω| and |V7ω| lie in a band roughly parallel to the ridge but displaced to higher gate voltage, strongest near (15, 25) (Supplementary Fig. 19).

**Alternatives.** A signal set by the temperature or current derivative of resistance would also tend to follow the gate dependence of resistance.

**Strongest reading.** In the two 5SL devices with a gate sweep through neutrality, the harmonics peak near the resistance maximum.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; Supplementary Figs. 8f, 12f, 19
- **Would settle it:** Rxx and V3ω on the same gate axes for every device, with neutrality fixed by the Hall sign.
- **Summary:** Holds in two 5SL devices; the 6SL maps peak off the resistance ridge.

### D-02: Exists only below the Néel temperature

**Claim (verbatim).** "The higher odd-order nonlinear Hall voltage exhibits a twofold angular dependence and exists only below the Néel temperature." (Abstract)

**Internal evidence.** In Fig. 3b |V3ω| falls smoothly: about 28 µV at 1.8 K, 14 µV at 5 K, 3 µV at 10 K, and below visibility near 20 K. Nothing happens at TN. The visibility limit moves with order (20, 10, 7 K), so it is set by signal size.

**Alternatives.** A heating response dies as dR/dT falls toward the resistance minimum near 28 K (Fig. 1c) and as heat capacity and thermal coupling rise.

**Standard practice.** A null above TN at a current large enough to show a smaller signal, or a kink at an independently measured TN (P-6).

**Strongest reading.** No harmonic is resolved above about 20 K at 5 µA.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b, Fig. 1c
- **Would settle it:** V3ω(T) at several currents on a flake with its own measured TN.
- **Summary:** Signal fades below visibility; no tie to TN is shown.

### D-03: Onset temperatures

**Check.** Fig. 3b supports visibility limits of roughly 20, 10 and 7 K. No threshold is defined, so these are noise-floor values, not transition temperatures.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Summary:** Detection limits, not intrinsic onsets.

### D-04: Values at 1.8 K

**Check.** Fig. 3b end points read −28.3, −7.3 and −2.5 µV, matching 28.5, 7.5 and 2.7 µV. At 5 K the same panel gives −13.7 µV against −18.5 µV in Figs. 2a and 3c for the same angle and current; the gate condition differs in wording.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches Fig. 3b.

### D-05: Generation efficiencies

**Check.** 28.5 µV/12.8 V⁻², 7.5 µV/2.2×10⁴ V⁻⁴ and 2.7 µV/4.6×10⁷ V⁻⁶ each imply V1ω_xx = 12.8–13.1 mV, so the three agree with each other. Supplementary Fig. 3 shows the same values. Because the harmonics do not follow I^(2n+1) (B-02), these ratios depend on the current at which they are taken and are not material constants.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** B-02
- **Summary:** Arithmetic holds; ratios are specific to 5 µA.

### D-06: Exponential decay with order

**Claim (verbatim).** "decays exponentially as the order of the nonlinear Hall effect increases" (Abstract)

**Internal evidence.** Fig. 3c: 18, 3.0, 0.6, 0.13 µV for N = 3, 5, 7, 9, successive ratios 6.0, 5.0, 4.6, close to a line on a log scale. Supplementary Figs. 8e, 12h and 17d show similar trends (17d less closely, with points up to about 1.6 times off the line). The caption gives the conditions: 5 K, 5 µA, 330°.

**Alternatives.** Near-geometric fall of Fourier amplitudes is what a smooth nonlinearity driven by a sine gives; it does not identify a mechanism (D-07).

**Strongest reading.** At fixed current the harmonic amplitudes fall roughly geometrically with order.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Roughly geometric at the stated current, over four orders.

### D-07: Different from nonlinear optics

**Check.** No comparison is made. Harmonics of a weakly nonlinear resistor also fall geometrically, with a ratio set by the drive, so the decay by itself needs no new origin. Strong-field high-harmonic plateaus belong to a non-perturbative regime.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** No analysis shows the decay is unusual.

### D-08: All behaviours reproduced in other odd-layer devices

**Check.** S2 reproduces angle, gate, temperature and order trends (Supplementary Figs. 8, 10). S3 shows angle, temperature and order data, but its angle dependence has a different, flat-topped shape and its gate sweep shows no clear peak (Supplementary Fig. 12). S3's layer number is not given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supplementary Figs. 8, 12
- **Summary:** Reproduced in S2; no clear gate peak in S3.

### D-09: Odd and even layers, comparable magnitudes

**Claim (verbatim).** "such higher odd-order nonlinear Hall effect is observed in both odd- and even-layer samples with comparable magnitudes" (Abstract)

**Internal evidence.** One 6SL device (Supplementary Figs. 16–19) shows third to ninth harmonics: about 30 µV at 3ω, 5 K, 4 µA, ungated, and up to 160 µV in the gate maps, against about 20 µV for the 5SL S1 at 5 µA.

**Alternatives.** A layer-parity-independent magnitude is also what a resistive heating response would give.

**Strongest reading.** One 6SL flake shows transverse odd harmonics of the same order of magnitude as the 5SL flakes.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: Supplementary Figs. 16–19
- **Would settle it:** as for B-03, on the 6SL device.
- **Summary:** Harmonics seen in one even-layer flake; inherits the open identification.

## Group D summary

- Verdicts: 2 Supported, 6 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-06
- Registry changes made in this phase: none
