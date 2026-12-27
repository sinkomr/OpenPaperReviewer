# Group D: Normal-state conduction regimes and hopping

Re-read: pp. 4–5, Figs. 5, 6, 7 (Fig. 7 viewed at 250 dpi), source C-009 on the VRH regime.

### D-01: Weak temperature dependence at 150–250 K, disordered metal

**Claim (verbatim).** "At higher temperatures, approximately 150–250 K, the resistance exhibits weak temperature dependence characteristic of a disordered metallic regime." (p. 4)

**Internal evidence.** No R(T) above 50 K is plotted for the films discussed, except within Fig. 6, whose panels are unlabelled; the sentence that follows says the data "are best described by a monotonic, metallic–like conduction model", but no model, fit or sign of dR/dT is given. Fig. 1's normalisation to 90 K shows R(5 K) > R(90 K) for all films, i.e. resistance rising on cooling below 90 K.

**Literature.** None cited.

**Alternatives.** Not assessable without data.

**Standard practice.** P-1, P-14.

**Strongest reading.** None beyond the statement.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; Figs. 1, 6
- **Would settle it:** R(T) from 300 K to 2 K for representative films, with the model fitted above 150 K.

### D-02: Smooth crossover between 150 and 50 K

**Check.** Asserted without a figure or analysis for this range. It also presupposes that the low-temperature state is hopping (D-04).

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: p. 4
- **Would settle it:** the full R(T) curves and the logarithmic derivative d ln R/d ln T across 2–300 K.

### D-03: ln R is most linear in T−1/4 over 15–50 K

**Check.** Fig. 5 (one unidentified 200 nm film) shows ln R from ≈ 6.35 to ≈ 6.485 over 15–50 K, i.e. a ≈ 14 % change; against T−1/4 the curve is close to straight, while T−1/2 and 1/T bend visibly. The observation is shown for this film. Over a 14 % change and a factor 3.3 in temperature, linearisations have limited power to discriminate exponents (P-43), no residuals or derivative analysis are shown (P-37), and why this film was chosen is not stated (P-18).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-04: Transport below 50 K is 3D Mott VRH, phonon-assisted hopping between localized states

**Claim (verbatim).** "In the insulating regime, low-temperature transport is well described by 3D Mott variable-range hopping (VRH)" / "Below ∼50 K, the resistance is well described by three–dimensional Mott VRH, indicating phonon–assisted hopping between localized states." (Abstract; p. 4)

**Internal evidence.** The slope in Fig. 5 is Δ ln R / Δ T−1/4 ≈ 0.135 / (0.66 − 0.38) ≈ 0.48 K^1/4, so T0 = slope⁴ ≈ 0.05 K, consistent with Fig. 7, where T0 runs from ≈ 5 × 10⁻⁵ to ≈ 0.6 K. In Mott VRH, R ∝ exp[(T0/T)^1/4], and the exponent (T0/T)^1/4 is of the order of the ratio of the optimal hopping length to the localization length. Over the fit window of 15–50 K:

- for T0 ≈ 0.05 K, (T0/T)^1/4 ≈ 0.18–0.24;
- for T0 ≈ 5 × 10⁻⁵ K, it is ≈ 0.03–0.04;
- for the largest T0 ≈ 0.6 K, it is ≈ 0.33–0.45.

For every film in Fig. 7 the exponent is below 1, so the implied hop is shorter than the localization length. That is outside the regime where the Mott law is derived, which requires the hopping length to exceed the localization length (temperatures below the Mott temperature) [C-009]. Put differently, T0 is two to six orders of magnitude below the measurement temperatures. A Mott-VRH system has T0 far above T. The exponential factor exp[(T0/T)^1/4] changes by only ≈ 1–12 % across 15–50 K. Most of the resistance is in the prefactor, which is what a disordered metal with a weak correction looks like, not a hopping insulator. "Insulating regime" is also not defined: the 1.1–3 sccm films of Fig. 1 change resistance by only 10–40 % between 90 K and 5 K, and several Fig. 7 films superconduct.

**Literature.** C-009 states Mott's argument and defines the VRH regime as the temperatures where the Mott hopping length exceeds the localization length, i.e. below the Mott temperature. It treats 1D wires, but Mott's argument is stated generally there. The paper cites no source for applying VRH with T0 ≪ T. Refs. 34 and 36 (hopping studies) are listed but not cited in the text.

**Alternatives.** Quantum corrections to the conductivity of a disordered metal (weak localization and electron–electron interaction, giving a weak rise of R on cooling), and granular-metal or tunnelling-between-grains conduction, produce small, smooth upturns that can look straight against T−1/4 over a narrow window. Nothing in the paper tests them (no magnetoresistance in the normal state, no fit to √T or ln T forms, no d ln R/d ln T analysis).

**Standard practice.** P-11, P-42 to P-44: a VRH assignment normally shows (T0/T)^p ≫ 1, a self-consistent hopping length and localization length, and a derivative (reduced activation energy) analysis over a wide range.

