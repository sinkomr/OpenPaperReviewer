# Group D: Model against data, and switching edges

Numbers marked "extracted" come from the vector paths or embedded images of the PDF. Refits use this review's implementation of Eqs. (1)–(3).

### D-01: the model reproduces the measured spectra

**Claim (verbatim).** "A Chebyshev-propagator model for the repeated on/off block reproduces the measured spectra" (Abstract)

**Internal evidence.** Fringe positions and their movement with τ agree well in Figs. 3c (centre), 3d and 4. The continuous-drive curve (Fig. 3a), the N = 1 and 2 curves (Fig. 3b) and the central dips of Fig. 3c (model 0.28, data 0.32) agree closely. Elsewhere depths differ: Fig. 3b, N = 3, the plotted model minima are 0.13 and 0.31 where the data give about 0.23 and 0.44; Fig. 3d, the simulation is shallower than the data (1st-percentile Pe 0.34 against 0.20; map rms difference 0.12); Fig. 4 maps differ by rms 0.07 and 0.11. The plotted N = 3 curve follows from the stated coupling only with a different block number (D-02). The curves need a vertical scale (0.77 to 0.93 in this review's refits), a frequency offset (+0.18 MHz in Fig. 3b) and a block number that the paper does not state for most panels. The outer dips need an added phenomenological loss (D-05), which Sec. III.C states openly.

**Literature.** The model class is standard [C-004].

**Alternatives.** The residual depth differences could be a mislabelled block number (D-02), drift of geff, unmodelled decay and readout scaling, or switching transients; none is tested.

**Standard practice.** One stated parameter set, fitted quantities identified, residuals shown (P-2, P-20).

**Strongest reading.** The block model reproduces the positions of the central fringes, their dependence on τ and duty cycle, and their contrast approximately. It has not been shown to reproduce the measured values from one stated parameter set.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3b, 3d
- **Would settle it:** Code or a parameter table (geff, κ, ωq,on, N, offset, scale) with residuals for each panel.
- **Summary:** Central fringe positions are reproduced; depths not everywhere, and fitted quantities are unstated.

### D-02: growth of the dips with N

**Claim (verbatim).** "the same repeated-block model based on Eq. (3) reproduces the emergence and growth of multiple interference dips as the number of on/off blocks is increased." (Sec. III.A)

**Internal evidence.** Data and curves both grow from a shallow dip at N = 1 to three dips at N = 3, at matching positions. With the stated geff/2π = 0.14 MHz and κ/2π = 0.375 MHz, this review's Eq. (3) reproduces the plotted N = 1 and N = 2 curves (rms 0.002 and 0.004, vertical scales 0.90 and 0.86). The curve labelled N = 3 is not reproduced with N = 3 (rms 0.074, free vertical scale; central minimum 0.33 against 0.13 plotted). It is reproduced with N = 6 (rms 0.009, scale 0.75), and nearly with N = 5 (rms 0.024). It can also be matched at N = 3 with geff/2π ≈ 0.20 MHz, or with a free baseline offset, but that needs a scale of 1.24 and an offset of −0.50, which is not physical. The points labelled N = 3 are themselves fitted better with N = 5 (rms 0.029) than with N = 3 (rms 0.055). See figures/fig3b_N3.png.

**Literature.** Not applicable.

**Alternatives.** A wrong block label is the simplest reading; a separately adjusted coupling would also work. The paper states neither.

**Standard practice.** Same parameters for every N, with N as run (P-20).

**Strongest reading.** Eq. (3) reproduces the growth of the dips with N; the block number or parameters of the third curve need correcting or stating.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, Sec. II.B, Eq. (3)
- **Would settle it:** The block number and parameters used for the third data set and curve.
- **Summary:** The curve labelled N = 3 matches the stated parameters only at N of about 6.

### D-03: two-dimensional maps

**Check.** In Figs. 3d and 4 the simulated fringes follow the measured ones (correlation of colour-inverted maps 0.71 to 0.85, this review); depths differ most in Fig. 3d. The claim speaks of capturing the evolution, which holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The evolution of the fringes is captured.

### D-04: fringes confined within the envelope

**Claim (verbatim).** "showing interference features confined within the single-slit, sinc2 Ωτon/2 envelope (dashed black curves)" (Fig. 3 caption)

**Internal evidence.** The dashed curves sit near |Δm|/2π = 0.375/τon (±1.5 MHz at 250 ns, ±0.75 MHz at 500 ns), while the first zero of sinc²(Ωτon/2) is near 0.5/τon. The level drawn (about 10% of the peak) is not defined. Fringes continue outside: Fig. 1c shows them to ±5 MHz.

**Literature.** Not applicable.

**Alternatives.** The outer fringes are attributed by the paper to switching edges (Sec. III.C).

**Standard practice.** Define the plotted contour.

**Strongest reading.** The strong central fringes lie mostly within an envelope whose width scales as 1/τon.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1c, 3d, 4
- **Would settle it:** The formula and level of the dashed curves.
- **Summary:** The envelope level is undefined and weak fringes lie outside it.

### D-05: outer dips come from sharp switching edges

**Claim (verbatim).** "these smaller dips are consequence of sharp on/off switching edges (solid red line) which are not captured with the piecewise-constant model (cyan dashed) where we assume smooth switching." (Fig. 3 caption)

**Internal evidence.** The piecewise-constant model switches instantaneously, so it already contains the sharpest possible edges of the coupling; "smooth switching" does not describe it. An ideal square gate gives harmonic weights falling as sinc² [C-004]. The added model assumes delta-function transients at each edge, whose weights do not fall with k, with fitted gb, Aoff amplitude and phase, none reported. The dips' spacing of 1/tc shows only that they repeat with the gate, which any per-cycle transient would give. The paper itself calls the model phenomenological.

**Literature.** See [C-004].

**Alternatives.** Feed-through or ringing of the microwave switch, flux-line or bias-tee distortion, and a residual tone during the off window all repeat at 1/tc. None is tested.

**Standard practice.** Vary the rise time, record the waveform at the device input (P-8, P-19).

**Strongest reading.** The outer dips are periodic in the gate frequency and are consistent with a once-per-cycle transient of the switching hardware. The paper calls the attribution phenomenological (Sec. III.C), and neither abstract nor conclusion rests on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.C, Eqs. (7)–(9); C-004
- **Would settle it:** Outer-dip depth against gate rise time.
- **Summary:** No edge-rate test; the comparison model already switches instantaneously.

### D-06: positions of central and outer dips

**Claim (verbatim).** "Including the switching-induced loss channels reproduces the positions of both the central and outer dips." (Sec. III.C)

**Internal evidence.** Extracted from Fig. 3c: on the negative side the data minima are at −5.96, −4.80, −3.60, −2.40 MHz and the model's at −6.24, −5.00, −3.76, −2.48 MHz. The differences, 0.28, 0.20, 0.16, 0.08 MHz, grow with detuning: the data are spaced by 1.19 MHz, the model by 1.25 MHz (1/tc for 800 ns). The largest exceed the half width of the model dips. On the positive side the data minima at 1.28, 2.44 and 3.68 MHz lie within 0.08 MHz of model dips; the one at 5.80 MHz has none nearer than 5.00 or 6.24. Central dips agree. See figures/fig3c_outer_dips.png.

**Literature.** Not applicable.

**Alternatives.** A true block time near 0.83 µs, or a frequency-axis scale error, would explain the data spacing; the paper does not discuss either. Fig. 1b shows the same 1.2 MHz spacing.

**Standard practice.** Overlay dip positions against k/tc (P-5).

**Strongest reading.** The model places the central dips correctly and the outer dips to within about 0.3 MHz, a quarter of their spacing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Would settle it:** The measured block period at the device and a fit of outer-dip positions.
- **Summary:** Central and positive-side dips agree; far negative outer dips are off by up to 0.28 MHz.

### D-07: smoother edges suppress the outer dips

**Claim (verbatim).** "these resonances can be suppressed by using smoother pulse edges, which reduce the higher-frequency Fourier components generated by abrupt switching." (Sec. III.C)

**Internal evidence.** No measurement or simulation with smoother edges is shown.

**Literature.** Smoothing reduces high harmonics of a waveform, which is textbook; whether it removes these dips depends on their origin (D-05).

**Alternatives.** A fault independent of edge speed (leakage during off) would persist.

**Standard practice.** A rise-time series (P-19).

**Strongest reading.** A reasonable expectation, not an observation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.C
- **Would settle it:** The spectrum with shaped edges.
- **Summary:** Asserted without data.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
