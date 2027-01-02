# Group D: One-moat device

### D-01: One-fluxon state

**Check.** (0.525 - 0.4265)/0.525 = 18.8%. The side assignment rests on a small image offset together with the later two-peak decomposition.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, 4c
- **Summary:** Reduction reads 18.8%; side assignment is supported by the state sequence.

### D-02: Line cut and side

**Claim (verbatim).** "The line cut also shows a clear, single peak in the flux, confirming the localization on the right side of the SQUID in Fig. 4(c)." (Sec. III, p. 5)

**Internal evidence.** The cut has one dip. Its x axis has no ticks and the bias line is not marked. In the image the feature is offset from panel centre by about 1 µm (read from a 350 dpi crop).

**Alternatives.** Registration error of that size is not excluded.

**Strongest reading.** One localized source; its side is not shown by the cut alone.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Would settle it:** Line cuts with a position axis and the bias-line edges drawn.
- **Summary:** A single peak is shown; the cut has no position scale or bias-line marker.

### D-03: Recovery with two fluxons

**Check.** Against the measured Device 2 zero-field 0.525 mA the two-fluxon 0.5134 mA is 2.2% low; against the design 0.522 mA, 1.7%. The claim holds to rounding.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Summary:** Reads 2.2 ± 0.3% against Device 2 zero field, 1.7% against design.

### D-04: Two peaks in the cut

**Claim (verbatim).** "This is further confirmed by examining the line cut where two distinct peaks are observed. Here the orange curve (left fluxon) was obtained by subtracting the curve from Fig. 4(c) from the total flux response" (Sec. III, p. 5)

**Internal evidence.** In Fig. 4d the measured (black dashed) curve is a single broad, flat-bottomed dip. The blue curve is the Fig. 4c profile and the orange one is total minus blue, so two components appear by construction.

**Alternatives.** A single wider source, or two sources at other positions, also give total minus (c) with a peak. The decomposition assumes that fluxon 1 returns to the same place after a thermal cycle and that the two scans are aligned.

**Strongest reading.** The two-fluxon profile is broader than the one-fluxon profile and is compatible with a second source displaced to the left. The same construction is used for Fig. 4e. The broadening of the measured curve itself is evidence for D-05, which is judged separately.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4d
- **Would settle it:** A two-source fit with the sensor point spread function, compared with a one-source fit.
- **Summary:** The measured cut is one broad dip; the two peaks come from subtracting an assumed component.

### D-05: Moat split in two

**Claim (verbatim).** "These results confirm that the SQUID bias line acts as a bridge for the screening current and practically separates the single rectangular moat into two regions that can trap fluxons independently." (Sec. III, p. 5)

**Internal evidence.** Ic goes 0.525, 0.4265, 0.513, 0.437 mA for 0-3 fluxons. In a two-junction model at the designed 9.1 pH, two fixed opposite couplings (about 0.38 and 0.44 Φ0) give all three states within 5 µA; one undivided hole misses at least one by 19 µA or more. The measured line cut changes shape from a narrow dip (Fig. 4c) to a broad flat one (Fig. 4d), which one hole with a fixed field profile would not do. Fig. 5 (Device 2) shows two maxima inside the moat without any subtraction.

**Literature.** The predicted behaviour is attributed to ref. 25; only its abstract was read, which does not mention it [C-001].

**Alternatives.** At a loop inductance near 13 pH, one undivided hole with about 0.47 Φ0 per fluxon also fits Ic within 6 µA; the change of image shape and the design inductance count against it. No Device 2 field simulation or matched moat without a crossing line is given; either would strengthen the case.

**Strongest reading.** As written: two regions fill separately, and the crossing bias line is the layout feature that can divide them.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Fig. 5; C-001
- **Summary:** Ic sequence at design inductance and the image shapes support two separately filled regions; no Device 2 simulation is given.

### D-06: Screening current path

**Claim (verbatim).** "The screening current associated with the trapped fluxon follows a path around the right section of the moat in the superconducting ground plane, transfers to the upper superconducting layer through the Josephson junction, and then crosses the SQUID bias line" (Sec. III, p. 5)

**Internal evidence.** Fig. 4b draws the loops over a susceptometry image.

**Alternatives.** A dc screening current may use vias or other galvanic connections; no cross-section or current-density solution for Device 2 is shown.

**Strongest reading.** A proposed path.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Would settle it:** A current-density solution for Device 2 like Fig. 3a.
- **Summary:** The path is drawn, not measured or simulated.

### D-07: Three-fluxon asymmetry

**Claim (verbatim).** "In this configuration Ic is once again suppressed, but slightly less than the one fluxon configuration, due to asymmetries in the coupling between the left and right current paths." (Sec. III, p. 5)

**Internal evidence.** 0.437 vs 0.4265 mA.

**Alternatives.** With two equal and opposite couplings the three-fluxon state would repeat the one-fluxon Ic, so unequal couplings are the natural cause once D-05 holds. A two-junction model with about 0.38 and 0.44 Φ0 reproduces the difference within a few µA.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Summary:** Unequal couplings in a two-region model account for the smaller suppression.

## Group D summary

- Verdicts: 4 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
