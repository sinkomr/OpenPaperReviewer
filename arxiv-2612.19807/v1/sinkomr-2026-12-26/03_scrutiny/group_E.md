# Group E: Carrier damping model

### E-01: One coupling constant

**Claim (verbatim).** "With the measured carrier conductivity of each channel, one coupling constant describes the broadening of the co-rotating phonon below the crossing and the narrowing of the counter-rotating one" (Abstract)

**Internal evidence.** Λ = 0.0088±0.0009 fits ∆Γ in regime I (6 points), and the other fits agree. The same law fails in regime III (excess 0.046 THz, stated). Regime-I ∆Γ (about 0.021 THz at 0.6 T) is about four times the toy-model window contribution (0.005), so most of the channel difference below the crossing is not reproduced by that bias; a large part of the Γ− narrowing is (C-04). The toy model does not match the data quantitatively (05, Topic 1). The attribution rests on two monotonic drifts.

**Literature.** No outside source bears on this beyond those cited in the paper.

**Alternatives.** Field-dependent window bias; other monotonic field dependence of Γ.

**Standard practice.** Window-modelled widths.

**Strongest reading.** Within the fitted widths, one Λ describes regime I.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S3, Sec. S7; C-001
- **Would settle it:** Refit widths without window bias, then repeat Table S3.
- **Summary:** A single Λ describes the fitted widths; a model test indicates a field-dependent window bias that could account for much of the counter-rotating narrowing.

### E-02: Carrier share of linewidth

**Claim (verbatim).** "attributes (59 ± 8)% of the zero-field linewidth to the carriers" (Abstract; Sec. S4 D)

**Internal evidence.** The share is 2ΛσD1/Γ(0.1 T): 2×0.0088×2.11 = 0.037 of 0.062 (60%), with Γ0 = 0.025-0.029 THz extrapolated to σD1 = 0. Numerator and denominator come from fitted widths. A toy film with no coupling (05, Topic 1), processed with the paper's 3.6 ps window, gives 0.064 THz for a true 0.025 THz line (0.072 at 3.35 ps, 0.058 at 3.85 ps). Such a bias in the data would inflate the denominator and Γ0, so the share of the intrinsic linewidth could not be read from these fits. The paper also notes that the exact pole solution changes Λ by about 30% (p.17).

**Defence.** The slope Λ comes from the difference between channels in regime I (Table S3, Sec. S4 D). The uncoupled toy film gives Λ of about 0.0015 there against the measured 0.0088, so most of that carrier-dependent part is not window bias. A carrier contribution therefore survives; its 59% share does not. The toy also overstates the measured splitting at 1.6 T tenfold and does not reproduce the Γ+ rise, so the size of the bias in the data is not known.

**Literature.** [C-001] shows the window length affects width and amplitude, and judges 3.33 ps a credible compromise for a 1.6 µm film.

**Alternatives.** Instrument or processing broadening.

**Standard practice.** Show Γ versus window length or fit the windowed model (P-16).

**Strongest reading.** Part of the fitted zero-field width, a few hundredths of a THz, follows the carrier conductivity; its fraction of the intrinsic linewidth is not measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. S4 D, Table S3, Sec. S1 C, Fig. S1; C-001
- **Would settle it:** Zero-field spectra analysed with a window-included model; or a film with a different carrier density at the same processing.
- **Summary:** A carrier-dependent part of the fitted width is indicated, but the 59% share of the linewidth is not shown to be free of window broadening.

### E-03: Damping rather than splitting

**Claim (verbatim).** "because the cyclotron resonance is as broad as the phonon frequency, this coupling appears in the damping rather than in the splitting of the two circular phonons." (Abstract; Sec. S7 D)

**Internal evidence.** Eq. S29 re-derived and correct: the splitting/width ratio (ν0²−νc²−γ²)/(4γν0) is independent of g and small for γ≈ν0. With the measured σD2 the carrier term predicts the co-rotating phonon above, the opposite of the data (χ²/dof 91, p.19). So the damped model explains why the splitting from the coupling is small, not the splitting observed. The field-like vertex behind a real Λ is also rejected by the paper's own asymmetry (E-06).

**Literature.** No outside source bears on this beyond those cited in the paper.

**Alternatives.** No further ordinary alternative beyond those above.

**Standard practice.** Items P-6, P-9 apply; no further gap the claim needs closed.

**Defence.** The paper says itself that the carrier term has the wrong sign for the measured splitting (p.5, "Beyond one coupling constant"; Sec. S7 A) and that the frequency shifts need other contributions (Conclusions). The algebra is a statement about the coupling, and the carrier-dependent width it rests on survives the window test in part (E-02). Severity stays Major only because the rubric's headline rule requires it for an Abstract claim that holds in a narrower form; the narrowing asked for is small: the damping statement is a model result, and the measured splitting is not explained by this coupling.

