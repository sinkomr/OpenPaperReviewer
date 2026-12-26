# Group A: design and model

### A-01: Chebyshev synthesis and Table I

**Check.** Each section in Table I has Ze·Zo = 2500 Ω² (54.73×45.68 = 2500.1), and an ideal TEM cascade of the five sections computed for this review gives at most 0.31 dB imbalance and exactly 90° over 4–20 GHz, which matches the simulated ripple of Fig. 6b in size. Cristal and Young tabulate five-section equal-ripple couplers [C-009].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: §II-A, Eq. 2, Table I
- **Summary:** Table I reproduces an equal-ripple five-section 3 dB coupler.

### A-02: Design targets and 26 dB

**Check.** Eq. 1 with 0.5 dB (g = 1.059) and 5° gives 25.6 dB. The companion figure of 1.25 dB and 8° gives 20.0 dB. Both agree with the text.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 1
- **Summary:** Recomputed from Eq. 1.

### A-03: Table II modal parameters

**Claim (verbatim).** "Table II summarizes the extracted modal parameters of the unloaded coupled-line subsection" (§II-B)

**Internal evidence.** The impedances follow from the listed L′ and C′: √(1656.0/39.2)×√1000 = 205.5 Ω and √(232.7/235.6)×√1000 = 31.4 Ω. The units printed (nH/mm, pF/mm) do not: they give a phase velocity 1/√(L′C′) = 1.2×10⁵ m/s (even) and a 12 GHz quarter wave of about 2.6 µm, against a millimetre-scale device. Read as nH/m and pF/m the velocities are 0.41c and 0.45c, as expected for a line on alumina with SiO₂.

**Literature.** None needed.

**Alternatives.** A unit-label slip is the only reading that fits.

**Standard practice.** P-13, P-14.

**Strongest reading.** The numbers are right with units of per metre.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table II
- **Would settle it:** a corrected table.
- **Summary:** Impedances recompute, but the L′ and C′ units are wrong by a factor of 1000.

### A-04: Bare-line impedances

**Check.** 205.7 Ω against a 205.10 Ω target and 31.4 Ω against 12.19 Ω (Tables I, II).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Tables I and II
- **Summary:** Follows from the two tables.

### A-05: Optimised loaded-section impedances

**Claim (verbatim).** "The coupling capacitances were then numerically optimized … yielding: Z0e = 207.0 Ω, Z0o = 10.3 Ω." (§II-B)

**Internal evidence.** The text says the capacitors have no effect on the even mode, so the even-mode image impedance of the cascade (Eqs. 11, 13) must equal the bare 205.7 Ω of Table II, not 207.0 Ω (0.6 % apart). Z0o depends on frequency: Fig. 4c falls from about 11 Ω at 5 GHz to about 9 Ω at 12 GHz and 2 Ω near 16.7 GHz, then rises to about 13 Ω. The frequency of the 10.3 Ω value is not given. Eqs. 8–13 need a subsection length, which is not stated. A recomputation for this review with the Table II values reproduces the shape of Fig. 4c for a length near 0.3 mm. With 2.2 mm/4, taking the 2.2 mm of Fig. 3 as the four subsections, the odd mode is in a stop band at 12 GHz and does not reproduce the figure. The 2.2 mm label may measure something else.

**Literature.** None needed.

**Alternatives.** The quoted values may come from an optimiser objective averaged over the band, or from slightly different line parameters.

**Standard practice.** P-2.

**Strongest reading.** Loading brings the odd-mode impedance to roughly 9–11 Ω over the lower and middle band. The text says these values were only a starting point for full-wave optimisation, so no measured result depends on them.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §II-B, Fig. 4c, Table II
- **Would settle it:** the subsection lengths and the frequency (or band) at which 207.0 and 10.3 Ω were evaluated.
- **Summary:** Even-mode value disagrees with Table II; subsection length is not given; odd-mode value varies strongly with frequency.

### A-06: Niobium loss

**Check.** A superconductor well below its transition and gap frequency has very small RF surface resistance; the Nb gap frequency is far above 20 GHz (established; recalled, no source opened). The claim concerns the conductor only and says nothing about the measured loss (see C-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §II-A
- **Summary:** Established property of superconductors.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
