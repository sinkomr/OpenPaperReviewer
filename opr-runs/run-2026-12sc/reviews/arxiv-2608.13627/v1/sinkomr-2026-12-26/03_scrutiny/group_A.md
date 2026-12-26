# Phase 3: Group A: Design and filter characterization

### A-01: Two filter variants

**Check.** Fig. 1 shows both layouts and measured S21 with a high-pass and a low-pass edge near the design frequencies.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both variants were built and their measured transmission edges have the expected sense.

### A-02: Prototype coefficients

**Check.** Recomputed from the standard Chebyshev type-I recursion at 0.5 dB ripple (beta = ln coth(0.5/17.37)); all 45 entries agree to within 2.5e-4.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed 0.5 dB Chebyshev prototype values agree with every entry to within 0.00025.

### A-03: High-pass element values

**Check.** C = 1/(Z0 wc g) has units 1/(ohm x 1/s) = F and L = Z0/(wc g) has units ohm x s = H.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Eq. (1) is the standard low-pass to high-pass scaling and is dimensionally correct.

### A-04: Low-pass element values

**Claim (verbatim).** "The cutoff frequency was set to ωcl /2π = 5 GHz, giving43" (p. 3, Eq. (2))

**Internal evidence.** Printed: C = Z0 g/wc and L = g/(Z0 wc). Units: Z0 g/wc is ohm x s = H, and g/(Z0 wc) is s/ohm = F. So the two are dimensionally swapped. The standard scaling is C = g/(Z0 wc), L = g Z0/wc. With Z0 = 50 ohm, wc/2pi = 5 GHz, g1 = 1.7572: C1 = 1.12 pF, and with g2 = 1.2743: L2 = 2.03 nH.

**Literature.** No outside source is needed for a dimensional check.

**Alternatives.** Z0 could not stand for an admittance: Eq. (1) on the previous page uses it as an impedance.

**Standard practice.** P-12: recomputation fails for the printed expression.

**Strongest reading.** The 5 GHz design cutoff is stated, and the simulated and measured edges sit near 5 GHz, so the fabricated values were evidently not computed from the printed expression (inference).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (2)
- **Would settle it:** An erratum to Eq. (2), with the element values used on the F-LPF chip.
- **Summary:** The printed low-pass formulas have the impedance factor inverted; capacitance has units of inductance.

### A-05: Simulation against measurement

**Claim (verbatim).** "the two agree well, confirming that the lumped-element design behaves as intended." (p. 3, Fig. 1d)

**Internal evidence.** Read from Fig. 1d: measured HPF edge 6.45 +/- 0.05 GHz, simulated 6.55 +/- 0.05; dissipation peak 6.00 against 6.08 GHz. The measured passband lies at about +5 to +20 dB and the simulation at 0 dB, so the trace includes chain gain. Below 6 GHz the data flatten at about -40 to -55 dB while the simulation falls to about -100 dB. The passband upper edge near 8.4 GHz is not in the simulation.

**Literature.** None needed.

**Alternatives.** A measured floor can be receiver noise or leakage around the filter through the package or substrate. The paper does not separate them.

**Standard practice.** P-5: no reference level or through-line normalization is stated.

**Strongest reading.** The fabricated filters have their transmission edges and dissipation peak close to the simulated frequencies, with several tens of dB of contrast.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d
- **Would settle it:** S21 normalized to a reference line, with the noise floor shown, for both filters.
- **Summary:** Edge positions agree within about 0.1 GHz; absolute insertion loss and deep stopband rejection are not tested by the uncalibrated trace.

### A-06: Compactness

**Claim (verbatim).** "the filter is substantially more compact than a CPW-resonator filter of comparable performance" (p. 3)

**Internal evidence.** No dimension of the filter is stated. Scaling Fig. 1b with the SEM scale bar (my estimate, uncertainty about a factor 1.5) gives a section about 2 mm long, so two sections take about 4 mm of feedline, comparable to the 5 mm coupling line itself. No CPW filter is specified or compared.

**Literature.** A broadband CPW stepped-impedance Purcell filter is 37.5 mm long [C-003], much longer than these lumped sections; its rejection and passband are not matched to this filter.

**Alternatives.** The authors' reply (p. 3; Fig. 1b,c): lumped L and C do not scale with the wavelength, unlike CPW resonators. That supports smallness, not the size of the advantage.

**Standard practice.** P-10: a footprint comparison would state both areas at matched rejection and passband.

**Strongest reading.** Built from lumped elements whose size is not set by a wavelength, the filter is expected to be smaller than a CPW filter of similar order.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; Fig. 1b,c; C-003
- **Would settle it:** A table of areas for this filter and a named CPW filter with the same rejection at the qubit frequency and the same readout bandwidth.
- **Summary:** Lumped elements plausibly make it compact, but no footprint, comparator filter or performance criterion is given.

### A-07: HPF mode placement

**Check.** Measured 6.00 GHz (Fig. 1d) and simulated 5.70 GHz (Fig. S2) are both above the 4.9 GHz maximum qubit frequency. The 0.3 GHz spread between them is not discussed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The HPF mode (about 5.7-6.0 GHz) lies about 1 GHz above the maximum qubit frequency.

### A-08: LPF mode placement

**Claim (verbatim).** "Following the same consideration as for the HPF, the coupling feedline length was also set to about 5 mm." (p. 3 (LPF design))

**Internal evidence.** The consideration referred to is to keep the mode far detuned from the qubit frequency. The LPF protected band lies above 5 GHz with a maximum qubit frequency near 6.3 GHz. The mode is measured at 5.77 GHz (Fig. 1h) and produces a T1 dip at 5.76 GHz in Fig. 4a, with fitted points down to about 0.02 us, against about 30 us on either side. It therefore lies about 0.34 GHz below the sweet spot (about 6.1 GHz) and within the tuning range. T1 returns to about 30 us on both sides and at the sweet spot. The paper's supplement says the mode "must be kept clear of that band" when it overlaps the qubit band (Sec. II A).

**Literature.** None needed.

**Alternatives.** The authors' reply: the mode is used on purpose for reset, reached by a Z pulse (Fig. 4c; p. 6), and is narrow, so it does not limit T1 at the operating point (Fig. 4a). This answers the decay concern there, not across the whole range.

**Standard practice.** P-11: the usable band is not stated.

**Strongest reading.** The mode is detuned from the sweet-spot operating point. Unlike the HPF case it is not outside the qubit's tuning range, which therefore has a narrow unprotected window.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; Fig. 1h; Fig. 4a
- **Would settle it:** A statement of the allowed LPF operating band, or a feedline length that puts the mode outside 5.0-6.3 GHz, with T1 measured across it.
- **Summary:** The LPF mode (5.76 GHz) is detuned from the sweet spot but lies inside the tuning range, unlike the HPF case.

## Group A summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other claims depend on: A-07
- Registry changes made in this phase: none
