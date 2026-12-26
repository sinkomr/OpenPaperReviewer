# Group D: Parasitic loss, dephasing and Kerr

### D-01: Extra loss attributed to idler swaps

**Claim (verbatim).** "We attribute the extra loss rate κa to parasitic 1-photon swap between the memory and modes of the buffer line at ωa ± ωJ [55]." (p. 5)

**Internal evidence.** Review fit of Table S3 against cos²: unweighted slope 3.8 MHz, error-weighted 2.3 MHz with reduced χ² ≈ 41, against 2.9 MHz quoted. The inferred Re Z is 3 to 4 times the HFSS value and the difference is attributed to fabrication without a test. Eq. (S15) also uses a prefactor 4 where a golden-rule estimate with the paper's zero-point φa gives π, which would raise the inferred Re Z to about 2.3 Ω (review calculation).

**The paper's reply.** The population tail of Fig. 3c indicates loss well above the off-state value at |cos| = 0.192 (see C-05), and the as-fabricated circuit model of Fig. S12 gives about 1.5 to 2 Ω at the idler frequencies, the order of the inferred 1.8 Ω. Neither isolates the mechanism.

**Alternatives.** Flux-line coupling or quasiparticle and other modes changing with flux; the fitting artefact of C-05 (which grows with κ2 ∝ EJ²).

**Standard practice.** An independent impedance measurement or a controlled change (P-12).

**Strongest reading.** Some extra memory loss that grows with EJ is likely; the idler-swap mechanism is a plausible order-of-magnitude explanation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; paper: Table S3; paper: Sec. VII C
- **Would settle it:** Extract κa with a correct model, and vary Re Z(ωa ± ωJ) (another filter length) or measure it in situ.
- **Summary:** Idler swaps are a plausible cause of the extra loss, but its EJ² law rests on a doubtful extraction and Re Z is not measured independently.

### D-02: Inferred impedance consistent with simulation

**Claim (verbatim).** "yields Re[Z(ωa ± ωJ )] = 1.8 Ω, which is consistent with our electromagnetic simulations [55]." (p. 5)

**Internal evidence.** S VII C: 1.8 Ω is 'a few times larger than the 0.5 Ω predicted' by finite elements. The 5-segment circuit model of Fig. S12 gives about 1.5 to 2 Ω, but its parameters are not stated. Separately, Eq. (S16) has prefactor 4κb where substituting the paper's own Eq. (S15) and κ2 = 4g2²/κb gives 16κb (review algebra; numerically the quoted slopes agree with 16).

**Alternatives.** Fig. S12, a circuit model of the chip as fabricated, gives about 1.5 to 2 Ω (read at 3.5 and 4.6 GHz), which supports 'consistent' for that model. The main text does not say which simulation is meant.

**Strongest reading.** The value is consistent with a circuit model, not with the as-designed simulation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VII C; paper: Fig. S11
- **Would settle it:** Say which simulation it agrees with and how the 'as-fabricated' model was fixed.
- **Summary:** 1.8 Ω agrees with the as-fabricated circuit model (Fig. S12) but is a few times the 0.5 Ω of the as-designed finite-element simulation.

### D-03: Filter extension removes the loss

**Claim (verbatim).** "We find that adding 3 periods to the filter should decrease the loss rate by at least 3 orders of magnitude" (p. 5; Fig. S12)

**Internal evidence.** Read from Fig. S12 at 3.51 and 4.57 GHz (±20 %): 5 segments 1.5 and 2.2 Ω, 11 segments 0.0025 and 0.0040 Ω. Weighted by 1/idler frequency the ratio is about 560. Only at 4.04 GHz does it reach about 1000. The calculation assumes idealized segments.

**Alternatives.** Not applicable.

**Strongest reading.** Between two and three orders of magnitude in an ideal circuit model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S12
- **Would settle it:** Give the computed Re Z at ωa ± ωJ for 5 and 11 segments.
- **Summary:** Fig. S12 gives a factor of about 500-600 at the idler frequencies, slightly under 1000.

### D-04: Dephasing explained by Stark shifts

**Claim (verbatim).** "can be explained by the ac-Stark shift induced by the coupled modes of the environment when they are driven by the dc-voltage-biased SQUID." (p. 5)