**Strongest reading.** Over 15–50 K, ln R of the films is closer to linear in T−1/4 than in T−1/2 or 1/T (D-03). The fitted T0 values are not consistent with Mott hopping as the mechanism. That empirical statement is registered separately as D-03; the claim judged here is the mechanism.

- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 5 slope, Fig. 7 T0 values, fit window 15–50 K (p. 4–5); C-009
- **Would settle it:** a reduced-activation-energy plot, w = d ln R/d ln T against T over 2–100 K, with fits of disordered-metal quantum-correction forms alongside the VRH form, and the localization length implied by T0 for a stated density of states.

### D-05: VRH most pronounced at room-temperature deposition, window narrows with heating

**Check.** Rests on the unlabelled Fig. 6 (see B-10) and on the VRH assignment (D-04). The observation that heated films are more metallic may hold, but which curve is which cannot be read from the figure.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-10, D-04
- **Basis:** paper: Fig. 6
- **Would settle it:** labelled Fig. 6 panels with deviation temperatures marked.

### D-06: T0 increases monotonically with R□

**Check.** Fig. 7 (25 room-temperature films) shows a steep, consistent rise of T0 with R□ over ≈ 1.5 decades in R□, with scatter of a factor ≈ 2–10 at fixed R□ (e.g. near 130 Ω/□ and at the high-R□ end, where T0 runs from ≈ 0.06 to ≈ 0.6 K). As a trend the statement is shown. T0 is the fourth power of the slope of ln R against T−1/4, so it tracks how strongly resistance rises on cooling, which in disordered films commonly grows with R□ whatever the mechanism. The text says the fits were over 15–50 K, the Fig. 7 caption 5–50 K (P-8, P-12).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-07: T0 spans about four orders of magnitude, showing tunable localization strength

**Claim (verbatim).** "Across the dataset, T0 varies by nearly four orders of magnitude, from ∼ 10−5 to ∼ 10−1 K, demonstrating the broad tunability of the localization strength achieved in these systems." (p. 5)

**Internal evidence.** Fig. 7 shows T0 from ≈ 5 × 10⁻⁵ to ≈ 0.6 K, about four decades, which agrees with "four orders", though the text's endpoints (10⁻⁵ and 10⁻¹ K) differ from the plotted ones by a factor of ≈ 5 at each end. Reading T0 as "localization strength" requires the Mott framework to apply, which the T0 values themselves rule out (D-04).

**Literature.** C-009 (see D-04).

**Alternatives.** As for D-04 and D-06: T0 here measures the size of a weak resistance upturn.

**Standard practice.** P-11, P-13.

**Strongest reading.** The fitted parameter T0 varies by about four decades across the films.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-04
- **Basis:** paper: Fig. 7; p. 5
- **Would settle it:** as for D-04.

### D-08: T0 scaling confirms disorder-driven localization

**Claim (verbatim).** "Within the Mott VRH framework, larger values of T0 correspond to reduced localization lengths, making the scaling with R□ consistent with disorder-driven localization." / "...confirms disorder-driven localization as the governing mechanism in the normal state." (p. 5; Conclusion)

**Internal evidence.** The reasoning holds only within the Mott framework, whose condition the data do not meet (D-04). No localization length is extracted, and no density of states is given, so the claimed reduction of localization length is not quantified. "Confirms" is stronger than any result shown (P-9). The same monotonic T0–R□ rise is expected from weak-localization and interaction corrections, which also grow with disorder, and which the paper does not test.

**Literature.** C-009.

**Alternatives.** As D-04.

**Standard practice.** P-6, P-9, P-42, P-44.

**Strongest reading.** More resistive films show a stronger low-temperature resistance rise.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-04
- **Basis:** paper: Fig. 7, Conclusion; C-009
- **Would settle it:** as for D-04, plus normal-state magnetoresistance to test for weak localization.

### D-09: Superconducting samples fall on the same T0–R□ trend

**Claim (verbatim).** "Superconducting samples fall on the same trend as non-superconducting films, indicating that superconductivity emerges from a common disorder-controlled electronic landscape rather than from a distinct transport regime." (p. 5)

**Internal evidence.** Fig. 7 does not mark which films superconduct. Fig. 8, which plots only superconducting films, contains three 4.39 W cm−2 triangles at T0 ≈ 0.1–0.12 K and eleven 3.29 W cm−2 squares, while Fig. 7 has no 4.39 W cm−2 series, no triangle above T0 ≈ 0.012 K and only five squares. The superconducting films of Fig. 8 cannot be located in Fig. 7 (P-14, P-15).

**Literature.** None.

**Alternatives.** Not assessable.

**Standard practice.** P-14, P-15.

**Strongest reading.** None beyond the statement.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 7 and 8 legends and data
- **Would settle it:** Fig. 7 with superconducting films marked, and a sample table linking Figs. 7 and 8.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 5 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04 (D-02, D-05, D-07, D-08, E-02, F-03), D-06 (E-05)
- Registry changes made in this phase: none
