# Phase 3: Group C, Magnetic-field anisotropy

### C-01: Suppression with perpendicular field

**Check.** Fig. 2a.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2a shows a symmetric peak at zero field.

### C-02: No interference for perpendicular field

**Check.** Geometry of Fig. 1b,c.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A field along the current threads no flux through the barrier cross-section.

### C-03: Suppression fields

**Check.** Figs. 2a and 3a show a faint low-resistance tail beyond both values; the numbers are visual limits.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The maps show these scales, though no threshold criterion is stated.

### C-04: Anisotropy increase

**Claim (verbatim).** "The field anisotropy, γ = B∥ /B⊥ , is thus increased from γtri = 3.18 for the as-grown sample to γJ ≈ 30 for the fabricated junction." (p. 3)

**Internal evidence.** 2.51/0.79 = 3.18; 1.5/0.05 = 30.

**Literature.** Ref. 16 gives 0.79 T and 2.51 T at 300 mK for the trilayer [C-001].

**Alternatives.** Criterion differences account for part of the change.

**Standard practice.** Same criterion for both. (P-4)

**Strongest reading.** The junction's supercurrent is much more anisotropic than the film's resistive transition.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3; C-001
- **Would settle it:** R(B) of the electrodes on this chip.
- **Summary:** The ratios are right, but film critical fields and junction suppression fields are different quantities.

### C-05: Thin-film scenario

**Claim (verbatim).** "we obtain B⊥ ≈ 0.08 T and B∥ ≈ 1.8 T, in reasonable agreement with the measured suppression fields" (p. 3)

**Internal evidence.** Recomputed: ξ = 63 nm gives Φ0/(2πξ²) = 0.083 T and √12 Φ0/(2πξt) = 1.81 T (t = 10 nm). The estimate for B∥ omits junction interference. Pauli limit Δ/(√2 µB) = 0.69 T for 56.5 µeV (g = 2, no spin-orbit).

**Literature.** The paper states both assumptions itself.

**Alternatives.** Electrodes with a much larger gap; strong spin-orbit coupling raising the Pauli limit.

**Standard practice.** Independent gap and ξ. (P-13, P-22)

**Strongest reading.** A possible scenario, as the paper calls it, not a test of it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Would settle it:** Electrode Hc2 and Tc after fabrication.
- **Summary:** The estimate uses the unmeasured 56.5 µeV gap, and 1.5 T is about twice the paramagnetic limit that gap implies.

### C-06: In-plane fall-off is orbital

**Claim (verbatim).** "ISW falls off following the junction’s own orbital suppression" (p. 5)

**Internal evidence.** For device A, width W ≈ 17 µm (√300 µm²). Uniform junction: minima at multiples of ΔB = Φ0/(W d). With d = 1.5 nm (barrier only) ΔB = 80 mT; with d_eff = t_Si + 2λ tanh(t/2λ) = 11.4 nm (λ = 29 nm from ref. 16, t = 10 nm) ΔB = 10 mT, i.e. about 19 to 143 flux quanta at 1.5 T. Fig. 4b (about 2 mT steps to ±150 mT) and Fig. 3a show no minima; ISW rises to about 65 mT and then falls smoothly. Smooth survival to 1.5 T needs current paths narrower than about 0.1 µm (d_eff) to 0.9 µm (barrier only).

**Literature.** Effective magnetic thickness and Fraunhofer form for thin-electrode junctions [C-007]; ref. 16 λ = 29 nm [C-001].

**Alternatives.** Field misalignment cannot remove flux through the barrier. Strongly disordered Jc gives irregular modulation, not a smooth envelope. Localised paths fit.

**Standard practice.** Show the interference pattern, or explain its absence. (P-9, P-13, P-24)

**Strongest reading.** ISW decreases smoothly above the maximum; its cause is not the orbital response of a uniform junction.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a; Fig. 4b; Fig. 1c; C-007
- **Would settle it:** Interference measurement on junctions of different widths, field aligned in each in-plane direction.
- **Summary:** A uniform junction about 17 µm wide should show interference minima every 10 to 80 mT; none appears from 0 to 1.5 T.

### C-07: Unusual enhancement

**Check.** Standard; the enhancement is unusual, though reported before (refs. 30, 31).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** This is standard behaviour.

## Group C summary

- Verdicts: 4 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-06
- Registry changes made in this phase: none