**Strongest reading.** In a damped two-mode model with γ ≈ ν0, a given coupling shifts the channels much less than the undamped formula implies.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. S29, Sec. S7 A, S7 D
- **Would settle it:** A fit of the full complex response (Eq. S24) to both channels.
- **Summary:** The algebra holds for the model; the measured splitting is not explained, as the paper states, and the coupling rests on fitted widths.

### E-04: Zero-parameter prediction at B×

**Claim (verbatim).** "At B×, the same constant predicts ∆Γ = 0.024 THz with no free parameter, as observed." (p.5)

**Internal evidence.** 2×0.0088×(2.84−1.48) = 0.024. Read from Fig. 3b, ∆Γ is about 0.030 at 1.1 T and 0.020 at 1.3 T: the point lies on the steep part of the resonance, which in the fit of Sec. S7 B has a zero at B×.

**Literature.** No outside source bears on this beyond those cited in the paper.

**Alternatives.** No further ordinary alternative beyond those above.

**Standard practice.** Items P-12 apply; no further gap the claim needs closed.

**Strongest reading.** The number recomputes, but ∆Γ varies from about 0.03 to 0.02 across the crossing, so agreement at one field is weak.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b, Sec. S5
- **Would settle it:** the analysis named under A-03 (window-modelled refit).
- **Summary:** The number recomputes, but ∆Γ varies from about 0.03 to 0.02 across the crossing, so agreement at one field is weak.

### E-05: Field-like vertex cannot give both

**Claim (verbatim).** "so the damping and the charge dressing cannot come from one field-like coupling [51, Sec. S7 D]." (p.5)

**Internal evidence.** Ξ from 1/q = −0.15 gives Λ = 0.0007–0.0009 against 0.0088. Recomputed Λ from Eq. S23 with Ξ = 0.079 per kS/cm and Ω0 ≈ 20 THz: 6×10^-4, consistent. The asymmetry is itself window-sensitive (toy model +0.08 offset), so the factor is uncertain, but the paper states the conclusion.

**Literature.** No outside source bears on this beyond those cited in the paper.

**Alternatives.** No further ordinary alternative beyond those above.

**Standard practice.** Items P-6 apply; no further gap the claim needs closed.

**Strongest reading.** so the damping and the charge dressing cannot come from one field-like coupling [51, Sec. S7 D].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. S23, Sec. S7 D
- **Summary:** Given the fitted values, the implied Λ differ by 10–13 times; note this is the premise of Eq. (1).

### E-06: Coupling strength like Cd3As2

**Claim (verbatim).** "The dimensionless constant λ = 2g+^2/ν0^2 is 0.13 ± 0.01 at 0.6 T and 0.079 ± 0.008 at B× [51, Table S4], similar to λ ≈ 0.09 in Cd3As2 [34]." (p.5)

**Internal evidence.** Table S4 gives λ = −0.008 (splitting), 0.079–0.15 (damping), 0.011–0.012 (dressing), 0.005 (narrow mode), about 0.2 (high-field tail). The damping value assumes the field-like coupling that Sec. S7 D shows is inconsistent with the asymmetry, and it uses fitted widths (E-02). Only the damping value is quoted as comparable with Cd3As2, whose λ comes from a splitting.

**Literature.** Cheng et al. obtain λ ≈ 0.09 from the phonon splitting with an undamped model [C-003].

**Alternatives.** No further ordinary alternative beyond those above.

**Standard practice.** Items P-3, P-9 apply; no further gap the claim needs closed.

**Strongest reading.** Under the field-like assumption and the fitted widths, λ is of order 0.1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S4, Sec. S7 D; C-003
- **Would settle it:** Independent vertex determination.
- **Summary:** λ depends on a vertex the paper's own asymmetry rejects; Table S4 spans −0.008 to 0.2.

### E-07: Effects beyond one coupling

**Claim (verbatim).** "The frequency shifts and lineshape changes require contributions beyond this coupling." (Abstract)

**Internal evidence.** The carrier term fails for splitting (χ²/dof 91 and 76) and for widths above the crossing.

**Literature.** No outside source bears on this beyond those cited in the paper.

**Alternatives.** No further ordinary alternative beyond those above.

**Standard practice.** Items P-10 apply; no further gap the claim needs closed.

**Strongest reading.** The frequency shifts and lineshape changes require contributions beyond this coupling.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S3
- **Summary:** The carrier term fails for splitting (χ²/dof 91 and 76) and for widths above the crossing.

## Group E summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
