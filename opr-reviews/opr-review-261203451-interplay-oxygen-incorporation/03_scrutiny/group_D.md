# Group D: Electrical transport

Passages re-read: Experimental p. 3; pp. 8–9; Fig. 7; SI pp. 18–20 (Figs. S6–S8, Eqs. 1–3); Table S2.

### D-01: ~25-fold reduction of room-temperature resistivity

**Claim (verbatim).** "simultaneously reduces the room-temperature resistivity by more than one order of magnitude (approximately 25-fold)." (Abstract)

**Internal evidence.** Table S2 gives ρ = 1.05 × 10^5 Ω·cm for LCO_0 and 4.2 × 10^3 Ω·cm for LCO_200, a ratio of exactly 25. Fig. 7a and Fig. S7 (ln ρ ≈ 11.55 and 8.35 at 1/T ≈ 0.0033 K^-1) agree. Fig. S6 gives the raw conductances at ~30 °C: 7.97 × 10^-10 S (LCO_0) and 1.43 × 10^-8 S (LCO_200), a ratio of 18. Taking ρ × G, the effective geometric factor is ~8.4 × 10^-5 cm for LCO_0 but ~6.0 × 10^-5 cm for both LCO_200 and LCO_400. Different film thicknesses or contact geometries could account for this, but the paper gives neither the electrode geometry nor per-sample thicknesses (P-34). On either number the change exceeds one order of magnitude. LCO_0 at ~1 × 10^5 Ω·cm is at the stated limit of the setup (D-03 discusses this). The measured currents (~1.6 × 10^-11 A at 0.02 V) are still well above the 10^-12 A sensitivity.

**Literature.** Not needed for the measurement.

**Alternatives.** Contact resistance in this two-electrode, pressed-contact method (P-33) adds to the film resistance, and could differ between samples with different surfaces. LCO_0 has the roughest perovskite surface. A substrate contribution is excluded by the >10^12 Ω·cm substrate value. A conducting reduced-STO layer is unlikely, because growth was oxidising and the most resistive film is the least oxidised.

**Standard practice.** Four-terminal or van der Pauw geometry, a stated geometric factor and thickness per film, and an uncertainty (P-33, P-34, P-3). These are needed for the 25 to be a precise number. "More than one order of magnitude" survives without them.

**Strongest reading.** Room-temperature resistivity is lower by more than an order of magnitude in LCO_200 than in LCO_0. The figure is 18–25-fold depending on the unstated geometric factor.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table S2; Fig. 7a; Fig. S6

### D-02: LCO_200 and LCO_400 differ by nearly an order of magnitude

**Check.** ρ is 4.2 × 10^3 vs 3.2 × 10^4 Ω·cm (Table S2), a ratio of 7.6. The raw conductances (1.43 × 10^-8 vs 1.87 × 10^-9 S, Fig. S6) give 7.6 as well. "Nearly one order of magnitude" is fair. The values come from single films with no uncertainty (P-17).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-03: Setup sensitivity and range

**Check.** At 0.02 V and 10^-12 A, the minimum conductance is ~5 × 10^-11 S. The lowest conductance reported (LCO_0, ~8 × 10^-10 S at 30 °C) is 16 times above it, so the measured range is within the instrument's stated capability. The PPMS resistance-limit arithmetic (50–100 MΩ, then π/ln2 × R, then 230–460 MΩ/sq, then 690–1380 Ω·cm at 30 nm) checks out. The apparatus is documented only in an SSRN preprint with no identifier (ref. 20, not checked).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-04: Linear I–V confirms ohmic contact

**Claim (verbatim).** "A linear I–V response was obtained under a load of 11 kg, confirming ohmic contact." (p. 3)

**Internal evidence.** Fig. S6 shows linear I–V curves through the origin over −0.02 to +0.025 V at each temperature. The range is only ±20 mV. Pressed contacts under an 11 kg load are not described (material, area, spacing). The measurement is two-electrode, so a linear contact resistance in series with the film cannot be separated from it (P-33).

**Literature.** Not needed.

**Alternatives.** A linear but large contact resistance, or a non-linearity appearing above ~25 mV, would give the same curves.

**Standard practice.** I–V over a wider range, and a four-terminal or transmission-line measurement to separate contact resistance (P-33, P-36). Needed only to make the absolute ρ values precise.