**Internal evidence.** The inset compares below EJ/h ≈ 1.5 GHz, where model dots and tomography squares differ by up to about a factor 2. From Table S3, κφ rises by a factor 58 between |cos| = 0.088 and 0.243, while EJ² rises by 7.6 (review calculation), and reaches 12 MHz at 0.439, far beyond the compared range. The paper says the perturbative model overestimates shifts at large EJ.

**Alternatives.** Heating or population of the bias-line mode, pumping of further modes, or model misspecification (κφ absorbs any mismatch).

**Standard practice.** Direct comparison over the whole range (P-8).

**Strongest reading.** At weak coupling, noise acting through mode-induced frequency pulling accounts for the order of magnitude of κφ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c inset; paper: Table S3
- **Would settle it:** Compare κφ with σJ·∂δω/∂ωJ measured at every flux used, up to |cos| = 0.44.
- **Summary:** The comparison covers only weak coupling; fitted dephasing then grows much faster than the EJ² Stark scaling.

### D-05: Perturbative model reproduces spectroscopy

**Claim (verbatim).** "A perturbative model is able to reproduce the memory spectroscopy (Fig. 4c)." (p. 5)

**Internal evidence.** S VII D: amplitudes of all four shifts are arbitrary; one mode is 'undetermined' and quoted as 758 MHz (caption) and 766 MHz (supplement).

**Alternatives.** Any four dispersive features with free amplitudes would fit.

**Strongest reading.** The line shape is consistent with driven modes at these frequencies.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. VII D
- **Would settle it:** Predict the amplitudes from measured mode parameters.
- **Summary:** Positions and widths are reproduced with arbitrary amplitudes and one unidentified mode.

### D-06: Bare self-Kerr bound

**Claim (verbatim).** "At zero EJ , we measure an upper bound of K/2π < 3 kHz for the self-Kerr rate." (p. 5)

**Internal evidence.** Only the method 'Displacing to vacuum [1]' is named.

**Alternatives.** Not testable.

**Strongest reading.** Nothing can be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1, no data
- **Would settle it:** Show the displacement-to-vacuum data and analysis.
- **Summary:** No data or analysis is shown for this bound.

### D-07: Self-Kerr does not increase with EJ

**Claim (verbatim).** "shows that the self-Kerr rate does not visibly increase when EJ rises as expected for dc-voltage-biased junctions [55]." (p. 5; S VIII F)

**Internal evidence.** S VIII F uses a single movie at |cos| = 0.036, below the Fig. 3 working point (0.192) and far below the maximum used (0.439). The deflate and Wigner fits fix K = 3 kHz rather than fit it. The 10 kHz bound is still far below the static value at that flux (A-01).

**The strongest reply.** The Wigner fits at every flux hold K at 3 kHz and reproduce the frames shown (Fig. S15), up to |cos| = 0.243. The paper derives no bound from them, and dephasing and fitted detuning could absorb a Kerr term.

**Alternatives.** At higher EJ, dephasing hides Kerr shear; not tested.

**Strongest reading.** K/2π ≲ 10 kHz at EJ/h ≈ 0.47 GHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. VIII F; paper: Fig. S16
- **Would settle it:** Kerr bounds at two or more higher EJ values, including the working point.
- **Summary:** The bound (≲10 kHz) is taken at one weak-coupling flux, so no trend with EJ is measured.

### D-08: Splittings identified with a bias-line mode

**Claim (verbatim).** "the first two splittings correspond to the single- and two-photon driving of a well-identified standing wave mode" (p. 5; Fig. 4c)

**Internal evidence.** V = h f/2e gives 0.47 µV and 0.94 µV for 227 and 454 MHz, where the features are; Fig. S7 shows emission at ωb ± ωc.

**Alternatives.** The assignment to the bias line rests on a reported shift with line length (data not shown).

**Strongest reading.** As claimed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S7; paper: Fig. 4c
- **Summary:** Features sit at 0.47 and 0.94 µV, matching 227 MHz and twice it; emission sidebands give the same frequency.

## Group D summary

- Verdicts: 1 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-04, D-05
- Registry changes made in this phase: none
