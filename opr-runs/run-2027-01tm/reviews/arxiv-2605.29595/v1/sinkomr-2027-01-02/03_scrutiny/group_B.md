# Group B: Harmonic signals at zero field

### B-01: Nonlinear 3ω, 5ω, 7ω voltages

**Check.** Fig. 1c shows signals at the three odd harmonics that grow with current well above the scatter of the even channels in Fig. 1d (about 0.02-0.03 µV), with the same magnitudes at 2 µA in Fig. 2a,b.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Figure 1c shows current-dependent odd-harmonic voltages above the noise.

### B-02: Even-odd behaviour at zero field

**Check.** At 2 K, 2 µA (Fig. 2a) the even harmonics (about 3e-9 to 4e-8 V) are one to three orders below the odd ones (4e-7 to 3.4e-6 V); Figs. 1d and 2b agree. An inversion-symmetric conductor with any nonlinear I-V that is odd in current shows this, so it does not identify a mechanism (see G-01). The claim as written (abstract) is about the observation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** At zero field odd harmonics exceed even ones by one to three orders of magnitude.

### B-03: "Higher-order nonlinear transport up to the seventh harmonic order"

**Claim (verbatim).** "Here, we observe higher-order nonlinear electronic transport up to the seventh harmonic order in multilayer magnetic topological insulator MnBi2 Te4." (abstract)

**Internal evidence.** Harmonic voltages at 3ω, 5ω, 7ω are shown (B-01). A perturbative n-th order response j ∝ E^n requires V_nω ∝ I^n at low drive. Marker positions taken from the vector graphics of Fig. 1c and fitted to a·I^k give k = 1.85 ± 0.05 for "3ω", 2.17 ± 0.11 for "5ω" and 2.30 ± 0.19 for "7ω" (statistical errors only), against 3, 5, 7. The authors' own guide curves, read from the same vector paths, have log-log slopes of 1.84, 2.16 and 2.74. With a free constant offset the marker fits give 1.7, 2.0 and 2.6; forcing I^3, I^5, I^7 (with an offset) raises the rms residual two- to four-fold over the free power law. Anchored at the last point, I^5 predicts 0.53 × (0.84/1.24)^5 = 0.08 µV for 5ω at 0.84 µA; plotted: 0.27 µV. I^7 predicts 0.25 × (1.00/1.48)^7 = 0.016 µV for 7ω at 1.00 µA; plotted: 0.10 µV. At 2 µA (Fig. 2a,b) V3ω ≈ 3.4 µV, whereas I^3 scaling from 1.69 µV at 1 µA would give 13.5 µV (the two are separate sweeps). The caption calls the curves "power-law fits as guides to the eye" and states no exponent.

**Literature.** The work on Mn(Bi,Sb)2Te4 [C-006] reports I^3, I^5 and I^7 for its Hall harmonics; that is the expected test.

**Defence.** At low current the 5ω and 7ω points are at noise level: 5ω points up to 0.87 µA alone give 3.0 ± 0.3, and 7ω gives 1.9 ± 0.5, so a cubic-like start cannot be excluded for 5ω, but no order shows its expected slope over its range. The alternating signs (3ω and 7ω positive, 5ω negative) are what an odd nonlinearity would give and are no objection.

**Alternatives.** A drive range beyond the perturbative regime (then 3ω also contains 5th- and 7th-order terms); a threshold-like or non-analytic nonlinearity at a contact or junction; lock-in phase or offset effects. Nothing in the main text excludes these; Supplementary Note 1 is not available. Channel self-heating is very small for Device 1 at these currents (P ≈ (2 µA)² × 184 Ω = 0.7 nW).

**Standard practice.** P-13: departs.

**Strongest reading.** Voltages at odd harmonics up to 7ω are measured. They are not shown to be third-, fifth- and seventh-order responses, and over the plotted range they do not behave as such.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1c, Fig. 2a,b; C-006
- **Would settle it:** log-log V_nω(I) for n = 3, 5, 7 over a decade of current, with X and Y channels, showing slope n at low drive.
- **Summary:** Harmonic voltages are seen, but their current exponents are about 2, not 3, 5 and 7.

### B-04: Earlier work limited to second and third order

**Claim (verbatim).** "experimental harmonic measurements in all studied materials have so far almost exclusively been limited to the second and third harmonic orders." (p. 3)

**Internal evidence.** Asserted with refs. 30-38.

**Literature.** Third- to seventh-order Hall responses in Mn(Bi1-xSbx)2Te4, with I^5 and I^7 scaling, were posted on 23 April 2026 and published on 20 May 2026 [C-006], before this preprint (28 May 2026). The paper does not cite it. That source also calls such studies "scarce".

**Alternatives.** The two studies may be concurrent, and the earlier one measures Hall rather than longitudinal voltages.

**Strongest reading.** As written: the sentence says "almost exclusively", which already allows such exceptions (p. 3). The missing citation is a note for the authors, not a reason to lower the verdict.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 3; C-006
- **Summary:** True as hedged; the earlier seventh-order report in the sister compound should nevertheless be cited.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