**Strongest reading.** I–V is linear over ±20 mV. This shows no rectification in that range, but does not show that contact resistance is negligible.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S6; Experimental p. 3
- **Would settle it:** A four-terminal or transmission-line measurement on one film to give the contact-resistance fraction.

### D-05: Thermally activated semiconducting behaviour

**Check.** Fig. 7b and Fig. S6 show resistivity falling with temperature by about ×13 between ~303 and ~353 K for every film. The claim is plain from the data.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-08: SPH representation yields the best linearity

**Claim (verbatim).** "Within this relatively narrow temperature window, Mott variable-range hopping (VRH), small-polaron hopping (SPH) and Arrhenius law provide reasonable descriptions of the data, although the SPH representation yields the best linearity (Fig. S7)." (p. 9)

**Internal evidence.** The R² values printed in Fig. S7 are, for Arrhenius / SPH / VRH: LCO_0 0.72 / 0.74 / 0.76; LCO_200 0.93 / 0.94 / 0.93; LCO_400 0.92 / 0.93 / 0.93. For LCO_0, VRH has the highest R². For LCO_400, SPH and VRH tie. SPH is best only for LCO_200, by 0.01. With 6 points over 50 K, differences of 0.01–0.02 in R² do not discriminate between models (P-44). The LCO_0 fits are dominated by one point (353 K) that lies far below the line in all three panels.

**Literature.** Not needed.

**Alternatives.** Not applicable; this concerns the paper's own fit statistics.

**Standard practice.** Residual plots and a stated criterion. Over such a narrow window no model choice is expected, and the first half of the sentence already says so.

**Strongest reading.** All three models fit comparably. SPH is not the best for LCO_0 by the paper's own R².

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S7 (R² values)
- **Would settle it:** Not needed; the R² values printed in Fig. S7 already show it. A residual analysis would show whether any model is preferred.

### D-06: Ea lowest for LCO_200 (337 meV), > 400 meV for the others

**Claim (verbatim).** "The optimally grown film LCO_200 exhibits the lowest activation energy (Ea = 337 meV), whereas the less conductive samples display larger values (Ea > 400 meV)." (p. 9)

**Internal evidence.** Averaging the Arrhenius and SPH values in Fig. S7 gives LCO_200 (0.323 + 0.35)/2 = 0.337 eV ✓ and LCO_0 0.425 eV ✓, but LCO_400 (0.355 + 0.45)/2 = 0.40 eV. Fig. S8 plots ~0.436 eV for LCO_400, which differs from 0.40 eV (P-13). Fitting ρ and ρ/T to the same data should give SPH and Arrhenius energies that differ by about k_BT ≈ 0.027 eV, as they do for LCO_0 (0.03) and LCO_200 (0.027). For LCO_400 they differ by 0.095 eV. The LCO_400 Arrhenius panel also runs to 1/T ≈ 0.0034 K^-1 (≈ 293 K), while its SPH panel and Fig. 7b stop at ≈ 303 K. That points to a different temperature axis in that one fit (P-13, P-16). The error bars in Fig. S8 (LCO_0 ≈ ±0.08 eV, LCO_200 ≈ ±0.04 eV) overlap, so LCO_200 being lowest is not resolved against LCO_0 (P-18, P-46). The caption of Fig. S8 describes black and red points, but only one series is shown.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Consistent fitting inputs across models, and differences judged against the stated error bars (P-46, P-18).

**Strongest reading.** LCO_200 has the lowest central Ea (~0.34 eV). The LCO_400 value is internally inconsistent (0.40 vs 0.44 eV, with the two model fits not mutually consistent). The differences are within the stated uncertainties.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. S7, S8; p. 9
- **Would settle it:** Refitting LCO_400 with the same temperature values in both models, and stating Ea for each film with an uncertainty.

### D-07: Oxygen vacancies as compensating defects explain LCO_0's high ρ

**Check.** The claim is worded "consistent with". LCO_0 has both the largest c and the highest ρ, which fits hole compensation in a p-type self-doped cobaltite (ref. 8, record checked). The carrier type was not measured: there is no Hall effect and no measured S. The co-variation does not separate compensation from the lower crystalline quality of LCO_0 seen in RHEED and peak intensity. As a consistency statement it holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group D summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02 (E-03, E-05, F-01, F-02); D-06 (F-05)
- Registry changes made in this phase: D-05 split into D-05 (thermally activated behaviour) and D-08 (SPH best linearity)
