# Group C: Electrical noise and its origin


### C-01: Telegraph noise

**Check.** Fig. 2B shows switching between discrete levels from about 16 nA; one step is already visible at 14.96 nA.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** time traces show it directly


### C-02: Lorentzian fits

**Check.** The fits follow the spectra (Fig. 2D). The corner frequencies 0.6 and 1.1 Hz lie below the plotted band, which starts near 2 Hz, so there the data fix only a 1/f² tail and an upper bound on fc; no fit range, averaging or uncertainty is given (P-5).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2D-E, p. 19
- **Would settle it:** Longer records reaching below 0.1 Hz and fit uncertainties.
- **Summary:** fits are good but the lowest corner frequencies are not constrained


### C-03: Current-induced broadband noise and memory

**Check.** Figs. 2B-C show the onset and spreading of noise with current; Fig. 3F shows scan-to-scan memory; Device 2 repeats the noise (Fig. S2).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** observed directly, in two devices


### C-04: Heating is unlikely

**Claim (verbatim).** "(Note that current-induced heating is unlikely to produce the observed telegraph noise, see more discussions later.)" (p. 5)

**Internal evidence.** The parenthesis promises 'more discussions later'; no later passage on heating exists in the main text or supplement. At I = 20 nA the Hall voltage of a C = 2 state is I h/2e² ≈ 0.26 mV (eV/kB ≈ 3 K) and the power is about 5 pW, at a 12 mK base. In Fig. 4B the noise ridge falls from about 21 nA at base temperature to about 9 nA at 0.8 K (±1 nA) and disappears near 0.9 K, the qualitative shape expected if the current carries electrons across a fixed temperature.

**Authors' best reply.** Thermal noise cannot give two-level switching, and the noise is confined to one region and weakly field dependent (Figs. 3A, 3D). Heating through a transition would also be confined to that region, so this does not decide.

**Literature.** Noise is also found at phase transitions, not only at sliding onset [C-003].

**Alternatives.** Electron heating through a melting or phase-coexistence region, where switching noise peaks. A field-driven depinning threshold that falls with T would give a similar ridge, so the existing data do not separate the two.

**Standard practice.** An electron-temperature estimate, or scaling of the threshold with device length or geometry (P-13).

**Strongest reading.** Telegraph switching is unlikely to be ordinary thermal (Johnson) noise; that the transition into it is not thermally driven is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 4B
- **Would settle it:** Measure electron temperature against current (e.g. from a calibrated thermometer state or noise thermometry) and test whether onset follows voltage (field) or power.
- **Summary:** promised discussion is absent and the (I,T) data do not exclude heating


### C-05: Magnetic domains excluded

**Check.** Fig. 3A: the noise ridge near 20 nA persists from 0 to -0.25 T, about 3.5 times the coercive field; current-driven switching of magnetic domains should be suppressed there. The ridge position moves by a few nA, and only one field sign is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** noise is little changed far above the coercive field


### C-06: Onset current in the line cuts

**Check.** The dashed guide curves sit at |I| ≈ 17 nA (Fig. 3B) and ≈ 13-15 nA between ν ≈ -2.53 and -2.36 (Fig. 3C), not at 'I ≳ 20nA'. The curves are drawn by hand on the negative side only.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3B-C
- **Would settle it:** State the threshold criterion and extract it numerically.
- **Summary:** the guide curves are below the 20 nA stated


### C-07: Chern-number domain fluctuations excluded

**Claim (verbatim).** "The results exclude the random fluctuations of Chern number domains (e.g. 𝐶 of different signs and/or magnitude) as the origin of the observed electrical noise." (p. 6)

**Internal evidence.** The argument is that the onset curve barely changes across transitions in two line cuts. The maps in Fig. S8 tell more: at the lowest bias, 14 nA, noise is strongest in a compact spot near ν ≈ -2.38, D ≈ 0.056 V/nm, which Figs. 1G-H place in the highly resistive region between the C = +2 and negative-C states, with mixed Rxy. That is where the argument says domain noise should appear. Thresholds in Fig. 3B-C are hand-drawn guides, and the guide in Fig. 3C itself rises to about 30 nA towards ν = -2.23.

