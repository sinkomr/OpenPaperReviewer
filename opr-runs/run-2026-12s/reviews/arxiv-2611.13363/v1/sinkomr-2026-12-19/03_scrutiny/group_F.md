# Group F: Coherent phonons

### F-01: The stated 270 fs period

**Claim (verbatim).** "The kinetic profile and a fit curve display a time-dependent modulation of intensity with a periodicity of 270 fs (3.6 THz) (Fig. 4a)." (p. 10)

**Internal evidence.** In Fig. 4a the plotted dashed fit has maxima at ≈0.05, 0.59, 1.17 and 1.73 ps and minima at ≈0.36, 0.88 and 1.40 ps (located from the red pixels of the figure image, reading uncertainty ±0.02 ps): a period of 0.55 ± 0.03 ps, i.e. 1.8 THz (1/0.55 ps = 1.82 THz). The data maxima (≈0.21, 0.63, 1.19, 1.69 ps) and minima (≈0.35, 0.91–0.98, 1.54 ps) have the same spacing, ≈0.5–0.6 ps. A 270 fs period would give about seven maxima in the plotted range (1.9 ps ÷ 0.27 ps); the fit shows four. The stated "270 fs (3.6 THz)" is thus about half the period of the curve in the same figure. The conversion itself is a rounding (1/0.27 ps = 3.7 THz; 1/3.6 THz = 0.278 ps). The sampling step is ≈0.07 ps, so a 270 fs oscillation would be sampled 3.9 times per period, close to the Nyquist limit (period/step = 3.9 versus a minimum of 2). The oscillation amplitude is ≈1.5 × 10^-4 against pre-time-zero scatter of ≈0.7 × 10^-4 (six points, ±0.3 × 10^-4), a signal-to-noise per point of about 2. The fit function, amplitude, damping and their uncertainties are not reported. Between the first maximum and minimum (0.21 → 0.35 ps), the data do fall by 3.5 × 10^-4 in 0.14 ps, which is a half period of ≈0.28 ps, so an additional faster component may be present; if so it is not what the plotted fit shows. The authors' best reply is Fig. 4b, whose highest point is at ≈3.5 THz. Phase 7 re-measured the trace: the fit maxima are at 0.041, 0.602, 1.166 and 1.725 ps (spacing 0.56 ps, 1.79 THz); a least-squares sinusoid with quadratic background fitted to the data points read from the figure has amplitude ≈1.1 × 10^-4 at 1.8 THz against ≈0.3 × 10^-4 at 3.6 THz (residual scatter 0.65 and 0.98 × 10^-4). Fig. 4b is therefore not explained by the data and fit shown in Fig. 4a; the paper does not say what was transformed.

**Literature.** [18] reports a 2D twisting mode but its frequencies were not accessible [C-008].

**Alternatives.** Misplotted fit; two components; noise.

**Standard practice.** Report fitted frequency, damping and phase with uncertainties, after subtracting a smooth background (P-3, P-23).

**Strongest reading.** The 45.9–46.3 eV trace shows a modulation with spacing ≈0.5–0.6 ps (≈1.8 THz) in the plotted fit; a 270 fs component is not demonstrated.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a (fit and data extrema), p. 10
- **Would settle it:** the fitted parameters with uncertainties and the fit overlaid on all data points, with the residual.
- **Summary:** The fit plotted in Fig. 4a has a ≈0.55 ps period (≈1.8 THz), not 270 fs.

### F-02: Highest FFT peak

**Check.** In Fig. 4b the point at ≈3.5 THz is the highest; the points at ≈6.1, ≈5.1 and ≈1.5 THz stand at ≈0.85, 0.77 and 0.62 of its height (±0.03, read from the enlarged panel). The FFT points are spaced ≈0.5 THz, consistent with the ≈2.3 ps trace length (resolution ≈0.43 THz); no window, padding, background subtraction, noise floor or uncertainty is given. The statement is true of the plotted curve, but its significance is not shown: a step-like rise leaves a low-frequency 1/f background in a raw FFT, and the ≈1.5 THz peak lies near the 1.8 THz spacing of F-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The marked point is the highest plotted; its significance is not established.

### F-03: Assignment to the cluster-twisting mode

**Claim (verbatim).** "The periodicity aligns with a coherent phonon motion associated with the twisting of superatomic clusters in an Re6Se8Cl2 layer, primarily driven by the displacement of the corner Se atoms" (p. 10)

