# Group C

### C-01: Transmission only with the particle (180°)

**Claim (verbatim).** "no transmission occurs in the absence of the magnetic particle (yellow line Fig. 3-(b)), and we observed significant packets with dense oscillations whose amplitude, shape, and frequency are very sensitive to the microsphere's height." (p.3)

**Internal evidence.** Fig. 3(b): no-sphere trace near zero apart from a small baseline; packets with |Re S| up to about 3e-4 that change with height (Fig. 3c).

**Literature.** Not needed.

**Alternatives.** Leakage would not track height.

**Standard practice.** Particle-absent control shown (P-3).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(b,c)
- **Summary:** Control and height dependence are both shown.

### C-02: Height and frequency window of maximum amplitude

**Check.** Fig. 3(c) is largest at about 85 to 130 µm, within the stated window. Peak frequencies over 70 to 140 µm span roughly 0.65 to 1.12 GHz; a 500 MHz peak belongs to about 180 µm. If the quoted range means packet edges rather than peaks, the lower edge near 140 µm reaches about 0.5 GHz and the statement is close to the figure; the text does not say which.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c)
- **Would settle it:** State the frequency range for the same heights.
- **Summary:** The quoted frequency range is wider than the quoted height window gives.

### C-03: Damping alone does not explain the weaker signal

**Claim (verbatim).** "the transmission amplitudes are one order of magnitude smaller than the ones for the 90◦ configuration, which could not be solely explained by the spin wave damping as the possible paths remain smaller than the attenuation length" (p.3)

**Internal evidence.** Peak |Re S| about 2.3e-3 (Fig. 2b) against 3e-4 (Fig. 3b), a factor of about 8.

**Literature.** Attenuation formula as given; damping constant not stated.

**Alternatives.** Different devices, gaps and heights (80 and 85 µm) also change the coupling.

**Standard practice.** Calculation (this review): going from a 90° to a 180° arc at R = 60 µm adds 94 µm, a factor exp(−94/300) = 0.73; even with 100 µm attenuation length it is 0.39, short of 0.13.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(b), 3(b)
- **Summary:** Extra path cannot account for the factor of about 8.

### C-04: Near-reciprocity at 180°

**Check.** Fig. 3(b,d): S12 and S21 have similar envelopes; individual arrivals differ by up to about 1.5 times in either direction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Amplitudes are similar, as the geometry suggests.

### C-05: Cancellation between the two senses

**Claim (verbatim).** "we anticipate that the somewhat noisy aspect of the spin-wave spectra and the reduction in transmission amplitude are a consequence of the mild chiral excitation between CW and CCW." (p.3)

**Internal evidence.** Offered as an expectation ('we anticipate'). No calculation or simulation isolates the two senses.

**Literature.** Not applicable.

**Alternatives.** A longer and more refracted route, poorer spatial overlap with the receiving antenna, and defocusing could all reduce the amplitude.

**Standard practice.** Calculation (this review): with the roughly 2:1 amplitude ratio of the two senses (Fig. 2d, 80 µm) full antiphase would leave about half of the stronger one, and with the 0.73 damping factor a reduction near 3, not 8. This assumes equal coupling otherwise.

**Strongest reading.** Partial cancellation is possible; it has not been shown to produce the reduction.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(d), 3(b)
- **Would settle it:** Simulation or measurement with one sense blocked, comparing the received amplitude.
- **Summary:** A hedged explanation with no test; cancellation at the observed chirality seems too small alone.

### C-06: First broad peak at 90 to 140 ns

**Check.** Fig. 3(d): about 143 ns (85 µm), 115 to 128 ns (100 µm), 97 ns (130 µm), ±5 ns. No distinct peak at 75 or 180 µm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Delays and trend match for the three heights with a clear peak.

### C-07: 180° peak as the half turn

**Claim (verbatim).** "We attribute this peak to the half-loop between the two antennas, as this delay is of the order of magnitude of the one expected for a circular trajectory (e.g. t1/2 ≃2t1/4 ∼80 ns for a sphere height of 80 µm)." (p.4)

**Internal evidence.** The only test is order of magnitude: expected about 80 to 84 ns, observed about 140 ns at 85 µm. The observed delay is later than the 3/4-turn arrival of the 90° device at 80 µm (≈120 ns), and the simulated half turn arrives at 67 ns (Fig. 4a).

**Literature.** Not applicable.

**Alternatives.** A larger effective radius (antennas end 60 µm from the centre instead of 40 µm), a slower refracted route (Fig. 4c), or a different path. πR/vg = 140 ns would need R ≈ 100 µm at vg = 2.25 µm/ns.

**Standard practice.** A delay prediction for this geometry with uncertainty is needed (P-11).

**Strongest reading.** A delayed arrival at the opposite antenna that moves with height; its route is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(d), 3(d), 4(a)
- **Would settle it:** A simulation with the 180° antenna geometry whose received delays reproduce 97 to 143 ns against height, with the route shown.
- **Summary:** Observed delay is about 1.7 to 2 times the half-turn expectation; order of magnitude cannot identify the path.

### C-08: Later 180° peaks as further loops

**Claim (verbatim).** "one notices some delayed peaks corresponding possibly to subsequent loops (e.g. 3/2, 5/2, 7/2), although not systematically located at multiple of t1/2 ." (p.4)

**Internal evidence.** For a half turn repeating, arrivals should be at odd multiples: at 85 µm, 143, 429, 715 ns. Labels sit near 350, 575 and 860 ns. At 100 µm, weak features near 600 and 830 ns are close to 5 and 7 times the first delay (about 120 ns), but those near 390 and 590 ns at 130 µm (first peak 97 ns) are not odd multiples. The labelled features are comparable with the surrounding fluctuations. The paper states they are not systematically at multiples.

**Literature.** Not applicable.

**Alternatives.** Noise, reflections, or other routes; none excluded.

**Standard practice.** No noise floor or peak criterion (P-6, P-13).

**Strongest reading.** Some weak late features exist; they are not shown to be loops.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(d)
- **Would settle it:** As for B-12, with arrivals matching a predicted sequence.
- **Summary:** Labelled peaks are noise-level and not at the expected delays.

## Group C summary

- Verdicts: 4 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-06, C-07, C-08
- Registry changes made in this phase: none