**Authors' best reply.** Noise also fills quantized regions, where Chern domains should not proliferate, and the guides stay flat across the C = 2 and C = -1 boundaries; the 14 nA spot lies where the sample is most resistive, so voltage and dissipation at fixed current are largest. Either way the lowest-bias noise is not insensitive to the electronic state, which the exclusion assumes.

**Literature.** No outside source bears directly; hysteretic Hall switching in the same filling region is reported [C-005].

**Alternatives.** Current-driven switching between domains of different Chern number or valley near coexistence, broad in (ν, D) because of disorder and a first-order transition.

**Standard practice.** A threshold map over (ν, D) compared with the positions of the transitions (P-14).

**Strongest reading.** Noise is not confined to Chern transition lines; it occurs both inside quantized regions and between them.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. S8A, 1G-H, 3B-C
- **Would settle it:** Extract the onset current at every (ν, D) and compare with the transition boundaries.
- **Summary:** lowest-bias noise peaks between opposite-sign states, against the exclusion


### C-08: Extent of the noisy region

**Check.** Figs. 3D and S8 contain no data below ν ≈ -2.61, so the lower bound -2.7 is not shown; the other bounds agree with the map (P-8).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3D, S8
- **Would settle it:** Map down to ν = -2.8 or quote the measured range.
- **Summary:** the noise maps stop at ν about -2.61


### C-09: Noise arises from charge-ordered domains

**Claim (verbatim).** "the most likely origin is current-induced random fluctuations in charge-ordered domains" (p. 6; Abstract)

**Internal evidence.** The case is by elimination: magnetic domains (C-05, holds), Chern domains (C-07, not shown), heating (C-04, not shown). No direct signature of a lattice is presented: no narrow-band noise, no length or frequency scaling with current, no imaging or finite-wavevector probe.

**Literature.** Broadband and telegraph noise accompany crystal breakdown [C-001, C-002] but also arise without sliding, from interacting fluctuators and at a phase transition, in a charge-density-wave material [C-003]. Sliding solids can show washboard peaks at frequencies linear in current [C-002]; none is reported here.

**Authors' best reply.** The wording is hedged ('most likely') and imaging is named as future work (p. 8). The abstract and conclusions nevertheless rest on this identification.

**Alternatives.** Switching between competing phases near a first-order transition; orbital-magnetic domain switching (A-05); heating across a phase boundary (C-04).

**Standard practice.** Narrow-band noise or a second probe of charge order (P-6, P-12, P-14).

**Strongest reading.** A collective state with pinned, metastable configurations, which a charge-ordered state is a reasonable candidate for, overlaps the Chern states.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3; C-002; C-003
- **Would settle it:** Washboard peaks with frequency proportional to current, or local imaging of the crystal in this pocket.
- **Summary:** charge order is a plausible candidate but is not shown to be the most likely source


### C-10: Hysteresis from degenerate domain configurations

**Check.** Metastable configurations would give sweep-dependent states (Fig. 3F). That they are charge domains, and not valley or Chern domains, is not tested (A-05, C-09). The reading holds only as 'metastable configurations of some order'.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1D-H, 3F; C-005
- **Would settle it:** The test proposed under A-05.
- **Summary:** metastability is shown; its charge-order origin is not


### C-11: Scan-to-scan variation below threshold

**Check.** Fig. 3F: 11 scans differ by up to about ±8 µV below roughly 18 nA and converge above. One position in one device.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** visible directly in repeated scans


### C-12: Similar fluctuations in STM

**Check.** The cited preprint reports spectral fluctuations tied to electron crystal phases [C-007], in hexalayer graphene, by tunnelling, with metallic crystals. 'Similar' holds only as a loose analogy.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-007
- **Would settle it:** Say that it is hexalayer graphene with a metallic crystal.
- **Summary:** the source is a different system and probe


### C-13: Overlap of noise, QAH and hysteresis

**Check.** Figs. 1G-H, 3D and 3E occupy broadly the same part of (ν, D). The noisy and hysteretic regions are wider than the quantized ones, and the noise pattern changes with current (Fig. S8), so 'nearly complete overlap' holds as broad overlap, not as coincidence of boundaries.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1G-H, 3D-E, S8
- **Would settle it:** Overlaid contours of the three maps.
- **Summary:** broad overlap holds; the regions do not coincide


## Group C summary

- Verdicts: 4 Supported, 6 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Registry changes made in this phase: none