**Internal evidence.** The only evidence is the quoted mode window of 1.69–5.25 THz (p. 10): a window this wide contains both the stated 3.6 THz and the 1.8 THz of the plotted fit, so "alignment" does not discriminate between frequencies. Fig. 4c is a schematic. No calculated phonon eigenvector for this mode is given.

**Literature.** [18] (abstract only) reports three types of coherent phonons including "2D synchronized twisting of superatoms in layers" [C-008]; the frequency range, the corner-Se assignment and the mode frequencies could not be checked.

**Alternatives.** Other modes in the range (0D breathing modes, interlayer modes).

**Standard practice.** Identify the mode by its specific frequency and, if possible, polarization or temperature dependence (P-23, P-27).

**Strongest reading.** A twisting coherent phonon of this material is reported in [18]; a specific frequency match is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 10; C-008
- **Would settle it:** the listed mode frequencies of [18] against a fitted frequency with its uncertainty.
- **Summary:** The 1.69–5.25 THz window is too wide to identify a mode; the source was reached only at abstract level.

### F-04: Cosine character implies DECP

**Claim (verbatim).** "The oscillation has a cosine character at t0 that suggests the mechanism of this oscillation is due to displacive excitation of coherent phonons (DECP) rather than impulsive stimulated Raman scattering (ISRS)." (p. 10)

**Internal evidence.** No phase is reported. The fit in Fig. 4a starts at a maximum near 0.05 ps, but the trace rises from zero to its plateau over ≈0.14 ps, the instrument response and the time-zero uncertainty are not stated, and the sampling step is ≈0.07 ps. If t0 is known only to half a step (±0.035 ps), the phase uncertainty at the stated frequency is 360° × 0.035 ps ÷ 0.278 ps = 45° (for the plotted 0.55 ps period: 23°). Cosine and sine phases differ by 90°, so at 3.6 THz a half-step uncertainty is comparable to the separation to be resolved. With a rise time of ≈0.1 ps comparable to the oscillation period, the observed phase also depends on the response function. The model-dependence of the phase of an XUV-probed oscillation (spectral phase, carrier-relaxation dependence) is shown in [39], which resolves it with a 6.4 fs response, finds a small energy-dependent phase (0.05π rad) and concludes that the excitation is "not through a pure displacive excitation" in Te, with "a weak dependence upon carrier relaxation" [C-002].

**Literature.** [37] and [38] were not opened (metadata only; C-012, C-010); the DECP/ISRS phase criterion is recalled here, not verified. [39] gives a case where the phase carries a weak carrier-relaxation dependence [C-002].

**Alternatives.** ISRS or resonant ISRS with a cosine-like phase in an absorbing medium; a phase set by the rise function; a probe sensitive to the phonon through the edge position (a derivative of the line shape).

**Standard practice.** Fit with instrument response, report phase with uncertainty and compare with a control of known excitation type (P-5, P-23).

**Strongest reading.** The plotted fit begins near a maximum; the phase is not determined to the precision needed to separate DECP from ISRS.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, p. 10; SI Note 2; C-002
- **Would settle it:** a global fit with the measured instrument response and t0 (independent calibration), energy-resolved phase, and a pump-polarization or fluence dependence.
- **Summary:** No phase value, response function or t0 uncertainty; the half-step phase uncertainty equals the cos/sin separation.

### F-05: "Only in the positive signal" means hole-mediated

**Claim (verbatim).** "this coherent oscillation is only present in the positive absorption signal at the Re O2 edge, suggesting that DECP is hole-mediated" (p. 10)

**Internal evidence.** One trace averaged over 45.9–46.3 eV is shown (Fig. 4a). No spectrally resolved oscillation analysis is given to show that the modulation is absent from the negative (CB, ≈47.8 eV) region; in Fig. 2a the negative band near 47.5–48 eV varies strongly between delays (strong at ≈0.3 and ≈1.0 ps, weak at ≈0.7 and ≈1.5 ps; reading ±0.1 ps), which looks like the same modulation with the opposite sign. The averaged window (45.9–46.3 eV) lies next to the ≈46.5 eV feature that the authors assign to band-gap renormalisation (C-08), a quantity a lattice mode modulates directly; an oscillating edge position or screening gives a positive signal on one side of an edge and a negative one on the other, without any "hole-mediated" excitation. A positive sign marks increased absorption, not the origin of the driving force.

**Literature.** [39] supports coherent coupling of holes and electrons to the A1 phonon and an oscillating edge shift in Te; it does not derive "hole-mediated" from the sign of the signal [C-002].

**Alternatives.** Phonon-modulated edge energy (derivative lineshape); electron-mediated force; mixed.

**Standard practice.** Energy-resolved phase and amplitude of the oscillation across the whole edge, and pump-energy dependence (P-7, P-10, P-23).

**Strongest reading.** A modulation is visible in one positive-signal window; its absence elsewhere and its hole origin are not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 4a, p. 10; C-002
- **Would settle it:** energy-resolved oscillation amplitude and phase over 40–49 eV after background subtraction.
- **Summary:** One positive-signal window; no energy-resolved analysis, and the cited source does not use the sign argument.

### F-06: Mechanism paragraph

**Claim (verbatim).** "photoexcited holes transporting through metallic sites from Re to Se atoms in Re6Se8Cl2 single crystals" (p. 10)

**Check.** This restates E-03 as a mechanism that "mediates" the phonon; nothing separates it from alternatives. Re6Se8Cl2 is a semiconductor (gap 1.2 eV DFT, 1.6 eV measured [C-001]); the "metallic sites" wording is not defined and no metallic state is shown. At 1.2 pairs per cell the system is strongly excited, so a transient metallic response cannot be excluded, but it is not demonstrated either.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Would settle it:** as E-03 and F-05.
- **Summary:** A mechanism restated from E-03; "metallic sites" is undefined.

### F-07: Energy transfer to adjacent interclusters

**Claim (verbatim).** "hole transport from Re to Se atoms displacively excites coherent cluster twisting phonons, which facilitate energy transfer towards adjacent interclusters within 2D metal layers" (p. 11)

**Check.** No measurement addresses energy transfer between clusters, "2D metal layers" or displacive excitation (F-04). It is an extrapolation in the closing paragraph; the introduction links such coherent phonons to enhanced thermal transport ([17,25,26]) without a measurement here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** a measurement of heat or energy flow between clusters.
- **Summary:** Closing statement with no evidence behind its second half.

### F-08: Hole-mediated displacive phonon (headline)

**Claim (verbatim).** "We observe phonon oscillations driven by hole-mediated displacive excitations." (Abstract; p. 10)

**Internal evidence.** What is shown: one trace (Fig. 4a) with a modulation of ≈1.5 × 10^-4 (about 2σ per point) on a ≈9 × 10^-4 step and an FFT whose highest point is not clearly above others (F-02). The stated frequency is inconsistent with the plotted fit (F-01); the mode assignment is a wide-window match (F-03); the "displacive" call has no phase result (F-04); "hole-mediated" rests on one window and one sign (F-05). The existence of a modulation (amplitude ≈ 6–8σ for the fitted sinusoid by a simple estimate: σ_A = 0.7 × 10^-4 × √(2/27) = 0.19 × 10^-4, 27 points, giving 1.1/0.19 ≈ 6 for the least-squares amplitude and 1.5/0.19 ≈ 8 for the half peak-to-peak; a white-noise assumption, and the estimate ignores model uncertainty from background subtraction) is plausible, but a coherent phonon attribution requires frequency, damping and phase.

**Literature.** [39] is a more complete demonstration in another material and finds a non-purely-displacive launch [C-002]; [18] supports the existence of a twisting mode [C-008].

**Alternatives.** Phonon-modulated edge shift; electron-driven displacive force; noise-induced structure; a coherent oscillation of a different frequency.

**Standard practice.** As F-04, F-05 (P-23).

**Strongest reading.** A weak modulation of the Re O2 signal at 45.9–46.3 eV is seen, with a frequency of ≈1.8 THz by the plotted fit (3.6 THz by the stated number), consistent with a coherent lattice mode; its displacive and hole-mediated character are not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, p. 10; C-002, C-008
- **Would settle it:** fitted frequency/damping/phase with the instrument response, energy-resolved amplitude and phase maps, and fluence dependence.
- **Summary:** A modulation is visible; frequency, phase and hole-mediation are not established.

## Group F summary

- Verdicts: 1 Supported, 2 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01, F-04, F-05
- Registry changes made in this phase: none
